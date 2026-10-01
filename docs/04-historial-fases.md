# 04 — Historial de fases

## Fase 1–2 · 2026-09-29 — Base funcional
App web completa en `app.html` + landing en `index.html` + Worker `wauuf-web`.
Roles dueño/paseador/(sitter básico), descubrimiento por radio, wizard de reserva con pago simulado,
tracking simulado, rating mutuo, verificación, botón de pánico, panel admin en `/admin`.
Seed inicial: 8 cuentas demo (`wauuf123`). Validado con smoke test de 40 aserciones.

## Fase 3 · 2026-09-30 — Calidad y mapa
- **Umbral mínimo 4.0★:** paseador con 3+ calificaciones y promedio < 4.0 queda "En revisión" (insignia, último en descubrimiento, aviso en su panel y en admin; se recupera al subir el promedio).
- **Calificaciones ciegas** estilo Rover/Uber (`ratedBy` por paseo; tarjeta "Calificación oculta").
- **Mapa interactivo:** clic en marcador abre burbuja con nombre clicable + botón "Ver perfil".
- Mejoras visuales: fondo de huellitas, tarjetas con lift, estrellas con pop, pines con hover, focus accesible, popups Leaflet con estilo chunky.
- Harness: **30/30 PASS**.

## Fase 4 · 2026-09-30 — Correcciones de Carlos
1. Estrellas de comentarios del perfil no respondían (faltaba `id="cmStars"`) → corregido + animación pop.
2. Nombres clicables en burbujas del mapa (helpers `popupName`/`popupProfileBtn`).
3. Landing → registro por rol: "Soy dueño"/"Soy paseador" → `/app?rol=dueno|paseador`.
- Harness nuevo **19/19** + re-corridos los 30 de fase 3. Total 49/49.

## Research · 2026-09-30 — Análisis de pet sitting
Deep research de plataformas: Rover, TrustedHousesitters, PetBacker, Care.com, Holidog, CuidaMiMascota,
DogHero/Petlove, **Dogin** y **Pet Mates** (Chile), Time To Pet (B2B).
Informe: `~/workspace/research_notes/wauuf-pet-sitter-analysis-20260930-0215/report.md` + página web
(slug `an-lisis-de-plataformas-pet-sitter`). Hallazgos: benchmark Santiago **$19.000–$28.000/noche**,
**12 must-haves** (escrow, calendario+cupo, extras configurables con feriados chilenos, Meet & Greet,
ficha de ingreso con vacunas, report cards diarios, verificación en capas, cobertura vet por reserva,
cancelación tiered + rebooking, reseñas verificadas, check-in/out explícitos, soporte con protocolo),
diferenciador top para Chile: **plan/cobertura de salud veterinaria** (nadie lo ofrece).

## Fase 5 · 2026-09-30 — Pet sitter de primera clase + seed renovado
- **Landing:** 3 botones ("Busco Paseador" → `/app?rol=dueno`, "Soy paseador" → `/app?rol=paseador`, "Regístrate como Pet sitter" → `/app?rol=petsitter`); hero con ilustración propia generada (`assets/hero-pets.jpg`); pet sitter sin "Próximamente".
- **Logo inteligente:** sin sesión → landing `/`; con sesión → mapa/panel según rol. Eliminado el enlace `← web`.
- **Registro sitter completo:** RUT, experiencia, documento, tarifas hora/día/semana, servicios incluidos (8 checkboxes), tipo de lugar, comuna, descripción del lugar, ubicación GPS, descripción del encargado.
- **Panel sitter** (`renderSitterHome`): verificación, tarifas, ubicación, Meet & Greet pendientes (aceptar/rechazar).
- **Descubrimiento de sitters** para dueños: mapa (pines teal `.pin-s`) + lista, radio configurable; perfil público con tarifas, servicios, mini-mapa y Meet & Greet gratis.
- **Reportes con paridad** walker/sitter (botón y título dinámicos: "Reportar paseador" / "Reportar pet sitter").
- **Seed renovado:** 34 perfiles entrelazados (12 dueños, 14 paseadores, 8 sitters), 30 comentarios con `fromId` válido (15 autores reales), 5 paseos, 1 reporte, 1 solicitud, 1 alerta. **Demos antiguas eliminadas**; `DB_KEY` subido a `wauuf_db_v2` (los datos viejos se descartan solos).
- **Deploy:** el Worker ahora sirve `/assets/hero-pets.jpg` (import `Data`); el JPG se optimizó a 196 KB (el PNG de 2 MB excedía el límite del Worker).
- Validación: `node --check` OK + harness **44/45** (el único "fail" era un conteo del harness, no del código: los slides del hero se generan por JS desde 5 entradas).

