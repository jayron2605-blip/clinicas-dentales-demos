# Demo #13 — Consultorio dental deicio dens

Copia de la demo #9 (`~/workspace/clinicas-dentales/demos/09-clinica-dental-dents-2/`)
con solo los datos verificados de esta clínica. Página exactamente igual,
solo cambia logo e información específica. (NO se tocaron #1–#12 ni la
plantilla ni `progreso-leads.md`.)

## Datos puestos (verificados en vivo en Google Maps 2026-12-03 01:37–01:40 CST, por la tarea)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Consultorio dental deicio dens (así, en minúsculas, es el nombre de la ficha) | Ficha de Google Maps (tarea) |
| Calificación | Sin opiniones en Maps (no se inventa rating; no se muestra en la página) | Ficha de Google Maps (tarea) |
| Dirección | Av. México 171, Col. Zacatepec, Iztapalapa, CDMX 09500 | Ficha de Google Maps (tarea) |
| Teléfono | 55 5642 4262 | Ficha de Google Maps (tarea) |
| WhatsApp | 525556424262 → wa.me/525556424262 | Excel: "Por verificar" — **PENDIENTE: Jairon debe probarlo en su teléfono** |
| Coordenadas | 19.3591647, -99.0205735 | Ficha de Google Maps (tarea) |
| Mapa | iframe OFICIAL de Compartir > Insertar un mapa, place ID 0x85d1fd4e512daf6b:0x598c6de4383dbd04 | Código exacto de la tarea (src tal cual, sin recortar el pb) |
| Horario | **NO EXISTE en Maps** (solo "Añadir horario") → **QUITADO por completo** | Ficha de Google Maps (tarea) |
| Logo | **INVENTADO** (ver "Logo") | Sin logo: en Maps solo Street View, se ve un taller Castrol |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (Maps no lista servicios) |

## Horario — QUITADO (no existe en Maps)

Se eliminó en los 3 lugares donde vivía en la #9:

- Tarjeta "Horario" en Ubicación (`src/App.tsx`): objeto completo eliminado
  del array de tarjetas (quedan solo Dirección y Teléfono) y el import
  `Clock` de lucide-react, que ya no se usaba.
- Línea del pie (`src/App.tsx`): eliminado el bloque con 🕐 y el horario.
- JSON-LD `openingHoursSpecification` (`index.html`): bloque completo
  eliminado (ya no hay `openingHours` en el schema).

