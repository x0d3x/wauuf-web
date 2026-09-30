#!/usr/bin/env python3
"""Sube el proyecto a GitHub como una nueva versión (Release + tag + ZIP).

Versión portable del script de versionado automático: lee el token desde la
variable de entorno GITHUB_TOKEN en vez de la bóveda de Muse.

Uso:
    export GITHUB_TOKEN="<token del colega>"
    python3 gh_snapshot.py --project ./wauuf-web --tag deploy-20260930-220000Z \\
        --note "deploy a Cloudflare"

También acepta --repo dueño/nombre o un archivo github.json junto al script:
    {"default_repo": "x0d3x/wauuf-web"}
"""

import argparse
import base64
import hashlib
import io
import json
import os
import sys
import urllib.error
import urllib.request
import zipfile

API = "https://api.github.com"
IDENT = {"name": "wauuf-deploy", "email": "deploy@wauuf.local"}

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist",
             "build", ".wrangler", ".DS_Store"}
SKIP_SUFFIXES = (".map",)


def gh_token():
    tok = os.environ.get("GITHUB_TOKEN", "").strip()
    if not tok:
        sys.exit("falta GITHUB_TOKEN: export GITHUB_TOKEN=\"<tu token>\"")
    return tok


class GHError(Exception):
    def __init__(self, status, body):
        super().__init__("HTTP %d: %s" % (status, body[:200]))
        self.status = status
        self.body = body


def gh_api(token, method, path, body=None, content_type=None):
    headers = {"Authorization": "Bearer " + token,
               "Accept": "application/vnd.github+json",
               "User-Agent": "wauuf-deploy"}
    if body is not None:
        headers["Content-Type"] = content_type or "application/json"
    req = urllib.request.Request(API + path, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            raw = resp.read()
            return resp.status, (json.loads(raw) if raw else None)
    except urllib.error.HTTPError as e:
        raise GHError(e.code, e.read().decode("utf-8", "replace"))


def post_json(token, path, payload):
    return gh_api(token, "POST", path,
                  body=json.dumps(payload).encode(), content_type="application/json")


def list_files(project):
    out = []
    for root, dirs, files in os.walk(project):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and (d == ".github" or not d.startswith("."))]
        for f in files:
            if f.endswith(SKIP_SUFFIXES) or f == ".DS_Store":
                continue
            full = os.path.join(root, f)
            rel = os.path.relpath(full, project).replace(os.sep, "/")
            out.append((rel, full))
    out.sort()
    return out


