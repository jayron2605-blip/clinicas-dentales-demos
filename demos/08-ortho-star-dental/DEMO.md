# Demo #8 — ORTHO STAR DENTAL

Copia de la plantilla genérica (`~/workspace/clinicas-dentales/plantilla-generica/`)
con solo los datos verificados de esta clínica. Página exactamente igual,
solo cambia logo e información específica. (NO se tocaron #1-#7 ni la plantilla.
NO se editó `progreso-leads.md`.)

## Datos puestos (verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | ORTHO STAR DENTAL | Excel Leads #8 + ficha Google Maps (tarea) + exa.ai + clinicascerca.com |
| Categoría | Dentista | Excel Leads #8 + exa.ai |
| Dirección (web) | Av. de las Torres 3-60 lote, Col. San Miguel Teotongo, Iztapalapa, CDMX 09630 | Revisión visual en vivo de Google Maps 2026-12-02 ~23:53 CST (ver "Mapa REAL" abajo) |
| Teléfono | 55 3398 4874 | Tarea + exa.ai (+525533984874) + clinicascerca.com |
| WhatsApp | 525533984874 → wa.me/525533984874 | Tarea (dígitos dados). Excel dice "Por verificar": el botón se PONE tal cual (ver abajo) |
| Coordenadas | 19.3561659, -99.0225302 | Ficha de Google Maps (tarea) + exa.ai |
| Mapa | iframe con el src OFICIAL EXACTO copiado de Compartir > Insertar un mapa (sin recortar el pb): `https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3764.3543609991173!2d-99.0224807!3d19.3562489!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85ce1d53c1090321%3A0xa2baeed972e33244!2sORTHO%20STAR%20DENTAL!5e0!3m2!1sen!2smx!4v1796277151385!5m2!1sen!2smx` | Código oficial copiado por el coordinador de Google Maps (tarea 2026-12-02 ~23:53 CST); aplicado en `src/App.tsx` línea 1278, verificado en `dist/index.html` (src exacto, 0 `maps?q=`) |
| Horario | Lunes, Miércoles a Sábado de 16:00 a 20:00, Martes de 9:00 a 16:00, Domingo cerrado | **CONFIRMADO exacto en Google Maps** (revisión visual en vivo 2026-12-02 ~23:53 CST) |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (los directorios no listan servicios de esta clínica) |
| Calificación | SIN calificación ni opiniones (Excel) | No se inventó rating; no se muestra en la página |
| Logo | **INVENTADO** (no se encontró logo real) — ver "Logo" abajo. `src/logo.png` 1516×420 px, `src/logo.svg`. Favicon nuevo: solo estrella dorada + diente azul marino (`public/favicon.png`) | Búsquedas web 2026-12-02/03, sin logo real en ninguna fuente |

## Investigación (búsqueda web + apertura de texto, 2026-12-02 ~23:35 CST)

- **browser.search** "ORTHO STAR DENTAL Av. de las Torres Iztapalapa horario" →
  clinicascerca.com (ficha completa: dirección, CP 09630, teléfono, horarios) +
  mexicoo.mx "Dental Star" (OTRA clínica distinta: Av. de las Torres No. 1,
  San Miguel Teotongo — NO es esta; no se usó nada de ahí) + otros homónimos
  ("Star Dental" Ixtapaluca, "Denti Star" Agrícola Oriental, etc. — ninguno es esta).
