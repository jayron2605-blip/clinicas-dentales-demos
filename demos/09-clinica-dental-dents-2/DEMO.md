# Demo #9 — Clinica Dental Dent's 2

Copia de la plantilla genérica (`~/workspace/clinicas-dentales/plantilla-generica/`)
con solo los datos verificados de esta clínica. Página exactamente igual,
solo cambia logo e información específica. (NO se tocaron #1–#8 ni la plantilla.)

## Datos puestos (verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Clinica Dental Dent's 2 | Ficha de Google Maps (tarea) / exa.ai |
| Categoría | Dentista, 5.0, 3 opiniones | Ficha de Google Maps (tarea) |
| Dirección | Plan de Ayala, Mz. 78 Lt. 23 E, Col. Zona Urbana Ejidal Santa María Aztahuacan, Iztapalapa, CDMX 09570 | Tarea ("E, Plan de Ayala LT 23, Iztapalapa, CDMX") + exa.ai ("Av Mza 78 Lote 23 E Zona Urbana Ejidal Santa María Aztahuacan Iztapalapa CDMX MX 09570, Plan de Ayala") |
| Teléfono | 55 7041 5360 | Tarea + exa.ai (+525570415360) |
| WhatsApp | 525570415360 → wa.me/525570415360 | Tarea (dígitos dados). **POR VERIFICAR** (ver abajo) |
| Coordenadas | 19.3560702, -99.0323621 | Ficha de Google Maps (tarea, URL del place) |
| Mapa | iframe OFICIAL copiado de Compartir > Insertar un mapa (revisión visual en vivo, 2026-12-02 ~23:53 CST), place ID 0x85d1fd5e753fe789:0xa8abf1da464d9fd6 | Place ID y src oficial de la tarea del coordinador |
| Horario | Lun–Vie 10:00–14:00 **y 16:00–20:00 (turno partido)**, Sáb 10:00–16:00, Dom cerrado | **CORREGIDO 2026-12-02 ~23:53 CST por revisión visual en vivo de Google Maps** (la tarde faltaba en exa.ai) |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (Maps/directorios no listan servicios de esta clínica) |
| Logo | **INVENTADO** (ver "Logo") | No se encontró logo real en ninguna fuente |
| Calificación | 5.0 (3 opiniones) | Ficha de Google Maps (tarea). No se muestra en la página (igual que #1–#4) |

## Investigación (búsqueda web por texto, 2026-12-02 ~23:35 CST)

- **browser.search** `"Clinica Dental Dent's 2" "Plan de Ayala" Iztapalapa` → solo
  exa.ai (`https://exa.ai/library/place/wqk1lmkktv7`): ficha completa con
  dirección, CP 09570, horario, teléfono +525570415360, categoría Dentist.
- **browser.search** `"Dent's 2" Iztapalapa dentista Facebook Instagram` → solo la
  ficha de exa.ai (misma). Sin Facebook, sin Instagram, sin email, sin web.
  Los demás resultados son otras clínicas (Dent's #2 Viveros 5, DENTAL
  "Aztahuacan", etc.) — ninguna es esta.
- **browser.search** `"Clinica Dental Dent's 2" horario telefono 5570415360` →
  solo exa.ai, mismos datos.
- **browser.search** `"Dent's 2" "Santa María Aztahuacan" dentista` → solo exa.ai.
  Confirma que en la zona hay varias clínicas distintas (DENTAL "Aztahuacan"
  Plan de Ayala 784 A, ARTE DENTAL, etc.); ninguna se usó.
- **browser.open de la ficha de exa.ai → FALLÓ** (HTTP 429 del origen, 3
  intentos). Los datos de exa.ai se tomaron del snippet del buscador, que sí
  mostró la ficha completa (dirección, horario, teléfono).
- **NO se contactó a la clínica. NO se inició sesión en Google.** No hay fotos
  de la clínica descargables desde las fuentes consultadas; las fotos de la
  página son las genéricas de la plantilla (stock dental / tratamientos /
  Tecnología), igual que #1–#4.
- **Discrepancia de coordenadas (anotada, no un error):** exa.ai da
  19.349744, -99.033402, pero la URL del place de la tarea da 19.3560702,
  -99.0323621. Se usaron las de la tarea (vienen de la propia ficha de Google
  Maps); las de exa.ai parecen un centroide aproximado de la zona.

## Qué NO se pudo verificar en vivo (lo hace el coordinador/padre si hace falta)

Soy subagente genérico: **NO puedo abrir un navegador en vivo**. Todo lo
anterior se verificó por búsqueda web por texto (browser.search), NO por visita
visual en vivo a Google Maps. **RESUELTO 2026-12-02 ~23:53 CST por el
coordinador/padre con revisión visual en vivo: horario corregido con turno
partido y mapa oficial copiado de Compartir > Insertar un mapa (ver
"Mapa REAL" y "Horario CORREGIDO" arriba).** Pendiente de revisión visual en
vivo por el coordinador/padre:
- **Colonia y CP** (Zona Urbana Ejidal Santa María Aztahuacan, 09570): vienen
  de exa.ai; la tarea pedía verificarlos en Maps sin inventarlos — están
  puestos con esa fuente y pendientes de confirmación visual.
- **Logo real**: no apareció en ninguna fuente de texto; si en las fotos de
  Maps hay un logo real, sustituir el inventado por la recreación fiel.
- **WhatsApp**: ver abajo.

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: no se encontró en ninguna fuente. Botones del pie eliminados.
  0 facebook.com en `dist/index.html`.
- **Instagram**: igual, no existe. 0 instagram.com en `dist/index.html`.
- **Email**: ningún correo encontrado. Sin tarjeta de Email ni línea en el pie.
- **Logo oficial**: NO encontrado → inventado (ver "Logo").
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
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

- **Forma: escudo CUADRADO REDONDEADO** (no circular ni óvalo, para no
  parecerse al logo óvalo azul/rojo de la #2 Dent's).
- **Paleta VERDE ESMERALDA**: degradado #059669 → #065F46, diente blanco.
  Distinta a #1 azul, #2 óvalo azul/rojo, #3 morado, #4 diente azul/verde,
  #5 rosa/magenta, #6 turquesa, #7 rojo y #8 azul marino/dorado.
- **Texto:** "Dent's 2" grande en Noto Sans Bold ("Dent's" verde oscuro
  #064E3B, " 2" esmeralda #059669) + "CLÍNICA DENTAL" debajo en gris
  oscuro #374151, con tracking.
- **Archivos:** `src/logo.png` 1516×420 fondo transparente, `src/logo.svg`
  (mismo lockup en vector), `public/favicon.png` 512×512 (solo el escudo con
  diente), `public/og-image.jpg` 1200×630. Script generador: `make_logo.py`
  (PIL, supersampleado 3× + LANCZOS, misma técnica que #4).
- **Una sola vez por página:** solo en el header, `h-9` (36 px) móvil /
  `h-12` (48 px) escritorio, a la izquierda, sin duplicar ni encimar.
  `src={logo}` aparece 2 veces en `src/App.tsx` (header + menú móvil, es el
  mismo header). Hero SIN logo: empieza directo con "Comprometidos con tu
  salud y la de tu familia." Pie solo con nombre en texto ("Dent's 2" /
  "CLÍNICA DENTAL"), sin imagen de logo.
- Verificado visualmente el PNG y el OG (lectura de imagen): escudo
  esmeralda con diente blanco visible, texto "Dent's 2" con los 2 verdes,
  nítido, sin recortes ni solapamientos.

## Mapa REAL (oficial, copiado de Compartir > Insertar un mapa)

- **2026-12-02 ~23:53 CST — revisión visual en vivo de Google Maps por el
  coordinador/padre.** El src anterior (construido a mano con el patrón
  oficial) se sustituyó por el código EXACTO copiado de Compartir >
  Insertar un mapa, sin recortar el `pb`:
  `https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d3764.3020385061623!2d-99.03236210680147!3d19.356070241086268!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd5e753fe789%3A0xa8abf1da464d9fd6!2sClinica%20Dental%20Dent's%202!5e0!3m2!1sen!2smx!4v1796277176521!5m2!1sen!2smx`
- Place ID exacto: `0x85d1fd5e753fe789:0xa8abf1da464d9fd6` (1× en
  `dist/index.html`, codificado `%3A`). 0 `maps?q=` en todo `dist/`.
- **Nota:** el centro oficial (19.356070241086268, -99.03236210680147) difiere
  levemente de las coords del Excel (19.3560702, -99.0323621); se usa el src
  oficial tal cual. El `geo` del JSON-LD y la dirección visible NO se
  tocaron (siguen con las coords/datos del Excel).
- Solo cambió el `src` del iframe (`src/App.tsx`, línea ~1279); las clases
  de tamaño (`w-full h-full min-h-[400px] lg:min-h-[500px]`) se mantienen.
  `referrerPolicy="strict-origin-when-cross-origin"`.
- El src anterior construido a mano era:
  `...!1m14!1m8!1m3!1d3764.3!2d-99.0323621!3d19.3560702!...!5e0!3m2!1ses!2smx!4v1796274480125!5m2!1ses!2smx`
  (0 apariciones en el `dist/` nuevo).

## Horario CORREGIDO — turno partido (revisión visual en vivo de Maps, 2026-12-02 ~23:53 CST)

- **Antes (exa.ai, incompleto):** Lun–Vie 10:00–14:00, Sáb 10:00–16:00, Dom cerrado.
- **Ahora (Google Maps en vivo):** **Lun–Vie 10:00–14:00 y 16:00–20:00
  (turno partido — la tarde faltaba)**, Sáb 10:00–16:00, Dom cerrado.
- Actualizado en los 3 lugares:
  - Tarjeta "Horario" en Ubicación (`src/App.tsx`): "Lunes a Viernes de
    10:00 a 14:00 y de 16:00 a 20:00, Sábado de 10:00 a 16:00, Domingo
    cerrado".
  - Línea del pie (`src/App.tsx`): mismo texto con 🕐.
  - JSON-LD `openingHoursSpecification` (en `index.html`, no en
    `src/App.tsx`): tramo de tarde 16:00–20:00 Lun–Vie añadido como
    especificación separada, igual que hace la #8 con sus dos tramos
    (ahora 3 especificaciones: Lun–Vie 10:00–14:00, Lun–Vie 16:00–20:00,
    Sáb 10:00–16:00).
- Verificado en `dist/index.html`: "16:00 a 20:00" 2× (tarjeta + pie),
  `"opens": "16:00"` 1× y `"closes": "20:00"` 1× (JSON-LD).

## Dirección — ambas fuentes anotadas (visible SIN cambios)

- **Visible en la página (sin cambiar):** "Plan de Ayala, Mz. 78 Lt. 23 E,
  Col. Zona Urbana Ejidal Santa María Aztahuacan, Iztapalapa, CDMX 09570"
  (4× en `dist/index.html`: tarjeta Dirección, JSON-LD, pie, OG).
- **Google Maps muestra:** "E, Plan de Ayala, Col. Zona Urbana Ejidal
  Santa María Aztahuacan, Iztapalapa, CDMX 09570" (Maps solo muestra "E").
- **exa.ai daba:** "Mz. 78 Lt. 23 E..." — el "Mz. 78 Lt. 23" venía de ahí
  y **se conserva** en la dirección visible, por decisión de la tarea.
- Sin enlaces en Maps (no web, no redes, no email) — nada que añadir ni
  quitar. Logo, teléfono y WhatsApp sin tocar.

## WhatsApp — POR VERIFICAR

- El Excel decía "WhatsApp en Maps: Por verificar" para esta clínica.
- El botón se PONE tal cual (no se quita): `wa.me/525570415360` con texto
  "Hola. Me gustaría agendar una cita." — 3× en `dist/index.html` (burbuja
  flotante + botón flotante + tarjeta de Teléfono/WhatsApp en Ubicación; el
  número 525570415360 aparece 6× en total).
- Burbuja flotante: "¡Hola! 👋 Desde aquí puedes agendar tu cita."
- **Pendiente:** que Jairon pruebe en su teléfono si el número tiene
  WhatsApp activo; si no existe, quitar el botón (dejar solo Llamar), como
  quedó anotado para #2–#4.

## NO mezclado con la #2 (ni con la tercera "Dents")

- Esta es OTRA clínica distinta a la #2 Clinica Dental Dent's (Viveros 5,
  55 1546 8480, logo óvalo azul/rojo, horario Lun/Mié/Vie 10–14 y 16–20,
  servicios de fachada preventiva/ortodoncia/cirugía/blanqueamiento/
  implantes/prótesis). **Nada de eso se usó**: 0 "Viveros", 0 "1546 8480",
  0 "515468480" en `dist/index.html`; logo nuevo verde esmeralda (no óvalo
  azul/rojo); horario propio (Lun–Vie 10:00–14:00 y 16:00–20:00, Sáb
  10:00–16:00).
- Tampoco se usó nada de la otra "Dents" de Plan de Ayala con teléfono
  5582374502 (tercera clínica distinta): 0 "5582374502", 0 "582374502" en
  `dist/index.html`. Esa clínica ni siquiera apareció en las búsquedas.

## Vista previa al compartir por WhatsApp — Open Graph

- **Título** (`<title>`, `og:title`, `twitter:title`): "Clinica Dental Dent's 2".
- **Descripción** (`meta description`, `og:description`, `twitter:description`):
  "Clínica dental en Santa María Aztahuacan, Iztapalapa, CDMX: odontología
  general, limpieza, diagnóstico digital, estética y rehabilitación.
  Atención personalizada en Plan de Ayala LT 23." — servicios genéricos de
  la plantilla + ubicación verificada; sin datos inventados.
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px
  — logo nuevo grande y centrado sobre fondo claro + "Plan de Ayala, Mz. 78
  Lt. 23 E, Col. Zona Urbana Ejidal" / "Santa María Aztahuacan, Iztapalapa,
  CDMX 09570 • 55 7041 5360" (datos verificados) en 2 líneas. Verificado
  visualmente.
- **`og:type`**: website. **`og:locale`**: es_MX. **`twitter:card`**:
  summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL;
  teléfono +525570415360, dirección, CP 09570, geo 19.3560702 / -99.0323621,
  horario Lun–Vie 10:00–14:00 y 16:00–20:00, Sáb 10:00–16:00 (3
  especificaciones, tarde añadida 2026-12-02 ~23:53 CST).
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`,
  `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder
  **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`). NO se inventó
  dominio ni se usó la URL del Space como definitiva. Se sustituye cuando se
  suba al hosting.

## Sin "Desarrollado por"

Pie solo "© Clinica Dental Dent's 2. Todos los derechos reservados."
0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org" en `dist/index.html`.

## Verificación del build (2026-12-02 ~23:55 CST, tras mapa oficial + horario partido)

- `npm run build` OK (vite 7.2.4, 5.70 s). `dist/` = 15 MB
  (`index.html` 546,084 bytes, `<head>` ~90 KB, 7 páginas de tratamientos,
  `.htaccess`, hero, imagen, video).
- En `dist/index.html`: place ID exacto `0x85d1fd5e753fe789%3A0xa8abf1da464d9fd6`
  1× (src oficial, `4v1796277176521`, `1sen!2smx`); 0 `maps?q=`; src viejo
  construido a mano 0× (`1796274480125` ausente).
- Horario con tarde: "16:00 a 20:00" 2× (tarjeta + pie), "16:00" 6× en total,
  `"opens": "16:00"` 1× y `"closes": "20:00"` 1× (JSON-LD, 3 especificaciones).
- 0 "Viveros" / 0 "1546 8480" / 0 "515468480" en todo `dist/` (nada de la #2);
  0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org" en todo `dist/`.
- Teléfono "55 7041 5360" 4×, "525570415360" 6×, `wa.me/525570415360` 3×,
  "Mz. 78 Lt. 23 E" 4×, burbuja WhatsApp presente (texto fragmentado en el
  bundle JS: "¡Hola! 👋 Desde aquí puedes" + "agendar tu cita").
- Cambios de esta revisión: SOLO el `src` del iframe, el horario en 3 lugares
  y este DEMO.md. Logo, teléfono, WhatsApp, dirección y resto de la página
  sin tocar. Las demás demos y la plantilla NO se tocaron. Nada subido a
  GitHub. `progreso-leads.md` NO editado (lo actualiza el coordinador).

## Verificación del build anterior (2026-12-02 ~23:40 CST)

- `npm run build` OK (vite 7.2.4, 5.29 s). `dist/` = 15 MB
  (`index.html` 542 KB, `<head>` 90,127 bytes, 7 páginas de tratamientos,
  `.htaccess`, hero, imagen, video).
- En `dist/index.html`: 0 `maps?q=`, 0 `../img/`, 0 placeholders `{{...}}`
  salvo los 8 `{{URL_DEMO}}` del OG; 0 Gama real (el único "gama"
  case-insensitive es ruido base64 dentro del logo inlined; "Materiales de
  Alta Gama" solo aparece en `dist/tratamientos/caries.html`, frase genérica
  de la plantilla); 0 teléfonos de Gama; 0 Facebook/Instagram/email/COFEPRIS.
- En `dist/`: teléfono "55 7041 5360" 4×, "525570415360" 6×, horario 2×,
  "Dent's 2" 11×, CP 09570 5×, burbuja WhatsApp presente, nombres genéricos
  de reseñas presentes (María G., Juan P., Ana L., etc.).
- Las 7 páginas de tratamientos ya van corregidas (rutas `imagen/`, 0
  `../img/` en fuente y dist); regeneradas con
  `node scripts/generate_pages.js`.
- Los 2 videos de arriba (`./video/1.mp4`, `2.mp4`), los videos de
  tratamientos y las 4 fotos de Tecnología (radiografía, cámara intraoral,
  láser, escáner) se conservan y están en `dist/`.
- El único `{{NOMBRE_CLINICA}}` restante en el código fuente está en el
  ejemplo COMENTADO de doctores en `src/App.tsx` (líneas 150–152, igual que
  en la plantilla y en la #4) — no aparece en `dist`.

## Pendiente

- **Space: RE-PUBLICAR con el build real nuevo de `dist/` (15 MB). NO se
  pudo hacer desde este subagente**: soy subagente genérico sin navegador en
  vivo y el namespace `artifact` aquí solo expone `restore`/`share`/`unshare`,
  sin función de creación (igual que en la #4). Lo re-publica el
  coordinador/padre con el MISMO slug `clinica-dental-dent-s-2`, nombre
  "Clinica Dental Dent's 2". Tras re-publicarlo, verificar en vivo móvil y
  escritorio: logo verde único en header, mapa oficial en Ubicación (pin y
  nombre de esta clínica), horario partido visible, burbuja WhatsApp, 2
  videos de arriba, videos de tratamientos, fotos de Tecnología, carrusel,
  sin errores de consola ni imágenes rotas. Nota honesta: si en la
  auditoría el mapa sale en blanco porque ese entorno bloquea google.com,
  es el entorno, no un defecto de la página.
- Confirmación visual en vivo (coordinador/padre): colonia/CP, logo real en
  fotos de Maps, y prueba de WhatsApp en el teléfono de Jairon.
