# 02 — Arquitectura

## Despliegue: Cloudflare Worker `wauuf-web`

`src/index.js` importa los HTML como módulos de texto y responde según la ruta:

| Ruta | Responde |
|---|---|
| `/`, `/index.html` | `index.html` (landing) |
| `/app`, `/app/` | `app.html` (la app) |
| `/admin`, `/admin/` | `app.html` (alias de la app; el admin entra con su cuenta por el login principal) |
| `/assets/hero-pets.jpg` | JPG del hero (importado como `Data`/ArrayBuffer) |
| `/favicon.svg`, `/robots.txt`, `/sitemap.xml` | Archivos estáticos |
| otro | 404 con estilo |

`wrangler.toml`: reglas `Text` (`*.html, *.svg, *.txt, *.xml`) y `Data` (`*.jpg, *.jpeg`, `fallthrough = true`).
**Importante:** todo asset local nuevo debe importarse en `src/index.js` y servirse con una ruta explícita
(el Worker no sirve archivos sueltos del disco). Mantener los assets livianos: el script del Worker tiene
límite de tamaño (~1 MB comprimido); el hero se optimizó a JPG 196 KB por este motivo.

## Frontend: dos archivos, sin framework ni build

- **Librerías por CDN:** Tailwind (`cdn.tailwindcss.com`), Leaflet 1.9.4 (mapas), Google Fonts (Nunito).
- **Estilo propio:** "chunky" (bordes gruesos `#2E1E12`, sombras duras, bordes redondeados grandes),
  paleta `#FF7A1A` (naranjo), `#2EC4B6` (teal), `#FFF6EC` (crema), `#FFD23F` (sol).
- **Iconos:** sistema propio `ic(name, cls)` / `data-ic` + `hydrateIcons()` (SVG inline, sin emojis en UI salvo 📍 puntuales).

### `index.html` — landing
Hero con slider JS (`HERO_DOGS`, 5 slides; el primero usa `assets/hero-pets.jpg`), 3 CTAs
(`/app?rol=dueno|paseador|petsitter`), tarjetas por rol, cómo funciona, tarifas, seguridad, FAQ.
Responsive con Tailwind.

### `app.html` — la app (~190 KB, todo inline)
SPA por secciones (`<section id="view-*">`, función `go(id)` muestra/oculta). Vistas:

| Vista | Quién la usa |
|---|---|
| `view-login`, `view-register` | acceso y registro por rol (píldoras Dueño/Paseador/Pet sitter; `regRole()` alterna `regExtraWalker` / `regExtraSitter`) |
| `view-owner` | descubrimiento: mapa Leaflet + lista de paseadores y de sitters en radio 1/3/5/10 km |
| `view-walker` | panel paseador: disponibilidad, solicitudes, paseos |
| `view-sitter` | panel sitter: verificación, tarifas, ubicación, Meet & Greet (`renderSitterHome()`) |
| `view-profile` | perfil público de cualquier usuario (`openProfile(id)`, `renderProfileExtras()`) |
| `view-wizard` | wizard de 5 pasos para publicar solicitud de paseo (pago previo simulado) |
| `view-matching` | espera/asignación de paseador |
| `view-track` | seguimiento en vivo simulado (código del paseo, ETA, chat, pánico) |
| `view-summary` | resumen + calificación ciega con estrellas |
| `view-chat` | chat simulado |
| `view-ownerpub` | solicitudes publicadas por el dueño |
| `view-admin` | panel admin (métricas, verificaciones, reportes, pánico, restablecer datos). El login es el principal: la cuenta `admin`/`admin` (rol `admin`) redirige aquí vía `enterApp()`. |

Funciones clave por área (nombres reales en el código):
- Sesión/nav: `goHome()` (sin sesión → `/`; con sesión → `enterApp()` por rol), deep-link `?rol=` → `regRole()`.
- Registro: `doRegister()`, `sitterUseLocation()` (GPS), `previewPhoto()`, `docOk()`.
- Descubrimiento: `renderDiscovery()`, `sitsInRadius()`, `renderSitterDiscovery()` (pines `.pin-s` teal).
- Perfil: `openProfile()`, `renderProfileExtras()`, `initSitterProfileMap()`, `requestMeetGreetSitter()`.
- Meet & Greet: `decideMGS(id, ok)`.
- Reportes: `openReport(uid)`, `submitReport()` → `REPORTS` (el admin los ve).
- Rating: `starRow()`, calificación ciega vía `ratedBy` por paseo.

## Estado y persistencia (sin backend)

- Todo vive en `localStorage` bajo **`DB_KEY = 'wauuf_db_v2'`**.
- `seedDB()` genera los 34 perfiles demo + la cuenta admin + comentarios + paseos + reportes + solicitudes + alertas la primera vez (o tras "Restablecer datos" en el admin). `ensureAdmin()` recrea la cuenta admin en DBs guardadas de versiones anteriores.
- `saveDB()` / `loadDB()` serializan `USERS, COMMENTS, BOOKINGS, REPORTS, REQUESTS, ALERTS, MEETGREETS`.
- **Consecuencia:** un solo dispositivo/navegador a la vez; sin multiusuario real; GPS, pagos, chat, llamadas y notificaciones están **simulados**.
- **Regla:** si cambias el seed o el esquema, sube `DB_KEY` (v2 → v3…) para que los datos viejos se descarten automáticamente.