- **browser.search** `"ORTHO STAR DENTAL" Iztapalapa Facebook Instagram` →
  exa.ai (ficha completa: dirección, coords, horario, teléfono; sin enlaces
  sociales) + clinicascerca.com (misma ficha) + dentistamexico.com (la lista
  como "ORTHO STAR DENTAL, calle noche buena mazana, Av. de las Torres 3-60
  lote, C.P. 09630").
- **browser.open** de clinicascerca.com (ficha completa, leída entera):
  "calle noche buena mazana, Av. de las Torres 3-60 lote, San Miguel Teotongo,
  alcadia IZTAPALAPA, 09630 CDMX", teléfono +525533984874, horarios
  Lun 04:00-20:00, Mar 09:00-16:00, Mié-Sáb 04:00-20:00, Dom cerrado.
  "Datos comprobados el 30 de septiembre de 2026. Las fichas se elaboran a
  partir de OpenStreetMap y fuentes públicas."
- **browser.open de la ficha de Google Maps (URL de la tarea) → NO se intentó
  extraer texto** (como subagente genérico no puedo abrir el navegador en vivo;
  la ficha se usó solo por los datos de la tarea: nombre, coords, place ID).
- **NO se contactó a la clínica. NO se inició sesión en Google.** No hay fotos
  de la clínica descargables desde las fuentes consultadas; las fotos de la
  página son las genéricas de la plantilla (stock dental / tratamientos /
  Tecnología), igual que #1-#4.

## Horario — por qué 16:00–20:00 y no 04:00

Las dos fuentes concuerdan en el PATRÓN (Lun/Mié–Sáb igual, Mar 09:00–16:00,
Dom cerrado), pero clinicascerca.com lo escribe "04:00-20:00" y exa.ai lo
escribe **"4–8 PM"**. 4 PM = 16:00: lo de clinicascerca es el mismo dato
mal convertido a 24 h (perdió el PM). Una clínica dental abriendo a las
4:00 AM es inverosímil; 16:00–20:00 (tardes) es plausible y es lo que dice
exa.ai explícitamente. Se puso **Lun, Mié–Sáb 16:00–20:00, Mar 09:00–16:00,
Dom cerrado** en la tarjeta de Horario, en el pie y en el JSON-LD (dos
`OpeningHoursSpecification`: Lun/Mié–Sáb 16:00-20:00 y Mar 09:00-16:00).
**PENDIENTE: confirmar visualmente en la ficha de Google Maps** — el horario
de Maps manda sobre estas fuentes; si Maps dice otra cosa, se corrige.

## Mapa REAL + dirección completada (2026-12-02 ~23:53 CST)

Fuente: revisión visual en vivo de Google Maps (coordinador/padre) + código
oficial copiado de Compartir > Insertar un mapa.

- **Mapa REAL aplicado**: en `src/App.tsx` (~línea 1278) se sustituyó SOLO el
  `src` del iframe por el oficial EXACTO copiado (sin recortar el `pb`,
  clases de tamaño intactas). Place ID
  `0x85ce1d53c1090321:0xa2baeed972e33244` (codificado `%3A` en dist).
  El centro oficial (19.3562489, -99.0224807) difiere levemente de las coords
  del Excel (19.3561659, -99.0225302, ~10 m); se usa el src oficial tal cual
  y el JSON-LD `geo` se deja con las coords del Excel (no se tocó).
- **Dirección completa en Maps**: "calle noche buena mazana, Av. de las
  Torres 3-60 lote, Col. San Miguel Teotongo, Iztapalapa, CDMX 09630".
  La web muestra la versión corta con colonia y CP:
  **"Av. de las Torres 3-60 lote, Col. San Miguel Teotongo, Iztapalapa,
  CDMX 09630"** — aplicada en TODOS los lugares donde aparece: `src/App.tsx`
  (chip sobre videos, tarjeta de Ubicación, pie), `index.html` (meta
  description, og:description, twitter:description, JSON-LD `streetAddress` +
  nuevo `"postalCode": "09630"`) y `public/og-image.jpg` regenerada
  (dirección en 2 líneas + teléfono).
- **Sin enlaces en Maps** (no web, no redes, no email): nada que añadir ni
  quitar. Horario CONFIRMADO exacto (no se tocó), logo inventado, teléfono y
  WhatsApp sin cambios.
- **Rebuild 2026-12-02 ~23:55 CST**: `npm run build` OK (`dist/index.html`
  558.82 kB, gzip 200.58 kB). Verificado en `dist/`: place ID exacto presente
  (codificado `%3A`), src oficial completo 1×, 0 `maps?q=`, "San Miguel
  Teotongo" 7×, "09630" 8×, 0 "Desarrollado por", 0 "Jairon",
  0 "mioptica.org", 0 dirección vieja ("Av. de las Torres 3-60, Iztapalapa").

## Dirección exacta — RESUELTO (era "por confirmar")

En la web se puso SOLO lo indicado en la tarea: **"Av. de las Torres 3-60,
Iztapalapa, CDMX"**. Las dos fuentes de directorios (exa.ai y
clinicascerca.com, ambas derivadas de OpenStreetMap) dan la dirección completa
**"calle noche buena mazana, Av. de las Torres 3-60 lote, San Miguel
Teotongo, Iztapalapa, 09630 CDMX"** — colonia San Miguel Teotongo y CP 09630.
**CONFIRMADO 2026-12-02 ~23:53 CST por revisión visual en vivo de Google
Maps**: la dirección completa de Maps es "calle noche buena mazana, Av. de
las Torres 3-60 lote, Col. San Miguel Teotongo, Iztapalapa, CDMX 09630" y la
web ya muestra la versión corta con colonia y CP (ver "Mapa REAL" arriba).

