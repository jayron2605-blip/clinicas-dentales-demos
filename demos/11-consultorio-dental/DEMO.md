# Demo #11 — CONSULTORIO DENTAL

Copia de la demo #9 (`~/workspace/clinicas-dentales/demos/09-clinica-dental-dents-2/`,
que a su vez es copia de la plantilla genérica) con solo los datos verificados
de esta clínica. Página exactamente igual, solo cambia logo e información
específica. (NO se tocaron #1–#10 ni la plantilla ni `progreso-leads.md`.)

## Datos puestos (verificados en vivo en Google Maps 2026-12-03 01:37–01:40 CST, por la tarea)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | CONSULTORIO DENTAL (así, en mayúsculas, es el nombre de la ficha) | Ficha de Google Maps (tarea) |
| Categoría | Dentista, 5.0, 1 opinión | Ficha de Google Maps (tarea). No se muestra en la página (igual que #1–#9) |
| Dirección | Anillo de Circunvalacion 34A, Iztapalapa, CDMX 09570 | Tarea. Maps NO muestra colonia — no se inventó ninguna |
| Teléfono | 55 3240 5253 | Tarea |
| WhatsApp | 525532405253 → wa.me/525532405253 | Tarea (dígitos dados). **POR VERIFICAR** (ver abajo) |
| Coordenadas | 19.3555835, -99.0288362 | Ficha de Google Maps (tarea) |
| Mapa | iframe OFICIAL copiado de Compartir > Insertar un mapa, place ID 0x85d1fd5ac49e064f:0x76689ad9ec0d91f9 | Place ID y src oficial de la tarea |
| Horario | Lun–Vie 10:00–19:30, Sáb y Dom cerrado | Revisión visual en vivo de Google Maps (tarea) |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (Maps no lista servicios de esta clínica) |
| Logo | **INVENTADO** (ver "Logo") | Sin logo real: solo foto Street View de un edificio verde, sin rótulo con logo |
| Calificación | 5.0 (1 opinión) | Ficha de Google Maps (tarea). No se muestra en la página |

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: no existe en Maps. Botones del pie eliminados (ya lo estaban en la #9). 0 facebook.com en `dist/index.html`.
- **Instagram**: igual, no existe. 0 instagram.com en `dist/index.html`.
- **Email**: ningún correo encontrado. Sin tarjeta de Email ni línea en el pie.
- **Logo oficial**: NO encontrado → inventado (ver "Logo").
- **COFEPRIS**: sin aviso conocido. Línea eliminada (ya lo estaba en la #9).
- **Colonia**: Maps no la muestra. La dirección visible es solo "Anillo de Circunvalacion 34A, Iztapalapa, CDMX 09570", sin colonia inventada.
- **Sitio web propio**: no tiene (por eso es lead). `og:url`, `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image` quedan con placeholder `{{URL_DEMO}}` (8 apariciones en `dist/index.html`).
- **Servicios/precios/descripción/doctores**: Maps no lista servicios ni precios ni descripción; no hay doctores publicados. Se conservan los 7 tratamientos genéricos y las 18 reseñas genéricas de la plantilla (María G., Juan P., Ana L., etc.).

## Logo — INVENTADO (no se encontró el real)

Por la regla de Jairon ("si no tiene logo inventa uno, crea una imagen con su
nombre como logo y ponlo bien"), se creó uno profesional, distinto a todos
los anteriores:

- **Forma: CÍRCULO** (no escudo ni óvalo).
- **Paleta BURDEOS/VINO**: degradado #881337 → #4C0519, **anillo dorado**
  #D4AF37 y diente blanco. Distinta a #1 azul, #2 óvalo azul/rojo, #3 morado,
  #4 diente azul/verde, #5 diente con brackets naranja coral, #6 turquesa,
  #7 rosa/azul marino, #8 azul marino/dorado y #9 escudo verde esmeralda.
- **Texto:** "CONSULTORIO" grande en vino oscuro #4C0519 (Noto Sans Bold,
  140 px, auto-ajuste) + "DENTAL" debajo en dorado #B45309 con tracking.
- **Archivos:** `src/logo.png` 1516×420 fondo transparente, `src/logo.svg`
  (mismo lockup en vector), `public/favicon.png` 512×512 (solo el círculo
  con diente), `public/og-image.jpg` 1200×630. Script generador:
  `make_logo.py` (PIL, supersampleado 3× + LANCZOS, misma técnica que #4/#9).
- **Una sola vez por página:** solo en el header, `h-9` (36 px) móvil /
  `h-12` (48 px) escritorio, a la izquierda, sin duplicar ni encimar.
  `src={logo}` aparece 2 veces en `src/App.tsx` (header + menú móvil, es el
  mismo header). Hero SIN logo: empieza directo con "Comprometidos con tu
  salud y la de tu familia." Pie solo con nombre en texto ("CONSULTORIO
  DENTAL" / "CLÍNICA DENTAL"), sin imagen de logo.
- Verificado visualmente el PNG y el OG (lectura de imagen): círculo vino
  con anillo dorado y diente blanco visible, texto "CONSULTORIO" / "DENTAL"
  dorado, nítido, sin recortes ni solapamientos.

## Mapa REAL (oficial, copiado de Compartir > Insertar un mapa)

- El src EXACTO dado en la tarea, sin recortar el `pb`:
  `https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d1881.8031051082047!2d-99.0288362!3d19.3555835!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd5ac49e064f%3A0x76689ad9ec0d91f9!2sCONSULTORIO%20DENTAL!5e0!3m2!1ses!2smx!4v1796283511930!5m2!1ses!2smx`
- Place ID exacto: `0x85d1fd5ac49e064f:0x76689ad9ec0d91f9` (1× en
  `dist/index.html`, codificado `%3A`). 0 `maps?q=` en todo `dist/`.
- Solo cambió el `src` del iframe (`src/App.tsx`); las clases de tamaño
  (`w-full h-full min-h-[400px] lg:min-h-[500px]`) se mantienen.
  `referrerPolicy="strict-origin-when-cross-origin"`.

## Horario

- **Lun–Vie 10:00–19:30, Sáb y Dom cerrado** (un solo tramo, sin turno
  partido y sin sábado abierto — distinto de la #9).
- Actualizado en los 3 lugares:
  - Tarjeta "Horario" en Ubicación (`src/App.tsx`): "Lunes a Viernes de
    10:00 a 19:30, Sábado y Domingo cerrado".
  - Línea del pie (`src/App.tsx`): mismo texto con 🕐.
  - JSON-LD `openingHoursSpecification` (en `index.html`): UNA sola
    especificación Lun–Vie 10:00–19:30 (la #9 tenía 3; se eliminaron los
    tramos 10:00–14:00, 16:00–20:00 y sábado 10:00–16:00).
- Verificado en `dist/index.html`: "Lunes a Viernes de 10:00 a 19:30" 2×
  (tarjeta + pie), `"opens": "10:00"` 1×, `"closes": "19:30"` 1×,
  `"opens": "16:00"` 0×.

## WhatsApp — POR VERIFICAR

- El Excel decía "WhatsApp en Maps: Por verificar" para esta clínica.
- El botón se PONE tal cual (no se quita): `wa.me/525532405253` con texto
  "Hola. Me gustaría agendar una cita." — 3× en `dist/index.html` (burbuja
  flotante + botón flotante + tarjeta de Teléfono/WhatsApp en Ubicación; el
  número 525532405253 aparece 6× en total).
- Burbuja flotante: "¡Hola! 👋 Desde aquí puedes agendar tu cita."
- **Pendiente:** que Jairon pruebe en su teléfono si el número tiene
  WhatsApp activo; si no existe, quitar el botón (dejar solo Llamar), como
  quedó anotado para #2–#4.

## Vista previa al compartir por WhatsApp — Open Graph

- **Título** (`<title>`, `og:title`, `twitter:title`): "CONSULTORIO DENTAL".
- **Descripción** (`meta description`, `og:description`, `twitter:description`):
  "Consultorio dental en Iztapalapa, CDMX: odontología general, limpieza,
  diagnóstico digital, estética y rehabilitación. Atención personalizada en
  Anillo de Circunvalacion 34A." — servicios genéricos de la plantilla +
  ubicación verificada; sin datos inventados.
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px
  — logo nuevo grande y centrado sobre fondo claro + "Anillo de
  Circunvalacion 34A, Iztapalapa, CDMX 09570" / "55 3240 5253" (datos
  verificados) en 2 líneas. Verificado visualmente.
- **`og:type`**: website. **`og:locale`**: es_MX. **`twitter:card`**:
  summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL;
  teléfono +525532405253, dirección, CP 09570, geo 19.3555835 / -99.0288362,
  horario Lun–Vie 10:00–19:30 (1 especificación).
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`,
  `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder
  **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`). NO se inventó
  dominio ni se usó la URL del Space como definitiva. Se sustituye cuando se
  suba al hosting.

## Sin "Desarrollado por"

Pie solo "© CONSULTORIO DENTAL. Todos los derechos reservados."
0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org" en `dist/index.html`
(y en todo `dist/`).

## Verificación del build (2026-12-03 ~01:50 CST)

- `npm install` + `npm run build` OK (vite 7.2.4, 10.36 s). `dist/` = 15 MB
  (`index.html` 571,730 bytes, 7 páginas de tratamientos, `.htaccess`,
  hero, imagen, video).
- En `dist/index.html`: place ID exacto `0x85d1fd5ac49e064f%3A0x76689ad9ec0d91f9`
  1× (src oficial, `4v1796283511930`, `1ses!2smx`); 0 `maps?q=`; 0 `../img/`
  en todo `dist/`; `{{URL_DEMO}}` exactamente 8×; 0 placeholders `{{...}}`
  de ningún otro tipo.
- 0 "Dent's 2" / 0 "Viveros" / 0 "7041 5360" / 0 "525570415360" / 0 "Santa
  María" / 0 "Plan de Ayala" en todo `dist/` (nada de la #9); 0 "Gama" en
  `dist/index.html` (el único "Gama" en `dist/` es "Materiales de Alta Gama"
  en `dist/tratamientos/caries.html`, frase genérica de la plantilla, igual
  que en la #9); 0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org" en
  todo `dist/`; 0 facebook.com / 0 instagram.com / 0 gmail / 0 hotmail.
- Datos nuevos en `dist/index.html`: "CONSULTORIO DENTAL" 11×, teléfono
  "55 3240 5253" 4×, "525532405253" 6×, `wa.me/525532405253` 3×, dirección
  "Anillo de Circunvalacion 34A" 7×, CP 09570 5×, "19.3555835" 2×, burbuja
  WhatsApp presente, nombres genéricos de reseñas presentes (María G.,
  Juan P., Ana L., etc.).
- Las 7 páginas de tratamientos regeneradas con
  `node scripts/generate_pages.js`: "CONSULTORIO DENTAL" 5× y
  `wa.me/525532405253` 1× cada una, rutas `imagen/`, 0 `../img/`.
- Los 2 videos de arriba (`./video/1.mp4`, `2.mp4`), los videos de
  tratamientos y las 4 fotos de Tecnología (radiografía, cámara intraoral,
  láser, escáner) se conservan y están en `dist/`.
- El único `{{NOMBRE_CLINICA}}` restante en el código fuente está en el
  ejemplo COMENTADO de doctores en `src/App.tsx` (igual que en la plantilla
  y en la #9) — no aparece en `dist`.

## Pendiente

- **Space: PUBLICAR con el build real de `dist/` (15 MB). NO se pudo hacer
  desde este subagente**: soy subagente genérico sin navegador en vivo y el
  namespace `artifact` aquí solo expone `restore`/`share`/`unshare`, sin
  función de creación (igual que en la #9). Lo publica el coordinador/padre
  con el slug `consultorio-dental`, nombre "CONSULTORIO DENTAL". Tras
  publicarlo, verificar en vivo móvil y escritorio: logo vino/dorado único
  en header, mapa oficial en Ubicación (pin y nombre de esta clínica),
  horario Lun–Vie 10:00–19:30 y Sáb/Dom cerrado, burbuja WhatsApp, 2 videos
  de arriba, videos de tratamientos, fotos de Tecnología, carrusel, sin
  errores de consola ni imágenes rotas. Nota honesta: si en la auditoría el
  mapa sale en blanco porque ese entorno bloquea google.com, es el entorno,
  no un defecto de la página.
- **WhatsApp por verificar:** Jairon debe probar en su teléfono si el
  55 3240 5253 tiene WhatsApp activo (Excel: "Por verificar").
- Confirmación visual en vivo (coordinador/padre): logo real en fotos de
  Maps (si aparece uno, sustituir el inventado por la recreación fiel).
