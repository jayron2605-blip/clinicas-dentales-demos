# Demo #14 — Dentista. Central de Sonrisas. Plaza Ermita

Copia de la demo #09 (`09-clinica-dental-dents-2/`) con solo los datos
verificados de esta clínica. Página exactamente igual a la plantilla,
solo cambia logo e información específica. (NO se tocaron las otras
demos ni `progreso-leads.md`; el coordinador lo actualiza.)

## Datos puestos (verificados en vivo en Google Maps 2026-12-03 01:37–01:40 CST, por el coordinador)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre | Central de Sonrisas (nombre comercial; la ficha es "Dentista. Central de Sonrisas. Plaza Ermita") | Ficha de Google Maps (tarea) |
| Categoría | Dentista, 4.9, 115 opiniones | Ficha de Google Maps (tarea) |
| Dirección | Ermita Iztapalapa 3417, Col. Xalpa, Iztapalapa, CDMX 09640 · Plaza Ermita Iztapalapa | Tarea |
| Teléfono | 55 1641 9475 | Tarea |
| WhatsApp | 525516419475 → wa.me/525516419475 | Tarea (Excel: "Por verificar") — **Jairon debe probarlo en su teléfono** |
| Horario | Todos los días 11:00–20:00 | Tarea (revisión visual en vivo) |
| Coordenadas | 19.3478481, -99.0185472 | Tarea (URL del place) |
| Mapa | iframe OFICIAL copiado de Compartir > Insertar un mapa, place ID 0x85d1fdbebe915c45:0x346ac9dcb159471f | Tarea (src exacto, sin recortar el `pb`) |
| Logo | **REAL, recreado fielmente** (ver "Logo") | Ficha de Google Maps (tarea) |
| Calificación | 4.9 (115 opiniones) | Ficha de Google Maps (tarea). No se muestra en la página (igual que #1–#13) |

## Logo

Logo REAL, no inventado: "Central de Sonrisas®" — "Central de" en azul
oscuro/negro y "Sonrisas" con cada letra en un color distinto (rosa,
naranja, amarillo, verde, azul). Recreado como imagen limpia con
Python/PIL (`make_logo.py`): `src/logo.png` (1516×420, fondo
transparente) y `src/logo.svg` con la misma composición. Subtítulo
"CLÍNICA DENTAL • PLAZA ERMITA". Verificado visualmente en imagen:
nítido y legible sobre fondo blanco (header) y sobre el fondo claro de
la OG. Va UNA sola vez en el header (36 px móvil / 48 px escritorio,
`h-9 lg:h-12`); el hero NO lleva logo. Favicon regenerado (512×512:
diente azul oscuro sobre pastilla blanca) y `public/og-image.jpg`
(1200×630) regenerada con el logo + dirección y teléfono reales.

## Qué NO se pudo verificar / quitado (nada en blanco)

- **Facebook**: no aparece en Maps. Botones del pie eliminados (igual
  que #09). 0 facebook.com en `dist/index.html`.
- **Instagram**: igual, no existe. 0 instagram.com en `dist/index.html`.
- **Email**: ningún correo en Maps. Sin tarjeta de Email ni línea en
  el pie. 0 gmail/hotmail en `dist/index.html`.
- **Sitio web propio**: no tiene (por eso es lead). `og:url`,
  `canonical`, `og:image`, `twitter:image` y JSON-LD `url`/`image`
  quedan con placeholder `{{URL_DEMO}}` (8 apariciones en
  `dist/index.html`, contando el comentario que lo explica).
- **COFEPRIS**: sin aviso conocido. Línea eliminada.
- **Doctores**: no hay doctores publicados. Sección eliminada (como en
  la plantilla).
- **Servicios/precios/descripción**: Maps no lista servicios ni precios
  ni descripción. Se conservan los 7 tratamientos genéricos y las 18
  reseñas genéricas de la plantilla (María G., Juan P., Ana L., etc.).

## Cambios respecto a la copia #09

- Nombre, teléfono (55 1641 9475), WhatsApp (525516419475), dirección,
  CP 09640, horario (todos los días 11:00–20:00, en tarjeta de
  Ubicación, pie y JSON-LD), mapa oficial con el place ID de esta
  clínica, título/meta/OG/JSON-LD.
- Logo real recreado (ver arriba); `src/logo.svg` y `make_logo.py`
  reescritos para esta clínica.
- `scripts/generate_pages.js`: nombre, WhatsApp y "Materiales de Alta
  Gama" → "Materiales de Alta Calidad" (la frase contenía "Gama" y la
  verificación exige 0 "Gama" en `dist/`). Páginas regeneradas con
  `node scripts/generate_pages.js`: las 7 apuntan a `../imagen/`
  (0 referencias a `../img/`).
- Textos de misión: "Somos Central de Sonrisas, un gran equipo de
  profesionales en Xalpa, Iztapalapa, Ciudad de México."

## Verificación (build local, 2026-12-03 ~01:50 CST)

- `npm install` + `npm run build` OK (Vite 7.2.4, `dist/index.html`
  576 KB, `dist/` 15 MB).
- En `dist/`: 0 "Dent's 2", 0 "Viveros", 0 "7041 5360",
  0 "525570415360", 0 "Gama", 0 "Desarrollado por", 0 "Jairon",
  0 "mioptica.org", 0 "maps?q=", 0 "../img/", 0 "Dent's",
  0 facebook.com, 0 instagram.com.
- Place ID exacto en `dist/index.html`:
  `0x85d1fdbebe915c45:0x346ac9dcb159471f` (en el `src` del iframe
  oficial, verificado carácter por carácter contra el de la tarea).
- `{{URL_DEMO}}` ×8 en `dist/index.html`.
- OG: `og:title`/`og:description` reales ("Central de Sonrisas" /
  descripción con Plaza Ermita Iztapalapa y Ermita Iztapalapa 3417),
  `og:image` con el logo (1200×630), `twitter:card
  summary_large_image`.
- Burbuja de WhatsApp "¡Hola! 👋 Desde aquí puedes agendar tu cita."
  presente (el texto está partido por el span JSX, igual que en la
  plantilla) con `wa.me/525516419475?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
- Servidor local de prueba: `dist/index.html` 200 (576 KB),
  `tratamientos/limpieza-dental.html` 200, `og-image.jpg` 200.

## Space — ⚠️ PENDIENTE (lo publica el coordinador/padre)

- **No se creó el Space.** El namespace `artifact` disponible para
  este subagente solo expone `restore` / `share` / `unshare`; **no hay
  función de crear** artefacto/Space (mismo límite que en las demos
  #2–#4). No existe CLI de Spaces en `/opt/hatch/bin`.
- Para publicar: artefacto web con el build de `dist/`, nombre
  "Central de Sonrisas Plaza Ermita", slug
  `central-de-sonrisas-plaza-ermita`.
- Verificación en vivo pendiente (móvil y escritorio): logo único en
  header, videos, mapa, sin errores de consola. Nota: en la auditoría
  el mapa puede salir en blanco porque ese entorno bloquea google.com;
  lo que importa es que el `src` oficial ya está verificado en el
  código (ver arriba).

## Pendiente (Jairon)

- **Probar el WhatsApp 55 1641 9475 en su teléfono** (Excel decía "Por
  verificar"; si el número no existe en WhatsApp, quitar el botón y
  dejar solo Llamar, como se acordó para #2–#4).
- Abrir la sección Ubicación en el Space y confirmar que el pin y el
  nombre "Dentista. Central de Sonrisas. Plaza Ermita" se ven en el
  mapa.
