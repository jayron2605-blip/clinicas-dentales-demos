# Demo #6 — Consultorio dental Sta Ma

Copia de la plantilla genérica (`~/workspace/clinicas-dentales/plantilla-generica/`)
con solo los datos verificados de esta clínica. Página exactamente igual,
solo cambia logo e información específica. (NO se tocaron #1-#5 ni la plantilla.)

## Datos puestos (verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Consultorio dental Sta Ma | Ficha de Google Maps (tarea) / exa.ai / directorios |
| Categoría | Dentista | Ficha de Google Maps (tarea) |
| Dirección | Av. de Las Torres Eje 6 Sur 462 B Mz42, Col. Zona Urbana Ejidal Santa María Aztahuacan, Iztapalapa, CDMX 09570 | Revisión visual en vivo de Google Maps 2026-12-02 ~23:53 CST: la colonia es "Zona Urbana Ejidal Santa María Aztahuacan" (antes en la demo "Col. Ejidos de Santa María Aztahuacan", nombre de los directorios). Calle, Mz42, Iztapalapa y CP 09570 sin cambios. Actualizada en TODOS los lugares: tarjeta de Ubicación, pie, JSON-LD, meta/og:description, misión (2×) y og-image.jpg |
| Teléfono | 55 5642 2927 | Tarea + exa.ai + monitor.com.mx + guiamexico.mx (todos coinciden) |
| WhatsApp | 525556422927 → wa.me/525556422927 | Tarea (dígitos dados) + teléfono verificado. Excel dice "Por verificar": el botón SE PONE tal cual, NO se quita |
| Coordenadas | 19.3577216, -99.0245199 | Ficha de Google Maps (tarea) + exa.ai |
| Mapa | **MAPA REAL — iframe oficial EXACTO copiado de Compartir > Insertar un mapa** (sin recortar el pb): `https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3764.287123195125!2d-99.0245199!3d19.3577216!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd455d2c34b5%3A0xb8106509c7082f8a!2sConsultorio%20dental%20Sta%20Ma!5e0!3m2!1sen!2smx!4v1796277097808!5m2!1sen!2smx` — place ID 0x85d1fd455d2c34b5:0xb8106509c7082f8a. Sustituye al iframe construido a mano con el patrón oficial (que usaba `1ses/2smx` y `4v1796274480125`). Solo cambió el `src`; clases de tamaño intactas. Verificado en `dist/index.html`: place ID exacto (codificado `%3A`) 1×, 0 `maps?q=`. | Revisión visual en vivo de Google Maps 2026-12-02 ~23:53 CST (código copiado por el coordinador/padre). Aplicado 2026-12-02 ~23:55 CST, rebuild OK. |
| Horario | SIN HORARIO en la página (tarjeta quitada, línea 🕐 del pie quitada, `openingHoursSpecification` quitado del JSON-LD) | **Confirmado en la ficha de Maps en revisión visual en vivo 2026-12-02 ~23:53 CST: la ficha NO tiene horario ("Add hours")** — el horario queda quitado como está, NO se inventa. Verificado en `dist/`: 0 "Horario"/"horario", 0 `openingHoursSpecification`. |
| Calificación | SIN rating ni opiniones (Excel: sin calificación; no se inventa nada) | Tarea (Excel Leads #6) |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (Maps/directorios no listan servicios de esta clínica) |
| Logo | **INVENTADO** (no se encontró logo real) — ver "Logo" abajo. `src/logo.png` 1516×420 px, `src/logo.svg` (mismo lockup en vector), `public/favicon.png` 512×512 (solo el diente) | Búsqueda web 2026-12-02/03 (ver "Investigación") |

## Investigación (búsqueda web + apertura de texto, 2026-12-02 ~23:35 CST)

- **browser.search** `"Consultorio dental Sta Ma" Avenida de Las Torres` → exa.ai (ficha: dirección completa + CP 09570, coords, teléfono +525556422927, email, web, Facebook) + monitor.com.mx + guiamexico.mx + guiamexican.com + hospitalesmexico.com (los 4 directorios coinciden: Ejidos de Santa María Aztahuacan, CP 09570, tel. 5556422927, registro desde julio 2010, 0-5 personas). **OJO: los directorios decían la colonia como "Ejidos de Santa María Aztahuacan", pero la revisión visual en vivo de Google Maps 2026-12-02 ~23:53 CST confirmó que la colonia en la ficha es "Zona Urbana Ejidal Santa María Aztahuacan" — ese es el nombre que usa la demo desde entonces (ver "Mapa REAL" abajo).**
- **browser.search** `Consultorio dental Sta Ma Iztapalapa horario` → mismo exa.ai + mexicopymes.com ("Sin horarios publicados") + horarios de OTRAS clínicas homónimas (no usar: "Consultorio Dental Santa Maria" de Santa María 90 con tel. 55 5634 8491 es OTRA clínica; "Dental Santa María" de San Miguel 7 también es otra).
- **browser.open de exa.ai → FALLÓ** (HTTP 429, 3 intentos; no reintentado por orden del sistema). Los datos de exa.ai se tomaron del snippet del buscador.
- **browser.open de https://cirdenteduardojuol.dmn.com.mx/ → OK**: es la web del **C. D. Eduardo Juárez Oliveros**, cuya práctica privada es el **Consultorio Santiago Acahueltepec** (Polotitlán MZ120 LT20, Santiago Acahualtepec, CP 09609, Lun–Vie 9:00–18:00) — **OTRA clínica distinta**. Por eso el email `eduardo58fe@gmail.com`, esa web y el Facebook `facebook.com/110742920663374` que exa.ai asocia a "Sta Ma" **NO se usaron**: exa.ai mezcla los datos del dentista con los del consultorio y no hay forma de verificar que pertenezcan a Sta Ma (guiamexico/monitor dicen email n/a, web n/a). Tampoco se pone al Dr. Eduardo Juárez como doctor de Sta Ma: su web lo vincula a Santiago Acahueltepec, no a Sta Ma.
- **NO se contactó a la clínica. NO se inició sesión en Google.** No hay fotos de la clínica descargables desde las fuentes consultadas; las fotos de la página son las genéricas de la plantilla (stock dental / tratamientos / Tecnología), igual que #1-#4.

## Código postal 09570 (NO 09010)

mexicopymes.com da CP **09010** para "CONSULTORIO DENTAL SANTA MARIA" en la misma dirección, pero **09570** lo confirman monitor.com.mx, guiamexico.mx, hospitalesmexico.com y exa.ai (4 fuentes contra 1), y 09570 es el CP de la Zona Urbana Ejidal Santa María Aztahuacan. La demo usa **09570**. Verificado en `dist/`: 09570 aparece 5×; 09010 no aparece.

## Horario — NO VERIFICADO EN NINGUNA FUENTE

- mexicopymes.com: "Sin horarios — Aún no hay horarios publicados".
- exa.ai solo dice "open", sin horas. Ningún directorio publica horario.
- **Confirmado en la ficha de Google Maps en revisión visual en vivo 2026-12-02 ~23:53 CST: la ficha NO tiene horario ("Add hours").**
- **NO se inventó horario.** Se quitó: tarjeta "Horario" de Ubicación (y su import `Clock`), línea `🕐 {{HORARIO}}` del pie, y `openingHoursSpecification` del JSON-LD. Verificado: 0 "Horario"/"horario" en `dist/index.html`.

## Mapa REAL + dirección confirmada (2026-12-02 ~23:53 CST)

Fuente: **revisión visual en vivo de Google Maps** (coordinador/padre). Aplicado en la demo 2026-12-02 ~23:55 CST.

- **Mapa REAL**: el iframe construido a mano con el patrón oficial se sustituyó por el **código oficial EXACTO copiado de Compartir > Insertar un mapa** (sin recortar el `pb`), solo cambió el `src` del iframe en `src/App.tsx` (~línea 1271); clases de tamaño intactas (`w-full h-full min-h-[400px] lg:min-h-[500px]`). URL nueva: `https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3764.287123195125!2d-99.0245199!3d19.3577216!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd455d2c34b5%3A0xb8106509c7082f8a!2sConsultorio%20dental%20Sta%20Ma!5e0!3m2!1sen!2smx!4v1796277097808!5m2!1sen!2smx` (antes: patrón `!1m14!1m8!1m3!1d3764.3…`, `1ses/2smx`, `4v1796274480125`). Place ID **0x85d1fd455d2c34b5:0xb8106509c7082f8a** (el mismo de antes, ahora en el código oficial).
- **Dirección confirmada en Maps**: la colonia es **"Zona Urbana Ejidal Santa María Aztahuacan"** (los directorios la daban como "Ejidos de Santa María Aztahuacan"). Dirección completa corregida: **Av. de Las Torres Eje 6 Sur 462 B Mz42, Col. Zona Urbana Ejidal Santa María Aztahuacan, Iztapalapa, CDMX 09570** — calle, Mz42, Iztapalapa y CP 09570 sin cambios. Actualizada en TODOS los lugares: `src/App.tsx` (píldora del hero, misión móvil + escritorio, tarjeta de Ubicación, pie — 5×), `index.html` (meta description, og:description, twitter:description, JSON-LD `streetAddress` — 4×), `apply_data.py` y `make_logo.py` (script de origen), y `public/og-image.jpg` regenerada con la dirección corregida. En `dist/index.html`: colonia nueva 9×, colonia vieja 0×.
- **Horario confirmado SIN horario**: la ficha de Maps NO tiene horario ("Add hours") — el horario sigue quitado (sin tarjeta, sin línea en pie, sin `openingHoursSpecification` en JSON-LD); NO se inventó horario. Verificado en `dist/`: 0 "Horario"/"horario", 0 `openingHoursSpecification`.
- **Sin enlaces en Maps**: la ficha no enlaza web, redes ni WhatsApp — no se añadió ni se quitó ninguna red. El wa.me del Excel (55 5642 2927 → wa.me/525556422927) queda tal cual, "Por verificar" (ver "WhatsApp" abajo).
- **Logo**: en Maps solo hay letrero genérico "DENTAL", sin logo real — el logo turquesa INVENTADO se queda.
- **Rebuild y verificación en `dist/` (2026-12-02 ~23:56 CST)**: `npm run build` OK (Vite 7.2.4, 4.31 s, `dist/index.html` 576.24 kB). Place ID exacto (codificado `%3A`) 1×; 0 `maps?q=`; 0 "Horario"/"horario"; colonia nueva 9× / vieja 0×; 0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org"; wa.me/525556422927 3×; "55 5642 2927" 4×; `{{URL_DEMO}}` 8× (pendiente de apuntar al hosting); videos `./video/1.mp4` y `2.mp4` + 7 de tratamientos presentes en `dist/video/`; fotos de Tecnología (`radiografia.jpg`, `camara intraoral.jpg`, `lacer.jpg`, `escaner.jpg`) presentes en `dist/imagen/`; og-image.jpg nueva en `dist/` (77,716 bytes).

## Qué NO se pudo verificar en vivo (lo hace el coordinador/padre si hace falta)

Soy subagente genérico: **NO puedo abrir un navegador en vivo**. Todo lo anterior
se verificó por búsqueda web y apertura de texto de página (browser.search /
browser.open), NO por visita visual en vivo a Google Maps. **RESUELTO por la
revisión visual en vivo del coordinador/padre 2026-12-02 ~23:53 CST (ver
"Mapa REAL" arriba): horario (NO tiene), logo (solo letrero genérico "DENTAL",
sin logo real), mapa (código oficial copiado y aplicado), dirección/colonia
("Zona Urbana Ejidal Santa María Aztahuacan") y sin enlaces en la ficha.**
Pendiente de revisión visual en vivo por el coordinador/padre: reseñas (el
Excel dice sin rating; ¿la ficha tiene opiniones?).

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: solo aparece como ID numérico `facebook.com/110742920663374` en el snippet de exa.ai, sin poder verificar que sea de esta clínica (ver arriba). Botones del pie eliminados. 0 facebook.com en `dist/index.html`.
- **Instagram**: no existe en ninguna fuente. 0 instagram.com en `dist/index.html`.
- **Email**: solo `eduardo58fe@gmail.com` en exa.ai, sin verificar y con pinta de correo personal del dentista de OTRA clínica. Sin tarjeta de Email ni línea en el pie. 0 gmail.com / 0 eduardo58fe en `dist/index.html`.
- **Sitio web propio**: no tiene (por eso es lead). `og:url`, `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image` quedan con placeholder `{{URL_DEMO}}` (ver OG).
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Doctores**: no hay doctores publicados para Sta Ma. Sección de doctores ya eliminada en la plantilla; ejemplo comentado conservado.
- **Horario**: ver arriba — quitado por completo, no inventado.
- **Servicios/precios/descripción**: Maps no lista servicios ni precios ni descripción. Se conservan los 7 tratamientos genéricos y las 18 reseñas genéricas de la plantilla (María G., Juan P., Ana L., etc.).

## Logo — INVENTADO (no se encontró logo real)

Ninguna fuente muestra un logo de esta clínica (no hay fotos de fachada/letrero
accesibles por texto). Por la regla de Jairon ("si no tiene logo inventa uno")
se creó uno profesional con PIL (`make_logo.py` en esta carpeta):

- **Icono: diente blanco** con **contorno dividido: mitad izquierda turquesa
  #14B8A6, mitad derecha teal oscuro #0F766E**, y una **sonrisa teal** dentro.
- **Texto:** "Sta Ma" grande en Noto Sans Bold — "Sta" #14B8A6, "Ma" #0F766E —
  + "CONSULTORIO DENTAL" debajo en gris oscuro #374151, con tracking.
- **Paleta TURQUESA/TEAL, distinta a las demás**: #1 azul, #2 óvalo azul/rojo,
  #3 morado, #4 diente azul/verde, #5 rosa/magenta.
- **Archivos:** `src/logo.png` 1516×420 fondo transparente (supersampleado 3× +
  LANCZOS), `src/logo.svg` (mismo lockup en vector: diente, sonrisa y textos
  con los mismos colores), `public/favicon.png` 512×512 (solo el diente, fondo transparente).
- **Una sola vez por página:** solo en el header, `h-9` (36 px) móvil / `h-12`
  (48 px) escritorio, a la izquierda, sin duplicar ni encimar. `src={logo}`
  aparece 2 veces en `src/App.tsx` (header + menú móvil, es el mismo header).
  Hero SIN logo: empieza directo con "Comprometidos con tu salud y la de tu
  familia." Pie solo con nombre en texto ("Sta Ma" / "CONSULTORIO DENTAL"),
  sin imagen de logo.
- Verificado visualmente el PNG y el OG (lectura de imagen): diente blanco con
  contorno teal y sonrisa visible, texto "Sta Ma" en los 2 teal, nítido, sin
  recortes ni solapamientos. Colores dominantes medidos: (15,118,110),
  (20,184,166), blanco y (55,65,81); 0 píxeles azules/morados/naranjas.

## WhatsApp — POR VERIFICAR (se pone tal cual)

- Burbuja flotante: "¡Hola! 👋 Desde aquí puedes agendar tu cita." (texto partido en JSX: "¡Hola! 👋 Desde aquí puedes " + "agendar tu cita" en negrita + "." — en `dist` aparecen ambas cadenas).
- Enlaces: `https://wa.me/525556422927?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.` (3× en `dist/index.html`: burbuja + botón flotante + tarjeta de Teléfono/WhatsApp en Ubicación; el número 525556422927 aparece 6× en total).
- El Excel dice "WhatsApp en Maps: Por verificar" y Jairon ya vio en #2-#4 que
  algunos números del Excel no tienen WhatsApp activo. ⚠️ **PENDIENTE: que Jairon
  compruebe en su teléfono si 55 5642 2927 tiene WhatsApp; si no existe, quitar
  el botón flotante/burbuja en esta demo (dejar solo Llamar), como quedó
  pendiente para #2-#4.**

## Vista previa al compartir por WhatsApp — Open Graph

- **Título** (`<title>`, `og:title`, `twitter:title`): "Consultorio dental Sta Ma".
- **Descripción** (`meta description`, `og:description`, `twitter:description`): "Clínica dental en Zona Urbana Ejidal Santa María Aztahuacan, Iztapalapa, CDMX: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en Av. de Las Torres Eje 6 Sur 462 B Mz42." — colonia corregida 2026-12-02 ~23:55 CST según la ficha de Maps (antes "Ejidos de Santa María Aztahuacan").
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px — logo nuevo grande y centrado sobre fondo claro/blanco + "Av. de Las Torres Eje 6 Sur 462 B Mz42, Col. Zona Urbana Ejidal / Santa María Aztahuacan, Iztapalapa, CDMX 09570 • 55 5642 2927" (dirección corregida 2026-12-02 ~23:55 CST, colonia confirmada en Maps) en 2 líneas. Regenerada con `make_logo.py` (logo y favicon byte-idénticos; solo cambió la og-image). Verificado visualmente: texto completo sin recortes ni solapamientos.
- **`og:type`**: website. **`og:locale`**: es_MX. **`twitter:card`**: summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL; teléfono +525556422927, dirección, CP 09570, geo 19.3577216 / -99.0245199. **Sin `openingHoursSpecification`** (sin horario verificado).
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`). NO se inventó dominio ni se usó la URL del Space como definitiva. Se sustituye cuando se suba al hosting.

## Sin "Desarrollado por"

- Pie solo "© [año] Consultorio dental Sta Ma. Todos los derechos reservados."
- Verificado: 0 "Desarrollado por" / 0 "Jairon" / 0 "mioptica.org" en `src/`, `index.html` y `dist/`.

## Build y verificación (2026-12-03 ~00:05 CST)

- `npm install + npm run build` OK (Vite 7.2.4, 4.46 s). `dist/` = 15 MB con assets (index.html 572 KB inlined).
- `dist/index.html` + 7 `dist/tratamientos/*.html`: **0** Gama (salvo "Materiales de Alta Gama", frase genérica de la plantilla en `caries.html`, igual que en la plantilla), 0 teléfonos de Gama, 0 placeholders `{{` salvo los 8 `{{URL_DEMO}}` del OG, 0 "Desarrollado por" / "Jairon" / "mioptica.org", 0 facebook/instagram/email no verificados, 0 `maps?q=`, 0 `../img/`, 0 "Horario".
- Mapa: place ID `0x85d1fd455d2c34b5:0xb8106509c7082f8a` exacto (1×) en el `src` del iframe; `referrerPolicy="strict-origin-when-cross-origin"`.
- WhatsApp: wa.me/525556422927 3×; teléfono "55 5642 2927" 4×; nombre 10×; dirección 7×.
- Logo: `h-9 lg:h-12` en header (1× en dist); hero sin logo grande (0 `h-40 sm:h-60`); logo inlined como data URI en dist (1× `data:image/png`); favicon.png + og-image.jpg en `dist/`; `.htaccess` copiado.
- Tratamientos: 7 páginas con nombre "Consultorio dental Sta Ma" (5× c/u) y wa.me/525556422927 (1× c/u); 0 `{{`, 0 `../img/`, rutas `imagen/*.webp`.
- Videos: `./video/1.mp4` y `./video/2.mp4` referenciados (1× c/u) y presentes en `dist/video/` junto a los 7 de tratamientos; fotos de Tecnología (`radiografia.jpg`, `camara intraoral.jpg`, `lacer.jpg`, `escaner.jpg`) presentes en `dist/imagen/`.

## Space — RE-PUBLICACIÓN PENDIENTE (la hace el coordinador/padre)

Mis herramientas de `artifact` aquí solo exponen restore/share/unshare, **sin
create** (igual que en la #4): no puedo re-publicar el Space desde este
subagente. El build real NUEVO (mapa oficial + colonia corregida) está en
`~/workspace/clinicas-dentales/demos/06-consultorio-dental-sta-ma/dist/`
— el coordinador/padre lo re-publica con el MISMO slug
**consultorio-dental-sta-ma** (nombre "Consultorio Dental Sta Ma") y verifica
en vivo móvil y escritorio (logo turquesa único en header, mapa oficial en
Ubicación, sin tarjeta de horario, burbuja WhatsApp, 2 videos de arriba,
videos de tratamientos, fotos de Tecnología, carrusel, sin errores de consola
ni imágenes rotas). Yo tampoco puedo hacer esa verificación en vivo
(subagente genérico sin navegador). Nota: si en la auditoría el mapa sale en
blanco porque ese entorno bloquea google.com, no es defecto de la demo.

## Pendiente (resumen)

1. **Space**: RE-PUBLICAR con este build nuevo (mismo slug consultorio-dental-sta-ma); verificar en vivo móvil y escritorio.
2. **Horario**: ✅ RESUELTO — la ficha de Maps NO tiene horario ("Add hours"), confirmado en vivo 2026-12-02 ~23:53 CST. Sigue sin horario.
3. **Logo real**: ✅ RESUELTO — en Maps solo hay letrero genérico "DENTAL", sin logo real; el logo turquesa inventado se queda.
4. **Mapa**: ✅ RESUELTO — código oficial EXACTO copiado de Compartir > Insertar un mapa y aplicado 2026-12-02 ~23:55 CST (place ID 0x85d1fd455d2c34b5:0xb8106509c7082f8a, verificado en `dist/`). Falta solo la confirmación visual en el Space re-publicado (pin + nombre de la clínica).
5. **WhatsApp**: Jairon comprueba en su teléfono si 55 5642 2927 tiene WhatsApp activo; si no, quitar burbuja/botón (dejar solo Llamar).
6. **URL definitiva**: sustituir `{{URL_DEMO}}` (8×) por el dominio del hosting cuando se suba.
