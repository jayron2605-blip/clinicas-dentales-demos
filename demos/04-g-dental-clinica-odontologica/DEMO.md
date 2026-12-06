# Demo #4 — G dental Clinica Odontologica

Copia de la plantilla genérica (`~/workspace/clinicas-dentales/plantilla-generica/`)
con solo los datos verificados de esta clínica. Página exactamente igual,
solo cambia logo e información específica. (NO se tocaron #2 ni #3.)

## Datos puestos (verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | G dental Clinica Odontologica (también aparece como "G- Dental") | Ficha de Google Maps (tarea) / exa.ai / eldoctor.com.mx |
| Categoría | Dentista | Ficha de Google Maps (tarea) |
| Dirección | Jesús Morales 14, Col. San Sebastián Tecoloxtitla, Iztapalapa, CDMX 09520 | exa.ai (dirección completa + CP 09520); eldoctor.com.mx confirma "Calle Jesus Morales, Iztapalapa", entre Calle Chihuahua y Av. Yucatán, calle posterior Rafael Merino |
| Teléfono | 55 2237 1567 | Tarea + exa.ai (+525522371567) |
| WhatsApp | 525522371567 → wa.me/525522371567 | Tarea (dígitos dados) + teléfono verificado en exa.ai |
| Coordenadas | 19.360667, -99.0193814 | Ficha de Google Maps (tarea) + exa.ai |
| Mapa | iframe OFICIAL de Compartir > Insertar un mapa (place ID 0x85ce027c176827cd:0xfc4a0a9f17822355): `https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d3764.19593398165!2d-99.0193814!3d19.360667!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85ce027c176827cd%3A0xfc4a0a9f17822355!2sG%20dental%20Clinica%20Odontologica!5e0!3m2!1sen!2smx!4v1796274480125!5m2!1sen!2smx` | Copiado de su ficha de Google Maps 2026-12-02 23:06-23:08 CST; verificado en dist/index.html (src exacto, 0 `maps?q=`) |
| Horario | Lun–Vie 10:00–20:00, Sáb 10:00–18:00, Dom cerrado | exa.ai + **CONFIRMADO en vivo en la ficha de Google Maps por el coordinador 2026-12-02 22:10 CST** |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (Maps/directorios no listan servicios de esta clínica) |
| Calificación | 5 (1 opinión) | Ficha de Google Maps (tarea) + exa.ai (5.0, 1 review). No se muestra en la página (igual que la #1) |
| Logo | **REAL, recreado** de la Foto 3 de su ficha de Google Maps (mayo 2018) — ver "Logo" abajo. `src/logo.png` 1516×420 px, `src/logo.svg`. Favicon nuevo: solo el diente gris con alambre y bracket (`public/favicon.png`) | Revisión visual EN VIVO de Maps por el coordinador, 2026-12-02 22:10 CST |

## Investigación (búsqueda web + apertura de texto, 2026-12-02 ~21:43 CST)

- **browser.search** "G dental Clinica Odontologica Jesús Morales 14 CDMX" → exa.ai (ficha completa: dirección, CP, coords, horario, teléfono, 5.0/1) + eldoctor.com.mx ("G- Dental", Calle Jesus Morales, Iztapalapa; referencias de ubicación; 0 opiniones ahí) + gdental.com.mx (ver abajo: OTRA clínica, no usar).
- **browser.search** `"G dental" "Clínica Odontológica" 55 2237 1567` → solo homónimos de otros países (Bolivia, Ecuador, Guatemala, Rep. Dominicana, Argentina); ninguno es esta clínica.
- **browser.search** `"G dental" Iztapalapa Facebook Instagram dentista "Jesús Morales"` → solo la ficha de exa.ai. Sin Facebook, sin Instagram, sin email, sin web propia.
- **browser.open de la ficha de Google Maps (URL de la tarea) → FALLÓ** (sin contenido extraíble). **browser.open de exa.ai → FALLÓ** (error de red/DNS). Los datos de exa.ai se tomaron del snippet del buscador, que sí mostró la ficha completa.
- **gdental.com.mx NO es esta clínica**: es otra "G Dental" con teléfonos (55) 5545.7639 / (55) 4619.3340 y horario Lun–Vie 10:00–19:00, Sáb 9:00–14:00. NO se usó nada de ahí: ni teléfonos, ni horario, ni web, ni email (info@example.com es placeholder de esa página).
- **NO se contactó a la clínica. NO se inició sesión en Google.** No hay fotos de la clínica descargables desde las fuentes consultadas; las fotos de la página son las genéricas de la plantilla (stock dental / tratamientos / Tecnología), igual que la #1.

## Verificación del código postal 09520 (NO 09300) — coordinador, 2026-12-02

La ficha de Google Maps muestra CP 09300, pero la demo se queda en **09520**.
Verificado con varias fuentes públicas: el **Pueblo San Sebastián
Tecoloxtitla tiene CP 09520** (codigo-postal.co, tucodigo.mx, Catálogo de
Códigos Postales CDMX) y un contrato CONALEP de Av. Yucatán 25 en ese mismo
pueblo usa CP 09520. El 09300 que muestra Maps corresponde a la **Colonia
Guadalupe del Moral, OTRA colonia distinta** — Maps asigna el CP por el punto
del pin, no por la colonia nombrada. Dirección correcta en la demo: "Jesús
Morales 14, Col. San Sebastián Tecoloxtitla, Iztapalapa, CDMX 09520".
Verificado en `dist/`: 09300 NO aparece; 09520 sí.

## Qué NO se pudo verificar en vivo (lo hace el coordinador/padre si hace falta)

Soy subagente genérico: **NO puedo abrir un navegador en vivo**. Todo lo anterior
se verificó por búsqueda web y apertura de texto de página (browser.search /
browser.open), NO por visita visual en vivo a Google Maps. **El coordinador YA
hizo la revisión visual en vivo 2026-12-02 22:10 CST: horario CONFIRMADO exacto
(Lun–Vie 10:00–20:00, Sáb 10:00–18:00, Dom cerrado) y logo REAL encontrado en
la Foto 3 de Maps (mayo 2018)** — ambos ya aplicados en esta demo. Pendiente
de revisión visual en vivo por el coordinador/padre: reseñas (¿qué dice la
única opinión de 5 estrellas?), accesibilidad, y confirmación de que no haya
Facebook/Instagram/email enlazados en la ficha. Además: **la descarga de
Chromium headless para verificar el render local pidió aprobación del usuario y
no se respondió a tiempo — NO reintentarlo sin que el usuario lo pida**; por eso
tampoco hay captura local del render. El Space NO se pudo crear desde este
subagente (las herramientas de artifact aquí solo exponen restore/share/unshare,
sin create): lo crea el coordinador/padre con el build real de esta carpeta.

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: no se encontró en ninguna fuente (búsquedas + exa.ai sin enlaces). Botones del pie eliminados (ya venían eliminados de la #1). 0 facebook.com en `dist/index.html`.
- **Instagram**: igual, no existe. 0 instagram.com en `dist/index.html`.
- **Email**: ningún correo encontrado. Sin tarjeta de Email ni línea en el pie.
- **Logo oficial**: SÍ existe — estaba en la Foto 3 de la ficha de Google Maps (mayo 2018). Recreado (ver "Logo").
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Sitio web propio**: no tiene (por eso es lead). `og:url`, `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image` quedan con placeholder `{{URL_DEMO}}` (ver OG).
- **Servicios/precios/descripción/doctores**: Maps no lista servicios ni precios ni descripción; no hay doctores publicados. Se conservan los 7 tratamientos genéricos y las 18 reseñas genéricas de la plantilla.

## Logo — EL REAL, recreado de la Foto 3 de Google Maps

La Foto 3 de la ficha de Google Maps (mayo 2018), vista EN VIVO por el
coordinador 2026-12-02 22:10 CST, SÍ muestra el logo real de la clínica. Por
la regla de Jairon ("busca su logo y ponlo") se sustituyó el logo naranja
inventado por esta recreación fiel:

- **Icono: diente gris estilizado** (relleno gris claro #d1d5db) con **contorno
  dividido: mitad izquierda azul #2563eb, mitad derecha verde #16a34a**,
  cruzado en diagonal por un **alambre fino azul con un bracket pequeño
  cuadrado blanco en el centro**.
- **Texto:** "G. Dental" grande en Noto Sans Bold con los colores exactos del
  original: **"G." azul #2563eb, "D" verde #16a34a, "ental" azul #2563eb** +
  "CLÍNICA ODONTOLÓGICA" debajo en gris oscuro #374151, con tracking.
- **NADA naranja**: 0 píxeles naranjas en `src/logo.png`; sin `#ff6b4a`,
  `#f97316` ni `#ea580c` en `src/logo.svg`, `src/logo.png`, `public/favicon.png`
  ni `public/og-image.jpg`.
- **Archivos:** `src/logo.png` 1516×420 fondo transparente (generado con PIL,
  supersampleado 3× + LANCZOS, script `make_logo.py` reescrito en esta
  carpeta), `src/logo.svg` (mismo lockup en vector: diente, alambre+bracket y
  textos con los mismos colores), `public/favicon.png` 512×512 (solo el diente
  con alambre y bracket, fondo transparente).
- **Una sola vez por página:** solo en el header, `h-9` (36 px) móvil / `h-12`
  (48 px) escritorio, a la izquierda, sin duplicar ni encimar. `src={logo}`
  aparece 2 veces en `src/App.tsx` (header + menú móvil, es el mismo header).
  Hero SIN logo: empieza directo con "Comprometidos con tu salud y la de tu
  familia." Pie solo con nombre en texto ("G dental" / "CLÍNICA
  ODONTOLÓGICA"), sin imagen de logo.
- **Nota:** el lockup horizontal del header (diente a la izquierda, texto a la
  derecha) adapta el original de la foto; los colores, el diente, el alambre
  con bracket y el texto "G. Dental" son los del logo real.
- Verificado visualmente el PNG y el OG (lectura de imagen): diente gris con
  contorno azul/verde visible, alambre con bracket visible, texto "G. Dental"
  con los 3 colores, nítido, sin recortes ni solapamientos.

## WhatsApp

- Burbuja flotante: "¡Hola! 👋 Desde aquí puedes agendar tu cita." (texto partido en JSX: "¡Hola! 👋 Desde aquí puedes " + "agendar tu cita" en negrita + "." — en `dist` aparecen ambas cadenas).
- Enlaces: `https://wa.me/525522371567?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.` (3× en `dist/index.html`: burbuja + botón flotante + tarjeta de Teléfono/WhatsApp en Ubicación; el número 525522371567 aparece 6× en total).

## Vista previa al compartir por WhatsApp — Open Graph

- **Título** (`<title>`, `og:title`, `twitter:title`): "G dental Clinica Odontologica".
- **Descripción** (`meta description`, `og:description`, `twitter:description`): "Clínica dental en San Sebastián Tecoloxtitla, Iztapalapa, CDMX: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en Jesús Morales 14." — servicios genéricos de la plantilla + ubicación verificada; sin datos inventados.
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px — logo nuevo grande y centrado sobre fondo claro/blanco (NADA naranja) + "Jesús Morales 14, Col. San Sebastián Tecoloxtitla," / "Iztapalapa, CDMX 09520 • 55 2237 1567" (datos verificados) en 2 líneas. Verificado visualmente.
- **`og:type`**: website. **`twitter:card`**: summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL; teléfono +525522371567, dirección, CP 09520, geo 19.360667 / -99.0193814, horario Lun–Vie 10:00–20:00 y Sáb 10:00–18:00.
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`). NO se inventó dominio ni se usó la URL del Space como definitiva. Se sustituye cuando se suba al hosting.

## Sin "Desarrollado por"

Pie solo: "© {año} G dental Clinica Odontologica. Todos los derechos reservados." centrado. Verificado en `dist/index.html`: 0 "Desarrollado por", 0 "Jairon", 0 "mioptica.org".

## Corrección aplicada a la copia (subpáginas de tratamientos)

Las 7 subpáginas `public/tratamientos/*.html` y su generador
`scripts/generate_pages.js` venían copiados de la #1 con el nombre y el WhatsApp
de la #1 (5× nombre + 1× wa.me por archivo). Se corrigieron en esta copia:
nombre → "G dental Clinica Odontologica" (35× en total) y wa.me →
525522371567 (7×). **Nota para el coordinador: conviene revisar si la
plantilla genérica también arrastra datos de la #1 en sus subpáginas** (aquí NO
se editó la plantilla).

## Verificación del build (local, 2026-12-02 — logo REAL)

- `npm install` + `npm run build` OK; `dist/index.html` 586.29 kB (gzip 221.74 kB). Plugin `moveScriptsToBody` movió 1 script al final del `<body>`; el JS del bundle se extrajo y pasó `node --check` (sintaxis OK, 0 corrupción `!</body>` — los 3 `$&` que hay son literales JS legítimos del código minificado).
- `dist/index.html`: 0 "Gama", 0 teléfonos de Gama (5557440064 / 5581270542), 0 facebook.com, 0 instagram.com, 0 COFEPRIS, 0 "Desarrollado por", 0 "Jairon", 0 "mioptica.org", 0 "Insurgentes", 0 "55 6747 8316", 0 "Reforma LT", 0 "09300", 0 hex naranjas (`ff6b4a`/`f97316`/`ea580c`). Los 8 `{{` que hay son solo `{{URL_DEMO}}` (placeholder previsto).
- Presentes (ocurrencias con `grep -o`): "G dental Clinica Odontologica" 8×, "55 2237 1567" 4×, 525522371567 6×, wa.me/525522371567 3×, "Jesús Morales 14" 7×, "San Sebastián Tecoloxtitla" 9×, 09520 5×, 19.360667 2×, -99.0193814 2×, "Lunes a Viernes de 10:00 a 20:00" 2×, "Sábado de 10:00 a 18:00" 2×, "Domingo cerrado" 2×, "María G." 1× (reseñas genéricas), mapa embed `google.com/maps?q=19.360667,-99.0193814` 1×, logo como data URI 1× (el logo REAL nuevo), 9 referencias `video/*.mp4` (1.mp4, 2.mp4 + 7 de tratamientos) con sus archivos en `dist/video/`, 12 imágenes en `dist/imagen/` (7 tratamientos + 4 Tecnología + thumbnails).
- `src/App.tsx`: `src={logo}` 2× (header + menú móvil); bloque del logo del hero eliminado (heredado de la #1); pie con texto, sin `<img>` de logo. Logo solo en header `h-9` móvil / `h-12` escritorio.
- `dist/tratamientos/`: 7 archivos, 0 "Insurgentes", 0 wa.me de la #1; 35× "G dental Clinica Odontologica", 7× 525522371567.
- Logo REAL verificado visualmente (lectura de imagen): `src/logo.png` diente gris grande con contorno azul/verde, alambre azul con bracket blanco, "G. Dental" azul/verde/azul, subtítulo con tracking, sin recortes; `public/favicon.png` solo el diente; `public/og-image.jpg` fondo claro con logo + dirección + teléfono. 0 píxeles naranjas en `logo.png`.

## Space — PENDIENTE DE CREAR POR EL COORDINADOR/PADRE

- **NO se creó el Space desde este subagente**: mis herramientas de artifact
  solo exponen `restore` / `share` / `unshare`, sin create. El coordinador debe
  crear UN Space con el build real de esta copia (no una recreación): nombre
  "G dental Clinica Odontologica", slug `g-dental-clinica-odontologica`.
- **Verificación visual del Space pendiente** (móvil y escritorio, en vivo, por
  el coordinador): logo una sola vez y legible, sin duplicar, sin tapar el
  titular, 2 videos de arriba reproduciéndose, videos de tratamientos, fotos
  de Tecnología, carrusel de reseñas, sin errores de consola, sin imágenes
  rotas, sin desborde horizontal. El intento de instalar Chromium headless
  local para verificar el render pidió aprobación y no se respondió a tiempo:
  no reintentarlo sin que el usuario lo pida.
- Carpeta de la copia: `~/workspace/clinicas-dentales/demos/04-g-dental-clinica-odontologica/` (con `dist/` ya compilado y verificado).

## Faltante (para Jairon / la clínica)

- Email, Facebook e Instagram: no se encontraron en ninguna fuente pública; solo confirmar con la clínica si los tuviera.
- Servicios/precios/descripción reales y la única reseña de 5 estrellas (qué dice).
- Fotos reales de la clínica (las actuales son genéricas de la plantilla).

## Mapa REAL (corrección 2026-12-02 23:06 CST, Jairon)

El mapa genérico por coordenadas (`google.com/maps?q=<lat>,<lng>&output=embed`) NO apuntaba a la ficha real de la clínica. Regla nueva de Jairon: en su Google Maps, Compartir > Insertar un mapa, copiar el HTML `<iframe>` oficial con `embed?pb=...` (con el place ID) y poner ESE código en la web. Aplicado en `src/App.tsx` (solo cambió el `src` y `referrerPolicy="strict-origin-when-cross-origin"`; el iframe sigue a ancho 100% del contenedor), build reconstruido y verificado en `dist/index.html` (src exacto presente, 0 `maps?q=`).
