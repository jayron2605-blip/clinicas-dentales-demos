# Demo #20 — Consultorio Dental Vidaldent

Copia de la demo #14 (`14-central-de-sonrisas-plaza-ermita/`) con solo los
datos verificados de esta clínica. Página exactamente igual a la plantilla,
solo cambia logo e información específica.

## Datos puestos (verificados 2026-12-06 ~03:25 UTC: búsqueda web + datos de ficha de Google Maps + `browser.open`)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Vidaldent (la ficha es "Consultorio Dental Vidaldent") | Ficha de Google Maps / Excel |
| Categoría | Dentista, 4.6 (45 opiniones en Excel) | Excel |
| Dirección | Sur 110 31, Col. Tolteca, Álvaro Obregón, CDMX 01150 | Ficha (place data) |
| Teléfono | 55 3521 1408 | Excel + ficha coinciden |
| WhatsApp | 525535211408 → wa.me/525535211408 | Excel ("Por verificar") — **Jairon debe probarlo en su teléfono** |
| Horario | Lun–Vie 9:00–20:00, Sáb 9:00–15:00, Dom 8:00–16:00 | Ficha + directorio coinciden |
| Coordenadas | 19.392859, -99.194517 | Ficha (URL del place) |
| Mapa | Embed en formato oficial con el place ID real 0x85d201d73b3b2bb7:0xeb91bee4a1c57619 (ver "Mapa") | Place ID del Excel (parámetro `data` de la URL de Maps) |
| Logo | **INVENTADO** (ver "Logo") | Sin logo real en Maps |
| Calificación | Excel 4.6 (45) vs exa.ai 4.9 (30) — no se muestra en la página (igual que #1–#14) | Directorios |

## Logo

Sin logo real en Maps (la búsqueda web solo devolvió otros "Vidal
Dental" en España y EUA — ninguna es esta clínica, no se usó nada de
ahí). Logo INVENTADO, distinto a todos los demás: **círculo** verde
bosque #166534 (no pastilla, para distinguirse) con diente blanco +
sonrisa lima #A3E635 recortada en el diente; nombre "Vidaldent" en
verde bosque #166534; subtítulo "CONSULTORIO DENTAL • TOLTECA" gris
con tracking. Generado con Python/PIL (`/tmp/make_logos.py`):
`src/logo.png` (1516×420, fondo transparente), `src/logo.svg` con la
misma composición, favicon 512×512 (círculo verde + diente) y
`public/og-image.jpg` (1200×630) con el logo + dirección y teléfono.
Verificado visualmente: nítido y legible sobre blanco. Va UNA sola vez
en el header (36 px móvil / 48 px escritorio); el hero NO lleva logo.

## Mapa

**CORREGIDO 2026-12-05:** el mapa ya es el código oficial copiado en vivo del diálogo Compartir > Insertar un mapa (navegador de escritorio, 2026-12-05), aplicado en `src/App.tsx` y reconstruido. Place ID 0x85d201d73b3b2bb7:0xeb91bee4a1c57619, verificado exacto en `dist/index.html`. El pin y el nombre de la clínica en el mapa **siguen necesitando confirmación visual** en el Space (en la auditoría el mapa sale en blanco porque el entorno bloquea google.com).

## Qué NO se pudo verificar / quitado (nada en blanco)

- **Facebook**: SÍ verificado — https://www.facebook.com/105877414519092
  (fb_page ligado a la ficha exacta). Botón del pie incluido.
- **Instagram**: NO confirmado — solo aparece un enlace de ubicación,
  sin cuenta. No se incluyó.
- **Email**: ningún correo verificado en la ficha. Sin tarjeta de Email
  ni línea en el pie.
- **Sitio web propio**: no tiene web en ninguna fuente. **Sigue siendo
  prospecto.** `og:url`, `canonical`, `og:image`, `twitter:image` y
  JSON-LD `url`/`image` quedan con placeholder `{{URL_DEMO}}`
  (8 apariciones en `dist/index.html`).
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Doctores**: no hay doctores publicados. Sección eliminada.
- **Servicios/precios/descripción**: la ficha solo dice "Consultorio
  Dental Vidaldent". Se conservan los 7 tratamientos genéricos y las 18
  reseñas genéricas de la plantilla (María G., Juan P., Ana L., etc.).
- **OJO homónimo**: existe otro Vidaldent en Sur 111-A 706, Sector
  Popular (tel 55 1156 9044, 5.0/1) — es OTRA ubicación, nada de ahí
  se usó.

## Cambios respecto a la copia #14

- Nombre, teléfono (55 3521 1408), WhatsApp (525535211408), dirección,
  CP 01150, horario (Lun–Vie 9–20, Sáb 9–15, Dom 8–16, en tarjeta de
  Ubicación, pie y JSON-LD), mapa con el place ID de esta clínica,
  título/meta/OG/JSON-LD, botón de Facebook en el pie.
- Logo inventado (ver arriba); `src/logo.svg` y favicon/OG nuevos.
- `scripts/generate_pages.js`: nombre y WhatsApp nuevos; páginas
  regeneradas con `node scripts/generate_pages.js`: las 7 apuntan a
  `../imagen/` (0 referencias a `../img/`).
- Textos de misión: "Somos Vidaldent, un gran equipo de profesionales
  en Tolteca, Álvaro Obregón, Ciudad de México."

## Verificación (build local, 2026-12-06 ~03:40 UTC)

- `npm install` + `npm run build` OK (Vite 7.2.4, `dist/index.html`
  557 KB, `dist/` 42 archivos).
- En `dist/`: 0 "Central de Sonrisas", 0 "Ermita Iztapalapa 3417",
  0 "55 1641 9475", 0 "525516419475", 0 "Gama", 0 "Desarrollado por",
  0 "Jairon", 0 "mioptica.org", 0 "maps?q=", 0 "../img/".
- Place ID exacto en `dist/index.html` (en el `src` del iframe).
- `{{URL_DEMO}}` ×8 en `dist/index.html`. wa.me/525535211408 ×10,
  teléfono ×4, nombre ×47, dirección ×7 en `dist/`.
- OG: `og:title`/`og:description` reales, `og:image` con el logo
  (1200×630), `twitter:card summary_large_image`.
- Burbuja de WhatsApp "¡Hola! 👋 Desde aquí puedes agendar tu cita."
  presente (el texto está partido por el span JSX, igual que en la
  plantilla) con `wa.me/525535211408?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
- 7 páginas de tratamientos con el nombre nuevo (×35 en total), 0 con
  el nombre viejo.

## Incidencias de este lote

- El comentario del logo nuevo empezaba sin `//` en la primera línea y
  rompía el build (esbuild: `Expected ";" but found "INVENTADO"`).
  Corregido en los 5 `App.tsx` y en el script de construcción.
- El script de construcción tenía un typo (`generate_pages.py` en vez
  de `.js`) que atascó el lote; lo delató `strace`. Corregido.

## Space — ✅ PUBLICADO y verificado en vivo

- **Space publicado**, nombre "Consultorio Dental Vidaldent", slug
  `consultorio-dental-vidaldent`.
- Verificación del build SUCCEEDED en vivo móvil y escritorio: 34
  archivos binarios idénticos a `dist/` (cmp sin diferencias);
  `index.html` igual al del `dist/` salvo reescrituras mecánicas
  (rutas relativas bajo `assets/`, script de módulo a clásico, y los 7
  enlaces a tratamientos llevan `.html` porque aquí no existe el
  `.htaccess` que en el hosting Apache resuelve las URLs sin
  extensión); sin errores de consola, sin recursos rotos, sin
  desbordamiento; capturas muestran hero con video, logo Vidaldent una
  vez en header y botón flotante de WhatsApp; con el probe en vivo se
  entró desde el pie a la página de Limpieza Dental y cargó bien (nav
  200, con su botón Regresar). Las páginas de tratamientos se ven sin
  estilos dentro de la auditoría solo porque el entorno bloquea
  cdn.tailwindcss.com; en la página publicada ese CDN carga normal.
  Dos señalamientos que se dejan a propósito por ser el diseño
  original: carrusel de Opiniones con scroll horizontal interno y un
  botón 48×48 (expandir/contraer de una tarjeta con animación al hacer
  scroll) marcado "invisible" en móvil porque su sección aún no entraba
  en pantalla durante la medición — en un teléfono real aparece al
  llegar a su sección. El mapa y las fuentes externas tampoco cargan en
  la auditoría por su bloqueo de red; son los enlaces originales del
  build y cargan en la página publicada.
- **Falta la confirmación visual del pin/nombre en Ubicación por
  Jairon**.

## Pendiente (Jairon)

- **Probar el WhatsApp 55 3521 1408 en su teléfono** (Excel decía "Por
  verificar"; si el número no existe en WhatsApp, quitar el botón y
  dejar solo Llamar).
- Abrir la sección Ubicación en el Space y confirmar que el pin y el
  nombre "Consultorio Dental Vidaldent" se ven en el mapa.
- NO subir a GitHub hasta que él lo diga. `{{URL_DEMO}}` por apuntar
  cuando suba el `dist/` a su hosting.