## Fase 6 · 2026-09-30 — Admin por login principal
- **Cuenta admin real:** usuario `u_admin` (rol `admin`, email/usuario `admin`, clave `admin`) creada en el seed; `ensureAdmin()` la recrea en DBs guardadas de versiones anteriores.
- **Login principal unificado:** el campo de ingreso acepta correo o usuario; al entrar como admin, `enterApp()` muestra el badge `ADMIN` (sin botón de perfil) y redirige directo a `view-admin`.
- **Eliminado el acceso separado:** se retiró `view-adminlogin`, `adminLogin()` y el caso especial de `/admin` en el init; `/admin` queda como alias de la app (muestra el login principal).
- El admin no aparece en descubrimiento ni en verificaciones/tiers (filtros por rol) y el contador de usuarios del panel lo excluye.
- Validación: `node --check` OK + harness funcional (boot→login, admin→panel, clave errónea rechazada, recreación en DB vieja, login insensible a mayúsculas).

## Fase 7 · 2026-09-30 — Tarifas "desde" por duración + landing sin cobertura vet
- **Opinión de producto (Muse):** tarifas "desde un mínimo" en vez de fijas — el paseo no es un servicio idéntico (dura 30/60/90 min) y el piso de $2.000 protege el valor sin espantar oferta.
- **Campo `rate` numérico en walkers:** el seed trae `rate` (14 paseadores, $4.500–$7.000); el registro lo guarda numérico; `migrateDB()` lo rescata del texto antiguo ("$6.000/hora") o usa 5500.
- **Helper `walkDesde(w, mins)`:** precio "desde" = tarifa/hora × duración. Se muestra en la tarjeta de descubrimiento ("Desde $3.000 · 30 min"), en el popup del mapa y en una caja "Tarifas" (30/60/90 min) del perfil público del paseador.
- **Landing:** sección Tarifas reescrita al modelo "desde" (Express 30 min desde $1.000 · Clásico 60 min desde $2.000 · Aventura 90 min desde $3.000; subtítulo aclara que cada paseador define su tarifa $2.000–$15.000/hora).
- **Cobertura veterinaria eliminada del landing** (sin fondos por ahora): la tarjeta "Cobertura vet" de Seguridad se reemplazó por "Reseñas verificadas". En la app solo quedan los campos de veterinario de la ficha del perro (datos del dueño, no una promesa).
- Validación: `node --check` OK + harness funcional (walkDesde 6000→$3.000/$6.000/$9.000, 14/14 walkers con rate válido, migración de texto antiguo, tarjeta y perfil con "desde").

## Fase 8 — piso tarifario $5.000/hora + trayectoria real en vivo (2026-09-30)

- **Nuevos precios "desde"** (pedido de Carlos): Express 30 min desde $2.500 · Clásico 60 min desde $5.000 · Aventura 90 min desde $7.500. Implica **piso de $5.000/hora** (antes $2.000): sliders de registro y wizard, clamps de `doRegister`/`updRate`/`migrateDB`, validación de contraoferta y los 2 walkers del seed que estaban en $4.500 subieron a $5.000. Landing actualizado (tarjetas, subtítulo "entre $5.000 y $15.000", badge del hero y metas SEO).
- **Tracking con trayectoria real en tiempo real** (pedido de Carlos): el dueño ya NO ve una ruta fija. Se eliminó `routeLine` (la línea tenue con la ruta completa pre-generada). Ahora `startWalk()` inicializa `b.trail` en el punto de recogida, `tripTick()` agrega cada posición real recorrida y `drawTrip()` dibuja **solo** el trail acumulado, que crece en vivo. La ruta de simulación (`genRoute`) sigue moviendo al paseador en el prototipo pero nunca se muestra (en producción sería el GPS real).
- **Resumen con mapa de ruta real:** `view-summary` ahora incluye un mini-mapa (`mapSummary`) con la polyline de `b.trail` — cumple la promesa del landing "Resumen con ruta y distancia". La distancia (`trk.dist`) ya se acumulaba por segmentos reales y coincide con el trail.
- Validación: `node --check` OK + harness de 24 aserciones (14/14 walkers con rate $5.000–$7.000, coherencia 5000/h→$2.500/$5.000/$7.500, sin `routeLine`, trail inicializado/extendido/dibujado, mapa en resumen).

