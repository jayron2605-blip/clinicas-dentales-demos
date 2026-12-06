# Demo #3 — Clínica Dental Plaza

Copia de la plantilla genérica con solo los datos verificados de esta
clínica. Página exactamente igual que la #1 aprobada, solo cambian logo
e información específica. Base: copia de la demo #1
(`01-consultorio-dental-insurgentes-iztapalapa`, que ya es la plantilla
+ todas las correcciones aprobadas: logo imagen único en header, hero
sin logo, sin "Desarrollado por", OG con `{{URL_DEMO}}`, plugin
`moveScriptsToBody` corregido, assets genéricos) con los datos de la
#1 sustituidos por los de la #3. NO se editó la plantilla ni
`progreso-leads.md`.

## Método de investigación (sin navegador en vivo)

Soy un subagente genérico y **NO puedo abrir un navegador en vivo**:
no hubo visita visual a Google Maps ni a Facebook/Instagram.

- **Verificado por búsqueda web (`browser.search`)**: ficha de
  Clínica Dental Plaza en exa.ai (agregador de la ficha de Google
  Maps, actualizado hace 9 días): dirección, coordenadas,
  calificación 5 (1 opinión), horario, teléfono +525530243035 y un
  enlace de Facebook numérico (ver "Redes" abajo). Dos búsquedas
  independientes devolvieron los mismos datos.
