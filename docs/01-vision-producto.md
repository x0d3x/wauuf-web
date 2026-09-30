# 01 — Visión de producto

## Qué es Wauuf

Marketplace chileno que conecta **dueños de perros** con **paseadores** y **pet sitters** verificados,
con descubrimiento por cercanía (mapa), reserva, seguimiento en vivo, pago y calificaciones
mutuas. La analogía que usa Carlos: **"un Uber para pasear y cuidar perros"**.

- **Mercado:** Santiago, Chile. Idioma: español (chilenismos suaves: "paseador", "hospedaje").
- **Estado:** prototipo funcional navegable y demostrable; **sin backend real** (ver `05-estado-actual.md`).

## Los tres roles

### Dueño (`owner`)
Busca a alguien de confianza para su perro. Puede:
- Descubrir **paseadores y pet sitters** en un mapa dentro de un radio configurable (1/3/5/10 km).
- Ver perfiles públicos con foto, verificación, rating, distribución de estrellas, comentarios, tarifas y (en sitters) ubicación del hogar y servicios incluidos.
- Publicar **solicitudes de paseo** (wizard de 5 pasos, uno o más perros, pago previo simulado con tarjeta).
- Hacer **seguimiento en vivo** del paseo (simulado): mapa, código del paseo, distancia/ETA, chat y llamada (simulados), botón de pánico.
- Pedir **Meet & Greet gratuito** antes del primer servicio (a paseadores y sitters).
- Calificar con estrellas al terminar (calificación **ciega**: nadie ve la nota del otro hasta haber calificado).
- Reportar paseadores/sitters y usar alertas de **perro perdido**.

### Paseador (`walker`)
Ofrece paseos por hora. Define su **tarifa por hora entre $2.000 y $15.000 CLP** (slider en el registro).
- Toggle de disponibilidad, mapa con solicitudes abiertas en su radio, aceptar paseos.
- Vista de paseo en curso: check-in/out, chat, botón de pánico.
- **Umbral de calidad 4.0★:** con 3+ calificaciones y promedio bajo 4.0 queda **"En revisión"** (insignia visible, va al final del descubrimiento, aviso en su panel y en el admin). Se recupera solo al subir el promedio.
- **Niveles por desempeño** (comisión decreciente): Bronce 20% → Plata 18% → Oro 15% → Diamante 12%, según rating, aceptación, cancelaciones tardías y paseos completados.

### Pet sitter (`sitter`) — rol de primera clase desde fase 5
Ofrece **hospedaje y cuidado en su casa/local**. Define:
- **Tarifas por hora, día y semana** (él pone los valores; benchmark Santiago: $19.000–$28.000/noche).
- **Qué incluye** (checkboxes): comida, paseos diarios, medicación, reporte con fotos, recogida y entrega, baño y aseo, casa con patio, compañía 24/7.
- **Tipo de lugar:** casa con/sin patio, departamento, local/guardería. **Comuna**, descripción completa del lugar, **ubicación GPS** de su casa (fijada con botón en el registro o panel).
- Descripción del encargado (quién cuidará).
- Panel propio: estado de verificación, tarifas, ubicación, **Meet & Greet pendientes** (aceptar/rechazar), acceso a su perfil público (con mini-mapa de ubicación aproximada).

## Modelo de negocio (diseñado, no implementado el cobro real)

- Comisión de plataforma ~20% (con niveles decrecientes por desempeño, ver arriba).
- Pago previo del dueño con monto **retenido** (escrow simulado hoy; pendiente Mercado Pago).
- Wauuf Plus: suscripción simulada con 10% de descuento.
- Diferenciadores planificados (del análisis competitivo): cobertura/plan de salud veterinaria por reserva, rebooking con SLA si cancela el cuidador, pricing dinámico en feriados chilenos.

## Propuesta de valor por rol

- **Dueño:** confianza (verificación de identidad, reseñas verificadas, Meet & Greet gratis), cercanía (mapa), tranquilidad (seguimiento en vivo, botón de pánico).
- **Paseador/Sitter:** clientes sin captación propia, tarifas que ellos definen, reputación portable (rating), niveles que bajan la comisión.

## Competencia directa (Chile)

**Dogin** (~18.200 usuarios, ~3.000 "Doggers"): marketplace inverso (el dueño publica, los cuidadores postulan), con GPS y alertas. Internacional: **Rover** (referente global, 20% comisión sitter + ~11% dueño, Meet & Greet gratis, Rover Cards con foto), **PetBacker** (opera en Chile, escrow), **CuidaMiMascota** (México; su diferenciador es cobertura + plan de salud veterinaria — nadie lo ofrece en Chile).
