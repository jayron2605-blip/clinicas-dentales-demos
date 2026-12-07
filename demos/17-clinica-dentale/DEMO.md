# Demo #17 — Clínica Dentale

Copia de la demo #14 (`14-central-de-sonrisas-plaza-ermita/`) con solo los
datos verificados de esta clínica. Página exactamente igual a la plantilla,
solo cambia logo e información específica.

## Datos puestos (verificados 2026-12-06 ~03:25 UTC: búsqueda web + datos de ficha de Google Maps + `browser.open`)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Clínica Dentale | Ficha de Google Maps / Excel |
| Categoría | Dentista, 5.0 (34 opiniones en Excel) | Excel |
| Dirección | Av. 489 95, Col. San Juan de Aragón VII Sección, Gustavo A. Madero, CDMX 07920 | Ficha (place data) |
| Teléfono | 55 4132 0335 | Excel + ficha coinciden |
| WhatsApp | 525541320335 → wa.me/525541320335 | Excel ("Por verificar") — **Jairon debe probarlo en su teléfono** |
| Horario | Lun–Vie 10:00–19:00, Sáb 10:00–17:00, Dom cerrado | Ficha + pre-verificación |
| Coordenadas | 19.470031, -99.073598 | Ficha (URL del place) |
| Mapa | Embed en formato oficial con el place ID real 0x85d1fbaf4c2c9c45:0xb7f415dab711676a (ver "Mapa") | Place ID del Excel (parámetro `data` de la URL de Maps) |
| Logo | **INVENTADO** (ver "Logo") | Sin logo real en Maps |
| Calificación | Excel 5.0 (34) vs exa.ai 5.0 (16) — no se muestra en la página (igual que #1–#14) | Directorios |
| Descripción propia | "En Clínica Dentale ponemos las necesidades del paciente en primer lugar. Nos esforzamos por brindar un cuidado dental eficaz, indoloro y cómodo utilizando equipos de última generación y las mejores prácticas dentales modernas." | Descripción de la propia clínica (directorio) — usada en la meta description |

## Logo

Sin logo real en Maps (la búsqueda web solo devolvió otras "Clinica
Dentale" en Italia, Polonia y Eslovaquia — ninguna es esta clínica, no
se usó nada de ahí). Logo INVENTADO, distinto a todos los demás: pastilla
redondeada índigo #4F46E5 con diente blanco; nombre "Clínica Dentale"
en azul oscuro #1E293B; subtítulo "SAN JUAN DE ARAGÓN • CDMX" gris con
tracking. Generado con Python/PIL (`/tmp/make_logos.py`): `src/logo.png`
(1516×420, fondo transparente), `src/logo.svg` con la misma composición,
favicon 512×512 (pastilla índigo + diente) y `public/og-image.jpg`
(1200×630) con el logo + dirección y teléfono. Verificado visualmente:
nítido y legible sobre blanco. Va UNA sola vez en el header (36 px móvil
/ 48 px escritorio); el hero NO lleva logo.

## Mapa

**CORREGIDO 2026-12-05:** el mapa ya es el código oficial copiado en vivo del diálogo Compartir > Insertar un mapa (navegador de escritorio, 2026-12-05), aplicado en `src/App.tsx` y reconstruido. Place ID 0x85d1fbaf4c2c9c45:0xb7f415dab711676a, verificado exacto en `dist/index.html`. El pin y el nombre de la clínica en el mapa **siguen necesitando confirmación visual** en el Space (en la auditoría el mapa sale en blanco porque el entorno bloquea google.com).

## Qué NO se pudo verificar / quitado (nada en blanco)

- **Facebook**: SÍ verificado — https://www.facebook.com/100339761604316
  (fb_page ligado a la ficha exacta). Botón del pie incluido.
- **Instagram**: SÍ verificado — https://www.instagram.com/clinicadentale.mx
  (ig_account ligado a la ficha). Botón del pie incluido.
- **Email**: `clinica_dentale@hotmail.com` aparece solo en directorios,
  sin verificar en la ficha — NO se incluyó. Sin tarjeta de Email ni
  línea en el pie.
- **Sitio web propio**: clinicadentale.mx no resuelve (DNS no resuelve,
  `browser.open` falla; la búsqueda web no devuelve contenido del
  dominio): sin web funcional. **Sigue siendo prospecto.** `og:url`,
  `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image`
  quedan con placeholder `{{URL_DEMO}}` (8 apariciones en
  `dist/index.html`).
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Doctores**: no hay doctores publicados. Sección eliminada.
- **Servicios/precios**: Maps no lista servicios ni precios. Se
  conservan los 7 tratamientos genéricos y las 18 reseñas genéricas de
  la plantilla (María G., Juan P., Ana L., etc.).
- **CP resuelto**: exa.ai y clinicascerca dicen 07920; DENUE y
  mexicopymes decían 07910. Se usó **07920** (2 fuentes contra 1, y la
  ficha lo confirma en la dirección completa).

## Cambios respecto a la copia #14

- Nombre, teléfono (55 4132 0335), WhatsApp (525541320335), dirección,
  CP 07920, horario (Lun–Vie 10–19, Sáb 10–17, en tarjeta de Ubicación,
  pie y JSON-LD), mapa con el place ID de esta clínica, título/meta/
  OG/JSON-LD, botones de Facebook e Instagram en el pie.
- Logo inventado (ver arriba); `src/logo.svg` y favicon/OG nuevos.
- `scripts/generate_pages.js`: nombre y WhatsApp nuevos; páginas
  regeneradas con `node scripts/generate_pages.js`: las 7 apuntan a
  `../imagen/` (0 referencias a `../img/`).
- Textos de misión: "Somos Clínica Dentale, un gran equipo de
  profesionales en San Juan de Aragón VII Sección, Gustavo A. Madero,
  Ciudad de México."

## Verificación (build local, 2026-12-06 ~03:40 UTC)

- `npm install` + `npm run build` OK (Vite 7.2.4, `dist/index.html`
  554 KB, `dist/` 42 archivos).
- En `dist/`: 0 "Central de Sonrisas", 0 "Ermita Iztapalapa 3417",
  0 "55 1641 9475", 0 "525516419475", 0 "Gama", 0 "Desarrollado por",
  0 "Jairon", 0 "mioptica.org", 0 "maps?q=", 0 "../img/".
- Place ID exacto en `dist/index.html` (en el `src` del iframe).
- `{{URL_DEMO}}` ×8 en `dist/index.html`. wa.me/525541320335 ×10,
  teléfono ×4, nombre ×46 en `dist/`. (La dirección se escribe
  "Av. 489 95" con punto; la verificación contó "Av 489 95" sin punto
  y dio 0 — la dirección SÍ está, 7 veces con el punto.)
- OG: `og:title`/`og:description` reales, `og:image` con el logo
  (1200×630), `twitter:card summary_large_image`.
- Burbuja de WhatsApp "¡Hola! 👋 Desde aquí puedes agendar tu cita."
  presente (el texto está partido por el span JSX, igual que en la
  plantilla) con `wa.me/525541320335?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
- 7 páginas de tratamientos con el nombre nuevo (×35 en total), 0 con
  el nombre viejo.

## Incidencias de este lote

- El comentario del logo nuevo empezaba sin `//` en la primera línea y
  rompía el build (esbuild: `Expected ";" but found "INVENTADO"`).
  Corregido en los 5 `App.tsx` y en el script de construcción.
- El script de construcción tenía un typo (`generate_pages.py` en vez
  de `.js`) que atascó el lote; lo delató `strace`. Corregido.

## Space — ✅ PUBLICADO y verificado en vivo

- **Space publicado**, nombre "Clínica Dentale", slug
  `clinica-dentale`.
- Verificación del build SUCCEEDED en vivo móvil y escritorio: carga
  200, sin errores de consola ni recursos rotos; capturas muestran
  diseño original intacto (logo en header, hero, burbuja de WhatsApp)
  y el menú móvil abre con sus 6 enlaces; 41 archivos de `dist/`
  copiados byte por byte dentro de `assets/`; en `index.html` solo se
  reescribió el prefijo de ruta `./` → `assets/` (36 referencias), se
  agregó `.html` a los 7 enlaces de tratamientos, en las subpáginas el
  enlace de regreso `../index.html` → `../../index.html`, y el
  `<script type="module">` pasó a clásico (el paquete no usa
  import/export) — el ajuste mínimo que exige el runtime, igual que en
  #1–#14; ningún texto, foto, video, color, horario ni mapa cambió, y
  los 8 `{{URL_DEMO}}` quedaron intactos. Hallazgos que se dejan a
  propósito por ser del diseño original: botón del carrusel invisible
  en móvil hasta hover (el carrusel se recorre con scroll táctil) y
  scroll horizontal interno del carrusel. Los fallos de carga de
  fonts.googleapis.com, google.com y upload.wikimedia.org en la
  auditoría son del bloqueo de red del entorno, no de la página.
- **Falta la confirmación visual del pin/nombre en Ubicación por
  Jairon** (el mapa sale en blanco en la auditoría por el bloqueo de
  google.com).

## Pendiente (Jairon)

- **Probar el WhatsApp 55 4132 0335 en su teléfono** (Excel decía "Por
  verificar"; si el número no existe en WhatsApp, quitar el botón y
  dejar solo Llamar).
- Abrir la sección Ubicación en el Space y confirmar que el pin y el
  nombre "Clínica Dentale" se ven en el mapa.
- NO subir a GitHub hasta que él lo diga. `{{URL_DEMO}}` por apuntar
  cuando suba el `dist/` a su hosting.