## Fase 9 — escrow reforzado anti-impago (2026-09-30)

- **Problema de Carlos:** ¿qué pasa si el dueño no quiere pagar cuando el paseo termina?
- **Diseño:** el dinero se asegura ANTES del paseo (con pasarela real: pre-autorización en su tarjeta). El dueño no puede "no pagar": solo puede disputar dentro de 24 h. Si no hace nada, el pago se libera solo al paseador.
- **Máquina de estados `b.payout`:** `held` (al aceptar la reserva) → `pending` (paseo terminado, ventana de 24 h con `releaseAt`) → `released` (confirmación del dueño o auto-liberación) | `disputed` → `released` / `partial` / `refunded` (resolución del admin).
- **Implementado en el prototipo:** `checkout()` ya no libera de inmediato (pone `pending` + `releaseAt`); `checkAutoRelease()` libera vencidos al abrir la app o cambiar de vista (con backend real esto sería un cron); banner de estado en el resumen con cuenta regresiva y botones del dueño ("Confirmar y liberar" / "Reportar un problema" con motivo + detalle); tarjeta "pagos pendientes" en el home del dueño; sección "Disputas de pago" en el admin con evidencia automática (hora de recogida/término, distancia, duración, puntos de ruta GPS) y resolución en 3 vías (liberar total, reembolso parcial con monto, reembolso total).
- **Evidencia:** `pickupAt` se registra en `startWalk()`; el trail GPS real ya existía de fase 8.
- **Mapeo futuro a Mercado Pago** (cuando haya backend): pre-autorización al aceptar (`capture=false`), captura al terminar el paseo, refunds vía API ante disputa válida, y la evidencia (trail + timestamps + fotos) sirve para contestar contracargos. La auto-liberación la haría un cron del servidor.
- **Landing:** la promesa de pago ahora dice "se libera al terminar, o automáticamente en 24 horas si no hay reclamos".
- Validación: `node --check` OK + harness de 24 aserciones (transiciones, UI dueño/admin, evidencia, landing).

## Fase 10 — verificación por niveles + gate fiscal + confianza (2026-09-30)

