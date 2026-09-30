# 05 — Estado actual

## Lo que funciona hoy (demo navegable completa)

**Dueño:** registro/login, descubrimiento de paseadores **y sitters** en mapa+lista por radio,
perfiles públicos, wizard de solicitud de paseo (5 pasos, pago previo simulado), matching,
tracking en vivo simulado (código, ETA, chat/llamada simulados, pánico), resumen + calificación ciega,
Meet & Greet gratis (walkers y sitters), reportes, alertas de perro perdido, Wauuf Plus (simulado).

**Paseador:** registro con RUT/documento (queda "En verificación"), tarifa/hora $5.000–$15.000,
toggle online, solicitudes en su radio, aceptar paseos, vista de paseo (check-in/out, chat, pánico),
umbral 4.0★ ("En revisión"), niveles Bronce→Diamante. En descubrimiento y perfil la tarifa se muestra
como **"desde" por duración** (ej. "Desde $3.000 · 30 min") vía `walkDesde()`.

**Pet sitter:** registro completo (tarifas h/día/semana, incluye, tipo de lugar, comuna, descripción,
GPS de su casa), panel con verificación/tarifas/ubicación/Meet & Greet, perfil público con mini-mapa.

**Admin (cuenta `admin`/`admin` desde el login principal):** métricas, verificación documental/tributaria por niveles, vencimientos de antecedentes, pagos retenidos por gate fiscal, paseos recientes, reportes,
alertas de pánico con código/ubicación/chat, restablecer datos.

## Limitaciones conocidas (no son bugs: son diseño del prototipo)

- **Sin backend real:** `localStorage` por navegador. Sin multiusuario, sin sincronización entre dispositivos.
- **Simulados:** GPS en vivo, cobro con tarjeta (el "retenido" es lógico, sin pasarela real), chat, llamadas, notificaciones push, grabación. El escrow modela el flujo completo: `held → pending → released | disputed → released/partial/refunded`, con auto-liberación a 24 h, gate fiscal (`held_tax` si el prestador no completa verificación), reembolso automático por cancelación/no-show del paseador y disputas con evidencia que resuelve el admin.
- **Sin flujo de reserva pagada para hospedaje:** el sitter tiene perfil, tarifas y Meet & Greet, pero aún no hay calendario, cupo, ni reserva de noches con cobro (ver `06-roadmap.md`).
- **Seguridad demo:** cuenta admin hardcodeada (`admin`/`admin`) — **reemplazar antes de producción real**. Contraseñas de demos en texto plano en el JS.

## Novedades fase 10 (2026-09-30, desplegada a pedido de Carlos)

Verificación por niveles (RUT módulo 11, cédula, antecedentes con vencimiento, SII, tenencia responsable Ley 21.020),
tarjeta "Paseador verificado" para el dueño, fotos/clips a pedido con límites, Mis paseadores/Mis clientes con
re-solicitud directa, chat 1:1 persistente con reportar/bloquear, gate fiscal en el escrow y páginas legales
(borradores para abogado). Validado con harness de 49 aserciones + `node --check`. Desplegada el 2026-09-30
(etag `ba42024e`, verificada en vivo). Los documentos de verificación
en el prototipo se guardan en base64/localStorage; en producción van a almacenamiento cifrado con acceso por rol.

## Novedades fase 11 — integridad del paseo / anti-vehículo (2026-09-30, sin desplegar aún)

Monitor de ritmo GPS: `analyzeTrail()` detecta si el paseo se hizo a pie o en vehículo (solo el exceso sostenido
marca el paseo; picos de ruido GPS se descartan). El dueño ve el ritmo en vivo con badge (A pie / Ritmo alto /
Posible vehículo); el resumen trae tarjeta de integridad con veredicto; el admin ve "Alertas de integridad" en
Disputas. Incluye switch demo "simular en vehículo" en la vista del paseador (solo prototipo). Validado con
harness de 25 aserciones + `node --check`. Sin deploy (pendiente de orden de Carlos).

## Novedades fase 12 — sección legal pública + aceptación obligatoria en registro (2026-09-30, sin desplegar aún)

Sección `#legal` en el landing (Términos / Privacidad / Cancelaciones con deep-links a la app, aviso de
responsabilidad y aviso de borrador pendiente de abogado) + link en la nav y footer con enlaces reales.
Términos con nuevo punto 6 "Limitación de responsabilidad": Wauuf es solo intermediario y **no se hace
responsable por pérdidas, robos o accidentes** con animales ni personas; la custodia es responsabilidad
exclusiva del prestador. Registro con checkbox obligatorio (`rgLegal`) que abre los documentos y vuelve al
formulario; sin aceptar, no se crea la cuenta. Evidencia prototipo en el usuario: `legalAcceptedAt` +
`legalVersion`. `goLegal(tab, from)` con retorno al origen. Documentos siguen como borradores para abogado.
Validado con harness de 25 aserciones + `node --check`. Sin deploy (pendiente de orden de Carlos).

## Deudas y pendientes explícitos

1. **Definir e implementar fase 1** del roadmap pet sitter (ver `06-roadmap.md`): calendario con cupo, extras configurables con feriados chilenos, ficha de ingreso con vacunas.
2. **Backend real:** Firebase Auth + Firestore + Storage + Functions + FCM + Security Rules.
3. **Pagos reales:** Mercado Pago (escrow/retención + payout al cuidador).
4. **Compromiso separado (proyecto Solvatek, no Wauuf):** Carlos debe rotar la API key de Brevo expuesta y configurarla con `wrangler secret put BREVO_API_KEY` antes de desplegar el rediseño de Solvatek.
5. Inspección visual en navegador real: **no se ha hecho** en ninguna fase (validación = harness de aserciones + `node --check`). No afirmarlo.
