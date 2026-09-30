import landingHtml from '../index.html';
import appHtml from '../app.html';
import heroJpg from '../assets/hero-pets.jpg';
import faviconSvg from '../favicon.svg';
import robotsTxt from '../robots.txt';
import sitemapXml from '../sitemap.xml';

const SECURITY_HEADERS = {
  'X-Content-Type-Options': 'nosniff',
  'X-Frame-Options': 'DENY',
  'Referrer-Policy': 'strict-origin-when-cross-origin',
};

function htmlResponse(content) {
  return new Response(content, {
    headers: {
      'content-type': 'text/html;charset=UTF-8',
      'Cache-Control': 'public, max-age=300',
      ...SECURITY_HEADERS,
    },
  });
}

function staticResponse(content, contentType) {
  return new Response(content, {
    headers: {
      'content-type': contentType,
      'Cache-Control': 'public, max-age=86400',
      ...SECURITY_HEADERS,
    },
  });
}

function notFoundResponse() {
  const body = `<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>404 | Wauuf</title>
<style>
  body{background:#FFF6EC;color:#2E1E12;font-family:'Nunito',Arial,sans-serif;
    display:flex;align-items:center;justify-content:center;min-height:100vh;margin:0;text-align:center}
  .card{background:#fff;border:4px solid #2E1E12;border-radius:24px;box-shadow:8px 8px 0 #2E1E12;
    padding:48px 64px;transform:rotate(-2deg)}
  h1{font-size:72px;margin:0} a{color:#FF7A1A;font-weight:bold}
</style></head>
<body><div class="card"><div style="font-size:56px"><svg width="56" height="56" viewBox="0 0 24 24" fill="#FF7A1A"><circle cx="7.5" cy="9.5" r="2.2"/><circle cx="12" cy="7" r="2.2"/><circle cx="16.5" cy="9.5" r="2.2"/><path d="M12 11c-3 0-5.5 2.6-5.5 5.2 0 1.7 1.3 2.8 2.9 2.8 1 0 1.7-.4 2.6-.4s1.6.4 2.6.4c1.6 0 2.9-1.1 2.9-2.8C17.5 13.6 15 11 12 11z"/></svg></div><h1>404</h1>
<p>Esa página se escapó con la correa suelta.</p>
<p><a href="/">Volver al inicio</a></p></div></body></html>`;
  return new Response(body, {
    status: 404,
    headers: { 'content-type': 'text/html;charset=UTF-8', ...SECURITY_HEADERS },
  });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const path = url.pathname;

    // App web (los datos se crean con el registro de usuarios)
    if (path === '/app' || path === '/app/') return htmlResponse(appHtml);

    // /admin es un alias de la app: el admin ingresa con su cuenta (admin/admin) desde el login principal
    if (path === '/admin' || path === '/admin/') return htmlResponse(appHtml);

    if (path === '/favicon.svg' || path === '/favicon.ico') {
      return staticResponse(faviconSvg, 'image/svg+xml');
    }

    // Ilustración del hero del landing (JPG optimizado, importado como binario)
    if (path === '/assets/hero-pets.jpg') {
      return new Response(heroJpg, {
        headers: {
          'content-type': 'image/jpeg',
          'Cache-Control': 'public, max-age=86400',
          ...SECURITY_HEADERS,
        },
      });
    }
    if (path === '/robots.txt') {
      return staticResponse(robotsTxt, 'text/plain;charset=UTF-8');
    }
    if (path === '/sitemap.xml') {
      return staticResponse(sitemapXml, 'application/xml;charset=UTF-8');
    }

    if (path === '/' || path === '/index.html') return htmlResponse(landingHtml);

    return notFoundResponse();
  },
};