- **Autorización de Carlos:** implementar todo lo analizado del Plan Maestro que no requiera backend.
- **Configuración central `CONF`:** `autoReleaseH:24`, `commission:0.20`, `retentionCL:0.1525`, `ivaCL:0.19`, `graceDays:30`, `bgValidDays:180`, `bgWarnDays:30`, `photoMax:3`, `photoCooldownMin:15`. `RELEASE_WINDOW_MS` ahora deriva de `CONF.autoReleaseH`.
- **RUT chileno con dígito verificador:** `rutLimpio`/`rutValido` (módulo 11, acepta K) / `fmtRut`. Obligatorio en registro de walker/sitter, validado en vivo; los 22 RUTs del seed se corrigieron con DV calculado.
- **Niveles de verificación:** `pendiente` (sin identidad aprobada) → `basico` (RUT + cédula aprobados: puede operar, con 30 días de gracia) → `completo` (identidad + antecedentes vigentes + SII: puede cobrar). `bgVigente()` con vencimiento a 180 días y aviso a 30.
- **Registro:** RUT, foto de cédula (guardada y visible para el admin), certificado de antecedentes (PDF/imagen), checkbox de iniciación de actividades SII, compromiso obligatorio de tenencia responsable (Ley 21.020). Aviso de gracia de 30 días. **Prototipo:** documentos en base64/localStorage; con backend van a almacenamiento cifrado con acceso por rol.
- **Panel admin:** ve todos los incompletos (pendientes primero), aprueba/rechaza cédula (con visor), aprueba antecedentes, marca SII, muestra vencimientos próximos, parámetros `CONF` y pagos retenidos por gate fiscal con liberación manual.
- **Gate fiscal en el escrow:** si el paseador no está `completo` y su gracia venció, la liberación (manual o automática) deja el pago en `held_tax` con aviso a ambas partes; se libera solo al completar la verificación. Nuevo estado en la máquina: `held → pending → released | held_tax | disputed → released/partial/refunded`.
- **Tarjeta "Paseador verificado":** el dueño ve en el tracking (solo con reserva aceptada/activa) foto, nombre, RUT, estado de identidad/antecedentes/SII y el aviso "verifica que sea esta persona". En descubrimiento público solo badges (nunca el RUT completo).
- **Fotos/clips a pedido:** el dueño puede pedir hasta 3 por paseo (cooldown 15 min); el paseador sube foto (comprimida a JPEG ≤900px) o clip (máx 25 MB, prototipo). Se ven en vivo en el tracking y quedan en el resumen como evidencia. Sin videollamadas.
- **Mis paseadores / Mis clientes:** el dueño ve con quién paseó cada perro (paseos, última fecha), re-solicita directo (`directTo`, visible solo para ese paseador) o abre chat. El paseador ve sus clientes y les escribe.
- **Chat 1:1 persistente** (`DB.chats`, hilos por dupla): con reportar (va a reportes del admin) y bloquear/desbloquear. El chat anterior efímero se mantiene solo como demo del tracking.
- **Reembolso automático:** si el paseador cancela tras la retención → `refunded` + strike; si el dueño reporta "no llegó" y no hay `pickupAt` → reembolso total automático + strike.
- **Páginas legales (borradores para abogado):** términos, privacidad (Ley 21.719) y cancelaciones/reembolsos, enlazadas desde login y registro.
- Validación: `node --check` OK + harness de 49 aserciones (RUT, niveles, gate fiscal, chat, directTo, fotos, seed) + regresión fase 9 (7 aserciones). Desplegado el 2026-09-30 a pedido de Carlos (etag `ba42024e`, verificado en vivo).

## Fase 11 — integridad del paseo / anti-vehículo (2026-09-30)

- **Motivación de Carlos:** evitar que paseadores muevan a los perros en auto en vez de pasearlos a pie.
- **Método:** análisis del ritmo GPS registrado en vivo. `analyzeTrail(trail)` calcula velocidad por segmento (distancia haversiana / tiempo) y solo el exceso **sostenido** marca el paseo: `speedWalkMaxKmh:12` (sobre esto no es caminata), `speedVehicleKmh:20` (vehículo con alta probabilidad), `speedSuspMin:3` minutos sostenidos para marcar. Picos aislados > `speedJitterKmh:60` se descartan como ruido GPS; las ráfagas de perro corriendo no generan marca.
- **Trail con timestamps:** `b.trail` ahora guarda `[lat, lng, msVirtual]`; `b.virtMs` acumula el tiempo (en el prototipo cada tick de 2 s simula `virtMinPerTick:5` min). La simulación incluye pausas naturales (`pauseChance:0.18`) que se detectan como paradas (`pauseMaxKmh:1.5`, `pauseMinSec:60`).
- **Vista en vivo (dueño):** panel "Ritmo del paseo" con velocidad actual, promedio, distancia y badge (`🚶 A pie` / `⚠ Ritmo alto` / `🚗 Posible vehículo`) actualizado por tick según el promedio de los últimos 3 segmentos.
- **Resumen:** tarjeta "Integridad del paseo" con distancia, duración simulada, ritmo promedio, p95, paradas y veredicto (`✓ Paseo a pie verificado` o banner rojo `🚨 Paseo marcado para revisión` con motivos). Se guarda en `b.integrity`; `b.integrityFlag` marca el paseo.
- **Admin:** sección "Alertas de integridad" en Disputas (código, paseador→dueño, motivos, métricas) y la evidencia de disputas incluye el ritmo promedio con ✓/🚨. El dueño puede disputar dentro de 24 h; el pago sigue el flujo normal de escrow.
- **Demo anti-vehículo:** en la vista del paseador hay un switch "🚗 DEMO: simular en vehículo" que acelera la simulación (`simVehicleStep:5` puntos por tick ≈ 28 km/h) para ver la detección en acción. Solo existe en el prototipo.
- **Notas para producción (sin backend aún):** GPS real de alta frecuencia + permiso en segundo plano, cruce con podómetro/acelerómetro (distancia GPS sin pasos = señal fuerte), detección de ubicaciones simuladas (mock location), y exigir GPS continuo (sin posiciones no se inicia ni completa el paseo). Ningún método es infalible por sí solo: la defensa es en capas (GPS + pasos + fotos a pedido + reportes).
- Validación: `node --check` OK + harness de 25 aserciones (caminata normal, vehículo, jitter, pausas, ritmo alto, sin timestamps, liveFlag, CONF). Sin deploy (pendiente de orden de Carlos).

