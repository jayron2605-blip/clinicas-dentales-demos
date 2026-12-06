# Demo #1 — Consultorio médico y Dental Insurgentes Suc Iztapalapa

Copia de la plantilla genérica (`~/workspace/clinicas-dentales/plantilla-generica/`)
con solo los datos verificados de esta clínica. Página exactamente igual,
solo cambia logo e información específica.

## Datos puestos (verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Consultorio médico y Dental Insurgentes Suc Iztapalapa | Ficha de Google Maps (tarea) / exa.ai |
| También aparece como | Insurgentes Medical Group Iztapalapa | exa.ai / mexicodentistas.com |
| Dirección | Reforma LT 4, Col. Reforma Política, Iztapalapa, CDMX 09730 | Maps: "Reforma, Reforma Política, Iztapalapa, 09730 CDMX"; LT 4 confirmado por Places (street_address "Reforma LT 4") y exa.ai. "Mz. 66" solo venía de exa.ai y se quitó. |
| Teléfono | 55 6747 8316 | Tarea + Maps visual + Places |
| WhatsApp | 525567478316 → wa.me/525567478316; también existe wa.me/message/6IGUNKCSKVARK1 (enlace de la ficha) | Tarea + revisión visual de Maps |
| Coordenadas | 19.3377435, -99.0322192 | Ficha de Google Maps (tarea) |
| Mapa | iframe OFICIAL de Compartir > Insertar un mapa (place ID 0x85ce03b751363ddb:0xb867c8768069795e): `https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3764.7248239842856!2d-99.0322192!3d19.337743500000002!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85ce03b751363ddb%3A0xb867c8768069795e!2sConsultorio%20m%C3%A9dico%20y%20Dental%20Insurgentes%20Suc%20Iztapalapa!5e0!3m2!1sen!2smx!4v1796274428201!5m2!1sen!2smx` | Copiado de su ficha de Google Maps 2026-12-02 23:06-23:08 CST; verificado en dist/index.html (src exacto, 0 `maps?q=`) |
| Horario | Lun–Vie 9:00–22:00, Sáb 8:00–22:00, Dom cerrado | **Revisión visual de Google Maps 2026-12-02** (corrige el horario de exa.ai que se usó al inicio) |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | mexicodentistas.com (los 7 tratamientos de la plantilla se conservan) |
| Calificación | 4.5 (113 opiniones) según Excel; 4.8 (91) en exa.ai/mexicodentistas | Se usa la del Excel (4.5, 113) — no se muestra en la página |
| Logo | IMAGEN inventada (regla nueva de Jairon 2026-12-02 21:26, ver abajo): `src/logo.png` 1516×420 px — pastilla blanca redondeada con icono de diente blanco sobre cuadro azul degradado (dental-600 → dental-900) + "Dental Insurgentes" en azul oscuro + "CONSULTORIO MÉDICO • IZTAPALAPA" en azul. También `src/logo.svg`. Favicon nuevo: diente blanco sobre cuadro azul (`public/favicon.png`). La clínica NO tiene logo oficial (Maps visual + Places sin galería); el logo es inventado, solo eso, nada más inventado. Foto principal de Maps: foto dental (manos con alineador, ago 2026, crédito "Consultorio Médico y Dental RV"); 16 fotos en total (interior pared turquesa, sala de espera, consultorio). No se pudo ver el set completo sin iniciar sesión en Google (no se inició sesión). |
| Accesibilidad | Entrada accesible para silla de ruedas | Revisión visual de Maps |
| Reseñas | 4.5 con 113 opiniones; destacan trato amable, explican procedimientos, puntualidad, limpieza | Revisión visual de Maps (una primera carga mostró 4.8/60, no usar) |
| Crédito pie | Desarrollado por Jairon (mioptica.org) | Plantilla |

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: NO existe según la revisión visual de Google Maps 2026-12-02. Botones del pie eliminados. (Nota: Places listaba un enlace fb_page para esta ficha, pero la revisión visual manda: no hay Facebook.)
- **Instagram**: NO existe según la revisión visual de Google Maps. Solo existe una página de ubicación de Instagram, que no es cuenta de la clínica. Botones del pie eliminados.
- **Email**: no se encontró ningún correo (Maps visual + búsquedas). Tarjeta de Email en Ubicación y línea del pie eliminadas.
- **Logo oficial**: no existe logo separado (Maps visual + Places sin galería). **NUEVA REGLA de Jairon 2026-12-02 21:26: si la clínica no tiene logo, SE INVENTA uno** — se creó una imagen de logo profesional con su nombre (ver "Corrección 21:26" abajo). Solo el logo es inventado; teléfono, dirección, horario y redes siguen siendo solo datos verificados.
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Sitio web propio**: no tiene (por eso es lead). Metas og:url, canonical y og:image eliminadas.
- **Servicios/precios/descripción**: Maps no lista servicios ni precios ni descripción. Se conservan los 7 tratamientos genéricos de la plantilla.

