# Demo #5 — Smile Factory Iztapalapa

Copia de la plantilla genérica (`~/workspace/clinicas-dentales/plantilla-generica/`)
con solo los datos verificados de esta clínica. Página exactamente igual,
solo cambia logo e información específica. (NO se tocaron #1–#4 ni la plantilla.
NO se editó `progreso-leads.md`.)

## Datos puestos (verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre visible | Smile Factory Iztapalapa | Ficha de Google Maps (tarea) / exa.ai / Doctoralia |
| Nombre completo (OG/meta/título/JSON-LD) | Dentista - Clínica Dental - Smile Factory Iztapalapa | Ficha de Google Maps (tarea) |
| Categoría | Clínica dental, 5.0, 66 opiniones | Ficha de Google Maps (tarea) + exa.ai (5.0/66) |
| Dirección | No. 214, C. 10, Col. Leyes de Reforma 1a Sección, Iztapalapa, CDMX 09310 | exa.ai ("No. 214, C. 10, Leyes de Reforma 1a Sección, 09310") + Doctoralia ("Calle 10 214b, Leyes De Reforma 1Ra Sección, Iztapalapa 09310") — dos fuentes coinciden en colonia y CP |
| Teléfono | 55 3467 6722 | Excel Leads #5 (tarea) — SOLO para llamar |
| WhatsApp | 55 8643 8900 → wa.me/525586438900 | **CORREGIDO 2026-12-02 ~23:53 CST**: ficha de Google Maps (revisión visual en vivo por el coordinador) — es el WhatsApp REAL de la clínica; el 55 3467 6722 del Excel queda solo para llamar (ver "Discrepancia de teléfono") |
| Coordenadas | 19.3624413, -99.0705346 | Ficha de Google Maps (tarea) + exa.ai |
| Mapa | iframe oficial EXACTO copiado de Compartir > Insertar un mapa, place ID 0x85d1fd74ea0837df:0xe76ac7445e1ce716 (ver "Mapa REAL") | Código copiado en vivo por el coordinador 2026-12-02 ~23:53 CST |
| Horario | Lun–Mié 10:00–21:00, Jue 10:00–20:00, Vie 10:00–21:00, Sáb 9:00–14:00, Dom cerrado | **CONFIRMADO exacto en Maps (revisión visual en vivo 2026-12-02 ~23:53 CST)** — no tocar |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (los directorios solo listan "Dentista, Ortodoncista, radiología odontológica" en andymap) |
| Logo | **REAL (recreado)** — diente con brackets + "SMILE FACTORY" + "CREANDO SONRISAS" (ver "Logo") | Foto del logo en Google Maps (revisión visual en vivo por el coordinador 2026-12-02 ~23:53 CST) |
| Calificación | 5.0 (66 opiniones) | Ficha de Google Maps (tarea) + exa.ai. No se muestra en la página (igual que #1–#4) |

## Investigación (búsqueda web por texto, 2026-12-02 ~23:35 CST)

- **browser.search** "Smile Factory Iztapalapa clínica dental horario" → exa.ai
  (ficha completa: dirección + colonia + CP 09310, coords, 5.0/66, horario
  completo, "Booking: wa.me") + Doctoralia (Dr. José Rafael García Torres,
  consultorio Smile Factory, Calle 10 214b, Leyes de Reforma 1ra Sección,
  09310) + andymap/directmap (dirección, 1 foto, otro teléfono — ver
  "Discrepancia de teléfono") + eldoctor.com.mx ("Dental Factory", OTRA
  clínica en Atanasio G Sarabia 1566 — NO usar).
- **browser.search** `"Smile Factory" Iztapalapa dentista Facebook Instagram` →
  sin Facebook, sin Instagram, sin email, sin web propia para ESTA ubicación.
  Las redes que aparecen son de OTRAS "Smile Factory" (Izc: Instagram
  @smilefactoryizc + Facebook 104827965215397; Coapa: Facebook
  103395782617884; Ecatepec, Toluca, Cancún, Zapopan) — **ninguna es esta
  clínica, NO se usó nada de ahí**.
- **browser.open de la página de fotos de andymap → FALLÓ (HTTP 403)**.
  No se reintentó (la denegación no se repite). No hay logo descargable
  desde las fuentes consultadas.
- **NO se contactó a la clínica. NO se inició sesión en Google.** Las fotos
  de la página son las genéricas de la plantilla, igual que #1–#4.

## Discrepancia de teléfono — RESUELTA por revisión visual en Maps (2026-12-02 ~23:53 CST)

- Excel Leads #5: **55 3467 6722** (decía "WhatsApp en Maps: Por verificar").
- andymap y directmap mostraban **+52 55 8643 8900** para la misma ficha.
- **Resolución (revisión visual en vivo de la ficha de Google Maps, coordinador
  2026-12-02 ~23:53 CST): el WhatsApp REAL de la clínica es 55 8643 8900.**
  El 55 3467 6722 queda SOLO como teléfono para llamar.
- Aplicado 2026-12-02 ~23:55 CST: TODOS los `wa.me` pasan a
  `https://wa.me/525586438900?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
  (botón flotante, burbuja y tarjeta de Teléfono/WhatsApp en Ubicación en
  `src/App.tsx`; `sameAs` en `index.html`; las 7 subpáginas de tratamientos
  regeneradas con `node scripts/generate_pages.js`). Los números de WhatsApp
  que se muestran junto al icono (tarjeta de Ubicación y pie) también pasan a
  525586438900, y la FAQ de emergencias ahora dice línea directa 55 3467 6722
  o WhatsApp 55 8643 8900.
- **Se quedan con 55 3467 6722**: texto visible "☎️ 55 3467 6722" (tarjeta de
  Teléfono y pie), JSON-LD `telephone` +525534676722, OG (`og-image.jpg`) y
  la línea directa de la FAQ. Verificado en `dist/`: 0 `wa.me/525534676722`,
  10× `wa.me/525586438900` (3 en `index.html` + 7 subpáginas).

## Doctor encontrado — NO incluido en la página

Doctoralia lista al **Dr. José Rafael García Torres** (cédula 13632554,
Cirujano Dentista FES Iztacala UNAM, diplomado en Medicina del Sueño) con
consultorio "Smile Factory", Calle 10 214b, Leyes de Reforma 1ra Sección,
Iztapalapa 09310. La plantilla trae la sección de doctores ELIMINADA y las
demos #1–#4 no añaden doctores; por la regla "página exactamente igual,
solo cambia logo e información específica" NO se creó sección de doctores.
Queda anotado aquí por si Jairon decide añadirlo (la plantilla trae un
ejemplo comentado con el formato en `src/App.tsx`).

## Qué NO se pudo verificar en vivo (lo hace el coordinador/padre si hace falta)

Soy subagente genérico: **NO puedo abrir un navegador en vivo**. Todo lo
anterior se verificó por búsqueda web por texto (browser.search), NO por
visita visual a Google Maps — SALVO lo que el coordinador confirmó en vivo
el 2026-12-02 ~23:53 CST y ya está aplicado: **horario exacto** (no tocar),
**mapa oficial** (código copiado de Compartir > Insertar un mapa),
**logo real** (diente con brackets + texto) y **WhatsApp real 55 8643 8900**.
Pendiente de revisión visual en vivo: **colonia/CP** (dos fuentes coinciden,
pero falta el visto bueno visual) y confirmar que no haya
Facebook/Instagram/email enlazados en la ficha. El intento de instalar
Chromium headless local para verificar el render pidió aprobación en demos
anteriores y no se respondió a tiempo — **NO reintentarlo sin que el usuario
lo pida**.

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: no existe para esta ubicación. Botones del pie eliminados. 0 facebook.com en `dist/index.html`.
- **Instagram**: igual, no existe. 0 instagram.com en `dist/index.html`.
- **Email**: ningún correo encontrado. Sin tarjeta de Email ni línea en el pie.
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Sitio web propio**: no tiene (por eso es lead). `og:url`, `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image` quedan con placeholder `{{URL_DEMO}}` (ver OG).
- **Servicios/precios/descripción/doctores**: no hay servicios, precios ni descripción publicados (salvo "Dentista, Ortodoncista, radiología odontológica" en andymap). Se conservan los 7 tratamientos genéricos y las 18 reseñas genéricas de la plantilla.

## Logo — REAL (recreado del logo en Google Maps, 2026-12-02 ~23:53 CST)

La revisión visual en vivo de las fotos de Google Maps (coordinador
2026-12-02 ~23:53 CST) confirmó que SÍ hay logo real: **un diente con
brackets de ortodoncia y el texto "SMILE FACTORY CREANDO SONRISAS"**.
El logo rosa/magenta INVENTADO quedó sustituido en `src/logo.png`,
`src/logo.svg`, `public/favicon.png` y `public/og-image.jpg`.

- **Diseño:** pastilla blanca con insignia cuadrada redondeada en degradado
  **naranja coral #F97316 → #EA580C**, diente blanco con brackets metálicos
  (alambre gris + 3 brackets con ligadura naranja), texto **"SMILE FACTORY"**
  ("SMILE" naranja #EA580C, "FACTORY" pizarra #1E293B) +
  "CREANDO SONRISAS" en gris #64748b. Distinto a #1 azul, #2 óvalo
  azul/rojo, #3 morado, #4 azul/verde, #6 turquesa, #7 rosa D-cepillo,
  #8 azul marino/dorado y #9 esmeralda.
- **⚠️ Colores exactos NO verificables por texto:** solo el diseño está
  confirmado (diente con brackets + texto); los tonos exactos del logo real
  no se pudieron verificar y esta paleta naranja coral + pizarra es una
  recreación limpia. Si la clínica pasa su logo original, se sustituye.
- **Archivos:** `src/logo.png` 1516×420 fondo transparente, `src/logo.svg`
  (mismo lockup en vector), `public/favicon.png` 512×512 (solo la insignia
  naranja con el diente y los brackets), script `make_logo_real.py` (PIL,
  supersampleado 3× + LANCZOS; `make_logo.py` queda como registro de la
  versión inventada rosa/magenta). Regenerado `public/og-image.jpg`
  (1200×630) con el logo nuevo + dirección + teléfono 55 3467 6722.
- **Una sola vez por página:** solo en el header, `h-9` (36 px) móvil /
  `h-12` (48 px) escritorio, sin duplicar ni encimar. `src={logo}` aparece
  2 veces en `src/App.tsx` (header + menú móvil, es el mismo header).
  Hero SIN logo: empieza directo con "Comprometidos con tu salud y la de tu
  familia." Pie solo con nombre en texto ("Smile Factory Iztapalapa" /
  "CLÍNICA DENTAL"), sin imagen de logo.
- Verificado visualmente el PNG, el favicon y el OG (lectura de imagen):
  diente blanco con alambre y 3 brackets bien visibles, texto
  "SMILE FACTORY" con los 2 colores, "CREANDO SONRISAS" legible, nítido,
  sin recortes ni solapamientos. 0 `#EC4899` (rosa viejo) en `dist/index.html`.
## Mapa REAL — código oficial copiado de Compartir > Insertar un mapa (2026-12-02 ~23:53 CST)

El `src` del iframe en `src/App.tsx` (~línea 1279) se sustituyó SOLO por el
código oficial EXACTO copiado en vivo por el coordinador de Compartir >
Insertar un mapa de su ficha de Google Maps (sin recortar el `pb`, aunque
el centro difiera levemente del construido a mano). Clases de tamaño
intactas (`w-full h-full min-h-[400px] lg:min-h-[500px]`).

`https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3764.1566668764954!2d-99.070549!3d19.3623679!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd74ea0837df%3A0xe76ac7445e1ce716!2sDentista%20-%20Cl%C3%ADnica%20Dental%20-%20Smile%20Factory%20Iztapalapa!5e0!3m2!1sen!2smx!4v1796277063979!5m2!1sen!2smx`

- Place ID: **0x85d1fd74ea0837df:0xe76ac7445e1ce716** (el mismo; presente en
  `dist/` codificado `%3A`). Centro oficial 19.3623679, -99.070549 (el
  construido a mano usaba 19.3624413, -99.0705346 del Excel) y nombre
  completo de la ficha "Dentista - Clínica Dental - Smile Factory
  Iztapalapa".
- NUNCA el genérico `maps?q=lat,lng`. Verificado en todo `dist/`: place ID
  presente y 0 `maps?q=`.
- Nota honesta: si en la auditoría del Space el mapa sale en blanco es
  porque ese entorno bloquea google.com, no un defecto; el `src` verificado
  en `dist/` es lo que manda.

## WhatsApp — CORREGIDO al número real (2026-12-02 ~23:53 CST)

- Burbuja flotante: "¡Hola! 👋 Desde aquí puedes agendar tu cita." (texto
  partido en JSX: "¡Hola! 👋 Desde aquí puedes " + "agendar tu cita" en
  negrita + "." — en `dist` aparecen ambas cadenas).
- Enlaces: `https://wa.me/525586438900?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
  (3× en `dist/index.html`: burbuja + botón flotante + `sameAs` del JSON-LD;
  7× más en las subpáginas de tratamientos; el número 525586438900 aparece
  12× en total en `dist/`). El teléfono para llamar sigue siendo
  55 3467 6722 (visible "☎️ 55 3467 6722", JSON-LD `telephone`
  +525534676722, OG y FAQ línea directa).
- Fuente: revisión visual en vivo de la ficha de Google Maps (coordinador
  2026-12-02 ~23:53 CST). Ver "Discrepancia de teléfono" arriba.
- El wa.me solo abre el chat si el número tiene WhatsApp activo; eso solo
  lo comprueba la app de verdad (la página web "Chat on WhatsApp" NO
  confirma registro). Si Jairon comprueba en su teléfono que no existe,
  se quita el botón y se deja solo Llamar.

## Vista previa al compartir por WhatsApp — Open Graph

- **Título** (`<title>`, `og:title`, `twitter:title`): "Dentista - Clínica Dental - Smile Factory Iztapalapa" (nombre completo).
- **Descripción** (`meta description`, `og:description`, `twitter:description`): "Clínica dental en Leyes de Reforma 1a Sección, Iztapalapa, CDMX: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en No. 214, C. 10."
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px — logo nuevo (diente con brackets, naranja coral) grande y centrado sobre fondo claro + "No. 214, C. 10, Col. Leyes de Reforma 1a Sección," / "Iztapalapa, CDMX 09310 • 55 3467 6722" (datos verificados) en 2 líneas. Verificado visualmente.
- **`og:type`**: website. **`og:locale`**: es_MX. **`twitter:card`**: summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL; teléfono +525534676722, dirección, CP 09310, geo 19.3624413 / -99.0705346, horario Lun–Mié y Vie 10:00–21:00, Jue 10:00–20:00, Sáb 09:00–14:00.
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`). NO se inventó dominio ni se usó la URL del Space como definitiva. Se sustituye cuando se suba al hosting.

