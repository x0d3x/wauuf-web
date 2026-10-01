# Wauuf Web — Proyecto Cloudflare Workers

App web funcional de **Wauuf** (marketplace de paseadores de perros),
lista para publicar con Wrangler en Cloudflare.

> **Contexto completo del proyecto para IAs:** `docs/00-INDICE.md`
> (visión, arquitectura, modelo de datos, historial de fases, estado actual, roadmap y convenciones).

## Qué incluye

- `/` — Landing pública (propuesta de valor, cómo funciona, tarifas, seguridad).
- `/app` — App web funcional:
  - **34 perfiles de demostración entrelazados** (contraseña: `wauuf123`):
    12 dueños con perros y fichas completas, 14 paseadores y 8 pet sitters
    con tarifas, servicios incluidos, comuna y descripción de su casa/local.
    Comentarios y valoraciones cruzadas entre usuarios reales del seed, 5 paseos
    completados, 1 reporte pendiente, 1 solicitud abierta y 1 alerta de perro perdido.
    El admin se conserva (`admin` / `wauuf123`).
  - **Registro por rol** (dueño, paseador, pet sitter) con foto de perfil, RUT
    y documento de identidad (verificación) para paseadores/sitters.
    El **pet sitter** define sus **tarifas por hora/día/semana**, marca qué
    **incluye su servicio** (comida, paseos, medicación, reportes, recogida,
    baño, patio, compañía 24/7), el **tipo de lugar** (casa con patio/sin patio,
    departamento, local), su **comuna**, la **descripción del lugar** y fija la
    **ubicación de su casa** con GPS. Desde el landing,
    **"Busco Paseador"** (`/app?rol=dueno`),
    **"Soy paseador"** (`/app?rol=paseador`) y
    **"Regístrate como Pet sitter"** (`/app?rol=petsitter`)
    llevan directo al formulario de registro con ese rol preseleccionado.
  - Los datos **persisten en el navegador** (localStorage, clave `wauuf_db_v3`):
    sobreviven recargas. Desde el panel admin se pueden restablecer al estado inicial.
  - **Perfil de usuario:** foto, insignia Verificado / En verificación, gráfico de
    estrellas + distribución, datos de contacto (teléfono, correo) y comentarios de otras personas.
    El perfil público del **pet sitter** muestra tarifas hora/día/semana, servicios incluidos,
    tipo de casa/local, comuna, descripción completa, mini-mapa de ubicación aproximada
    y botón de **Meet & Greet gratuito**.
  - **Dueño:** mapa con paseadores **y pet sitters** disponibles en un radio configurable (1/3/5/10 km)
    — al hacer clic en un marcador se abre una burbuja con el nombre y botón
    **Ver perfil** —,
    publicar solicitud de paseo para **uno o más perros** (wizard de 5 pasos con **pago previo
    con tarjeta**, monto retenido), asignación automática del paseador que acepta,
    seguimiento en vivo con **código del paseo**, distancia y tiempo estimado de llegada,
    **chat y llamada** con el paseador, botón de pánico, resumen y rating.
  - **Paseador:** toggle de disponibilidad, mapa con solicitudes abiertas en el radio
    (burbuja con nombre del dueño y botón **Ver perfil**),
    aceptar paseos, vista de paseo en curso (check-in/out, botón de pánico, chat con el dueño).
  - **Pet sitter:** panel con estado de verificación, tarifas, servicios incluidos,
    ubicación de su casa/local (fijable con GPS), solicitudes de Meet & Greet
    pendientes (aceptar/rechazar) y acceso a su perfil público.
- `/admin` — **URL especial** del panel de administración (no aparece en la navegación):
  login con usuario/contraseña (demo: `admin` / `wauuf123`). Métricas, verificación de
  paseadores, paseos recientes, **alertas de pánico con código del paseo**, paseador,
  dueño, ubicación en el mapa y acceso al chat. Incluye botón **Restablecer datos**
  para volver a las cuentas de demostración iniciales.
- **Niveles de paseador** (Bronce 20% / Plata 18% / Oro 15% / Diamante 12% de comisión)
  según rating, tasa de aceptación, cancelaciones tardías y paseos completados,
  con insignias visibles en descubrimiento, perfiles y home del paseador.
- **Reputación bilateral:** al terminar el paseo, el dueño califica al paseador
  (estrellas + comentario + propina opcional) y el paseador califica al dueño
  (estrellas + comentario). El rating del dueño es visible para el paseador
  antes de aceptar una solicitud, estilo Uber.
- **Calificaciones ciegas:** nadie ve la nota que le puso la otra parte hasta
  haberla calificado a su vez (evita represalias, estilo Rover/Uber).
- **Umbral mínimo:** paseador con 3+ calificaciones y promedio bajo **4.0★**
  queda automáticamente **en revisión**: insignia visible, aparece al final del
  listado y ve un aviso en su home hasta recuperar su promedio.
- **Propinas 100% para el paseador** (sin comisión) al calificar el paseo.
- **Política de cancelación:** dueño cancela gratis dentro de 2 min tras aceptación;
  después paga 25% (mín. $1.000). Paseador que cancela tarde acumula strike;
  3 strikes = penalizado (aparece al final en descubrimiento).
- **Tarifa dinámica:** multiplicador ×1,5 en horarios peak (7–9h y 18–20h),
  ×1,2 en almuerzo/fin de semana, ×1,0 resto. La tarifa por hora la define el
  paseador entre **$2.000 y $15.000**.
- **Wauuf Plus** ($4.990/mes, simulado): 10% de descuento en paseos.
- **"Pon tu precio":** el dueño propone tarifa por hora (entre $2.000 y $15.000)
  y el paseador puede contraofertar; el dueño acepta desde "Mis solicitudes".
- **Paseos recurrentes semanales** desde el wizard.
- **Perfil de mascota extendido:** salud/condiciones, temperamento, veterinario y
  tarjeta ID con código único (WUF-PET-XXXXX).
- **Meet & Greet** gratuito de 15 min: el dueño lo solicita desde el perfil del
  paseador; el paseador acepta/rechaza desde su home.
- **Alertas comunitarias de perro perdido** con feed para dueños y paseadores.
- **Grabación de audio de seguridad** (simulada) durante el seguimiento del paseo.
- Mapas con Leaflet + OpenStreetMap (sin API key).
- **Diseño responsivo:** la app se adapta a teléfonos (mapas, tipografías,
  botones táctiles y formularios optimizados para pantallas pequeñas).

> **Nota:** esta fase guarda los datos en el navegador (localStorage). El backend real
> (Firebase: Auth, Firestore, Functions, FCM + Mercado Pago) se conecta en
> la fase 2 siguiendo el documento `Prompt-Desarrollo-Wauuf.md`.
> Los puntos de integración están marcados en el código como `TODO(backend)`.

## Desarrollo local

```bash
npm install
npm run dev
```

Abrir http://localhost:8787 (landing) y http://localhost:8787/app (demo).

## Publicar en Cloudflare

```bash
npx wrangler login      # solo la primera vez
npm run deploy          # o: npx wrangler deploy
```

Wrangler entregará la URL `https://wauuf-web.<tu-cuenta>.workers.dev`.
Para usar un dominio propio: `npx wrangler domains add wauuf.cl` (o configurar
la ruta en `wrangler.toml`).

## Estructura

```
wauuf-web/
├── wrangler.toml      # config del Worker
├── package.json
├── src/index.js       # router: /, /app, favicon, robots, sitemap, 404
├── index.html         # landing
├── app.html           # demo web funcional
├── favicon.svg
├── robots.txt
├── sitemap.xml
└── README.md
```
