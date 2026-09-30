# TODO — pendientes y notas del proyecto

> Revisión de verificación de identidad y antecedentes (2026-09-30).
> Estado: implementado como prototipo en `app.html` (fase 10). Todo vive en
> `localStorage`; nada de esto es cumplimiento legal real todavía.

## Verificación por niveles — estado actual

- Registro de paseador/sitter pide: RUT obligatorio con dígito verificador
  (módulo 11), foto de cédula/pasaporte, certificado de antecedentes (PDF o
  foto), declaración de iniciación de actividades (SII) y aceptación de
  tenencia responsable (Ley 21.020).
- Niveles: `pendiente` → `basico` (RUT + cédula aprobada: opera, 30 días de
  gracia) → `completo` (antecedentes vigentes + SII: puede cobrar).
- Antecedentes vencen a los 180 días (`CONF.bgValidDays`), aviso 30 días antes
  (`CONF.bgWarnDays`); vencidos, el prestador baja solo a `basico`.
- Admin: lista de incompletos, visor de cédula y certificado, aprobar/rechazar
  cada documento, toggle SII, vencimientos próximos, liberación manual de pagos
  retenidos por gate fiscal (`held_tax`).
- Dueño ve tarjeta "Paseador verificado" en el seguimiento en vivo (foto,
  nombre, RUT, vigencia de antecedentes).

## Para reemplazar con backend real (no olvidar)

1. **La cédula no es estrictamente obligatoria al registrarse** — hoy se puede
   crear la cuenta sin subirla (queda "en verificación"). Definir si se exige
   antes de operar.
2. **El RUT solo valida el dígito verificador**, no que exista ni que pertenezca
   a la persona. Sin conexión con Registro Civil ni SII no hay verificación real.
3. **Documentos en base64 dentro de `localStorage`** (límite ~5 MB del
   navegador): con varios PDFs se rompe. Mover a Storage real (ej. Firebase
   Storage) con acceso por rol.
4. **Aprobación 100% manual y a ojo por el admin.** Evaluar servicio de
   validación de identidad para no depender de revisión humana.
5. Clave admin demo (`admin`/`admin`) debe reemplazarse antes de producción.

## Mapa — fase 13 (2026-09-30)

- Pin rojo "Mi ubicación actual" para el usuario conectado (reemplaza la casa).
- Dueños pueden sugerir zonas en el mapa (clic + pin) que ven los paseadores.
- Botón ⌖ en el mapa para volver a la ubicación actual.