## Qué NO se pudo verificar en vivo (lo hace el coordinador/padre si hace falta)

Soy subagente genérico: **NO puedo abrir un navegador en vivo**. Todo lo
anterior se verificó por búsqueda web y apertura de texto de página
(browser.search / browser.open), NO por visita visual en vivo a Google Maps.
**Revisión visual en vivo HECHA por el coordinador/padre 2026-12-02
~23:53 CST**: horario exacto CONFIRMADO, dirección exacta CONFIRMADA
(manzana/lote/calle Noche Buena, colonia, CP), sin enlaces en Maps
(no web, no redes, no email), y código oficial del mapa copiado de
Compartir > Insertar un mapa — todo aplicado en esta copia (ver "Mapa REAL"
arriba). Queda pendiente: logo real (¿hay fotos de la fachada con logo en
Maps?).

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: no se encontró en ninguna fuente. Botones del pie eliminados. 0 facebook.com en `dist/index.html`.
- **Instagram**: igual, no existe. 0 instagram.com en `dist/index.html`.
- **Email**: ningún correo encontrado. Sin tarjeta de Email ni línea en el pie.
- **Logo oficial**: NO existe en fuentes públicas (ver "Logo").
- **COFEPRIS**: sin aviso conocido. Línea eliminada (también de las 7 subpáginas).
- **Sitio web propio**: no tiene (por eso es lead). `og:url`, `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image` quedan con placeholder `{{URL_DEMO}}` (ver OG).
- **Servicios/precios/descripción/doctores**: los directorios no listan servicios ni precios ni descripción; no hay doctores publicados. Se conservan los 7 tratamientos genéricos y las 18 reseñas genéricas de la plantilla.

## Logo — INVENTADO (no se encontró el real)

