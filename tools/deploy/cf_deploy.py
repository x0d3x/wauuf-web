#!/usr/bin/env python3
"""Despliega un Worker a Cloudflare y versiona el proyecto en GitHub.

Versión portable del script de deploy: lee el token desde la variable de
entorno CLOUDFLARE_API_TOKEN en vez de la bóveda de Muse.

Requisitos: Python 3, Node.js (para npx esbuild).

Uso:
    export CLOUDFLARE_API_TOKEN="<token con plantilla 'Edit Cloudflare Workers'>"
    export GITHUB_TOKEN="<token con Contents read/write en el repo>"   # opcional
    python3 cf_deploy.py --project ./wauuf-web --name wauuf-web \\
        --compatibility-date 2026-07-09 --repo x0d3x/wauuf-web

Tras un deploy exitoso ejecuta gh_snapshot.py (misma carpeta) salvo --no-github.
El tag del snapshot es deploy-AAAAMMDD-HHMMSSZ.
"""

import argparse
import base64
import datetime
import json
import os
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

CF_API = "https://api.cloudflare.com/client/v4"


def cf_token():
    tok = os.environ.get("CLOUDFLARE_API_TOKEN", "").strip()
    if not tok:
        sys.exit("falta CLOUDFLARE_API_TOKEN: export CLOUDFLARE_API_TOKEN=\"<tu token>\"")
    return tok