def make_zip(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for rel, full in files:
            z.write(full, rel)
    return buf.getvalue()


def snapshot(token, project, repo, tag, note):
    project = os.path.realpath(os.path.expanduser(project))

    status, _ = gh_api(token, "GET", "/repos/" + repo)
    if status != 200:
        sys.exit("el repo %s no existe en GitHub" % repo)

    try:
        gh_api(token, "GET", "/repos/%s/commits?per_page=1" % repo)
    except GHError as e:
        if e.status == 409:  # repo totalmente vacío: la Git Data API exige un commit previo
            print("repo vacío: creando README inicial...", flush=True)
            readme = ("# %s\n\nVersionado automático: cada deploy crea un commit, "
                      "un tag y un Release con el ZIP del código desplegado.\n"
                      % repo.split("/")[-1])
            gh_api(token, "PUT", "/repos/%s/contents/README.md" % repo,
                   body=json.dumps({
                       "message": "[bootstrap] README inicial",
                       "content": base64.b64encode(readme.encode()).decode(),
                       "committer": IDENT, "author": IDENT}).encode(),
                   content_type="application/json")
        else:
            raise

    status, ref = gh_api(token, "GET", "/repos/%s/git/ref/heads/main" % repo)
    base_sha = ref["object"]["sha"] if status == 200 else None

    files = list_files(project)
    print("subiendo %d archivo(s) como blobs..." % len(files), flush=True)
    entries = []
    for rel, full in files:
        with open(full, "rb") as f:
            content = f.read()
        try:
            text = content.decode("utf-8")
            payload = {"content": text, "encoding": "utf-8"}
        except UnicodeDecodeError:
            payload = {"content": base64.b64encode(content).decode(), "encoding": "base64"}
        _, blob = post_json(token, "/repos/%s/git/blobs" % repo, payload)
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})

    try:
        _, tree = post_json(token, "/repos/%s/git/trees" % repo, {"tree": entries})
    except GHError as e:
        if e.status == 403 and any(t["path"].startswith(".github/workflows") for t in entries):
            sys.exit("GitHub 403: el token necesita el permiso 'Workflows: Read and write' para versionar .github/workflows/ "
                     "(Settings -> Developer settings -> Personal access tokens -> Fine-grained tokens -> tu token -> "
                     "Repository permissions -> Workflows -> Read and write -> Save).")
        raise
    msg = "[snapshot %s] %s" % (tag, note or "nueva versión")
    # [skip ci]: el commit de versionado no debe disparar el workflow de
    # GitHub Actions (el deploy ya ocurrió o no se desea; evita loops).
    commit_payload = {"message": msg + " [skip ci]", "tree": tree["sha"],
                      "author": IDENT, "committer": IDENT}
    if base_sha:
        commit_payload["parents"] = [base_sha]
    _, commit = post_json(token, "/repos/%s/git/commits" % repo, commit_payload)
    print("commit %s sobre %s" % (commit["sha"][:7], (base_sha or "raíz")[:7]), flush=True)

    if base_sha:
        gh_api(token, "PATCH", "/repos/%s/git/refs/heads/main" % repo,
               body=json.dumps({"sha": commit["sha"]}).encode(),
               content_type="application/json")
    else:
        post_json(token, "/repos/%s/git/refs" % repo,
                  {"ref": "refs/heads/main", "sha": commit["sha"]})

    _, tag_obj = post_json(token, "/repos/%s/git/tags" % repo,
                           {"tag": tag, "message": msg, "object": commit["sha"],
                            "type": "commit", "tagger": IDENT})
    post_json(token, "/repos/%s/git/refs" % repo,
              {"ref": "refs/tags/" + tag, "sha": tag_obj["sha"]})
    print("tag %s -> %s" % (tag, commit["sha"][:7]), flush=True)

    zip_bytes = make_zip(files)
    zip_name = "%s-%s.zip" % (repo.split("/")[-1], tag)
    _, rel = post_json(token, "/repos/%s/releases" % repo,
                       {"tag_name": tag, "name": tag, "body": msg})
    upload_url = rel["upload_url"].split("{")[0] + "?name=" + zip_name
    headers = {"Authorization": "Bearer " + token,
               "Content-Type": "application/zip", "User-Agent": "wauuf-deploy"}
    req = urllib.request.Request(upload_url, data=zip_bytes, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            resp.read()
    except urllib.error.HTTPError as e:
        raise GHError(e.code, e.read().decode("utf-8", "replace"))
    print("zip: %s (%d bytes)" % (zip_name, len(zip_bytes)), flush=True)
    print("OK github: https://github.com/%s/releases/tag/%s" % (repo, tag))


def main():
    ap = argparse.ArgumentParser(description="Versiona el proyecto en GitHub.")
    ap.add_argument("--project", required=True)
    ap.add_argument("--repo", default=None, help="dueño/nombre")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--note", default="")
    a = ap.parse_args()

    repo = a.repo
    if not repo:
        here = os.path.dirname(os.path.abspath(__file__))
        for cand in (os.path.join(here, "github.json"),
                     os.path.join(os.path.dirname(here), "github.json")):
            if os.path.isfile(cand):
                repo = json.load(open(cand, encoding="utf-8")).get("default_repo")
                break
    if not repo or "/" not in repo:
        sys.exit("sin repo: usa --repo dueño/nombre o crea github.json "
                 '{"default_repo": "dueño/nombre"} junto al script')

    snapshot(gh_token(), a.project, repo, a.tag, a.note)


if __name__ == "__main__":
    main()