No hay logo real de ORTHO STAR DENTAL en ninguna fuente pública consultada
(exa.ai y clinicascerca.com no muestran fotos ni logo; sin web ni redes).
Por la regla de Jairon ("si no tiene logo inventa uno") se creó uno
profesional con su nombre (script `make_logo.py` en esta carpeta, PIL,
supersampleado 3× + LANCZOS, misma técnica que #4):

- **Icono: estrella dorada #F59E0B de 5 puntas con un diente azul marino
  #1E3A8A centrado dentro** ("Ortho Star" = ortodoncia + estrella).
- **Texto:** "ORTHO STAR" grande en azul marino #1E3A8A (Noto Sans Bold) +
  "DENTAL" debajo en dorado #F59E0B con tracking ancho.
- **Paleta AZUL MARINO + DORADO, distinta a las demás demos**: #1 azul claro,
  #2 óvalo azul/rojo, #3 morado, #4 diente azul/verde, #5 rosa/magenta,
  #6 turquesa, #7 rojo. Verificado en `src/logo.png`: solo píxeles azul
  marino/dorado (top: #1E3A8A 51,472 px, #F59E0B 21,956 px).
- **Archivos:** `src/logo.png` 1516×420 fondo transparente, `src/logo.svg`
  (mismo lockup en vector), `public/favicon.png` 512×512 (solo estrella +
  diente, fondo transparente).
- **Una sola vez por página:** solo en el header, `h-9` (36 px) móvil / `h-12`
  (48 px) escritorio, a la izquierda, sin duplicar ni encimar. `src={logo}`
  aparece 2 veces en `src/App.tsx` (header + menú móvil, es el mismo header).
  Hero SIN logo: empieza directo con el titular. Pie solo con nombre en texto
  ("ORTHO STAR DENTAL" / "CLÍNICA DENTAL"), sin imagen de logo.
- Verificado visualmente el PNG y el OG (lectura de imagen): estrella dorada
  con diente azul visible, "ORTHO STAR" azul marino, "DENTAL" dorado con
  tracking, nítido, sin recortes ni solapamientos.

## WhatsApp — POR VERIFICAR

- El Excel dice "WhatsApp en Maps: Por verificar" para este número. Por la
  tarea, el botón wa.me se PONE tal cual (no se quita): burbuja flotante
  "¡Hola! 👋 Desde aquí puedes agendar tu cita." + botón flotante + tarjeta
  de Teléfono/WhatsApp en Ubicación, todos a
  `https://wa.me/525533984874?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
  (3× en `dist/index.html`; el número 525533984874 aparece 6× en total).
- **PENDIENTE: que Jairon pruebe en su teléfono si el número 55 3398 4874
  tiene WhatsApp activo** (la página "Chat on WhatsApp" del navegador no lo
  confirma; solo la app lo comprueba). Si no existe, quitar el botón de
  WhatsApp y dejar solo Llamar — igual que quedó pendiente para #2-#4.

## Vista previa al compartir por WhatsApp — Open Graph

- **Título** (`<title>`, `og:title`, `twitter:title`): "ORTHO STAR DENTAL".
- **Descripción** (`meta description`, `og:description`, `twitter:description`):
  "Clínica dental en Iztapalapa, CDMX: odontología general, limpieza,
  diagnóstico digital, estética y rehabilitación. Atención personalizada en
  Av. de las Torres 3-60 lote, Col. San Miguel Teotongo, Iztapalapa,
  CDMX 09630." — servicios genéricos de la plantilla + ubicación
  verificable; sin datos inventados.
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px —
  logo nuevo grande y centrado sobre fondo blanco con franjas doradas +
  "Av. de las Torres 3-60 lote, Col. San Miguel Teotongo" /
  "Iztapalapa, CDMX 09630" / "55 3398 4874" (datos verificados).
  Regenerada 2026-12-02 ~23:55 CST con la dirección completa.
- **`og:type`**: website. **`og:locale`**: es_MX. **`twitter:card`**:
  summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL;
  teléfono +525533984874, dirección "Av. de las Torres 3-60 lote, Col.
  San Miguel Teotongo, Iztapalapa, CDMX 09630" + postalCode "09630",
  geo 19.3561659 / -99.0225302, horario
  Lun/Mié–Sáb 16:00–20:00 y Mar 09:00–16:00.
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`, `og:image`,
  `twitter:image` y JSON-LD `url`/`image` usan el placeholder **`{{URL_DEMO}}`**
  (8 apariciones en `dist/index.html`). NO se inventó dominio ni se usó la URL
  del Space como definitiva. Se sustituye cuando se suba al hosting.

## Sin "Desarrollado por"

Pie solo: "© {año} ORTHO STAR DENTAL. Todos los derechos reservados."
centrado. Verificado en `dist/index.html`: 0 "Desarrollado por", 0 "Jairon",
0 "mioptica.org".

## Corrección aplicada a la copia (subpáginas de tratamientos)

Las 7 subpáginas `public/tratamientos/*.html` venían copiadas de la plantilla
con el nombre y el WhatsApp de la #4 (35× "G dental Clinica Odontologica" +
7× wa.me/525522371567). Se corrigieron en esta copia editando
`scripts/generate_pages.js` (nombre → "ORTHO STAR DENTAL", 5× por página;
wa.me → 525533984874) y regenerando con `node scripts/generate_pages.js`
(igual que hizo #4: además se quitaron la línea `og:image` con
`{{SITIO_WEB}}` y la línea COFEPRIS del generador). **Nota para el
coordinador: la plantilla genérica sigue arrastrando datos de la #4 en sus
subpáginas** (aquí NO se editó la plantilla).

## Verificación del build (local, 2026-12-02 ~23:40 CST)

- `npm install` + `npm run build` OK; `dist/index.html` 560.95 kB (gzip 200.71 kB).
  Plugin `moveScriptsToBody` movió 1 script al final del `<body>`.
- `dist/index.html`: 0 "Gama", 0 teléfonos de Gama (5557440064 / 5581270542 /
  581270542), 0 facebook.com, 0 instagram.com, 0 COFEPRIS, 0 "Desarrollado por",
  0 "Jairon", 0 "mioptica.org", 0 "Insurgentes", 0 "55 6747 8316", 0 "G dental",
  0 "55 2237 1567", 0 "525522371567", 0 "Emilio Elizondo", 0 "dentalgama891",
  0 `maps?q=`, 0 `../img/` (fuente + dist). Los 8 `{{` que hay son solo
  `{{URL_DEMO}}` (placeholder previsto).
- Presentes (ocurrencias con `grep -o`): "ORTHO STAR DENTAL" 11×, "55 3398 4874"
  4×, 525533984874 6×, wa.me/525533984874 3×, "Av. de las Torres 3-60" 7×,
  "Iztapalapa" 10×, 19.3561659 2×, -99.0225302 2×, place ID
  `0x85ce1d53c1090321:0xa2baeed972e33244` exacto 1× (en el src del mapa),
  "Lunes, Miércoles a Sábado de 16:00 a 20:00" 2×, "Martes de 9:00 a 16:00" 2×,
  "Domingo cerrado" 2×, "María G." 1× (reseñas genéricas), logo como data URI 1×,
  9 referencias `video/*.mp4` (1.mp4, 2.mp4 + 7 de tratamientos) con sus archivos
  en `dist/video/`, 12 imágenes en `dist/imagen/` (7 tratamientos + 4 Tecnología
  + thumbnails; "camara intraoral.jpg" referenciada como `camara%20intraoral.jpg`).
- `src/App.tsx`: `src={logo}` 2× (header + menú móvil); bloque del logo del hero
  eliminado (heredado de la plantilla); pie con texto, sin `<img>` de logo. Logo
  solo en header `h-9` móvil / `h-12` escritorio.
- `dist/tratamientos/`: 7 archivos, 0 "G dental", 0 wa.me de la #4, 0 `{{`;
  35× "ORTHO STAR DENTAL", 7× 525533984874.
- Logo INVENTADO verificado visualmente (lectura de imagen): `src/logo.png`
  estrella dorada grande con diente azul marino dentro, "ORTHO STAR" azul
  marino, "DENTAL" dorado con tracking, sin recortes; `public/favicon.png`
  solo estrella + diente; `public/og-image.jpg` fondo blanco con logo +
  dirección + teléfono. Solo píxeles azul marino/dorado en `logo.png`.
- `dist/` total 15 MB (assets genéricos copiados de la #4).

## Space — PUBLICADO POR EL COORDINADOR; RE-PUBLICACIÓN PENDIENTE (nuevo build)

- El Space existe (nombre "ORTHO STAR DENTAL", slug `ortho-star-dental`),
  creado y verificado en vivo por el coordinador/padre.
- **PENDIENTE DE RE-PUBLICAR POR EL COORDINADOR/PADRE**: este subagente NO
  puede re-publicar el Space — mis herramientas de artifact solo exponen
  `restore` / `share` / `unshare`, sin create ni edit. El coordinador debe
  re-publicar el MISMO slug (`ortho-star-dental`) con el build REAL nuevo de
  `dist/` (rebuild 2026-12-02 ~23:55 CST: mapa oficial exacto + dirección con
  colonia y CP), no una recreación.
- **Verificación visual del Space re-publicado pendiente** (móvil y
  escritorio, en vivo, por el coordinador): logo una sola vez y legible, sin
  duplicar, sin tapar el titular, mapa oficial en Ubicación, dirección con
  colonia y CP, horario confirmado, burbuja de WhatsApp, 2 videos de arriba
  reproduciéndose, videos de tratamientos, fotos de Tecnología, carrusel de
  reseñas, sin errores de consola, sin imágenes rotas, sin desborde
  horizontal. Nota: si en la auditoría el mapa sale en blanco porque ese
  entorno bloquea google.com, no es defecto de la demo. Tampoco hay
  verificación de render local (la descarga de Chromium headless pedía
  aprobación del usuario en #4 y no se reintentó).
- Carpeta de la copia: `~/workspace/clinicas-dentales/demos/08-ortho-star-dental/`
  (con `dist/` ya compilado y verificado).

## Faltante (para Jairon / la clínica)

- Confirmación visual en Google Maps: horario real ✅ (confirmado exacto
  2026-12-02 ~23:53 CST), dirección exacta ✅ (confirmada, ver "Mapa REAL"),
  logo real en fotos de la fachada (pendiente), y si hay Facebook/Instagram/
  email enlazados (Maps no enlaza ninguno — confirmado 2026-12-02 ~23:53 CST).
- WhatsApp: probar en el teléfono si 55 3398 4874 tiene WhatsApp activo.
- Email, Facebook e Instagram: no se encontraron en ninguna fuente pública;
  solo confirmar con la clínica si los tuviera.
- Servicios/precios/descripción reales y reseñas reales (el Excel dice que no
  tiene opiniones).
- Fotos reales de la clínica (las actuales son genéricas de la plantilla).
- ~~Código oficial del mapa copiado de Compartir > Insertar un mapa~~ ✅
  APLICADO 2026-12-02 ~23:55 CST (src oficial exacto en `src/App.tsx` y
  verificado en `dist/index.html`).
