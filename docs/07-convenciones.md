# 07 — Convenciones y decisiones de Carlos

## Flujo de trabajo (no negociable)
1. Muse trabaja sobre **copias en su workspace** (`~/workspace/wauuf-web`), nunca en el PC de Carlos.
2. El entregable es siempre un **ZIP actualizado** (`~/workspace/your_files/wauuf/wauuf-web.zip`).
3. Carlos reemplaza los archivos en su computador Windows y despliega él mismo con **Wrangler** (`npx wrangler deploy`).
4. Instrucción vigente: los cambios nuevos se aplican **sobre la última versión publicada**.

## Decisiones de producto ya tomadas
- **Sin Wauuf Card física**: se removió del producto (sin presupuesto para tarjetas).
- **Tarifa de paseadores:** el paseador la define, entre **$2.000 y $15.000 CLP/hora** (slider en registro).
- **Calificación mutua:** dueño y paseador/sitter se califican con estrellas (ciega hasta que ambos califican).
- **Todo responsive para teléfonos.** Probar/considerar móvil en cada cambio.
- **Pet sitter es rol de primera clase**, no un extra: registro, perfil, verificación, valoraciones, mapa, Meet & Greet, tarifas propias.

## Convenciones técnicas
- **Contraseña demos:** `wauuf123` para las 34 cuentas del seed.
- **Admin:** cuenta `admin` / `admin` desde el login principal (rol `admin` → panel directo); `/admin` es solo un alias de la app. Clave hardcodeada → reemplazar antes de producción.
- **`DB_KEY`:** versión de los datos en `localStorage` (`wauuf_db_v2`). **Subirla** cuando cambie el seed o el esquema.
- **IDs del seed:** `u_o_*` (dueños), `u_w_*` (paseadores), `u_s_*` (sitters), descriptivos en minúsculas.
- **Comentarios:** todo `fromId` debe existir en `USERS`; el nombre del autor es clicable a su perfil.
- **Chilenismos del dominio:** RUT obligatorio para paseadores/sitters, moneda CLP con formato `$12.345`, comunas de Santiago, feriados chilenos (para pricing futuro).
- **Assets locales:** importados en `src/index.js` con ruta servida explícita; livianos (límite del Worker ~1 MB comprimido).

## Validación
- `node --check` sobre el JS extraído de `app.html` e `index.html`.
- Harness Python de aserciones sobre el contenido de los archivos (fase 5: 44/45).
- **Honestidad:** no afirmar inspección visual en navegador real si no se hizo. Decirlo explícitamente.

## Tono con Carlos
Español, directo y cálido. Resúmenes con lo que cambió + ZIP adjunto. Ofrecer el siguiente paso concreto,
pero **no implementar roadmap sin su elección explícita de alcance**.