def cf_api(token, method, path, body=None, content_type=None):
    headers = {"Authorization": "Bearer " + token}
    data = None
    if body is not None:
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        headers["Content-Type"] = content_type or "application/json"
    req = urllib.request.Request(CF_API + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError("Cloudflare API %s %s -> HTTP %d: %s"
                           % (method, path, e.code, e.read().decode()[:300]))


def resolve_account(token, account_id):
    if account_id:
        return account_id
    res = cf_api(token, "GET", "/accounts")
    accs = res.get("result", [])
    if not accs:
        raise RuntimeError("el token no ve ninguna cuenta de Cloudflare")
    if len(accs) > 1:
        names = ", ".join("%s (%s)" % (a["name"], a["id"]) for a in accs)
        raise RuntimeError("el token ve varias cuentas, usa --account-id. Disponibles: " + names)
    return accs[0]["id"]


def build_bundle(project, entry, compatibility_date):
    """Empaqueta con esbuild (mismo criterio que el skill original)."""
    tmp = tempfile.mkdtemp(prefix="cfdeploy-")
    out = os.path.join(tmp, "worker.js")
    cmd = ["npx", "--yes", "esbuild", entry, "--bundle", "--format=esm",
           "--platform=browser", "--target=es2022",
           "--outfile=" + out,
           "--loader:.html=text", "--loader:.css=text",
           "--loader:.png=binary", "--loader:.jpg=binary",
           "--loader:.jpeg=binary", "--loader:.svg=text",
           "--define:process.env.NODE_ENV=\"production\""]
    r = subprocess.run(cmd, cwd=project, capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        raise RuntimeError("esbuild falló:\n" + r.stderr[-2000:])
    with open(out, "rb") as f:
        code = f.read()
    return code


def parse_wrangler(project):
    """Lee vars y bindings simples de wrangler.toml (sin dependencias)."""
    meta = {"vars": {}, "kv_namespaces": [], "r2_buckets": [], "d1_databases": []}
    path = os.path.join(project, "wrangler.toml")
    if not os.path.isfile(path):
        return meta
    section = None
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line.startswith("[vars]"):
            section = "vars"
        elif line.startswith("[[kv_namespaces]]"):
            section = "kv"; meta["kv_namespaces"].append({})
        elif line.startswith("[[r2_buckets]]"):
            section = "r2"; meta["r2_buckets"].append({})
        elif line.startswith("[[d1_databases]]"):
            section = "d1"; meta["d1_databases"].append({})
        elif line.startswith("["):
            section = None
        elif "=" in line and section == "vars":
            k, v = line.split("=", 1)
            meta["vars"][k.strip()] = v.strip().strip("'\"")
        elif "=" in line and section in ("kv", "r2", "d1") and meta[{
                "kv": "kv_namespaces", "r2": "r2_buckets", "d1": "d1_databases"}[section]]:
            k, v = line.split("=", 1)
            meta[{"kv": "kv_namespaces", "r2": "r2_buckets",
                  "d1": "d1_databases"}[section]][-1][k.strip()] = v.strip().strip("'\"")
    return meta


def deploy(token, account_id, name, code, compatibility_date, meta):
    boundary = "----cfdeploy1234"
    metadata = {"main_module": "worker.js",
                "compatibility_date": compatibility_date}
    if meta["vars"]:
        metadata["vars"] = meta["vars"]
    body = b""
    body += ("--%s\r\nContent-Disposition: form-data; name=\"metadata\"\r\n\r\n%s\r\n"
             % (boundary, json.dumps(metadata))).encode()
    body += ("--%s\r\nContent-Disposition: form-data; name=\"worker.js\"; "
             "filename=\"worker.js\"\r\nContent-Type: application/javascript\r\n\r\n"
             % boundary).encode() + code + b"\r\n"
    body += ("--%s--\r\n" % boundary).encode()
    res = cf_api(token, "PUT",
                 "/accounts/%s/workers/scripts/%s" % (account_id, name),
                 body=body,
                 content_type="multipart/form-data; boundary=" + boundary)
    if not res.get("success"):
        raise RuntimeError("deploy rechazado: " + json.dumps(res.get("errors")))
    return res


def main():
    ap = argparse.ArgumentParser(description="Deploy a Cloudflare + snapshot a GitHub.")
    ap.add_argument("--project", required=True, help="carpeta del proyecto")
    ap.add_argument("--name", required=True, help="nombre del worker")
    ap.add_argument("--compatibility-date", default="2026-07-09")
    ap.add_argument("--entry", default="src/index.js",
                    help="entry point relativo al proyecto")
    ap.add_argument("--account-id", default=None)
    ap.add_argument("--repo", default=None, help="dueño/nombre para el snapshot GitHub")
    ap.add_argument("--no-github", action="store_true",
                    help="no crear versión en GitHub")
    a = ap.parse_args()

    project = os.path.realpath(os.path.expanduser(a.project))
    token = cf_token()
    account_id = resolve_account(token, a.account_id)
    acc_info = cf_api(token, "GET", "/accounts/" + account_id)
    acc_name = acc_info.get("result", {}).get("name", account_id)
    print("cuenta Cloudflare: %s" % acc_name, flush=True)

    code = build_bundle(project, a.entry, a.compatibility_date)
    print("bundle: %d bytes" % len(code), flush=True)
    meta = parse_wrangler(project)
    res = deploy(token, account_id, a.name, code, a.compatibility_date, meta)
    etag = res.get("result", {}).get("etag", "?")
    print("OK deploy: worker '%s', etag %s" % (a.name, etag), flush=True)

    if a.no_github:
        print("(snapshot GitHub omitido por --no-github)")
        return

    tag = datetime.datetime.now(datetime.timezone.utc).strftime("deploy-%Y%m%d-%H%M%SZ")
    note = ("deploy cloudflare OK | cuenta: %s | worker: %s | etag: %s | bundle: %d bytes"
            % (acc_name, a.name, etag, len(code)))
    here = os.path.dirname(os.path.abspath(__file__))
    cmd = [sys.executable, os.path.join(here, "gh_snapshot.py"),
           "--project", project, "--tag", tag, "--note", note]
    if a.repo:
        cmd += ["--repo", a.repo]
    r = subprocess.run(cmd, timeout=600)
    if r.returncode != 0:
        sys.exit("deploy OK en Cloudflare, pero el snapshot GitHub falló "
                 "(reintenta gh_snapshot.py con el tag %s)" % tag)


if __name__ == "__main__":
    main()
