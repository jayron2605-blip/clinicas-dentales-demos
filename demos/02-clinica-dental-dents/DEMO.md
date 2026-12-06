# Demo #2 — Clinica Dental Dent's

Copia de la plantilla genérica (`~/workspace/clinicas-dentales/plantilla-generica/`)
con solo los datos verificados de esta clínica. Página exactamente igual,
solo cambia logo e información específica. Igual que la #1 aprobada.

> **Método de investigación (importante):** soy un subagente genérico y NO
> puedo abrir un navegador en vivo. Todo lo de abajo se verificó con
> `browser.search` / `browser.open` (texto de página) — NO hubo revisión
> visual en vivo de Google Maps ni de Facebook. El coordinador/padre debe
> hacer la revisión visual en vivo si hace falta (igual que se hizo con la
> #1). No se inició sesión en Google ni se contactó a la clínica.
>
> **Actualización 2026-12-02 22:10 CST (coordinador, revisión visual EN
> VIVO de Google Maps):** la foto principal de Maps (fachada) SÍ muestra
> el logo real, los servicios pintados en la fachada y el horario. Con
> eso se sustituyó el logo inventado por el logo REAL recreado y se
> corrigieron los servicios; el horario quedó CONFIRMADO en vivo (ver
> "Logo (REAL)" y "Conflicto de horario").

## Datos puestos (verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Clinica Dental Dent's | Tarea + ficha de Google Maps + exa.ai + santamariaaztahuacan.com |
| Categoría | Dentista, 4.7 (15 opiniones) | Tarea + exa.ai ("Rating: 4.7 out of 5 from 15 reviews"). No se muestra en la página (igual que la #1) |
| Dirección | Viveros 5, Sta. María Aztahuacan, Iztapalapa, CDMX 09500 | santamariaaztahuacan.com/clinica-dental-dents/ (abierta con browser.open 2026-12-03): "Viveros 5, Sta María Aztahuacan, Iztapalapa, 09500 Ciudad de México, CDMX, México"; exa.ai coincide ("Viveros 5, Santa María Aztahuacan, 09500") |
| Teléfono | 55 1546 8480 | Tarea + santamariaaztahuacan.com + exa.ai (+525515468480) + yoys.mx |
| WhatsApp | 525515468480 → wa.me/525515468480 | Tarea (dígitos dados) + teléfono verificado arriba |
| Coordenadas | 19.353815, -99.0261538 | Tarea (ficha de Google Maps) + exa.ai (19.353815, -99.026154) |
| Mapa | iframe OFICIAL de Compartir > Insertar un mapa (place ID 0x85d1fd5afbc60a41:0x9a7cf8ff23e62201): `https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d3764.3540861688425!2d-99.0261538!3d19.353815!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd5afbc60a41%3A0x9a7cf8ff23e62201!2sClinica%20Dental%20Dent%27s!5e0!3m2!1sen!2smx!4v1796274445241!5m2!1sen!2smx` | Copiado de su ficha de Google Maps 2026-12-02 23:06-23:08 CST; verificado en dist/index.html (src exacto, 0 `maps?q=`) |
| Horario | Lun, Mié y Vie 10:00–14:00 y 16:00–20:00; Mar, Jue, Sáb y Dom cerrado | santamariaaztahuacan.com (abierta con browser.open, publicada 2026-08-31): lunes/miércoles/viernes 10:00–14:00 y 16:00–20:00, martes/jueves/sábado/domingo cerrado. exa.ai coincide en las mañanas (10 AM–2 PM Lun/Mié/Vie) y en Mar/Jue/Sáb/Dom cerrado (su tabla no muestra el turno de tarde). Ver "Conflicto de horario" abajo |
| Servicios | Odontología preventiva, ortodoncia, cirugía bucal, blanqueamiento, implantes, prótesis | Pintados en la fachada de la clínica — verificados en la foto principal de Google Maps en revisión visual en vivo por el coordinador, 2026-12-02 22:10 CST. Los 7 tratamientos genéricos de la plantilla se conservan; la descripción (meta/og/twitter) usa estos 6 servicios reales |
| Logo | **REAL recreado** (ver "Logo (REAL)" abajo): óvalo con "Dent'S" azul y rojo + diente. Fuente: foto principal de Google Maps (fachada), revisión visual en vivo del coordinador 2026-12-02 22:10 CST | Sustituyó al logo inventado verde esmeralda el 2026-12-02 ~22:15 CST, por la regla de Jairon ("busca su logo y ponlo") |
| Reseñas | 4.7 con 15 opiniones | exa.ai / tarea (Excel). Sin detalle de reseñas verificado; se usan los 18 testimonios genéricos de la plantilla |
| Crédito pie | Nada de "Desarrollado por" (regla de Jairon 2026-12-02 21:35) | Pie solo "© Clinica Dental Dent's. Todos los derechos reservados." centrado |

## Conflicto de horario (decisión tomada)

Tres fuentes dan horarios distintos:

- **santamariaaztahuacan.com** (directorio del pueblo, copia de la ficha de
  Google, publicada 2026-08-31): Lun/Mié/Vie 10:00–14:00 **y 16:00–20:00**;
  Mar/Jue/Sáb/Dom cerrado.
- **exa.ai** (ficha del lugar, actualizada hace 7 días): Lun/Mié/Vie
  10:00–14:00; Mar/Jue/Sáb/Dom cerrado. No lista turno de tarde (sus tablas
  suelen mostrar solo el primer intervalo).
- **yoys.mx** (directorio, fecha desconocida): Lun–Vie 10:00–14:00,
  Sáb 09:00–16:00. No coincide con ninguna de las otras dos.

Se usó el de **santamariaaztahuacan.com**: es el único completo (dos
turnos), coincide con exa.ai en mañanas y días cerrados, y es el que
reproduce la ficha de Google. El de yoys.mx se descartó por contradecir a
las otras dos. **✅ CONFIRMADO en vivo en Google Maps por el coordinador
el 2026-12-02 22:10 CST: Lun/Mié/Vie 10:00–14:00 y 16:00–20:00,
Mar/Jue/Sáb/Dom cerrado — EXACTO, sin corregir. Ya no está pendiente.**

## Datos NO encontrados → quitados de la copia (nada en blanco)

- **Facebook**: exa.ai lista un enlace `https://facebook.com/1547835488834791`
  (ID numérico, sin nombre visible). **NO se puso en la página**: al abrirlo
  con browser.open devolvió "No public profile data is available… the
  account may not exist, be unavailable, or be hidden from logged-out
  viewers". No se pudo verificar que esa página sea de esta clínica ni que
  esté activa, así que no se incluye (poner un Facebook equivocado es peor
  que no ponerlo). Botones del pie eliminados. **Pendiente: verificar en
  vivo si ese ID es la página de la clínica; si sí, agregarla.**
- **Instagram**: no se encontró ninguna cuenta en ninguna búsqueda.
  Botones del pie eliminados.
- **Email**: no se encontró ningún correo de ESTA clínica. OJO: hay otra
  clínica distinta, "Dents" / "Clinica Dental Dents" en Plan de Ayala #23E
  Mz 78 (Iztapalapa), con teléfono 5582374502 y email ybagtv.10@gmail.com —
  **eso es otro negocio (Clinica Dental Dent's 2), NO se usó nada de ahí**.
  Tarjeta de Email en Ubicación y línea del pie eliminadas.
- **Web propia**: el directorio yoys.mx lista `http://clinica-dental-dents.negocio.site/`
  (sitio de Google Business), pero al abrirlo dio HTTP 404 — el sitio ya no
  existe. No se puso como web de la clínica.
- **Logo oficial**: la clínica SÍ tiene logo real (no aparecía en fuentes
  web de texto, pero está en la foto principal de su ficha de Google Maps:
  la fachada). Se recreó en vector/PIL el 2026-12-02 ~22:15 CST — ver
  "Logo (REAL)" abajo. El logo inventado verde esmeralda quedó sustituido.
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Doctores**: no se encontró ningún doctor con nombre. Sección de
  doctores sigue eliminada (como en la plantilla).

## Logo (REAL, recreado de la fachada — sustituye al inventado verde)

- **Fuente:** foto principal de Google Maps (la fachada de la clínica),
  revisión visual EN VIVO por el coordinador 2026-12-02 22:10 CST: un
  óvalo grande con "Dent'S" en azul y rojo, "CLINICA DENTAL" debajo y un
  diente a la izquierda. Por la regla de Jairon ("busca su logo y ponlo")
  se recreó ese logo real y se eliminó el inventado verde esmeralda.
- **Diseño:** óvalo horizontal grande (fondo blanco, borde azul grueso
  `#1e40af`), **diente azul** `#1e40af` a la izquierda con brillo blanco
  pequeño, nombre **"Dent"** en azul fuerte `#1e40af` + **"'S"** en rojo
  `#dc2626`, debajo **"CLINICA DENTAL"** en azul, más chico, con tracking
  amplio. **Sin verde en ningún lado** (0 píxeles verdes en logo y
  favicon, verificados por código).
- Archivos: `make_logo_real.py` (PIL, supersampleado 3× + LANCZOS, mismo
  patrón que la #4), `src/logo.png` 1516×420 px fondo transparente,
  `src/logo.svg` (mismo lockup en vector), `public/favicon.png` 512×512
  (miniatura del óvalo + diente, sin texto), `public/og-image.jpg`
  1200×630 (fondo azul `#1e40af`→`#1e3a8a`, logo nuevo grande centrado +
  "Viveros 5, Sta. María Aztahuacan, Iztapalapa, CDMX 09500" +
  "55 1546 8480"). Los archivos viejos verdes quedaron sobrescritos.
- El óvalo blanco hace que el logo se lea tanto sobre el hero oscuro
  (header transparente) como sobre el header blanco al hacer scroll, sin
  contorno ni sombra extra. Verificado visualmente sobre fondo blanco y
  sobre fondo oscuro: nítido en ambos.
- Correcciones durante la recreación (v1→v2): la v1 tenía el diente de
  300 px saliéndose del óvalo por arriba-izquierda y por abajo, el brillo
  blanco demasiado grande (parecía un agujero) y la "L" final de
  "CLINICA DENTAL" tapada por la curva inferior derecha del óvalo. La v2
  (final) usa diente de 210 px en (150,105) — entero dentro del óvalo —,
  brillo pequeño y suave, título a 175 px y subtítulo a 50 px con el
  bloque centrado en x 400–1400, con holgura del borde.
- **Un solo logo por página**: solo en el header, `h-9` (36 px) móvil /
  `h-12` (48 px) escritorio, sin escalados ni `clipPath`. En el menú móvil
  aparece el mismo logo del header con `brightness-200`. Hero SIN logo:
  empieza directo con "Comprometidos con tu salud y la de tu familia.".
  Pie solo con nombre en texto ("Dent's" / "CLÍNICA DENTAL"), sin imagen.
  Comentario en `src/App.tsx` línea ~4 actualizado: ya no dice
  "IMAGEN inventada", dice que es el logo REAL recreado de la fachada.

## WhatsApp

- Burbuja: "¡Hola! 👋 Desde aquí puedes agendar tu cita." (texto exacto de
  la plantilla, verificado en `dist/index.html`).
- Enlaces: `https://wa.me/525515468480?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
  (botón flotante ×2, corregido el `wa.me/52{{WHATSAPP}}` de la plantilla
  que duplicaba el 52, igual que en la #1).

## Vista previa al compartir por WhatsApp — Open Graph

Verificado en `dist/index.html` tras `npm run build`:

- **Título** (`<title>`, `og:title`, `twitter:title`): "Clinica Dental Dent's — Clínica Dental"
- **Descripción** (`meta description`, `og:description`, `twitter:description`):
  "Clínica dental en Santa María Aztahuacan, Iztapalapa, CDMX: odontología
  preventiva, ortodoncia, cirugía bucal, blanqueamiento, implantes y
  prótesis. Atención personalizada en Viveros 5, Sta. María Aztahuacan." —
  servicios REALES pintados en la fachada (verificados en Maps en vivo
  2026-12-02 22:10 CST), no los genéricos de la plantilla.
- **Imagen** (`og:image`, `twitter:image`): `public/og-image.jpg`, 1200×630 px,
  JPEG — logo nuevo grande y centrado + "Viveros 5, Sta. María Aztahuacan,
  Iztapalapa, CDMX 09500" + "55 1546 8480" (datos verificados). También
  `og:image:width 1200`, `height 630`, `type image/jpeg`,
  `og:image:secure_url`, `og:locale es_MX`.
- **`og:type`**: website. **`twitter:card`**: summary_large_image.
- **JSON-LD**: `Dentist`, con `"image"` y `"url"`, teléfono +525515468480,
  dirección, CP 09500, geo 19.353815 / -99.0261538, y DOS
  `OpeningHoursSpecification` (Lun/Mié/Vie 10:00–14:00 y 16:00–20:00),
  `sameAs` con el wa.me.
- **⚠️ CAMPO QUE FALTA POR APUNTAR (la URL)**: `og:url`, `canonical`,
  `og:image`, `twitter:image` y JSON-LD `url`/`image` usan el placeholder
  **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`, incluido un
  comentario en el `<head>` que lo explica). La URL definitiva NO se conoce
  todavía: se sustituye `{{URL_DEMO}}` por el dominio final cuando la demo
  se suba al hosting. NO se inventó dominio ni se usó la URL del Space como
  definitiva.

## Verificación (build local)

- `npm install` + `npm run build` OK; `dist/` 15 MB con todos los assets.
  Plugin `moveScriptsToBody` funcionó (script al final del `<body>`, sin
  romper el JS).
- `dist/index.html` (conteo por ocurrencias, no por líneas — el bundle es
  una sola línea):
  - 0 `{{` salvo los 8 `{{URL_DEMO}}` (los únicos placeholders que quedan,
    a propósito); 0 "Gama", 0 teléfonos de Gama (5557440064 / 5581270542 /
    581270542), 0 facebook.com / instagram.com, 0 COFEPRIS,
    0 "Desarrollado por", 0 "Jairon", 0 "mioptica.org", 0 "dentalgama",
    0 "Insurgentes", 0 "6747", 0 "Tonali", 0 "Emilio Elizondo".
  - Presentes: nombre "Clinica Dental Dent's" 8×, teléfono "55 1546 8480"
    4×, "525515468480" 6×, wa.me/525515468480 3×, "Viveros 5" 7×,
    "Santa María Aztahuacan" 4×, "09500" 3×, coords 19.353815 / -99.0261538
    2× c/u, mapa `maps?q=19.353815` 1×, horario completo 2× (tarjeta de
    contacto + pie), burbuja "Desde aquí puedes agendar tu cita" 1×,
    "María G." 1× (testimonio genérico), `og-image.jpg` 4×,
    `summary_large_image` 1×, `og:title` correcto.
  - Logo: `src={logo}` solo 2 veces en `src/App.tsx` (header + menú móvil,
    mismo header); en `dist` el logo va inline como data URI (1 cadena,
    referenciada 2 veces: alt "Dent's - Clínica Dental" 2×).
  - `src/App.tsx`: sin imports de Mail/Facebook/Instagram; bloque del logo
    del hero eliminado; pie con texto, sin `<img>` de logo ni redes ni
    COFEPRIS ni email.
  - Páginas de tratamientos regeneradas con `node scripts/generate_pages.js`
    (nombre + WhatsApp de esta clínica, sin COFEPRIS ni og:image con
    dominio): 0 "Insurgentes", 0 "6747", 0 "{{" en `dist/tratamientos/`;
    wa.me/525515468480 1× en cada una.
  - Logo verificado visualmente en imagen (no en el Space): nítido sobre
    fondo oscuro y sobre blanco; og-image.jpg verificado visualmente.
- **Actualización logo REAL 2026-12-02 ~22:15 CST** (`npm run build` OK
  tras sustituir el logo): `dist/index.html` — 0 "Gama",
  0 "Desarrollado por", 0 "Jairon", 0 "mioptica.org", 0 facebook.com /
  instagram.com, **8 `{{URL_DEMO}}`**, teléfono "55 1546 8480" 4×,
  "Viveros 5" 7×, "09500" 5×, horario 10:00 3× / 16:00 3×, nueva
  descripción con servicios reales 3×, logo como data URI 1×
  **byte-idéntico a `src/logo.png`** (mismo MD5). `public/og-image.jpg`
  y `public/favicon.png` idénticos a sus copias en `dist/` (mismo MD5).
  0 píxeles verdes en `src/logo.png` y `public/favicon.png`. El único
  `#10b981` en `dist/index.html` es un color de sombra hover de Tailwind
  en el CSS compilado (estilo de la plantilla, no del logo). Logo nuevo
  verificado visualmente como imagen: óvalo completo, diente entero
  dentro, "Dent" azul + "'s" rojo, "CLINICA DENTAL" completa sin tocar
  el borde, legible sobre blanco y sobre oscuro; favicon y og-image
  verificados visualmente (fondo azul, sin verde). Horario CONFIRMADO en
  vivo en Maps (ver "Conflicto de horario").
- **NO se pudo verificar visualmente el Space en vivo** (ver "Pendiente"
  abajo): no hay herramienta de creación de Spaces para este subagente y
  el Chromium local disponible no arranca capturas (ver detalle).

## Space — ⚠️ PENDIENTE (no lo pudo crear este subagente)

- **No se creó el Space.** Motivos:
  1. El namespace `artifact` disponible para este subagente solo expone
     `restore` / `share` / `unshare`; **no hay función de crear** artefacto/
     Space. No existe CLI de Spaces en `/opt/hatch/bin` (se revisó).
  2. El trabajo con navegador en vivo no está disponible para subagentes
     genéricos; la #1 se creó/actualizó desde el agente padre con navegador.
  3. Se intentó verificación local con el Chromium del sistema
     (`/opt/meta-chromium/chrome` + `hatch-chromium-sandbox`): el Chrome
     directo exige "Hatch WebGL domain policy" y no arranca; el wrapper
     sandbox arranca pero no deja el screenshot fuera de su namespace
     (sale con código 0 y sin archivo). No se pudo hacer captura local.
- **Lo que falta que haga el padre/coordinador:** crear el Space
  "Clinica Dental Dent's" (slug `clinica-dental-dents`) con el build real
  de `~/workspace/clinicas-dentales/demos/02-clinica-dental-dents/dist/`
  (NO una recreación), y verificarlo visualmente en móvil y escritorio:
  logo una sola vez y legible, sin duplicar, sin tapar el titular,
  2 videos de arriba reproduciéndose, videos de tratamientos, fotos de
  Tecnología, carrusel de reseñas, sin errores de consola, sin imágenes
  rotas, sin desborde horizontal. Si algo falla, avisar para corregirlo.
- El build local está completo y verificado por código (ver arriba); solo
  falta esa verificación visual en vivo del Space.

## Faltante (para Jairon / la clínica)

- **Facebook**: verificar en vivo si `facebook.com/1547835488834791` es la
  página de esta clínica; si sí, agregarla al pie y a `sameAs`.
- Instagram y email: no encontrados; solo confirmar con la clínica si los
  tuviera.
- URL definitiva del hosting para sustituir `{{URL_DEMO}}` (8 apariciones).
- ~~Logo oficial~~ ✅ resuelto 2026-12-02: logo real recreado de la fachada
  en Maps (ver "Logo (REAL)").
- ~~Confirmar el horario en vivo en Google Maps~~ ✅ confirmado 2026-12-02
  22:10 CST: Lun/Mié/Vie 10:00–14:00 y 16:00–20:00, resto cerrado.

## Mapa REAL (corrección 2026-12-02 23:06 CST, Jairon)

El mapa genérico por coordenadas (`google.com/maps?q=<lat>,<lng>&output=embed`) NO apuntaba a la ficha real de la clínica. Regla nueva de Jairon: en su Google Maps, Compartir > Insertar un mapa, copiar el HTML `<iframe>` oficial con `embed?pb=...` (con el place ID) y poner ESE código en la web. Aplicado en `src/App.tsx` (solo cambió el `src` y `referrerPolicy="strict-origin-when-cross-origin"`; el iframe sigue a ancho 100% del contenedor), build reconstruido y verificado en `dist/index.html` (src exacto presente, 0 `maps?q=`).