## Correcciones aplicadas a la plantilla en esta copia

- `wa.me/52{{WHATSAPP}}` → `wa.me/{{WHATSAPP}}` (con el número completo 525567478316; la forma anterior duplicaba el 52).
- Logo: `src/logo.png` es ahora el wordmark de texto; se importa en `App.tsx` y Vite lo incrusta como data URI.
- Hero (`hero-desktop.webp`, `hero-mobile.webp`, `hero-custom.jpg`): la foto traía el letrero "Dental Gama — Clínica Dental" impreso en el vidrio; se lavó esa zona con desenfoque (verificado visualmente, ya no se lee nada).
- Favicon: cuadrado azul con "D" (texto); el original era de Gama.
- Assets genéricos descargados del repo original dental-gama (sin recomprimir): 7 webp de tratamientos, 9 miniaturas, 4 fotos de Tecnología, hero, 9 MP4 (2 de arriba + 7 de tratamientos).

## Corrección 2026-12-02 21:26 — logo duplicado y gigante (queja de Jairon, con razón)

**Problema (captura de Jairon `workspace/user/files/1000111626_0_cs28.jpg`):** el logo anterior era solo texto azul sin icono (`src/logo.png` viejo) y se renderizaba 4 veces: header a 60/80 px con `scale-110`, menú móvil, hero a 160/240 px con glow, y pie. En móvil se veían DOS "Dental Insurgentes" gigantes a la vez (header transparente sobre la foto oscura + hero) y tapaban el titular.

**Arreglo aplicado:**
- Logo IMAGEN nuevo (`src/logo.png` 1516×420, generado con PIL, supersampleado 3× + LANCZOS, nítido): pastilla blanca redondeada (legible sobre la foto oscura del hero y sobre el header blanco al hacer scroll) con icono de diente blanco + sonrisa celeste sobre cuadro azul degradado, "Dental Insurgentes" en azul oscuro (Noto Sans Bold) y "CONSULTORIO MÉDICO • IZTAPALAPA" en azul. También `src/logo.svg` (mismo lockup en vector) y favicon nuevo con el diente (`public/favicon.png`, reemplaza el cuadrado con "D").
- Logo UNA sola vez en pantalla: solo en el header, `h-9` (36 px) en móvil y `h-12` (48 px) en escritorio, sin escalados ni `clipPath`. En el menú móvil abierto el mismo logo del header aparece en la barra del menú (es el mismo header, no una segunda aparición simultánea).
- Hero: bloque del logo eliminado por completo; el hero empieza directo con el titular "Comprometidos con tu salud y la de tu familia." + párrafo.
- Pie: imagen de logo eliminada; solo nombre en texto blanco + subtítulo azul claro.
- **NUEVA REGLA para futuras demos (Jairon 2026-12-02 21:26, manda sobre lo anterior): si una clínica NO tiene logo, INVENTAR uno como imagen profesional con su nombre (icono + tipografía limpia), una sola vez en el header, tamaño correcto. Nunca texto suelto duplicado ni gigante.**

## Verificación (build local, tras la corrección 21:26)

- `npm run build` OK; `dist/` 15 MB con todos los assets.
- `dist/index.html`: 0 `{{`, 0 "Gama", 0 teléfonos de Gama, 0 facebook.com / instagram.com, 0 COFEPRIS.
- Presentes: nombre, teléfono 55 6747 8316 (4×), wa.me/525567478316 (3×), dirección, coordenadas, horario "Lunes a Viernes de 9:00 a 22:00, Sábado de 8:00 a 22:00, Domingo cerrado" (Ubicación + pie), María G., burbuja "Desde aquí puedes agendar tu cita", "Desarrollado por Jairon".
- `src/App.tsx`: `src={logo}` solo 2 veces (header + menú móvil, mismo header); el bloque del logo del hero eliminado; pie con texto, sin `<img>` de logo.
- Space actualizado con esta misma copia corregida (mismo slug `consultorio-dental-insurgentes-iztapalapa`, edit v2, pendiente verificación visual del build del Space en móvil y escritorio).

## Vista previa al compartir por WhatsApp — Open Graph (Jairon 2026-12-02 21:30)

Todo preparado para que al compartir el enlace por WhatsApp se vea bien (título, descripción y logo). Verificado en `dist/index.html` tras `npm run build`:

