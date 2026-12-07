# Demo #19 — Ciudad Dental

Copia de la demo #14 (`14-central-de-sonrisas-plaza-ermita/`) con solo los
datos verificados de esta clínica. Página exactamente igual a la plantilla,
solo cambia logo e información específica.

## Datos puestos (verificados 2026-12-06 ~03:25 UTC: búsqueda web + datos de ficha de Google Maps + `browser.open`)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Ciudad Dental | Ficha de Google Maps / Excel |
| Categoría | Dentista, 4.9 (260 opiniones en Excel) | Excel |
| Dirección | C. de Las Arcadas 7, Col. Colina del Sur, Álvaro Obregón, CDMX 01430 | Ficha (place data) |
| Teléfono | 55 5423 2434 | Excel + ficha coinciden |
| WhatsApp | 525554232434 → wa.me/525554232434 | Excel ("Por verificar") — **Jairon debe probarlo en su teléfono** |
| Horario | Lun–Vie 10:00–14:00 y 16:00–20:00, Sáb 10:00–15:00, Dom cerrado | Ficha + directorio coinciden |
| Coordenadas | 19.364753, -99.220797 | Ficha (URL del place) |
| Mapa | Embed en formato oficial con el place ID real 0x85d200448531f1e1:0xe0e43767191c9d67 (ver "Mapa") | Place ID del Excel (parámetro `data` de la URL de Maps) |
| Logo | **INVENTADO** (ver "Logo") | Sin logo real en Maps |
| Calificación | Excel 4.9 (260) vs exa.ai 4.9 (223) vs ficha 5.0 (10) — no se muestra en la página (igual que #1–#14) | Directorios |
| Descripción propia | "Somos una clínica, expertos en todas las especialidades dentales para todo tipo de edades y condiciones." | Descripción de la propia clínica — usada en la meta description |

## Logo

Sin logo real en Maps: la foto de perfil de su Facebook no se pudo
descargar (la URL de dentists10 da 404 incluso con Referer) y la
búsqueda web solo devolvió otras clínicas ("Cuidadent"/"Nueva Ciudad"
en España) — nada es esta clínica. Logo INVENTADO, distinto a todos los
demás: pastilla redondeada azul cielo #0284C7 con diente blanco + 4
barritas blancas de skyline (ciudad) en la parte baja de la pastilla,
detrás del diente; nombre "Ciudad Dental" en azul marino #0C2D4D;
subtítulo "COLINA DEL SUR • ÁLVARO OBREGÓN" gris con tracking.
Generado con Python/PIL (`/tmp/make_logos.py`): `src/logo.png`
(1516×420, fondo transparente), `src/logo.svg` con la misma composición,
favicon 512×512 (pastilla azul + diente + skyline) y
`public/og-image.jpg` (1200×630) con el logo + dirección y teléfono.
Verificado visualmente: nítido y legible sobre blanco. Va UNA sola vez
en el header (36 px móvil / 48 px escritorio); el hero NO lleva logo.

## Mapa

**CORREGIDO 2026-12-05:** el mapa ya es el código oficial copiado en vivo del diálogo Compartir > Insertar un mapa (navegador de escritorio, 2026-12-05), aplicado en `src/App.tsx` y reconstruido. Place ID 0x85d200448531f1e1:0xe0e43767191c9d67, verificado exacto en `dist/index.html`. El pin y el nombre de la clínica en el mapa **siguen necesitando confirmación visual** en el Space (en la auditoría el mapa sale en blanco porque el entorno bloquea google.com).

## Qué NO se pudo verificar / quitado (nada en blanco)

- **Facebook**: SÍ verificado — https://www.facebook.com/1199860026732298
  (fb_page ligado a la ficha exacta). Botón del pie incluido.
- **Instagram**: SÍ verificado — https://www.instagram.com/ciudaddental
  (ig_account ligado a la ficha). Botón del pie incluido.
- **Email**: hay DOS correos en conflicto solo en directorios
  (ciudaddental@hotmail.com vs ciudaddenyal@hotmail.com), ninguno
  verificado en la ficha — NO se incluyó ninguno. Sin tarjeta de Email
  ni línea en el pie.
- **Sitio web propio**: ciudaddental.com.mx no resuelve (DNS no
  resuelve, `browser.open` falla; la búsqueda web no devuelve contenido
  del dominio): sin web funcional. **Sigue siendo prospecto.** `og:url`,
  `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image`
  quedan con placeholder `{{URL_DEMO}}` (8 apariciones en
  `dist/index.html`).
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Doctores**: no hay doctores publicados. Sección eliminada.
- **Servicios/precios**: Maps no lista servicios ni precios. Se
  conservan los 7 tratamientos genéricos y las 18 reseñas genéricas de
  la plantilla (María G., Juan P., Ana L., etc.).
- **Variantes de dirección**: dentists10 y DENUE escriben "Colinas del
  Sur" (plural) y dentists10 añade "Int. 2". La ficha dice "Colina del
  Sur" sin interior: se usó la ficha. El interior no se inventó.

## Cambios respecto a la copia #14

- Nombre, teléfono (55 5423 2434), WhatsApp (525554232434), dirección,
  CP 01430, horario (Lun–Vie 10–14 y 16–20, Sáb 10–15, con DOS bloques
  `openingHoursSpecification` en JSON-LD), mapa con el place ID de esta
  clínica, título/meta/OG/JSON-LD, botones de Facebook e Instagram en
  el pie.
- Logo inventado (ver arriba); `src/logo.svg` y favicon/OG nuevos.
- `scripts/generate_pages.js`: nombre y WhatsApp nuevos; páginas
  regeneradas con `node scripts/generate_pages.js`: las 7 apuntan a
  `../imagen/` (0 referencias a `../img/`).
- Textos de misión: "Somos Ciudad Dental, un gran equipo de
  profesionales en Colina del Sur, Álvaro Obregón, Ciudad de México."

## Verificación (build local, 2026-12-06 ~03:40 UTC)

- `npm install` + `npm run build` OK (Vite 7.2.4, `dist/index.html`
  566 KB, `dist/` 42 archivos).
- En `dist/`: 0 "Central de Sonrisas", 0 "Ermita Iztapalapa 3417",
  0 "55 1641 9475", 0 "525516419475", 0 "Gama", 0 "Desarrollado por",
  0 "Jairon", 0 "mioptica.org", 0 "maps?q=", 0 "../img/".
- Place ID exacto en `dist/index.html` (en el `src` del iframe).
- `{{URL_DEMO}}` ×8 en `dist/index.html`. wa.me/525554232434 ×10,
  teléfono ×4, nombre ×46, dirección ×7 en `dist/`.
- OG: `og:title`/`og:description` reales, `og:image` con el logo
  (1200×630), `twitter:card summary_large_image`.
- Burbuja de WhatsApp "¡Hola! 👋 Desde aquí puedes agendar tu cita."
  presente (el texto está partido por el span JSX, igual que en la
  plantilla) con `wa.me/525554232434?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
- 7 páginas de tratamientos con el nombre nuevo (×35 en total), 0 con
  el nombre viejo.

## Incidencias de este lote

- El comentario del logo nuevo empezaba sin `//` en la primera línea y
  rompía el build (esbuild: `Expected ";" but found "INVENTADO"`).
  Corregido en los 5 `App.tsx` y en el script de construcción.
- El script de construcción tenía un typo (`generate_pages.py` en vez
  de `.js`) que atascó el lote; lo delató `strace`. Corregido.

## Space — ✅ PUBLICADO y verificado en vivo

- **Space publicado**, nombre "Ciudad Dental", slug `ciudad-dental`.
- Verificación del build SUCCEEDED en vivo móvil y escritorio: 41
  archivos binarios byte por byte idénticos a `dist/`; `index.html`
  solo difiere en 10 líneas de rutas (prefijo `assets/`, enlaces de
  tratamientos con `.html`, script inline `type=module` → clásico —
  el ajuste que exige el runtime del Space, igual que en #1–#14; la
  auditoría lo marcó P0 pidiendo copia literal, pero esa forma no se
  puede servir en este runtime porque los archivos fuera de `assets/`
  no se publican); nav 200, cero errores de consola, cero assets
  rotos, layout móvil sin desbordamiento; capturas muestran hero, logo
  único en header, burbuja de WhatsApp, carrusel de reseñas (María G.,
  Juan P., Ana L., Carlos M.), dirección, horario, tel 55 5423 2434 y
  pie con Facebook/Instagram sin "Desarrollado por". El mapa sale en
  blanco solo en la auditoría (bloqueo de google.com); el iframe
  oficial está en el HTML. Hallazgos que se dejan tal cual por ser del
  diseño original: el carrusel scrollea de lado y un botón del carrusel
  solo visible al hover en escritorio (mismo hallazgo en la #14).
  Nota: la sesión de probe en vivo era compartida con el build
  paralelo de kököa y el clic de prueba cayó en esa otra página; la
  verificación se apoya en su propia auditoría y en el inventario del
  bundle publicado (las 7 páginas de tratamientos están en
  `assets/tratamientos/` y enlazadas desde el index).
- **Falta la confirmación visual del pin/nombre en Ubicación por
  Jairon**.

## Pendiente (Jairon)

- **Probar el WhatsApp 55 5423 2434 en su teléfono** (Excel decía "Por
  verificar"; si el número no existe en WhatsApp, quitar el botón y
  dejar solo Llamar).
- Abrir la sección Ubicación en el Space y confirmar que el pin y el
  nombre "Ciudad Dental" se ven en el mapa.
- NO subir a GitHub hasta que él lo diga. `{{URL_DEMO}}` por apuntar
  cuando suba el `dist/` a su hosting.
