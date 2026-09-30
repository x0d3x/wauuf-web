# 06 — Roadmap: qué sigue y cómo continuarlo

## Fase 1 del pet sitting — PENDIENTE DE DEFINICIÓN con Carlos

Candidatos propuestos (alto impacto, menor costo), en orden sugerido. **No implementar sin que Carlos elija el alcance.**

### 1. Calendario con cupo por noche (base de todo hospedaje)
El sitter marca disponibilidad por fecha y **cupo máximo de perros por noche**.
- Modelo: `sitter.calendar = { '2026-10-15': { open: true, capacity: 3, booked: 1 } }` (o estructura equivalente).
- UI: calendario mensual en el panel sitter (toggle por día + cupo); en el perfil público, selector de rango de fechas que filtra noches no disponibles.
- Sin esto no existe la reserva de hospedaje: es el prerrequisito de todo lo demás.

### 2. Extras configurables + feriados chilenos
- El sitter pone **precio a cada extra** (hoy "incluye" es solo checklist): ej. baño +$8.000, recogida +$5.000.
- **Recargo automático en feriados chilenos**: array de feriados (Año Nuevo, Fiestas Patrias 18-19 sep, etc.) → multiplicador o monto fijo por noche, visible en el desglose de precio. Inspiración: Rover "holiday rates".
- UI: en el registro/panel, tabla extra → precio; en la reserva, desglose base + extras + feriado.

### 3. Ficha de ingreso con vacunas
Formulario que el **dueño** completa antes del primer cuidado: vacunas al día (adjuntar carnet), alergias,
medicación, temperamento con otros perros/niños, rutina, contacto de emergencia y veterinario.
- Modelo: extender `dogs[]` con `vaccines: { rabies: '2026-03-01', ... }`, `vetEmergency`, etc., o colección `INTAKE`.
- El sitter la ve en el Meet & Greet / reserva. Es el requisito que más piden las plataformas serias.

### Más adelante (del análisis, no priorizado)
Report cards diarios con foto (estilo Rover Cards), cobertura/plan de salud veterinaria por reserva
(**el diferenciador top para Chile**), cancelación tiered + rebooking con SLA si cancela el cuidador,
check-in/out explícitos con GPS, reseñas verificadas + "clientes que repiten".

## Backend real (cuando el prototipo valide)
Firebase Auth + Firestore + Storage + Functions + FCM + Security Rules; Mercado Pago para escrow
y payouts. El esquema de `03-modelo-datos.md` es el punto de partida para las colecciones.
**Fase 10 dejó el diseño listo para el backend:** máquina de estados con `held_tax`, evidencias por reserva
(trail GPS, fotos/clips, timestamps), consentimientos versionados y documentos con acceso por rol.

## Fase 10 — confianza y cumplimiento (2026-09-30) — COMPLETADA y desplegada

Verificación por niveles, gate fiscal en escrow, tarjeta de identidad verificada, fotos/clips a pedido,
Mis paseadores/Mis clientes, chat 1:1, reembolso automático por cancelación/no-show y legales en borrador.
Detalle en `04-historial-fases.md`. Desplegado el 2026-09-30.

## Fase 11 — integridad del paseo / anti-vehículo (2026-09-30) — COMPLETADA, sin desplegar

Monitor de ritmo GPS (`analyzeTrail`): detecta paseos hechos en vehículo en vez de a pie. Ritmo en vivo para
el dueño, tarjeta de integridad en el resumen, alertas en el panel admin. Detalle en `04-historial-fases.md`.
**Para producción (con backend):** GPS nativo de alta frecuencia + permiso en segundo plano, cruce con
podómetro/acelerómetro (distancia GPS sin pasos = señal fuerte de vehículo), detección de ubicaciones
simuladas (mock location en Android) y GPS continuo obligatorio (sin posiciones no se inicia ni completa
el paseo). Ningún método es infalible solo: la defensa es en capas (GPS + pasos + fotos a pedido + reportes).

## Cómo continuar el trabajo (workflow establecido)

1. Editar `index.html` / `app.html` / `src/index.js` sobre la copia del workspace.
2. Extraer el JS y validar sintaxis: `node --check` (ver comandos usados en fase 5).
3. Correr/actualizar el **harness de aserciones** en Python sobre los archivos (landing, registro, paneles, seed: conteos por rol, `fromId` válidos, sin IDs antiguos).
4. Si cambia el seed o el esquema → subir `DB_KEY` (`wauuf_db_v2` → `v3`…).
5. Si se agrega un asset local → importarlo en `src/index.js`, servirlo por ruta, mantenerlo liviano.
6. Actualizar `README.md` y `docs/04-historial-fases.md` + `05-estado-actual.md`.
7. Reconstruir el ZIP: `zip -qr ../your_files/wauuf/wauuf-web.zip . -x "*.DS_Store"` desde `wauuf-web/`.
8. Entregar el ZIP a Carlos con resumen de cambios. **No desplegar por él**: él despliega con `npx wrangler deploy`.