- **Título** (`<title>`, `og:title`, `twitter:title`): "Dental Insurgentes — Consultorio Médico • Iztapalapa"
- **Descripción** (`meta description`, `og:description`, `twitter:description`): "Clínica dental en Iztapalapa, CDMX: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en Reforma, Col. Reforma Política." — servicios de mexicodentistas.com, ubicación verificada en Maps; sin datos inventados.
- **Imagen de vista previa** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px, JPEG — el logo nuevo inventado grande y centrado + "Reforma LT 4, Col. Reforma Política, Iztapalapa, CDMX" + "55 6747 8316" (datos verificados). También `og:image:width 1200`, `height 630`, `type image/jpeg`, `og:image:secure_url`, `og:locale es_MX`.
- **`og:type`**: website. **`twitter:card`**: summary_large_image.
- **JSON-LD**: con `"image"` y `"url"` apuntando a la misma imagen/URL.
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`, incluido un comentario en el `<head>` que lo explica). La URL definitiva NO se conoce todavía: se sustituye `{{URL_DEMO}}` por el dominio final cuando la demo se suba al hosting (flujo: Jairon lo sube a GitHub cuando diga → él la sube compilada en `dist` a su hosting → outreach). NO se inventó dominio ni se usó la URL del Space como definitiva. Sin dominio real, WhatsApp no puede resolver `og:image`; con el dominio puesto, la vista previa sale con título, descripción y logo. Solo hay que sustituir ese valor.
- **Plantilla**: `plantilla-generica/index.html` ya trae el bloque OG con su placeholder `{{SITIO_WEB}}`; se actualizó su descripción al mismo formato real (servicios + `{{CIUDAD}}`, `{{ESTADO}}`, `{{DIRECCION}}`) y el README anota que `public/og-image.jpg` (1200×630) se genera por clínica a partir de su logo.
- **Space**: el añadido OG se mandó con `send_input` al build v2 en curso del Space (mismo slug); pendiente confirmar en el handoff de v2 que quedó incluido — si no entró, hace falta un edit de seguimiento solo con esto.

## Crédito "Desarrollado por" ELIMINADO (Jairon 2026-12-02 21:35)

- Por orden de Jairon: **nada de "Desarrollado por Jairon" en el pie, ni en esta demo ni en ninguna otra copia**. Se quitó por completo el texto y el enlace a mioptica.org del pie (`src/App.tsx`, barra inferior del footer). La barra quedó con solo el © + nombre de la clínica, centrada (`justify-center`), sin hueco feo.
- Verificado en `dist/index.html` tras `npm run build`: 0 "Desarrollado por", 0 "Jairon", 0 "mioptica.org". (Ojo: antes había 2 "Jairon" en el dist — uno en el pie y otro en un comentario del `<head>` sobre la URL pendiente — los dos se quitaron.)
- Lo mismo se hizo en la plantilla genérica: eliminado el placeholder `{{DESARROLLADO_POR}}` / `{{SITIO_DESARROLLADOR}}` y toda la línea del pie, `npm run build` OK, `dist/` sin rastro (0 "Desarrollado por", 0 `{{DESARROLLADO_POR}}`, 0 "Jairon", 0 "mioptica.org"). Anotado en el README de la plantilla (tabla de placeholders tachada) y en el README de esta demo.
- El resto sigue igual: logo imagen único en header, OG preparado con `{{URL_DEMO}}`, teléfono, WhatsApp, horario y videos intactos.

## Faltante (para Jairon / la clínica)

- Logo oficial, si la clínica tiene uno (en Maps no hay logo separado; el actual es inventado por regla de Jairon y se cambia por el oficial cuando lo den).
- Email, Facebook e Instagram: según Maps no existen; solo confirmar con la clínica si los tuviera.
- Horario ya verificado en Maps (Lun–Vie 9:00–22:00, Sáb 8:00–22:00, Dom cerrado).

## Mapa REAL (corrección 2026-12-02 23:06 CST, Jairon)

El mapa genérico por coordenadas (`google.com/maps?q=<lat>,<lng>&output=embed`) NO apuntaba a la ficha real de la clínica. Regla nueva de Jairon: en su Google Maps, Compartir > Insertar un mapa, copiar el HTML `<iframe>` oficial con `embed?pb=...` (con el place ID) y poner ESE código en la web. Aplicado en `src/App.tsx` (solo cambió el `src` y `referrerPolicy="strict-origin-when-cross-origin"`; el iframe sigue a ancho 100% del contenedor), build reconstruido y verificado en `dist/index.html` (src exacto presente, 0 `maps?q=`).
