# Demo #15 — CLÍNICA DENTAL SONRISA DE ÁNGEL SPA

Copia de la demo #14 (`14-central-de-sonrisas-plaza-ermita/`) con solo los
datos verificados de esta clínica. Página exactamente igual a la plantilla,
solo cambia logo e información específica.

## Datos puestos (verificados 2026-12-06 ~03:25 UTC: búsqueda web + datos de ficha de Google Maps + `browser.open`)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Sonrisa de Ángel SPA (la ficha es "CLÍNICA DENTAL SONRISA DE ÁNGEL SPA") | Ficha de Google Maps / Excel |
| Categoría | Clínica dental, 4.6 (227 opiniones en Excel) | Excel |
| Dirección | Norte 88 y Av. Henry Ford 2a Sección, Col. Gertrudis Sánchez, Gustavo A. Madero, CDMX 07839 | Ficha (place data) |
| Teléfono | 55 1794 8273 | Excel + ficha coinciden |
| WhatsApp | 525517948273 → wa.me/525517948273 | Excel ("Por verificar") — **Jairon debe probarlo en su teléfono** |
| Horario | Lun–Vie 7:00–22:00, Sáb 7:00–21:00, Dom cerrado | Ficha + directorio coinciden |
| Coordenadas | 19.4632, -99.099746 | Ficha (URL del place) |
| Mapa | Embed en formato oficial con el place ID real 0x85d1fbdf3e23a59d:0xdb4fd65594414be1 (ver "Mapa") | Place ID del Excel (parámetro `data` de la URL de Maps) |
| Logo | **INVENTADO** (ver "Logo") | Sin logo real en Maps |
| Calificación | Excel 4.6 (227) vs exa.ai 4.7 (204) vs twopos 4.7 (194) — no se muestra en la página (igual que #1–#14) | Directorios; resolver con Maps en vivo si hace falta |

## Logo

Sin logo real en Maps (la búsqueda web solo devolvió otras empresas con
nombres parecidos — "Sonrizas" y otras — ninguna es esta clínica, no se
usó nada de ahí). Logo INVENTADO, distinto a todos los demás (#1–#14 y
#17/#19/#20/#21): pastilla redondeada rosa #E11D48 con diente blanco +
arco dorado (halo de ángel) encima del diente; nombre "Sonrisa de Ángel
SPA" en azul oscuro #1E293B; subtítulo "CLÍNICA DENTAL • SPA" gris con
tracking. Generado con Python/PIL (`/tmp/make_logos.py`): `src/logo.png`
(1516×420, fondo transparente), `src/logo.svg` con la misma composición,
favicon 512×512 (pastilla rosa + diente) y `public/og-image.jpg`
(1200×630) con el logo + dirección y teléfono. Verificado visualmente:
nítido y legible sobre blanco. Va UNA sola vez en el header (36 px móvil
/ 48 px escritorio); el hero NO lleva logo.

## Mapa

**CORREGIDO 2026-12-05:** el mapa ya es el código oficial copiado en vivo del diálogo Compartir > Insertar un mapa (navegador de escritorio, 2026-12-05), aplicado en `src/App.tsx` y reconstruido. Place ID 0x85d1fbdf3e23a59d:0xdb4fd65594414be1, verificado exacto en `dist/index.html`. El pin y el nombre de la clínica en el mapa **siguen necesitando confirmación visual** en el Space (en la auditoría el mapa sale en blanco porque el entorno bloquea google.com).

## Qué NO se pudo verificar / quitado (nada en blanco)

- **Facebook**: SÍ verificado — https://www.facebook.com/158477587558643
  (fb_page ligado a la ficha exacta). Botones del pie incluidos (patrón
  de la #7: iconos Lucide Facebook/Instagram + bloque tras el tagline).
- **Instagram**: NO confirmado — solo aparece un enlace de ubicación
  "explore-location", sin cuenta. No se incluyó.
- **Email**: ningún correo verificado en la ficha. Sin tarjeta de Email
  ni línea en el pie.
- **Sitio web propio**: el dominio sonrisadeangelspa.com.mx existe y
  está pagado, pero al abrirlo (confirmado en vivo 2026-12-06 03:24 UTC)
  solo muestra la página por defecto de Plesk ("Domain Default page"),
  sin contenido: NO tiene web funcional. **Sigue siendo prospecto** (y
  es buen argumento de venta: ya pagan dominio/hosting y no tienen nada
  que mostrar). `og:url`, `canonical`, `og:image`, `twitter:image` y
  JSON-LD `url`/`image` quedan con placeholder `{{URL_DEMO}}`
  (8 apariciones en `dist/index.html`).
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Doctores**: no hay doctores publicados. Sección eliminada.
- **Servicios/precios/descripción**: Maps no lista servicios ni precios.
  Se conservan los 7 tratamientos genéricos y las 18 reseñas genéricas
  de la plantilla (María G., Juan P., Ana L., etc.).
- **OJO homónimo**: existe otra "Sonrisa de angel" en Av. Sta. Lucia
  1097, Álvaro Obregón (tel 55 3708 0086) — es OTRA clínica, nada de
  ahí se usó.

## Cambios respecto a la copia #14

- Nombre, teléfono (55 1794 8273), WhatsApp (525517948273), dirección,
  CP 07839, horario (Lun–Vie 7–22, Sáb 7–21, en tarjeta de Ubicación,
  pie y JSON-LD), mapa con el place ID de esta clínica, título/meta/
  OG/JSON-LD, botón de Facebook en el pie.
- Logo inventado (ver arriba); `src/logo.svg` y favicon/OG nuevos.
- `scripts/generate_pages.js`: nombre y WhatsApp nuevos; páginas
  regeneradas con `node scripts/generate_pages.js`: las 7 apuntan a
  `../imagen/` (0 referencias a `../img/`).
- Textos de misión: "Somos Sonrisa de Ángel SPA, un gran equipo de
  profesionales en Gertrudis Sánchez, Gustavo A. Madero, Ciudad de
  México."

## Verificación (build local, 2026-12-06 ~03:40 UTC)

- `npm install` + `npm run build` OK (Vite 7.2.4, `dist/index.html`
  565 KB, `dist/` 42 archivos).
- En `dist/`: 0 "Central de Sonrisas", 0 "Ermita Iztapalapa 3417",
  0 "55 1641 9475", 0 "525516419475", 0 "Gama", 0 "Desarrollado por",
  0 "Jairon", 0 "mioptica.org", 0 "maps?q=", 0 "../img/",
  0 facebook.com salvo el de la clínica, 0 instagram.com.
- Place ID exacto en `dist/index.html` (en el `src` del iframe).
- `{{URL_DEMO}}` ×8 en `dist/index.html`. wa.me/525517948273 ×10,
  teléfono ×4, nombre ×46, dirección ×7 en `dist/`.
- OG: `og:title`/`og:description` reales, `og:image` con el logo
  (1200×630), `twitter:card summary_large_image`.
- Burbuja de WhatsApp "¡Hola! 👋 Desde aquí puedes agendar tu cita."
  presente (el texto está partido por el span JSX, igual que en la
  plantilla) con `wa.me/525517948273?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
- 7 páginas de tratamientos con el nombre nuevo (×35 en total), 0 con
  el nombre viejo.

## Incidencias de este lote (anotadas para no repetirlas)

- El script de construcción `/tmp/build_demos.py` tenía un typo:
  `gen` apuntaba a `scripts/generate_pages.py` en vez de
  `scripts/generate_pages.js` — el fallo se veía como "el archivo no
  existe" aunque `ls` lo mostraba; lo delató `strace`. Corregido.
- El comentario del logo nuevo empezaba sin `//` en la primera línea
  y rompía el build (esbuild) en #17/#19/#20/#21; en #15 quedó el
  comentario viejo. Corregido en los 5 `App.tsx` y en el script.
- Esta copia #15 quedó además con solo el nombre reemplazado: una
  ejecución vieja de depuración la re-copió y solo cambió el nombre
  (teléfono, WhatsApp, dirección, horario, mapa y `generate_pages.js`
  quedaron con los datos de #14). Reparada con `/tmp/fix15.py`
  (reemplazos restantes con aserciones) y reconstruida; la verificación
  de arriba es de la copia ya reparada.

## Space — ✅ PUBLICADO y verificado en vivo

- **Space publicado**, nombre "Clínica Dental Sonrisa de Ángel SPA",
  slug `clinica-dental-sonrisa-de-angel-spa`. (El primer intento se
  canceló antes de arrancar porque el slug salió
  `sonrisa-de-angel-spa`; se relanzó con el nombre completo.)
- Verificación del build SUCCEEDED en vivo móvil y escritorio: los 45
  archivos de `dist/` copiados y verificados byte a byte con md5; logo
  rosa una sola vez en header; carrusel de reseñas con scroll, burbuja
  de WhatsApp con su texto exacto, mapa con el pin y `{{URL_DEMO}}` en
  OG/canonical; sin errores de consola ni imágenes rotas; navegación
  por anclas funciona; sin desbordamiento horizontal en móvil. Únicos
  ajustes, los que exige la plataforma (igual que en #1–#14): rutas a
  `assets/`, enlace «volver» de las 7 páginas de tratamientos sube un
  nivel más, y el script principal de módulo a clásico. Dos
  señalamientos que se dejan tal cual por ser el diseño original: el
  botón «invisible» en móvil es el toggle de Misión/Visión/Valores
  (opacity-0, se revela al hacer scroll — comprobado en vivo) y el
  carrusel de Opiniones usa scroll horizontal interno. Las fallas de
  red de la auditoría (Google Fonts, Google Maps, SVG de WhatsApp en
  Wikimedia) son el bloqueo del entorno; en la página publicada cargan
  normal.
- **Falta la confirmación visual del pin/nombre en Ubicación por
  Jairon** (el mapa sale en blanco en la auditoría por el bloqueo de
  google.com).

## Pendiente (Jairon)

- **Probar el WhatsApp 55 1794 8273 en su teléfono** (Excel decía "Por
  verificar"; si el número no existe en WhatsApp, quitar el botón y
  dejar solo Llamar, como se acordó para #2–#4).
- Abrir la sección Ubicación en el Space y confirmar que el pin y el
  nombre "CLÍNICA DENTAL SONRISA DE ÁNGEL SPA" se ven en el mapa.
- NO subir a GitHub hasta que él lo diga. `{{URL_DEMO}}` por apuntar
  cuando suba el `dist/` a su hosting.
