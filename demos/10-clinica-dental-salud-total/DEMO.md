# Demo #10 — Clínica Dental Salud Total

Copia de la demo #9 (`09-clinica-dental-dents-2`, que a su vez es copia de la
plantilla genérica `~/workspace/clinicas-dentales/plantilla-generica/`) con
solo los datos verificados de esta clínica. Página exactamente igual, solo
cambia logo e información específica. (NO se tocaron #1–#9 ni la plantilla
ni `progreso-leads.md` — lo actualiza el coordinador.)

## Datos puestos (verificados en vivo en Google Maps 2026-12-03 01:37-01:40 CST)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Clínica Dental Salud Total | Ficha de Google Maps (tarea del coordinador) |
| Calificación | 4.9, **121 opiniones en Maps** | Ficha de Google Maps (tarea). **Discrepancia: el Excel decía 147 opiniones** — se anota, no se usa el 147. La calificación no se muestra en la página (igual que #1–#9) |
| Dirección | Av. Tlahuac 6266-int.1, entre calle Narciso Mendoza y Francisco Villa, Col. Santiago Zapotitlan, Tláhuac, CDMX 13300 | Tarea del coordinador (Maps en vivo) |
| Teléfono | 55 8652 6162 | Tarea del coordinador |
| WhatsApp | 525586526162 → wa.me/525586526162 | Tarea del coordinador. **POR VERIFICAR** (ver abajo) |
| Coordenadas | 19.2969541, -99.0409957 | Tarea del coordinador (URL del place) |
| Mapa | iframe OFICIAL copiado de Compartir > Insertar un mapa (tarea del coordinador), place ID 0x85d21ce7601f431d:0x6103f74f3173bd09 | Src exacto de la tarea, sin recortar el `pb` |
| Horario | Lun–Sáb 8:00–21:00, Dom 9:00–15:00 | Tarea del coordinador (Maps en vivo) |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (Maps no lista servicios de esta clínica) |
| Logo | **REAL RECREADO** (ver "Logo") | Logo real visto en la ficha de Maps (tarea del coordinador) |

## Logo — REAL RECREADO (no inventado)

La tarea del coordinador describe el logo real: "CLINICA DENTAL Salud
TOTAL" — "CLINICA" en teal, "DENTAL" en negro grueso, "Salud" en cursiva
morada, "TOTAL" en negro, junto a un diente de colores con flores. Se
recreó como imagen limpia con Python/PIL (script `make_logo.py`,
supersampleado 3× + LANCZOS, misma técnica que #4/#9):

- **Diente:** degradado vertical teal → azul → morado, con 3 flores
  (rosa arriba-derecha, amarilla abajo-izquierda, morada arriba-izquierda).
- **Texto:** línea 1 "CLINICA" teal #0D9488 + " DENTAL" negro #111827
  (Noto Sans Bold); línea 2 "Salud" morada #7C3AED en cursiva
  (Noto Serif Bold Italic) + " TOTAL" negro.
- **Archivos:** `src/logo.png` 1516×420 fondo transparente, `src/logo.svg`
  (mismo lockup en vector), `public/favicon.png` 512×512 (solo el diente
  con flores), `public/og-image.jpg` 1200×630.
- **Una sola vez por página:** solo en el header, `h-9` (36 px) móvil /
  `h-12` (48 px) escritorio, a la izquierda, sin duplicar ni encimar.
  `src={logo}` aparece 2 veces en `src/App.tsx` (header + menú móvil, es el
  mismo header). Hero SIN logo: empieza directo con "Comprometidos con tu
  salud y la de tu familia." Pie solo con nombre en texto ("Salud Total" /
  "CLÍNICA DENTAL"), sin imagen de logo.
- Verificado visualmente el PNG y el OG (lectura de imagen): diente de
  colores con flores visible, textos nítidos, sin recortes ni solapamientos
  (la flor rosa toca levemente el lóbulo superior derecho del diente, como
  adorno intencional).

## Mapa REAL (oficial, copiado de Compartir > Insertar un mapa)

- Src EXACTO de la tarea del coordinador, sin recortar el `pb`:
  `https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3765.664425047136!2d-99.0409957!3d19.2969541!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d21ce7601f431d%3A0x6103f74f3173bd09!2sCl%C3%ADnica%20Dental%20Salud%20Total!5e0!3m2!1ses!2smx!4v1796283459793!5m2!1ses!2smx`
- Place ID exacto: `0x85d21ce7601f431d:0x6103f74f3173bd09` (1× en
  `dist/index.html`, codificado `%3A`). 0 `maps?q=` en todo `dist/`.
- Solo cambió el `src` del iframe (`src/App.tsx`); las clases de tamaño
  (`w-full h-full min-h-[400px] lg:min-h-[500px]`) se mantienen.
  `referrerPolicy="strict-origin-when-cross-origin"`.

## Horario

- **Lun–Sáb 8:00–21:00, Dom 9:00–15:00** (Maps en vivo, tarea del
  coordinador). Actualizado en los 3 lugares:
  - Tarjeta "Horario" en Ubicación (`src/App.tsx`): "Lunes a Sábado de
    8:00 a 21:00, Domingo de 9:00 a 15:00".
  - Línea del pie (`src/App.tsx`): mismo texto con 🕐.
  - JSON-LD `openingHoursSpecification` (en `index.html`): 2
    especificaciones (Lun–Sáb 08:00–21:00, Dom 09:00–15:00).
- Verificado en `dist/index.html`: "Lunes a Sábado de 8:00 a 21:00" 2×
  (tarjeta + pie), `"opens": "08:00"` / `"closes": "21:00"` y
  `"opens": "09:00"` / `"closes": "15:00"` (JSON-LD, parseado y validado).

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: no enlaza en Maps. Botones del pie eliminados (ya venían
  quitados en la #9). 0 facebook.com en `dist/index.html`.
- **Instagram**: igual, no existe. 0 instagram.com en `dist/index.html`.
- **Email**: ningún correo encontrado. Sin tarjeta de Email ni línea en el
  pie. 0 `@` de correo en `dist/index.html` (el único "gmail/hotmail" es 0).
- **COFEPRIS**: sin aviso conocido. Línea eliminada (ya venía quitada).
- **Sitio web propio**: no tiene (por eso es lead). `og:url`, `canonical`,
  `og:image`, `twitter:image` y JSON-LD `url`/`image` quedan con placeholder
  `{{URL_DEMO}}` (**8 apariciones** en `dist/index.html`).
- **Servicios/precios/descripción/doctores**: Maps no lista servicios ni
  precios ni descripción; no hay doctores publicados. Se conservan los 7
  tratamientos genéricos y las 18 reseñas genéricas de la plantilla
  (María G., Juan P., Ana L., etc.).

## WhatsApp — POR VERIFICAR

- El Excel decía "WhatsApp en Maps: Por verificar" para esta clínica.
- El botón se PONE tal cual (no se quita): `wa.me/525586526162` con texto
  "Hola. Me gustaría agendar una cita." — 2× en `dist/index.html` (burbuja
  flotante + botón flotante; las 7 páginas de tratamientos llevan su propio
  botón, 10× `wa.me/525586526162` en todo `dist/`).
- Burbuja flotante: "¡Hola! 👋 Desde aquí puedes agendar tu cita."
- **Pendiente:** que Jairon pruebe en su teléfono si el número tiene
  WhatsApp activo; si no existe, quitar el botón (dejar solo Llamar), como
  quedó anotado para #2–#4.

## Vista previa al compartir por WhatsApp — Open Graph

- **Título** (`<title>`, `og:title`, `twitter:title`): "Clínica Dental
  Salud Total".
- **Descripción** (`meta description`, `og:description`,
  `twitter:description`): "Clínica dental en Santiago Zapotitlan, Tláhuac,
  CDMX: odontología general, limpieza, diagnóstico digital, estética y
  rehabilitación. Atención personalizada en Av. Tlahuac 6266-int.1." —
  servicios genéricos de la plantilla + ubicación verificada; sin datos
  inventados.
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630
  px — logo recreado grande y centrado sobre fondo claro +
  "Av. Tlahuac 6266-int.1, Col. Santiago Zapotitlan, Tláhuac, CDMX 13300" /
  "55 8652 6162" (datos verificados) en 2 líneas. Verificado visualmente.
- **`og:type`**: website. **`og:locale`**: es_MX. **`twitter:card`**:
  summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL;
  teléfono +525586526162, dirección, CP 13300, geo 19.2969541 /
  -99.0409957, horario Lun–Sáb 08:00–21:00, Dom 09:00–15:00 (2
  especificaciones).
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`,
  `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder
  **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`). NO se inventó
  dominio ni se usó la URL del Space como definitiva. Se sustituye cuando se
  suba al hosting.

## Sin "Desarrollado por"

Pie solo "© Clínica Dental Salud Total. Todos los derechos reservados."
0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org" en todo `dist/`.

## Verificación del build (2026-12-03 ~01:50 CST)

- `node scripts/generate_pages.js` OK (7 páginas regeneradas con el nombre
  y WhatsApp nuevos). `npm run build` OK (vite 7.2.4, 6.11 s). `dist/` =
  15 MB (`index.html` 595,520 bytes, 7 páginas de tratamientos,
  `.htaccess`, hero, imagen, video).
- En `dist/index.html`: place ID exacto
  `0x85d21ce7601f431d%3A0x6103f74f3173bd09` 1× (src oficial,
  `4v1796283459793`, `1ses!2smx`); 0 `maps?q=`; src completo verificado
  carácter por carácter contra la tarea.
- 0 "Dent's 2" / 0 "Viveros" / 0 "7041 5360" / 0 "525570415360" /
  0 "Aztahuacan" / 0 "09570" / 0 "Plan de Ayala" / 0 "dentalgama" en todo
  `dist/` (nada de la #9 ni de la plantilla original).
- 0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org" / 0 facebook.com /
  0 instagram.com en todo `dist/`.
- **Nota sobre "Gama":** las únicas 2 coincidencias case-insensitive en
  todo `dist/` son la frase genérica **"Materiales de Alta Gama"** en
  `dist/tratamientos/caries.html` — frase de la plantilla (no es el nombre
  de la clínica; el README de la plantilla la deja a propósito). 0 "Gama"
  como nombre de clínica en `dist/index.html`.
- Teléfono "55 8652 6162" 4×, "525586526162" 13× en todo `dist/`
  (`wa.me/525586526162` 10×), "Clínica Dental Salud Total" 45×,
  "Av. Tlahuac 6266-int.1" 7×, "Santiago Zapotitlan" 5×, CP 13300 3×,
  burbuja WhatsApp presente, nombres genéricos de reseñas presentes
  (María G., Juan P., Ana L., etc.).
- Las 7 páginas de tratamientos ya van corregidas (rutas `imagen/`, 0
  `../img/` en fuente y dist); regeneradas con
  `node scripts/generate_pages.js`.
- Los 2 videos de arriba (`./video/1.mp4`, `2.mp4`), los videos de
  tratamientos y las 4 fotos de Tecnología (radiografía, cámara intraoral,
  láser, escáner) se conservan y están en `dist/`.
- El único `{{NOMBRE_CLINICA}}` restante en el código fuente está en el
  ejemplo COMENTADO de doctores en `src/App.tsx` (igual que en la plantilla
  y en la #9) — no aparece en `dist`.
- `{{URL_DEMO}}` exactamente 8× en `dist/index.html`, como pide la tarea.

## Pendiente

- **Space: PUBLICAR con el build real de `dist/` (15 MB). NO se pudo hacer
  desde este subagente**: soy subagente genérico sin navegador en vivo y el
  namespace `artifact` aquí solo expone `restore`/`share`/`unshare`, sin
  función de creación (igual que en la #9). Lo publica el coordinador/padre
  con slug `clinica-dental-salud-total`, nombre "Clínica Dental Salud
  Total". Tras publicarlo, verificar en vivo móvil y escritorio: logo único
  en header, mapa oficial en Ubicación (pin y nombre de esta clínica),
  horario Lun–Sáb 8–21 / Dom 9–15 visible, burbuja WhatsApp, 2 videos de
  arriba, videos de tratamientos, fotos de Tecnología, carrusel, sin errores
  de consola ni imágenes rotas. Nota honesta: si en la auditoría el mapa
  sale en blanco porque ese entorno bloquea google.com, es el entorno, no
  un defecto de la página.
- Confirmación visual en vivo (coordinador/padre): pin/nombre del mapa y
  prueba de WhatsApp en el teléfono de Jairon (Excel: "Por verificar").
- Discrepancia anotada: Maps muestra 121 opiniones, el Excel decía 147.
