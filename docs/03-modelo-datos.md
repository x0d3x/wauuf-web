# 03 — Modelo de datos

Objetos globales en memoria (y en `localStorage` vía `saveDB()`/`loadDB()`). Todo el seed se genera en `seedDB()` dentro de `app.html`.

## USERS — `USERS[id]`

```js
{
  id: 'u_o_antonia', name: 'Antonia Vega', email: 'antonia.vega@mail.cl',
  phone: '+56 9 6123 8890', pass: 'wauuf123', rut: '12.345.678-9',
  role: 'owner' | 'walker' | 'sitter' | 'admin',
  photo: 'https://...',            // avatar (randomuser.me en seed; dataURL si la sube el usuario)
  verified: true,                  // true si nivel !== 'pendiente' (básico opera, completo cobra)
  // ---- Fase 10: verificación por niveles (solo walkers/sitters) ----
  rutOk: true,                   // RUT con dígito verificador válido (módulo 11)
  idDocOk: true,                 // admin aprobó la cédula (idDocName/idDocData guardados)
  idDocName: 'cedula.jpg', idDocData: 'data:image/...', // prototipo: base64; prod: storage cifrado
  bgOk: true, bgAt: 1727...,     // certificado de antecedentes aprobado + fecha (vence a 180 días)
  bgName: 'cert.pdf', bgData: 'data:application/pdf;base64,...',
  sii: true,                     // iniciación de actividades declarada (checkbox en registro)
  graceUntil: 1727...,           // fin de los 30 días de gracia para completar verificación
  tenencia: true,                // compromiso de tenencia responsable (Ley 21.020) aceptado
  rating: 4.8, reviews: 32, dist: {5: 28, 4: 3, 3: 1, 2: 0, 1: 0},
  bio: '...', extra: '...',        // texto libre + línea de tarifa/experiencia
  rate: 6000,                     // SOLO walkers: tarifa/hora numérica ($5.000–$15.000); se muestra como "desde" por duración
  dogs: [ { id:'d_toby', name:'Toby', breed:'Beagle', age:'3 años', weight:'12 kg',
            photo:'...', health:'...', temperament:'...', vet:'...' } ],  // solo owners
  online: true,                    // walkers: toggle de disponibilidad
  lat: -33.4310, lng: -70.6130,    // ubicación (walkers: GPS; sitters: su casa)
  suspended: false,
  sitter: null | {                 // SOLO role 'sitter'
    rateHour: 5000, rateDay: 20000, rateWeek: 120000,   // CLP, los define el sitter
    includes: ['Comida incluida', 'Paseos diarios incluidos', ...],
    homeType: 'Casa con patio',    // | 'Casa sin patio' | 'Departamento' | 'Local / guardería'
    comuna: 'Ñuñoa', homeDesc: '...', lat: -33.45, lng: -70.66
  }
}
```

## COMMENTS — `COMMENTS[userId] = [...]`

```js
{ fromId: 'u_w_diego', from: 'Diego Ramírez', stars: 5,
  text: '...', date: 'hace 2 días' }
```
**Regla:** todo comentario tiene `fromId` de un usuario real del seed (verificable). El nombre del autor es clicable → `openProfile(fromId)`.

## BOOKINGS — paseos

```js
  payout: 'held' → 'pending' → 'released' | 'held_tax' | 'disputed' → 'released'/'partial'/'refunded',
  // 'held_tax' (fase 10): gate fiscal — prestador no 'completo' y gracia vencida; no se libera hasta regularizar
  ratedBy: ['u_o_antonia'] }   // calificación ciega: la nota se revela cuando ambos califican
  photoReqs: [{kind:'foto'|'clip', at}],  // solicitudes del dueño (máx CONF.photoMax, cooldown CONF.photoCooldownMin)
  photos: [{kind, dataUrl, at}],          // fotos (JPEG comprimido ≤900px) / clips subidos por el paseador
  directTo: null | 'u_w_...'              // solicitud directa a un paseador favorito (solo él la ve)
  // ---- Fase 11: integridad del paseo (anti-vehículo) ----
  trail: [[lat, lng, msVirtual]],        // trayectoria con timestamps virtuales (cada tick = CONF.virtMinPerTick min)
  virtMs: 0,                            // ms virtuales acumulados del paseo en curso
  simVehicle: false,                    // demo prototipo: simula el paseo en vehículo (no existe en producción)
  integrity: { hasData, distKm, durMin, avgKmh, maxKmh, p95Kmh, stops,
               overVehicleMin, overWalkMin, suspicious, reasons[], lastKmh, liveFlag },
  integrityFlag: false                  // true si el monitor marcó ritmo sostenido imposible a pie
```

## REPORTS — reportes al admin

```js
{ id: 'rep...', targetId: 'u_w_...', targetName: '...',
  fromId: 'u_o_...', fromName: '...', reason: '...', text: '...',
  date: '...', status: 'open' }
```

## REQUESTS — solicitudes abiertas de paseo (las ven los walkers en su radio)

```js
{ id: 'req...', ownerId: '...', dogIds: [...], when: '...', ... }
```

## ALERTS — perros perdidos (comunitario)

```js
{ id: 'al...', dogName: '...', ownerId: '...', lastSeen: '...', ... }
```

## MEETGREETS — encuentros gratuitos previos

```js
{ id: 'mg...', ownerId: 'u_o_...', walkerId: 'u_w_...' | null,
  sitterId: 'u_s_...' | null, dogIds: [...], when: 'Mañana 17:00', status: 'pending' | 'accepted' | 'rejected' }
```

## ZONES — zonas sugeridas por dueños (fase 13)

```js
{ id: 'z...', ownerId: 'u_o_...', lat: -33.45, lng: -70.66,
  name: 'Plaza Ñuñoa', createdAt: 1759278000000 }
```

El dueño las marca clickeando el mapa en modo sugerencia; se dibujan con pin
morado en su mapa y en el del paseador. Solo el dueño autor (o el admin) puede
eliminarlas.

## Seed de demostración (fase 5)

- **34 usuarios:** 12 `owner`, 14 `walker`, 8 `sitter` — IDs `u_o_*`, `u_w_*`, `u_s_*` (descriptivos, ej. `u_w_diego`).
- **30 comentarios** con `fromId` válido, **15 autores distintos** reales.
- 5 paseos completados (con calificaciones bilaterales), 1 reporte pendiente, 1 solicitud abierta, 1 alerta.
- Contraseña de todos: `wauuf123`. Fotos: `randomuser.me` / `images.unsplash.com`.
- **Admin:** cuenta `admin` / `admin` (rol `admin`: en el seed + `ensureAdmin()` la recrea en DBs viejas) que entra por el login principal y redirige directo al panel. Contraseña hardcodeada → reemplazar antes de producción.

## CHATS — `CHATS['ownerId_proId']` (fase 10)

```js
{ id: 'u_o1_u_w2', ownerId: 'u_o1', proId: 'u_w2',
  msgs: [{from:'u_o1', text:'...', at: 1727...}],
  blockedBy: null | 'u_o1',      // bloqueo unilateral
  reports: [{by, reason, at}] }  // reportes que van a REPORTS del admin
```
Un hilo por dupla dueño↔prestador. Persistente en `localStorage`; sin multiusuario real hasta el backend.