Verificado en `dist/index.html`: 0 "Horario", 0 "Lunes a Viernes",
0 `openingHours`. **No se inventó ningún horario.**

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: no está en Maps. 0 facebook.com en `dist/index.html`.
- **Instagram**: igual, no existe. 0 instagram.com en `dist/index.html`.
- **Email**: ningún correo en Maps. Sin tarjeta de Email ni línea en el pie.
- **Logo oficial**: NO encontrado → inventado (ver "Logo").
- **COFEPRIS**: sin aviso conocido. Línea eliminada (ya no existía en la #9).
- **Sitio web propio**: no tiene (por eso es lead). `og:url`, `canonical`,
  `og:image`, `twitter:image` y JSON-LD `url`/`image` quedan con placeholder
  `{{URL_DEMO}}` (8 apariciones en `dist/index.html`).
- **Servicios/precios/descripción/doctores**: Maps no lista servicios ni
  precios ni descripción; no hay doctores publicados. Se conservan los 7
  tratamientos genéricos y las 18 reseñas genéricas de la plantilla
  (María G., Juan P., Ana L., etc.).

## Logo — INVENTADO (no se encontró el real)

Por la regla de Jairon ("si no tiene logo inventa uno, crea una imagen con su
nombre como logo y ponlo bien"), se creó uno profesional, distinto a todos
los anteriores:

- **Forma: CÍRCULO** (no escudo, ni óvalo, ni cuadrado redondeado).
- **Paleta AZUL PETRÓLEO + LIMA**: degradado #0F4C5C → #0A3642, diente
  blanco y sonrisa lima #A3E635. Distinta a #1 azul, #2 óvalo azul/rojo,
  #3 morado, #4 diente azul/verde, #5 diente con brackets naranja coral,
  #6 turquesa, #7 rosa/azul marino, #8 azul marino/dorado, #9 escudo
  verde esmeralda.
- **Texto:** "deicio" en azul petróleo #0D3C4A + " dens" en lima oscuro
  #65A30D + "CONSULTORIO DENTAL" debajo en gris oscuro #374151, con
  tracking.
- **Archivos:** `src/logo.png` 1516×420 fondo transparente, `src/logo.svg`
  (mismo lockup en vector), `public/favicon.png` 512×512 (solo el círculo
  con diente), `public/og-image.jpg` 1200×630. Script generador:
  `make_logo.py` (PIL, supersampleado 3× + LANCZOS, misma técnica que
  #4/#9).
- **Una sola vez por página:** solo en el header, `h-9` (36 px) móvil /
  `h-12` (48 px) escritorio, a la izquierda, sin duplicar ni encimar.
  `src={logo}` aparece 2 veces en `src/App.tsx` (header + menú móvil, es el
  mismo header). Hero SIN logo: empieza directo con "Comprometidos con tu
  salud y la de tu familia." Pie solo con nombre en texto ("deicio dens" /
  "CONSULTORIO DENTAL"), sin imagen de logo.
- Verificado visualmente el PNG y el OG (lectura de imagen): círculo
  petróleo con diente blanco y sonrisa lima visible, texto "deicio dens"
  con los 2 colores, nítido, sin recortes ni solapamientos.

## Mapa REAL (oficial, código exacto de la tarea)

- El src anterior de la #9 se sustituyó por el código EXACTO de Compartir >
  Insertar un mapa, sin recortar el `pb`:
  `https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d1882.1153067166886!2d-99.0205735!3d19.3591647!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd4e512daf6b%3A0x598c6de4383dbd04!2sConsultorio%20dental%20deicio%20dens!5e0!3m2!1ses!2smx!4v1796283572187!5m2!1ses!2smx`
- Place ID exacto: `0x85d1fd4e512daf6b:0x598c6de4383dbd04` (1× en
  `dist/index.html`, codificado `%3A`). 0 `maps?q=` en todo `dist/`.
- Solo cambió el `src` del iframe (`src/App.tsx`); las clases de tamaño
  (`w-full h-full min-h-[400px] lg:min-h-[500px]`) se mantienen.
  `referrerPolicy="strict-origin-when-cross-origin"`.

## WhatsApp — POR VERIFICAR

- El Excel decía "WhatsApp en Maps: Por verificar" para esta clínica.
- El botón se PONE tal cual (no se quita): `wa.me/525556424262` con texto
  "Hola. Me gustaría agendar una cita." — 2× en `dist/index.html` (burbuja
  flotante + botón flotante; el número 525556424262 aparece 6× en total:
  JSON-LD `telephone` + `sameAs` + 2 enlaces wa.me + tarjeta Teléfono +
  línea del pie).
- Burbuja flotante: "¡Hola! 👋 Desde aquí puedes agendar tu cita."
- **Pendiente:** que Jairon pruebe en su teléfono si el número tiene
  WhatsApp activo; si no existe, quitar el botón (dejar solo Llamar), como
  quedó anotado para #2–#4.

## Vista previa al compartir por WhatsApp — Open Graph

- **Título** (`<title>`, `og:title`, `twitter:title`): "Consultorio dental
  deicio dens".
- **Descripción** (`meta description`, `og:description`,
  `twitter:description`): "Consultorio dental en Zacatepec, Iztapalapa,
  CDMX: odontología general, limpieza, diagnóstico digital, estética y
  rehabilitación. Atención personalizada en Av. México 171." — servicios
  genéricos de la plantilla + ubicación verificada; sin datos inventados.
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px
  — logo nuevo grande y centrado sobre fondo claro + "Av. México 171, Col.
  Zacatepec, Iztapalapa, CDMX 09500" / "55 5642 4262" (datos verificados)
  en 2 líneas. Verificado visualmente.
- **`og:type`**: website. **`og:locale`**: es_MX. **`twitter:card`**:
  summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL;
  teléfono +525556424262, dirección, CP 09500, geo 19.3591647 /
  -99.0205735, **sin** `openingHoursSpecification` (horario quitado).
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`,
  `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder
  **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`). NO se inventó
  dominio ni se usó la URL del Space como definitiva. Se sustituye cuando se
  suba al hosting.

## Sin "Desarrollado por"

Pie solo "© Consultorio dental deicio dens. Todos los derechos reservados."
0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org" en `dist/index.html`.

## Verificación del build (2026-12-03 ~01:50 CST)

- `npm install` + `npm run build` OK (vite 7.2.4, 13.62 s). `dist/` = 15 MB
  (`index.html` 572,830 bytes, 7 páginas de tratamientos, hero, imagen,
  video).
- En `dist/index.html`: place ID exacto
  `0x85d1fd4e512daf6b%3A0x598c6de4383dbd04` 1× (src oficial,
  `4v1796283572187`, `1ses!2smx`); 0 `maps?q=`; 0 `../img/` en fuente y
  dist (las 7 páginas de tratamientos apuntan a `../imagen/`, regeneradas
  con `node scripts/generate_pages.js`); 0 placeholders `{{...}}` salvo los
  8 `{{URL_DEMO}}` del OG.
- 0 "Dent's 2" / 0 "Viveros" / 0 "7041 5360" / 0 "525570415360" / 0 "Plan de
  Ayala" / 0 "Aztahuacan" / 0 "09570" / 0 "1546 8480" en todo `dist/` (nada
  de la #9 ni de la #2); 0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org"
  en todo `dist/`; 0 facebook.com / 0 instagram.com en `dist/index.html`.
- El único "Gama" en todo `dist/` es "Materiales de Alta Gama" en
  `dist/tratamientos/caries.html`, frase genérica de la plantilla (igual que
  en la #9), no el nombre de la clínica original.
- "deicio dens" 11× en `dist/index.html`, "525556424262" 6×, "Av. México 171" 5×, "Zacatepec" 5×,
  CP 09500 3×, "55 5642 4262" presente en tarjeta Teléfono, FAQ y pie
  (el bundle JS minificado va en una sola línea, por eso los conteos por
  línea no reflejan ocurrencias), burbuja WhatsApp presente, nombres
  genéricos de reseñas presentes (María G., Juan P., Ana L., etc.).
- Los 2 videos de arriba (`./video/1.mp4`, `2.mp4`), los videos de
  tratamientos y las 4 fotos de Tecnología (radiografía, cámara intraoral,
  láser, escáner) se conservan y están en `dist/`.
- El único `{{NOMBRE_CLINICA}}` restante en el código fuente está en el
  ejemplo COMENTADO de doctores en `src/App.tsx` (igual que en la plantilla
  y en la #9) — no aparece en `dist`.

## Pendiente

- **Space: PUBLICAR con el build de `dist/` (15 MB). NO se pudo hacer desde
  este subagente**: soy subagente genérico sin navegador en vivo y el
  namespace `artifact` aquí solo expone `restore`/`share`/`unshare`, sin
  función de creación (igual que en la #9). Lo publica el coordinador/padre
  con slug `consultorio-dental-deicio-dens`, nombre "Consultorio dental
  deicio dens". Tras publicarlo, verificar en vivo móvil y escritorio: logo
  petróleo único en header, mapa oficial en Ubicación (pin y nombre de esta
  clínica), SIN tarjeta de horario, burbuja WhatsApp, 2 videos de arriba,
  videos de tratamientos, fotos de Tecnología, carrusel, sin errores de
  consola ni imágenes rotas. Nota honesta: si en la auditoría el mapa sale
  en blanco porque ese entorno bloquea google.com, es el entorno, no un
  defecto de la página.
- Confirmación visual en vivo (coordinador/padre): pin/nombre en el mapa y
  prueba de WhatsApp en el teléfono de Jairon (55 5642 4262).
- Nada subido a GitHub. `progreso-leads.md` NO editado (lo actualiza el
  coordinador).