## Fase 12 — sección legal pública + aceptación obligatoria en registro (2026-09-30)

- **Petición de Carlos:** crear una sección en la página sobre lo legal (términos y condiciones), aceptada obligatoriamente al momento del registro, y especificar que Wauuf no se hará cargo de pérdidas, robos o accidentes con animales ni personas.
- **Landing:** nueva sección `#legal` con 3 tarjetas (Términos / Privacidad / Cancelaciones) enlazadas a `/app#legal-terms|privacy|cancel`, aviso destacado de responsabilidad y aviso de borrador pendiente de revisión de abogado. Link "Legal" en la nav y columna legal del footer convertida en enlaces (corregida cita a Ley 21.719).
- **Términos:** nuevo punto 6 "Limitación de responsabilidad": Wauuf actúa solo como intermediario tecnológico; no se hace responsable por pérdidas, robos, accidentes, lesiones, enfermedades o fallecimientos que afecten a los animales o a las personas; el cuidado y la custodia son responsabilidad exclusiva del prestador contratado. Se recomienda seguros propios a prestadores e información completa al dueño.
- **Registro:** la aceptación implícita ("Al registrarte aceptas...") se reemplazó por checkbox obligatorio `rgLegal` con links que abren los documentos y vuelven al formulario. `doRegister()` bloquea el registro sin aceptación. Se guarda evidencia prototipo en el usuario: `legalAcceptedAt` (timestamp) + `legalVersion` (`LEGAL_VERSION = '2026-09-30'`). `migrateDB` normaliza cuentas antiguas a `null`.
- **`goLegal(tab, from)`:** ahora recibe el origen explícito y el botón ← Volver regresa a la última vista no-legal (el registro, si se vino de ahí). Deep-link por hash: `/app#legal-terms|privacy|cancel` abre el documento directamente.
- Los documentos siguen marcados como borradores para revisión de abogado; no se presentan como conformidad jurídica definitiva.
- Validación: `node --check` OK + harness de 25 aserciones. Sin deploy (pendiente de orden de Carlos).

## Fase 13 — mapa: pin de ubicación, zonas sugeridas y recentrar (2026-09-30)

