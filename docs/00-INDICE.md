# Wauuf — Índice de contexto para IAs

> **Lee este archivo primero.** Es la puerta de entrada a todo el contexto del proyecto Wauuf,
> diseñado para que otra IA entienda el proyecto y continúe el trabajo **sin gastar tokens de más**:
> cada documento es autocontenido; lee solo los que necesite tu tarea.

## Resumen en 30 segundos

**Wauuf** es un marketplace chileno (Santiago) que conecta **dueños de perros** con **paseadores** y
**pet sitters** verificados. Estilo "Uber para el cuidado de perros". Web app funcional en español,
sin backend real: persiste en `localStorage` del navegador. Se despliega como Cloudflare Worker
(`wauuf-web`) y se entrega a Carlos como **ZIP** que él copia a su PC y publica con Wrangler.

- **Stack:** HTML + Tailwind (CDN) + Leaflet (mapas). Sin framework, sin build. Dos archivos: `index.html` (landing) y `app.html` (la app, ~190 KB).
- **Roles:** `owner` (dueño), `walker` (paseador), `sitter` (pet sitter), `admin` (entra por el login principal y va directo al panel).
- **Datos demo:** 34 perfiles entrelazados (12/14/8), accesos demo `1`/`1` (dueña), `2`/`1` (paseador), `3`/`1` (sitter). Clave de storage: `wauuf_db_v3`.
- **Admin:** cuenta `admin` / `admin` que ingresa por el **login principal** y va directo al panel (la ruta `/admin` es solo un alias de la app; el login admin separado se eliminó el 2026-09-30). Contraseña hardcodeada — reemplazar antes de producción real.

## Qué leer según tu tarea

| Tarea | Leer |
|---|---|
| Entender el negocio y los usuarios | `01-vision-producto.md` |
| Modificar código (dónde está cada cosa) | `02-arquitectura.md` |
| Trabajar con usuarios, reservas, comentarios | `03-modelo-datos.md` |
| Saber qué se hizo y qué se validó | `04-historial-fases.md` |
| Saber qué funciona hoy y qué está simulado | `05-estado-actual.md` |
| Planificar/implementar lo siguiente (fase 1, backend) | `06-roadmap.md` |
| Respetar decisiones y convenciones de Carlos | `07-convenciones.md` |
| Ver pendientes y notas operativas | `TODO.md` |

## Mapa del repositorio

```
wauuf-web/
├── index.html          # Landing pública (/)
├── app.html            # La app completa (/app) — vistas, lógica, seed
├── src/index.js        # Cloudflare Worker: rutas /, /app, /admin, assets
├── wrangler.toml       # Worker "wauuf-web" + reglas Text/Data
├── assets/
│   └── hero-pets.jpg   # Ilustración del hero (JPG optimizado 196 KB)
├── docs/               # ESTA documentación
├── favicon.svg, robots.txt, sitemap.xml, package.json
└── README.md           # Resumen operativo para humanos
```

## Investigación relacionada (fuera del ZIP)

- Análisis competitivo de pet sitting (Rover, Dogin, PetBacker, etc.): `~/workspace/research_notes/wauuf-pet-sitter-analysis-20260930-0215/report.md`
- Página web del análisis (artifact): slug `an-lisis-de-plataformas-pet-sitter`
- Benchmark Santiago: **$19.000–$28.000 CLP/noche** de hospedaje.

## Reglas de oro (no romper)

1. **Flujo de Carlos:** se trabaja sobre copias en el workspace → se entrega **ZIP actualizado** → él reemplaza archivos en su PC y despliega con Wrangler. Nunca se edita su PC directamente.
2. **Responsive móvil** es requisito en todo lo nuevo.
3. **No afirmar inspección visual en navegador real** si no se hizo.
4. **Validar antes de entregar:** `node --check` al JS extraído + harness de aserciones sobre los archivos.
5. Los datos viven en `localStorage`: si cambias el seed o el esquema, **sube la versión de `DB_KEY`** para que los datos viejos se descarten solos.
