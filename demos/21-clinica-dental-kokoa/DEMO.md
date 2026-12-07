# Demo #21 — Clínica Dental kököa

Copia de la demo #14 (`14-central-de-sonrisas-plaza-ermita/`) con solo los
datos verificados de esta clínica. Página exactamente igual a la plantilla,
solo cambia logo e información específica.

## Datos puestos (verificados 2026-12-06 ~03:25 UTC: búsqueda web + datos de ficha de Google Maps + `browser.open`)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Clínica Dental kököa (la ficha es "Clínica Dental kököa", con diéresis y minúscula) | Ficha de Google Maps / Excel |
| Categoría | Dentista, 4.8 (485 opiniones en Excel) | Excel |
| Dirección | Calz. de Tlalpan 1230 Int. 103, Col. Zacahuitzco, Benito Juárez, CDMX 03550 | Ficha (place data) |
| Teléfono | 55 3483 2172 | Excel + ficha coinciden |
| WhatsApp | 525534832172 → wa.me/525534832172 | Excel ("Por verificar") — **Jairon debe probarlo en su teléfono** |
| Horario | Lun–Vie 9:00–20:00, Sáb 9:00–16:00, Dom cerrado | Ficha + 3 fuentes (ver "Horario") |
| Coordenadas | 19.373371, -99.140817 | Ficha (URL del place) |
| Mapa | Embed en formato oficial con el place ID real 0x85d1fe51fb45595d:0x4c1917a70f122b62 (ver "Mapa") | Place ID del Excel (parámetro `data` de la URL de Maps) |
| Logo | **INVENTADO** (ver "Logo") | Sin logo real en Maps |
| Calificación | Excel 4.8 (485) vs exa.ai 4.8 (432) vs ficha 5.0 (12) — no se muestra en la página (igual que #1–#14) | Directorios |
| Descripción propia | "¡Sonríe con confianza en clínica dental kököa!🦷✨ nuestro equipo experto está para cuidar tu sonrisa" | Descripción de la propia clínica — usada en la meta description |

## Logo

Sin logo real en Maps (la búsqueda web solo devolvió "KOOKA Dental" en
Shanghái y una clínica japonesa ここあ歯科 — ninguna es esta clínica, no
se usó nada de ahí). Logo INVENTADO, distinto a todos los demás:
pastilla redondeada cian #0E7490 con diente blanco + dos puntos blancos
(diéresis, como la ö de kököa) encima del diente; nombre "Clínica Dental
kököa" en azul petróleo #155E75 (kököa en minúscula, como la marca);
subtítulo "CLÍNICA DENTAL • TLALPAN" gris con tracking. Generado con
Python/PIL (`/tmp/make_logos.py`): `src/logo.png` (1516×420, fondo
transparente), `src/logo.svg` con la misma composición, favicon 512×512
(pastilla cian + diente + diéresis) y `public/og-image.jpg` (1200×630)
con el logo + dirección y teléfono. Verificado visualmente: nítido y
legible sobre blanco (la ö se ve bien con Noto Sans Bold). Va UNA sola
vez en el header (36 px móvil / 48 px escritorio); el hero NO lleva logo.

## Mapa

**CORREGIDO 2026-12-05:** el mapa ya es el código oficial copiado en vivo del diálogo Compartir > Insertar un mapa (navegador de escritorio, 2026-12-05), aplicado en `src/App.tsx` y reconstruido. Place ID 0x85d1fe51fb45595d:0x4c1917a70f122b62, verificado exacto en `dist/index.html`. El pin y el nombre de la clínica en el mapa **siguen necesitando confirmación visual** en el Space (en la auditoría el mapa sale en blanco porque el entorno bloquea google.com).

## Qué NO se pudo verificar / quitado (nada en blanco)

- **Facebook**: SÍ verificado — https://www.facebook.com/599749973460277
  (fb_page ligado a la ficha exacta). Botón del pie incluido.
- **Instagram**: NO confirmado — solo aparece un enlace de ubicación
  "explore-location", sin cuenta (la nota anterior "Instagram listado"
  no tenía URL). No se incluyó.
- **Email**: clinicadentalkokoa@gmail.com aparece solo en directorios,
  sin verificar en la ficha — NO se incluyó. Sin tarjeta de Email ni
  línea en el pie.
- **Sitio web propio**: no tiene web en ninguna fuente. **Sigue siendo
  prospecto.** `og:url`, `canonical`, `og:image`, `twitter:image` y
  JSON-LD `url`/`image` quedan con placeholder `{{URL_DEMO}}`
  (8 apariciones en `dist/index.html`).
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Doctores**: no hay doctores publicados. Sección eliminada.
- **Servicios/precios**: Maps no lista servicios ni precios. Se
  conservan los 7 tratamientos genéricos y las 18 reseñas genéricas de
  la plantilla (María G., Juan P., Ana L., etc.).
- **Horario (sábado)**: dentists10 dice Sáb 9:00–17:00, pero la ficha
  (place data) y otras 3 fuentes dicen Sáb 9:00–16:00. Se usó **9–16**.

## Cambios respecto a la copia #14

- Nombre, teléfono (55 3483 2172), WhatsApp (525534832172), dirección,
  CP 03550, horario (Lun–Vie 9–20, Sáb 9–16, en tarjeta de Ubicación,
  pie y JSON-LD), mapa con el place ID de esta clínica, título/meta/
  OG/JSON-LD, botón de Facebook en el pie.
- Logo inventado (ver arriba); `src/logo.svg` y favicon/OG nuevos.
- `scripts/generate_pages.js`: nombre y WhatsApp nuevos; páginas
  regeneradas con `node scripts/generate_pages.js`: las 7 apuntan a
  `../imagen/` (0 referencias a `../img/`).
- Textos de misión: "Somos Clínica Dental kököa, un gran equipo de
  profesionales en Zacahuitzco, Benito Juárez, Ciudad de México."

## Verificación (build local, 2026-12-06 ~03:40 UTC)

- `npm install` + `npm run build` OK (Vite 7.2.4, `dist/index.html`
  551 KB, `dist/` 42 archivos).
- En `dist/`: 0 "Central de Sonrisas", 0 "Ermita Iztapalapa 3417",
  0 "55 1641 9475", 0 "525516419475", 0 "Gama", 0 "Desarrollado por",
  0 "Jairon", 0 "mioptica.org", 0 "maps?q=", 0 "../img/".
- Place ID exacto en `dist/index.html` (en el `src` del iframe).
- `{{URL_DEMO}}` ×8 en `dist/index.html`. wa.me/525534832172 ×10,
  teléfono ×4, nombre ×46, dirección ×7 en `dist/`.
- OG: `og:title`/`og:description` reales, `og:image` con el logo
  (1200×630), `twitter:card summary_large_image`.
- Burbuja de WhatsApp "¡Hola! 👋 Desde aquí puedes agendar tu cita."
  presente (el texto está partido por el span JSX, igual que en la
  plantilla) con `wa.me/525534832172?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
- 7 páginas de tratamientos con el nombre nuevo (×35 en total), 0 con
  el nombre viejo.

## Incidencias de este lote

- El comentario del logo nuevo empezaba sin `//` en la primera línea y
  rompía el build (esbuild: `Expected ";" but found "INVENTADO"`).
  Corregido en los 5 `App.tsx` y en el script de construcción.
- El script de construcción tenía un typo (`generate_pages.py` en vez
  de `.js`) que atascó el lote; lo delató `strace`. Corregido.

## Space — ✅ PUBLICADO y verificado en vivo

- **Space publicado**, nombre "Clínica Dental kököa", slug
  `clinica-dental-kokoa`.
- Verificación del build SUCCEEDED en vivo móvil y escritorio: 41
  archivos binarios byte por byte idénticos a `dist/`; `index.html`
  solo difiere en prefijos de ruta a `assets/`, el enlace de regreso
  de las 7 páginas de tratamientos y el tipo de script (ajustes que
  exige el Space, igual que en #1–#14); sin errores de consola ni
  imágenes rotas; logo único en header, hero, reseñas, Ubicación con
  dirección (Calz. de Tlalpan 1230 Int. 103), horario (Lun–Vie
  9:00–20:00, Sáb 9:00–16:00), teléfono 55 3483 2172, pie con Facebook
  y burbuja de WhatsApp. Dos señalamientos que se dejan tal cual a
  propósito: el carrusel de Opiniones se desplaza en horizontal en
  móvil (es el carrusel con scroll pedido) y un botón de reproducción
  de video es invisible en móvil hasta pasar el cursor (comportamiento
  original de la plantilla). El mapa y las fuentes salieron bloqueados
  solo por el cerco de red del entorno de auditoría; en la página
  publicada cargan normal.
- **Falta la confirmación visual del pin/nombre en Ubicación por
  Jairon**.

## Pendiente (Jairon)

- **Probar el WhatsApp 55 3483 2172 en su teléfono** (Excel decía "Por
  verificar"; si el número no existe en WhatsApp, quitar el botón y
  dejar solo Llamar).
- Abrir la sección Ubicación en el Space y confirmar que el pin y el
  nombre "Clínica Dental kököa" se ven en el mapa.
- NO subir a GitHub hasta que él lo diga. `{{URL_DEMO}}` por apuntar
  cuando suba el `dist/` a su hosting.