## Sin "Desarrollado por"

Pie solo: "© {año} Smile Factory Iztapalapa. Todos los derechos reservados."
centrado. Verificado en `dist/index.html`: 0 "Desarrollado por", 0 "Jairon",
0 "mioptica.org".

## Corrección aplicada a la copia (subpáginas de tratamientos)

Las 7 subpáginas `public/tratamientos/*.html` venían copiadas de la #4 con
su nombre y su WhatsApp (G dental, wa.me/525522371567). Se corrigieron
regenerándolas con `node scripts/generate_pages.js` tras sustituir en el
generador: nombre → "Smile Factory Iztapalapa" (35× en total) y wa.me →
525534676722 (7×). La plantilla genérica ya viene limpia (placeholders),
así que no se tocó.
- **Corrección 2026-12-02 ~23:55 CST (WhatsApp real):** wa.me en el
  generador → 525586438900 y regeneradas las 7: 0 `wa.me/525534676722` y
  7× `wa.me/525586438900` en `dist/tratamientos/`.

## Verificación del build (local, 2026-12-02 ~23:55 CST — tras mapa oficial + logo real + WhatsApp)

- `npm run build` OK; `dist/index.html` 571.71 kB (gzip 208.31 kB). Plugin `moveScriptsToBody` movió 1 script al final del `<body>`.
- En TODO `dist/` (grep recursivo, no solo `index.html`): place ID exacto
  `0x85d1fd74ea0837df:0xe76ac7445e1ce716` presente 1× (codificado `%3A` en
  el `src` oficial con `4v1796277063979` y nombre completo "Dentista -
  Clínica Dental - Smile Factory Iztapalapa"), 0 `maps?q=`,
  0 `wa.me/525534676722`, 10× `wa.me/525586438900` (3 en `index.html`:
  burbuja + botón flotante + `sameAs` JSON-LD; 1 en cada una de las 7
  subpáginas), 12× `525586438900` en total (10 wa.me + 2 números mostrados
  junto al icono de WhatsApp), 0 "Desarrollado por", 0 "Jairon",
  0 "mioptica.org", 0 `#EC4899` (rosa viejo del logo inventado).
- Teléfono visible para llamar sigue siendo **55 3467 6722** (3× en `dist/`:
  tarjeta de Teléfono, pie y línea directa de la FAQ) + JSON-LD
  `telephone` +525534676722 (1×, único `525534676722` que queda en `dist/`).
  WhatsApp visible **55 8643 8900** 1× (FAQ) + 525586438900 2× (Ubicación y pie).
- `dist/index.html`: 0 "Gama" (salvo "Materiales de Alta Gama" en
  `tratamientos/caries.html`, frase genérica de la plantilla, no la clínica),
  0 teléfonos de Gama (5557440064 / 5581270542), 0 facebook.com,
  0 instagram.com, 0 COFEPRIS, 0 "G dental", 0 "55 2237 1567",
  0 "Jesús Morales", 0 `../img/`. Los 8 `{{` que hay son solo `{{URL_DEMO}}`
  (placeholder previsto). El único `{{...}}` que queda en `src/App.tsx` es
  el ejemplo COMENTADO de doctores de la plantilla (líneas 150–152), igual
  que en #4.
- Presentes: "Smile Factory Iztapalapa" 11×, "Lunes a Miércoles de 10:00 a
  21:00" 2×, "Sábado de 9:00 a 14:00" 2×, "María G." (reseñas genéricas),
  mapa embed oficial con place ID, logo nuevo como data URI 1× en
  `index.html`, 9 referencias `video/*.mp4` (1.mp4, 2.mp4 + 7 de
  tratamientos) con sus archivos en `dist/video/`, 12 imágenes en
  `dist/imagen/` (7 tratamientos + 4 Tecnología + thumbnails).
- `src/App.tsx`: `src={logo}` 2× (header + menú móvil); bloque del logo del
  hero eliminado; pie con texto, sin `<img>` de logo. Logo solo en header
  `h-9` móvil / `h-12` escritorio. Clases del iframe del mapa intactas.
- `dist/tratamientos/`: 7 archivos, 0 datos de la #4; 35× "Smile Factory
  Iztapalapa", 7× 525586438900.
- `dist/` total: 15 MB (assets completos con MP4). `dist/favicon.png` y
  `dist/og-image.jpg` con MD5 idéntico a `public/` (logo nuevo).
- Logo verificado visualmente (lectura de imagen): `src/logo.png` diente
  blanco con alambre y 3 brackets sobre insignia naranja coral, "SMILE
  FACTORY" naranja/pizarra, "CREANDO SONRISAS" legible, sin recortes;
  `public/favicon.png` solo la insignia; `public/og-image.jpg` fondo claro
  con logo nuevo + dirección + teléfono 55 3467 6722.

## Space — EXISTE (slug smile-factory-iztapalapa), PENDIENTE DE RE-PUBLICAR POR EL COORDINADOR/PADRE

- **NO se re-publicó el Space desde este subagente**: como subagente
  genérico no puedo operar el navegador en vivo ni publicar Spaces. El
  coordinador debe re-publicar el Space con el MISMO slug
  `smile-factory-iztapalapa` usando el build REAL de `dist/` de esta copia
  (no una recreación), con los 3 cambios de 2026-12-02 ~23:53 CST: mapa
  oficial, logo real y WhatsApp corregido.
- **Verificación visual del Space pendiente** (móvil y escritorio, en vivo,
  por el coordinador): logo nuevo una sola vez en header y legible, mapa
  oficial en Ubicación, burbuja WhatsApp con el número nuevo, 2 videos de
  arriba reproduciéndose, videos de tratamientos, fotos de Tecnología,
  carrusel de reseñas, sin errores de consola, sin imágenes rotas, sin
  desborde horizontal. Nota: si el mapa sale en blanco en la auditoría es
  porque ese entorno bloquea google.com (no es defecto); el `src`
  verificado en `dist/` es lo que manda.
- Carpeta de la copia: `~/workspace/clinicas-dentales/demos/05-smile-factory-iztapalapa/` (con `dist/` ya compilado y verificado).

## Faltante (para Jairon / la clínica)

- WhatsApp: el número real ya quedó puesto (55 8643 8900, ver arriba); solo
  falta que Jairon confirme en su teléfono que abre el chat.
- Logo real: recreado del de Maps; si la clínica pasa su logo original (con
  sus colores exactos), se sustituye. Email, Facebook e Instagram: no se
  encontraron en ninguna fuente pública; solo confirmar con la clínica si
  los tuviera.
- Servicios/precios/descripción reales, fotos reales de la clínica y si quieren añadir al Dr. José Rafael García Torres.