- **Petición de Carlos:** (1) pin rojo "Mi ubicación actual" para el usuario conectado en vez de la casa; (2) que el dueño pueda sugerir zonas en el mapa clickeando y marcando con pins (plazas que frecuenta con su mascota), visibles para el paseador; (3) botón que reinicie la vista del mapa a la ubicación actual. Además: tomar nota de la revisión de verificación y subirla al TODO del repo.
- **Pin rojo:** nuevo helper `mePin()` (clase `.pin-cur`, fondo `#E63946`, icono pin). Reemplaza la casa en el mapa del dueño ("Mi ubicación actual · Providencia") y la pata en el mapa del paseador ("Mi ubicación actual"). El punto de recogida en el tracking conserva la casa (es un punto de encuentro, no la ubicación en vivo).
- **Botón recentrar ⌖:** control Leaflet `topright` agregado vía `addRecenter(m, getPos, zoom)` en `mapOwner` y `mapWalker`; recentra en la ubicación actual con zoom 14. Con guard anti-duplicado (`m._recenterAdded`).
- **Zonas sugeridas:** colección `ZONES` en la DB (`{id, ownerId, lat, lng, name, createdAt}`), en `seedDB` y normalizada por `migrateDB`. Botón "📍 Sugerir zona" en la vista del dueño activa el modo (cursor crosshair + hint); clic en el mapa → `prompt` del nombre → pin morado `.pin-zone`. Popup con nombre, "Zona sugerida por {dueño}" y botón Eliminar (solo autor o admin). Se dibujan en el mapa del dueño (`renderDiscovery`) y en el del paseador (`renderRequests`, sin eliminar).
- **Fix de paso:** el marcador "Tú" del paseador se agregaba en cada `renderRequests` sin limpieza (fuga de marcadores); ahora se reutiliza via `walkerMeMark`. El del dueño también quedó con guard (`m._meMark`).
- **TODO del repo:** nuevo `docs/TODO.md` con la revisión de verificación de identidad/antecedentes (estado del prototipo + 5 puntos a reemplazar con backend real) y la fase 13. Referenciado en `00-INDICE.md`.
- Validación: `node --check` OK + harness de 15 aserciones (seed/migrate de zones, mePin, addRecenter, toggle/add/delete de zonas, persistencia en localStorage, popups dueño vs paseador). Sin deploy (pendiente de orden de Carlos).

## Fase 14 — "comisión justa": 15% escalonada, cargo por servicio y anti-fuga (2026-09-30)

- **Petición de Carlos:** bajar las comisiones para que el paseador reciba lo más cercano a su tarifa y se mantenga en la app en vez de operar por fuera; propuso absorber el IVA en Wauuf (verificado: la BTE del paseador está exenta de IVA por art. 12 letra E N°8; el IVA solo afecta a la comisión de Wauuf como empresa).
- **CONF:** `commission: 0.15` (base), nuevo `serviceFee: 500` (cargo por servicio que paga el dueño, no reduce al paseador) y `gatewayRate: 0.0289` (informativo, tipo Flow).
- **Niveles de lealtad por volumen mensual** (reemplazan los niveles por desempeño): Bronce 15% (0+), Plata 14% (10+), Oro 13% (20+), Diamante 12% (30+ paseos en 30 días). `walksThisMonth()` cuenta reservas `done` con `doneAt` + contador `stats.walksMonth` (semilla/migración); `nextTier()` calcula el progreso. Anti-fuga: al que se va por fuera le baja el volumen y le vuelve a subir la comisión.
- **Desglose "comisión justa"** (`payBreakdown(b)`): paseo + cargo por servicio = cobrado al dueño; comisión Wauuf (IVA incluido, lo absorbe Wauuf) + retención 15,25% → neto del paseador. El resumen de pago muestra las 6 filas + nota aclaratoria. Ejemplo $15.000 (Bronce): dueño paga $15.500, paseador recibe $10.806; en Diamante: $11.187.
- **Panel "Wauuf te trajo"** en el home del paseador (`#earnPanel`): clientes traídos en el mes, neto estimado y progreso al siguiente nivel ("te faltan N paseos para Oro").
- **Teléfonos enmascarados** (anti-fuga): `maskPhone()` / `phoneFor()` / `phoneRaw()`. En perfiles y solicitudes pre-reserva se muestra "+56 9 •••• •••• (visible al confirmar la reserva)"; el número completo solo con reserva activa entre ambos (o propio/admin). Botones de llamada se atenúan sin reserva activa. La tarjeta de mascota perdida conserva el teléfono visible (emergencia).
- **Términos:** punto 3 actualizado a comisión del 15% (IVA incluido, menor por lealtad) + cargo por servicio, y aclaración de que la boleta del prestador no lleva IVA.
- **Semilla:** Diego 32 paseos/mes (Diamante, cuenta de revisión `2`), Sofía 22 (Oro), Tomás 12 (Plata). `migrateDB` normaliza `walksMonth: 0` y `fee` en reservas antiguas (sin subir `DB_KEY`).
- **Pendiente no implementable en prototipo:** seguro de responsabilidad civil por paseo (cotizar con aseguradora; es el argumento anti-fuga más fuerte) y reseteo mensual calendario real de `walksMonth` (TODO backend).
- Validación: `node --check` OK + harness de 34 aserciones de marcado + 10 tests funcionales de matemática (tiers y desglose). Sin deploy (pendiente de orden de Carlos).

