# Demo #12 — Clínica Dental Santa Teresa

Copia de la demo #9 (`09-clinica-dental-dents-2`, que a su vez es copia de
la plantilla genérica) con solo los datos verificados de esta clínica.
Página exactamente igual, solo cambia logo e información específica.
(NO se tocaron #1–#11 ni la plantilla ni `progreso-leads.md`.)

## Datos puestos (verificados en vivo en Google Maps 2026-12-03 01:37–01:40 CST, por la tarea)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Clínica Dental Santa Teresa (en la ficha, con comillas: Clínica Dental "Santa Teresa"; en la web sin comillas) | Ficha de Google Maps (tarea) |
| Calificación | 4.3, 12 opiniones | Ficha de Google Maps (tarea). No se muestra en la página (igual que #1–#9) |
| Dirección | Cayetano Andrade 52, Col. Zona Urbana Ejidal Santa Martha Acatitla Sur, Iztapalapa, CDMX 09510 | Ficha de Google Maps (tarea) |
| Teléfono | 55 7159 3805 | Ficha de Google Maps (tarea) |
| WhatsApp | 525571593805 → wa.me/525571593805 | Excel: "Por verificar". **POR VERIFICAR** (ver abajo) |
| Coordenadas | 19.3696083, -99.0240091 | Ficha de Google Maps (tarea, URL del place) |
| Mapa | iframe OFICIAL copiado de Compartir > Insertar un mapa (tarea), place ID 0x85d1fd794eade067:0xec43bf685b77f765 | Place ID y src oficial de la tarea del coordinador |
| Horario | Lun–Sáb 10:00–19:00, Dom cerrado | Google Maps en vivo (tarea) |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (Maps no lista servicios de esta clínica) |
| Logo | **INVENTADO** (ver "Logo") | No se encontró logo propio: solo el letrero luminoso "CLINICA DENTAL / SANTA TERESA" |
| Calificación | 4.3 (12 opiniones) | Ficha de Google Maps (tarea) |

## Qué NO se pudo verificar en vivo (lo hace el coordinador/padre si hace falta)

Soy subagente genérico: **NO puedo abrir un navegador en vivo**. Todos los
datos de arriba vienen verificados en vivo por la tarea del coordinador
(Google Maps 2026-12-03 01:37–01:40 CST); yo no hice búsquedas ni directorios
adicionales, por orden de la tarea ("usa SOLO estos"). **NO se contactó a la
clínica. NO se inició sesión en Google.** No hay fotos de la clínica
descargables; las fotos de la página son las genéricas de la plantilla
(stock dental / tratamientos / Tecnología), igual que #1–#11.

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: no existe en Maps. Botones del pie eliminados (ya lo estaban
  en la #9, que tampoco tenía). 0 facebook.com en `dist/index.html`.
- **Instagram**: igual, no existe. 0 instagram.com en `dist/index.html`.
- **Email**: ningún correo encontrado. Sin tarjeta de Email ni línea en el pie.
- **Logo oficial**: NO encontrado → inventado (ver "Logo").
- **COFEPRIS**: sin aviso conocido. Línea eliminada (ya lo estaba en la #9).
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

- **Forma: MEDALLÓN CIRCULAR** (no cuadrado ni óvalo).
- **Paleta TERRACOTA cálido**: degradado #EA580C → #9A3412, diente blanco,
  anillo interior fino blanco. Distinta a #1 azul, #2 óvalo azul/rojo,
  #3 morado, #4 diente azul/verde, #5 diente con brackets naranja coral,
  #6 turquesa, #7 rosa/azul marino, #8 azul marino/dorado y #9 escudo
  cuadrado verde esmeralda.
- **Texto:** "Santa Teresa" grande en Noto Sans Bold terracota oscuro
  #7C2D12 (tamaño auto-ajustado a 140 para que quepa) + "CLÍNICA DENTAL"
  debajo en gris oscuro #374151, con tracking.
- **Archivos:** `src/logo.png` 1516×420 fondo transparente, `src/logo.svg`
  (mismo lockup en vector), `public/favicon.png` 512×512 (solo el medallón
  con diente), `public/og-image.jpg` 1200×630. Script generador:
  `make_logo.py` (PIL, supersampleado 3× + LANCZOS, misma técnica que #4/#9).
- **Una sola vez por página:** solo en el header, `h-9` (36 px) móvil /
  `h-12` (48 px) escritorio, a la izquierda, sin duplicar ni encimar.
  `src={logo}` aparece 2 veces en `src/App.tsx` (header + menú móvil, es el
  mismo header). Hero SIN logo: empieza directo con "Comprometidos con tu
  salud y la de tu familia." Pie solo con nombre en texto ("Santa Teresa" /
  "CLÍNICA DENTAL"), sin imagen de logo.
- Verificado visualmente el PNG y el OG (lectura de imagen): medallón
  terracota con diente blanco visible, texto "Santa Teresa" nítido, sin
  recortes ni solapamientos; OG con dirección y teléfono verificados.

## Mapa REAL (oficial, copiado de Compartir > Insertar un mapa)

- El src EXACTO de la tarea, sin recortar el `pb`:
  `https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d1881.6311881701054!2d-99.0240091!3d19.3696083!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd794eade067%3A0xec43bf685b77f765!2sCl%C3%ADnica%20Dental%20%22Santa%20Teresa%22!5e0!3m2!1ses!2smx!4v1796283551216!5m2!1ses!2smx`
- Place ID exacto: `0x85d1fd794eade067:0xec43bf685b77f765` (1× en
  `dist/index.html`, codificado `%3A`). 0 `maps?q=` en todo `dist/`.
- Solo cambió el `src` del iframe (`src/App.tsx`, línea ~1280); las clases
  de tamaño (`w-full h-full min-h-[400px] lg:min-h-[500px]`) se mantienen.
  `referrerPolicy="strict-origin-when-cross-origin"`.

## Horario

- **Lun–Sáb 10:00–19:00, Dom cerrado** (un solo tramo, sin turno partido —
  distinto a la #9, que tenía Lun–Vie 10–14 y 16–20 + Sáb 10–16).
- Actualizado en los 3 lugares:
  - Tarjeta "Horario" en Ubicación (`src/App.tsx`): "Lunes a Sábado de
    10:00 a 19:00, Domingo cerrado".
  - Línea del pie (`src/App.tsx`): mismo texto con 🕐.
  - JSON-LD `openingHoursSpecification` (en `index.html`): 1 sola
    especificación, Lun–Sáb 10:00–19:00 (se eliminaron las 3 de la #9).
- Verificado en `dist/index.html`: `"opens": "10:00"` 1×,
  `"closes": "19:00"` 1×; 0 "16:00 a 20:00" / 0 "14:00" en horario.

## WhatsApp — POR VERIFICAR

- El Excel decía "WhatsApp en Maps: Por verificar" para esta clínica.
- El botón se PONE tal cual (no se quita): `wa.me/525571593805` con texto
  "Hola. Me gustaría agendar una cita." — 3× en `dist/index.html` (burbuja
  flotante + botón flotante + tarjeta de Teléfono/WhatsApp en Ubicación; el
  número 525571593805 aparece 6× en total, "55 7159 3805" 4×).
- Burbuja flotante: "¡Hola! 👋 Desde aquí puedes agendar tu cita."
- **Pendiente:** que Jairon pruebe en su teléfono si el número tiene
  WhatsApp activo; si no existe, quitar el botón (dejar solo Llamar), como
  quedó anotado para #2–#4.

## NO mezclado con las otras demos

- Nada de la #9 (Dent's 2): 0 "Dent's 2", 0 "Viveros", 0 "7041 5360",
  0 "525570415360", 0 "Plan de Ayala", 0 "Aztahuacan", 0 "09570" en todo
  `dist/`; logo nuevo terracota (no escudo verde esmeralda); horario propio
  (Lun–Sáb 10:00–19:00, sin turno partido).
- Esta es OTRA clínica distinta a la #6 Sta Ma (también en zona Santa
  Martha, CP 09570): nombre, dirección (Cayetano Andrade 52 vs. la de
  Sta Ma), teléfono (55 7159 3805) y horario propios; nada de la #6 se usó.

## Vista previa al compartir por WhatsApp — Open Graph

- **Título** (`<title>`, `og:title`, `twitter:title`): "Clínica Dental Santa Teresa".
- **Descripción** (`meta description`, `og:description`, `twitter:description`):
  "Clínica dental en Santa Martha Acatitla Sur, Iztapalapa, CDMX: odontología
  general, limpieza, diagnóstico digital, estética y rehabilitación.
  Atención personalizada en Cayetano Andrade 52." — servicios genéricos de
  la plantilla + ubicación verificada; sin datos inventados.
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px
  — logo nuevo grande y centrado sobre fondo claro + "Cayetano Andrade 52,
  Col. Zona Urbana Ejidal" / "Santa Martha Acatitla Sur, Iztapalapa, CDMX
  09510 • 55 7159 3805" (datos verificados) en 2 líneas. Verificado
  visualmente.
- **`og:type`**: website. **`og:locale`**: es_MX. **`twitter:card`**:
  summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL;
  teléfono +525571593805, dirección, CP 09510, geo 19.3696083 / -99.0240091,
  horario Lun–Sáb 10:00–19:00 (1 especificación).
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`,
  `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder
  **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`). NO se inventó
  dominio ni se usó la URL del Space como definitiva. Se sustituye cuando se
  suba al hosting.

## Sin "Desarrollado por"

Pie solo "© Clínica Dental Santa Teresa. Todos los derechos reservados."
0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org" en `dist/index.html`
(ni en todo `dist/`).

## Verificación del build (2026-12-03 ~01:50 CST)

- `node scripts/generate_pages.js` OK (7 páginas regeneradas con el nombre
  y WhatsApp nuevos; rutas `imagen/`, 0 `../img/` en fuente y dist).
- `npm run build` OK (vite 7.2.4, 7.56 s). `dist/` = 15 MB
  (`index.html` 591 KB, 7 páginas de tratamientos, `.htaccess`, hero,
  imagen, video). `favicon.png` y `og-image.jpg` de `dist/` tienen el
  mismo MD5 que los regenerados en `public/`.
- En `dist/index.html`: place ID exacto
  `0x85d1fd794eade067%3A0xec43bf685b77f765` 1× (src oficial,
  `4v1796283551216`, `1ses!2smx`); src del mapa EXACTO al de la tarea
  (comparación de cadena completa: True); 0 `maps?q=`; 0 `../img/`;
  0 placeholders `{{...}}` salvo los 8 `{{URL_DEMO}}` del OG.
- 0 "Dent's 2" / 0 "Viveros" / 0 "7041 5360" / 0 "525570415360" /
  0 "Plan de Ayala" / 0 "Aztahuacan" / 0 "09570" en todo `dist/`.
  "Gama" aparece 3× pero NO es la clínica: 2× es la frase genérica de la
  plantilla "Materiales de Alta Gama" en `dist/tratamientos/caries.html`
  (igual que en la plantilla y en la #9) y 1× es ruido base64 dentro del
  logo inlined en `dist/index.html` (igual que en la #9).
- "Santa Teresa" 11×, "55 7159 3805" 4×, "525571593805" 6×,
  `wa.me/525571593805` 3×, "Cayetano Andrade 52" 5×, CP 09510 3×,
  burbuja WhatsApp presente, nombres genéricos de reseñas presentes
  (María G., Juan P., Ana L., etc.).
- Los 2 videos de arriba (`./video/1.mp4`, `2.mp4`), los videos de
  tratamientos y las 4 fotos de Tecnología (radiografía, cámara intraoral,
  láser, escáner) se conservan y están en `dist/`.
- Las demás demos y la plantilla NO se tocaron. Nada subido a GitHub.
  `progreso-leads.md` NO editado (lo actualiza el coordinador).

## Pendiente

- **Space: PUBLICAR con el build real de `dist/` (15 MB). NO se pudo hacer
  desde este subagente**: soy subagente genérico sin navegador en vivo y el
  namespace `artifact` aquí solo expone `restore`/`share`/`unshare`, sin
  función de creación (igual que en la #9). Lo publica el coordinador/padre
  con el MISMO método que las anteriores: nombre "Clínica Dental Santa
  Teresa", slug `clinica-dental-santa-teresa`. Tras publicarlo, verificar
  en vivo móvil y escritorio: logo terracota único en header, mapa oficial
  en Ubicación (pin y nombre de esta clínica), horario Lun–Sáb 10–19
  visible, burbuja WhatsApp, 2 videos de arriba, videos de tratamientos,
  fotos de Tecnología, carrusel, sin errores de consola ni imágenes rotas.
  Nota honesta: si en la auditoría el mapa sale en blanco porque ese
  entorno bloquea google.com, es el entorno, no un defecto de la página.
- Confirmación visual en vivo (coordinador/padre): pin/nombre en el mapa, y
  prueba de WhatsApp (55 7159 3805) en el teléfono de Jairon.