- **NO verificado**: la apertura de texto de la ficha de Google Maps
  (URL de la tarea) falló — sin contenido extraíble — y la apertura
  de exa.ai devolvió HTTP 429. No se pudo confirmar visualmente en
  vivo el horario, las fotos, la descripción ni si el Facebook
  listado es realmente de la clínica. **El coordinador/padre debe
  hacer la revisión visual en vivo** (como se hizo con la #1) antes
  de darla por definitiva, sobre todo el horario (jueves cerrado es
  inusual) y el Facebook.
- **Actualización — revisión visual EN VIVO hecha 2026-12-02 22:10 CST
  (coordinador): horario CONFIRMADO exacto en Maps (Lun–Mié y Vie
  10:00–19:30, jueves cerrado, Sáb 10:00–17:00, Dom cerrado). Sin web,
  Facebook, Instagram ni email. La #3 no tiene logo real en Maps: su
  logo morado inventado queda como está, sin tocar.**
- No se contactó a la clínica. No se inició sesión en Google.

## Datos puestos (verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Clínica Dental Plaza | Tarea + exa.ai |
| Categoría | Dentista, 5 (1 opinión) | Tarea + exa.ai |
| Dirección | Manzanillo #1 esquina Circunvalación y Av. México, Col. San Sebastián Tecoloxtitla, Iztapalapa, CDMX 09520 | Tarea + exa.ai (CP 09520 y colonia San Sebastián Tecoloxtitla, de exa.ai) |
| Teléfono | 55 3024 3035 | Tarea + exa.ai (+525530243035) |
| WhatsApp | 525530243035 → wa.me/525530243035, texto "Hola. Me gustaría agendar una cita." | Tarea (dígitos dados) |
| Coordenadas | 19.3593512, -99.0207936 | Tarea (ficha de Google Maps) |
| Mapa | iframe OFICIAL de Compartir > Insertar un mapa (place ID 0x85d1fdf6af0b5f73:0x4ca704ebca0b6819): `https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d3764.2263083635603!2d-99.0207936!3d19.3593512!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fdf6af0b5f73%3A0x4ca704ebca0b6819!2sCl%C3%ADnica%20Dental%20Plaza!5e0!3m2!1sen!2smx!4v1796274462729!5m2!1sen!2smx` | Copiado de su ficha de Google Maps 2026-12-02 23:06-23:08 CST; verificado en dist/index.html (src exacto, 0 `maps?q=`) |
| Horario | Lun–Mié y Vie 10:00–19:30, Jueves cerrado, Sáb 10:00–17:00, Dom cerrado | exa.ai (ficha de Maps). ✅ **CONFIRMADO en la revisión visual EN VIVO de Google Maps 2026-12-02 22:10 CST (por el coordinador): el horario es exacto, incluido el jueves cerrado — es real, aunque sea raro. Ya no está pendiente de confirmar.** |
| Servicios | Odontología general, limpieza, diagnóstico digital, estética, rehabilitación | Los 7 tratamientos genéricos de la plantilla se conservan (Maps no lista servicios) |
| Calificación | 5 (1 opinión) | Tarea + exa.ai |
| Logo | IMAGEN inventada (regla de Jairon 2026-12-02 21:26): ver "Logo" abajo. La clínica NO tiene logo oficial visible en ninguna fuente consultada. | — |
| Reseñas | 18 genéricas con nombres comunes (María G., Juan P., etc.) de la plantilla | Plantilla (la única opinión real de Maps no se muestra) |

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: exa.ai lista `https://facebook.com/103705502143101`
  (solo un ID numérico, sin nombre de página ni confirmación de que
  sea de esta clínica). No se pudo verificar en vivo ni por apertura
  de página, así que **NO se incluyó**: 0 `facebook.com` en el dist.
  Si la revisión visual confirma que esa página es de la clínica, se
  añade entonces.
- **Instagram**: aparece `@clinica_dental_plaza` en Viralist con
  0 publicaciones, 0 seguidores y 0 seguidos — no verificable como
  cuenta de la clínica (parece una cuenta vacía). **No se incluyó**:
  0 `instagram.com` en el dist.
- **Email**: no se encontró ningún correo en ninguna fuente. Tarjeta
  de Email y línea del pie eliminadas (igual que en la #1).
- **Logo oficial**: no existe logo separado en ninguna fuente
  consultada. Se inventó uno por regla de Jairon (ver abajo).
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Sitio web propio**: no tiene (por eso es lead). URL con
  placeholder `{{URL_DEMO}}` (ver OG).
- **Doctores**: eldoctor.com.mx menciona "1 médico" sin nombre y con
  un teléfono DISTINTO (+52 552 739 1913) que contradice el de la
  tarea y exa.ai. No se usó ese teléfono ni ningún doctor: la
  plantilla no tiene sección de doctores y así se quedó.

## Logo (inventado, DISTINTO al de la #1 y a los de #2/#4)

- **Diseño**: composición horizontal, **color MORADO / VIOLETA**
  (nada de azul ni verde). Insignia cuadrada redondeada (squircle,
  no pastilla ni círculo) con degradado violeta `#7C3AED → #4C1D95`
  a la izquierda, con diente blanco y arco de sonrisa morado oscuro
  (`#4C1D95`) sobre el diente. A la derecha, nombre "Clínica
  Dental Plaza" en tipografía serif elegante (Noto Serif Bold) color
  morado oscuro `#3B0764`, y subtítulo "IZTAPALAPA • CDMX" en
  Noto Sans Bold violeta. Todo sobre tarjeta blanca rectangular de
  esquinas suaves (legible sobre el hero oscuro y sobre el header
  blanco al hacer scroll).
- **Archivos**: `src/logo.png` 1516×420 px (renderizado con PIL a 3×
  y reducido con LANCZOS, nítido), `src/logo.svg` (mismo lockup en
  vector, silueta de muela de la plantilla), `public/favicon.png`
  512×512 (insignia morada con diente + sonrisa, sin texto).
- **Uso**: UNA sola vez en pantalla — solo en el header, `h-9`
  (36 px) en móvil y `h-12` (48 px) en escritorio, a la izquierda
  (`src/App.tsx`: `src={logo}` solo 2 veces: header + menú móvil,
  que es el mismo header). Hero SIN logo: empieza directo con el
  titular "Comprometidos con tu salud y la de tu familia." Pie solo
  con nombre en texto ("Clínica Dental Plaza" /
  "CLÍNICA DENTAL • IZTAPALAPA"), sin imagen de logo.
- **Distinto a la #1**: la #1 es pastilla blanca con diente blanco
  sobre cuadro azul degradado y texto azul; la #3 es tarjeta
  rectangular blanca con insignia morada cuadrada redondeada,
  diente con arco de sonrisa y texto morado serif.

## WhatsApp

- Burbuja flotante: "¡Hola! 👋 Desde aquí puedes agendar tu cita."
  con enlace `https://wa.me/525530243035?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
  (2 apariciones: burbuja + botón flotante; 3ª aparición de
  `wa.me/525530243035` en el JSON-LD `sameAs`).
- Tarjeta de Teléfono en Ubicación muestra "☎️ 55 3024 3035" y
  "525530243035" con icono de WhatsApp.

## Vista previa al compartir por WhatsApp — Open Graph

Todo preparado (igual que la #1), verificado en `dist/index.html`:

- **Título** (`<title>`, `og:title`, `twitter:title`):
  "Clínica Dental Plaza — Iztapalapa, CDMX"
- **Descripción** (`meta description`, `og:description`,
  `twitter:description`): "Clínica dental en Iztapalapa, CDMX:
  odontología general, limpieza, diagnóstico digital, estética y
  rehabilitación. Atención personalizada en Manzanillo #1, Col. San
  Sebastián Tecoloxtitla." — servicios genéricos de la plantilla +
  ubicación verificada; nada inventado.
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`,
  1200×630 px, JPEG — fondo degradado morado con el logo inventado
  grande y centrado + "Manzanillo #1 esquina Circunvalación y Av.
  México / Col. San Sebastián Tecoloxtitla, Iztapalapa, CDMX 09520"
  + "55 3024 3035" (datos verificados). También
  `og:image:width 1200`, `height 630`, `type image/jpeg`,
  `og:image:secure_url`, `og:locale es_MX`.
- **`og:type`**: website. **`twitter:card`**: summary_large_image.
- **JSON-LD**: `Dentist` con `"image"` y `"url"`, teléfono
  `+525530243035`, dirección, geo 19.3593512 / -99.0207936 y horario
  (Lun–Mié y Vie 10:00–19:30, Sáb 10:00–17:00).
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`,
  `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image`
  usan el placeholder **`{{URL_DEMO}}`** (8 apariciones en
  `dist/index.html`, incluido un comentario en el `<head>` que lo
  explica). NO se inventó dominio ni se usó la URL del Space como
  definitiva. Se sustituye `{{URL_DEMO}}` por el dominio final
  cuando se suba al hosting.

## Sin "Desarrollado por"

Pie solo "© Clínica Dental Plaza. Todos los derechos reservados."
centrado. Verificado en `dist/index.html`: 0 "Desarrollado por",
0 "Jairon", 0 "mioptica.org".

## Verificación del build

- `npm install` + `npm run build` OK (Vite 7.2.4, 3.75 s);
  `[move-scripts-to-body] movidos 1 scripts del <head> al final
  del <body>` — el plugin corregido funciona, JS intacto.
  `dist/` = 15 MB con todos los assets (9 MP4, 7 webp de
  tratamientos, 4 fotos de Tecnología, hero).
- `dist/index.html` (ocurrencias, `grep -o`): 0 `{{` salvo los 8
  `{{URL_DEMO}}` del head; 0 "Gama" (salvo la frase genérica
  "Materiales de Alta Gama" en `tratamientos/caries.html`, que
  viene de la plantilla y no es el nombre de la clínica); 0
  teléfonos de Gama (5557440064 / 5581270542); 0 facebook.com /
  instagram.com; 0 COFEPRIS; 0 "Desarrollado por" / "Jairon" /
  "mioptica.org" / "Insurgentes" en todo `dist/` (solo la frase de
  "Alta Gama" arriba).
- Presentes en `dist/index.html`: "Clínica Dental Plaza" 11×,
  "55 3024 3035" 4×, "525530243035" 6×, "wa.me/525530243035" 3×,
  "Manzanillo #1" 7×, "San Sebastián Tecoloxtitla" 7×, "09520" 5×,
  latitud 19.3593512 2×, longitud -99.0207936 2× (JSON-LD + iframe
  de Maps), horario completo 2× (tarjeta Ubicación + pie),
  burbuja "Desde aquí puedes agendar tu cita" 1×, logo como
  data URI 1×, "CLÍNICA DENTAL • IZTAPALAPA" en el pie.
- `src/App.tsx`: `src={logo}` solo 2 veces (header + menú móvil);
  hero sin logo; pie con texto, sin `<img>` de logo; 9 videos
  referenciados (`1.mp4`, `2.mp4` + 7 de tratamientos), todos
  presentes en `dist/video/`.
- Páginas de tratamientos (`dist/tratamientos/*.html`): con nombre
  y WhatsApp nuevos, sin datos de la #1 ni de Gama.

## Space — PENDIENTE (lo hace el coordinador/padre)

**No se pudo crear el Space desde este subagente**: no tengo
herramienta para crear Spaces/artifacts (solo restore/share/
unshare) ni navegador en vivo para la verificación visual. Para
completar el paso 8:

- Crear el Space con el build real de esta copia
  (`~/workspace/clinicas-dentales/demos/03-clinica-dental-plaza/dist/`),
  nombre **"Clínica Dental Plaza"**, slug **`clinica-dental-plaza`**.
- Verificar VISUALMENTE en móvil y escritorio: logo una sola vez y
  legible (morado, 36/48 px), sin duplicar, sin tapar el titular;
  2 videos de arriba reproduciéndose; videos de tratamientos;
  fotos de Tecnología; carrusel de reseñas; sin errores de consola;
  sin imágenes rotas; sin desborde horizontal. Si algo falla,
  corregir en esta copia y reconstruir.
- La revisión visual en vivo de Google Maps también queda
  pendiente (horario con jueves cerrado y Facebook por confirmar).

## Faltante (para Jairon / la clínica)

- Logo oficial, si la clínica tiene uno (el actual es inventado por
  regla de Jairon y se cambia por el oficial cuando lo den).
- Confirmar en vivo: horario (¿de verdad cierra los jueves?),
  Facebook `facebook.com/103705502143101` (¿es su página?),
  Instagram, email, descripción/servicios reales, fotos de la
  clínica y doctores (si los quiere mostrar).
- URL definitiva del hosting para sustituir `{{URL_DEMO}}`.

## Mapa REAL (corrección 2026-12-02 23:06 CST, Jairon)

El mapa genérico por coordenadas (`google.com/maps?q=<lat>,<lng>&output=embed`) NO apuntaba a la ficha real de la clínica. Regla nueva de Jairon: en su Google Maps, Compartir > Insertar un mapa, copiar el HTML `<iframe>` oficial con `embed?pb=...` (con el place ID) y poner ESE código en la web. Aplicado en `src/App.tsx` (solo cambió el `src` y `referrerPolicy="strict-origin-when-cross-origin"`; el iframe sigue a ancho 100% del contenedor), build reconstruido y verificado en `dist/index.html` (src exacto presente, 0 `maps?q=`).