## Fase 15 — perfil editable: datos, perros y tarifas (2026-10-01)

- **Petición de Carlos:** que pet sitters, dueños y paseadores puedan editar sus perfiles, perros y tarifas dentro de su perfil.
- **Editar perfil (todos los roles, solo propio):** botón "✏️ Editar perfil" en `view-profile` → tarjeta `#editProfileCard` con foto (reusa `compressImage`), nombre (obligatorio), teléfono y presentación. `saveProfile()` valida, sanitiza (`cleanTxt` quita `<>"'` en campos que van a `innerHTML`) y re-renderiza con `openProfile()`.
- **Perros (dueños):** antes solo se podía agregar/eliminar; ahora cada perro tiene botón ✏️ → `editDog()` pre-llena el formulario existente, `saveDog()` actualiza conservando `id` y `petCode` (o crea si es nuevo). Botón "+ Agregar" resetea el modo edición vía `newDogForm()`.
- **Tarifas paseador:** botón "✏️ Editar" en la tarjeta de tarifas → slider $5.000–$15.000 (mismo piso/techo del registro). `saveWalkerRate()` hace clamp y actualiza `u.extra` ("$X/hora").
- **Tarifas + servicio sitter:** formulario con tarifa hora/día/semana, los 8 checkboxes de "qué incluye" (`SITTER_INCLUDES`, mismos valores del registro), tipo de lugar, comuna y descripción. `saveSitter()` actualiza `u.sitter` y `u.extra` ("$X/día").
- **Seguridad:** todas las funciones de guardado verifican `currentUser.id === pfUser.id` y rol; el teléfono/nombre de perro se sanitizan porque `phoneFor()` muestra el número real sin escapar al propio usuario.
- **`migrateDB`:** defaults `rate: 5500` (walker) y objeto `sitter` completo para cuentas antiguas.
- **Ajustes post-revisión con Carlos (2026-10-01):** (1) el **nombre** sigue siendo editable, pero si un paseador/sitter con verificación avanzada lo cambia, se hace **reseteo total de verificación** (`rutOk`, `idDocOk`, `bgOk`, `sii` → false, gracia reiniciada): la verificación RUT+documentos se hizo contra el nombre anterior y queda inconsistente. Vuelve a "En verificación" hasta que el admin revalide. (2) Las **reseñas se suspenden, no se borran**: al cambiar el nombre se marca `reviewsSuspended` y en todo el frente (tarjetas, mapa, perfil, comentarios, distribución) se muestra "Reseñas en revisión" en vez de estrellas — nadie opera con estrellas ganadas bajo otra identidad. Cuando el admin aprueba la cédula (`decideDoc`), se restauran. Borrarlas habría permitido lavar reputación (un 2★ se cambiaría el nombre para partir de cero). (3) Como el reseteo dejaba al usuario sin vía de salida, se agregó la tarjeta **"Completa tu verificación"** en el perfil propio cuando queda pendiente: reenvía RUT + cédula + antecedentes + SII (`submitReverif`) y el admin los revisa en su panel de incompletos, igual que en el registro. (4) El **sitter puede actualizar su ubicación** con el botón "📍 Actualizar mi ubicación" (geolocalización, igual que en el registro) dentro del formulario de edición; al guardar se actualiza el pin del mapa "Dónde cuido" (`u.lat/lng` y `u.sitter.lat/lng`). Foto, teléfono y bio siguen editables: el teléfono no es dato de identidad (ya está enmascarado pre-reserva) y la bio es vitrina comercial.
- Validación: `node --check` OK + 41 tests funcionales (los 16 originales + reseteo total de verificación al cambiar nombre, suspensión/restauración de reseñas con aviso en todos los frentes, tarjeta de re-verificación, y ubicación del sitter) + 22 IDs verificados en el HTML. Sin deploy (pendiente de orden de Carlos).
