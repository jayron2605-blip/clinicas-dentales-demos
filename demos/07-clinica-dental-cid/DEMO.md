# Demo #7 — Clínica Dental CID | Urgencias 24 hrs

Copia de la plantilla genérica (`~/workspace/clinicas-dentales/plantilla-generica/`)
con los datos de la clínica. Build verificado 2026-12-02 ~23:50 CST.
**Space pendiente de crear por el coordinador/padre** (ver abajo).

## Datos usados (verificados)

| Dato | Valor | Fuente |
|---|---|---|
| Nombre visible | Clínica Dental CID | Excel Leads #7 + web oficial |
| Nombre completo | Clínica Dental CID \| Urgencias 24 hrs | Ficha Google Maps / Excel |
| Categoría / rating | Dentista, 4.8, 193 opiniones | Excel Leads #7 |
| Dirección | Av. Santa Ana 280, int. 2, Col. Ex Ejidos de San Francisco Culhuacan, Coyoacán, CDMX 04420 | Web oficial clinicadentalcid.com.mx + exa.ai + dentists10.com (los 3 coinciden; colonia/CP/alcaldía verificados, no inventados) |
| Teléfono | 55 3838 4975 | Excel + web oficial + dentists10 |
| WhatsApp | https://wa.me/525538384975 | Excel (ver nota abajo) |
| Email | onix_nancy@hotmail.com | Web oficial (pie de clinicadentalcid.com.mx) |
| Instagram | https://www.instagram.com/clinicadental.cid (12K seguidores) | Búsqueda web: varias publicaciones de @clinicadental.cid |
| Web real | https://www.clinicadentalcid.com.mx/ | dentists10 + visita directa |
| Horario | Abierto las 24 horas, todos los días (schema 00:00–23:59, lun–dom) | Google Maps vía exa.ai (lun–dom "Open 24 hours") + web oficial ("disponibilidad las 24 horas"). **El horario de Maps manda.** Su web y dentists10 añaden "URGENCIAS 24 HRS (Previa cita)". |
| Coords / Place ID | 19.3295987, -99.1257 / 0x85ce018e26584173:0xc64cc86e5c489ac0 | Datos de la tarea (ficha Maps) |
| Servicios reales (NO usados para cambiar la plantilla) | Limpieza con ultrasonido, blanqueamiento LED, caries sin dolor, endodoncia, odontopediatría, brackets, alineadores, diseño de sonrisa, carillas, implantes, periodoncia; consulta $500 (antes $900) | Web oficial. La demo conserva los 7 tratamientos genéricos de la plantilla, como mandan las reglas. |

## Lo encontrado

- **Logo REAL encontrado y recreado fiel**: en su web oficial
  (`clinicadentalcid.com.mx/wp-content/uploads/elementor/thumbs/logo-....png`,
  descargado y visto): **D rosa/magenta formada por un cepillo de dientes**
  (cerdas horizontales en la parte superior), **"DENTAL CID" en azul marino**,
  **"Servicio Dental 24 hrs." en rosa cursiva**. Su Instagram confirma el
  rebranding de oct-2025: "Mismo corazón, nueva imagen" (antes era un diente
  en forma de corazón rosa). Recreado con PIL (`make_logo.py`): D rosa
  #EC1877 + "DENTAL CID" azul #1B2A4A + tagline rosa itálica, adaptado a
  formato horizontal (icono izquierda, texto derecha) como las demos #1–#4.
  `src/logo.png` (1354×377), `src/logo.svg`, `public/favicon.png` (D blanca
  sobre rosa) y `public/og-image.jpg` (1200×630, logo + dirección + teléfono).
  > NOTA: la tarea pedía paleta ROJA si el logo era inventado; como el logo
  > real existe y se encontró, se recreó fiel en su rosa real (esa regla
  > manda primero). El rosa es distinto al de #5 (rosa/magenta) en diseño:
  > aquí es una D-cepillo, no un diente.
- **Segundo teléfono en su web**: (55) 7166-6172. NO se puso en la demo
  (la tarea da solo el 55 3838 4975); queda anotado por si Jairon lo quiere.
- **Doctora mencionada en su web/testimonios**: Dra. Nancy Muñoz (y Dr. José
  Luis). NO se agregaron doctores: la plantilla no lleva sección de doctores
  y la tarea no los pedía. El email publicado es su Hotmail personal
  (onix_nancy@hotmail.com); se puso porque está en su web oficial como
  contacto, pero si Jairon prefiere, se quita.
- **Facebook: NO existe para esta clínica.** Los resultados de Facebook
  "Consultorio Dental Cid" son OTRA clínica en Jalapa de Díaz, Oaxaca
  (WhatsApp 951 579 0966). Se quitó el icono de Facebook del pie.
- **COFEPRIS: no se encontró aviso.** Se borró la línea del pie y de las
  páginas de tratamientos.

## Lo quitado por no verificarse

- Facebook (es de otra clínica, ver arriba).
- Aviso COFEPRIS (no encontrado en ninguna fuente).
- Segundo teléfono 55 7166 6172 (existe en su web, pero la tarea da uno solo).
- Doctores (Dra. Nancy Muñoz / Dr. José Luis): mencionados en su web, pero
  sin sección en la plantilla y sin datos completos (cédula, foto).

## WhatsApp — POR VERIFICAR

- El botón wa.me/525538384975 se puso tal cual (Excel dice "Por verificar").
  El número es el teléfono publicado en su web oficial y en dentists10, así
  que es muy probable que sí tenga WhatsApp, pero **falta que Jairon lo
  compruebe en su teléfono** (como pasó con #2–#4, donde 2 números no
  existían en WhatsApp). Si falla, quitar el botón y dejar solo "Llamar".

## Cambios aplicados (igual que #1–#4)

- Logo solo en header (h-9 móvil / h-12 escritorio) y menú móvil; **hero sin
  logo** (bloque eliminado, como #1); pie con nombre en texto
  ("Clínica Dental CID" + "URGENCIAS 24 HRS"), sin imagen de logo.
- OG: `og:title` "Clínica Dental CID — Urgencias 24 hrs", descripción con
  "urgencias dentales 24 hrs", `og:image` (logo 1200×630),
  `twitter:card summary_large_image`; `og:url`, `canonical` y JSON-LD con
  placeholder **`{{URL_DEMO}}`** (8 apariciones en `dist/index.html`).
  NO se inventó dominio ni se usó URL de Space.
- Mapa: iframe con el código OFICIAL copiado de Compartir > Insertar un
  mapa (ver sección "Mapa REAL" abajo): place ID
  `0x85ce018e26584173:0xc64cc86e5c489ac0`, centro oficial
  (19.3295987, -99.1304636), nombre "Clínica Dental CID | Urgencias 24 hrs".
  Solo cambió el `src`; clases/tamaño intactos.
- Burbuja WhatsApp intacta: "¡Hola! 👋 Desde aquí puedes agendar tu cita."
  con `wa.me/525538384975?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.`
- Sin "Desarrollado por", sin "Jairon", sin "mioptica.org". Pie solo
  "© Clínica Dental CID. Todos los derechos reservados."
- Páginas de tratamientos regeneradas con `node scripts/generate_pages.js`
  (7 páginas con nombre CID, WhatsApp y `{{URL_DEMO}}`).

## Mapa REAL — código oficial aplicado 2026-12-02 ~23:53 CST

Fuente: revisión visual en vivo de Google Maps (ficha "Clínica Dental CID
| Urgencias 24 hrs", Compartir > Insertar un mapa, 600×450).

- **src oficial EXACTO aplicado** en `src/App.tsx` (línea ~1288), sin
  recortar el `pb`, solo cambió el `src` (clases/tamaño del iframe
  intactos):
  `https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d1889.7001921901657!2d-99.1304636!3d19.3295987!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85ce018e26584173%3A0xc64cc86e5c489ac0!2sCl%C3%ADnica%20Dental%20CID%20%7C%20Urgencias%2024%20hrs!5e0!3m2!1sen!2smx!4v1796277121836!5m2!1sen!2smx`
- Place ID: `0x85ce018e26584173:0xc64cc86e5c489ac0` (igual que el construido
  a mano; el cambio real es el centro, el nombre con "| Urgencias 24 hrs"
  y el `4v1796277121836`).
- **Centro oficial (19.3295987, -99.1304636) difiere de las coords del
  Excel (-99.1257)**: se usó el src oficial tal cual, sin "corregirlo".
  OJO: el JSON-LD de `index.html` sigue con longitud `-99.1257` (coords
  del Excel); solo se cambió el iframe, como mandaba la tarea. Si Jairon
  quiere, se actualiza el JSON-LD al centro oficial.
- Rebuild 2026-12-02 ~23:57 CST: `npm run build` OK (513.84 kB gzip
  167.02 kB). Verificado en todo `dist/`: place ID exacto (codificado
  `%3A`) ×1, 0 `maps?q=`, 0 "Desarrollado por", 0 "Jairon",
  0 "mioptica.org", Instagram `clinicadental.cid` ×2, email
  `onix_nancy@hotmail.com` ×2, src oficial ×1, viejo `pb` (`3764.3`)
  ×0. `dist/index.html`: burbuja WhatsApp presente ("¡Hola! 👋 Desde
  aquí puedes agendar tu cita."), wa.me/525538384975 ×3, "24 hrs" ×6 +
  "Abierto las 24 horas" ×2, 2 videos de arriba presentes
  (`video/1.mp4`, `2.mp4`), 7 páginas de tratamientos, `{{URL_DEMO}}` ×8.

### Dirección — ambas fuentes

- **Visible en la demo (SIN CAMBIO)**: "Av. Santa Ana 280, int. 2, Col.
  Ex Ejidos de San Francisco Culhuacan, Coyoacán, CDMX 04420".
- Web oficial + exa.ai + dentists10: **con "int. 2"** → se conserva.
- Google Maps: "Av. Sta. Ana 280, Ex-Ejido de San Francisco Culhuacan,
  Coyoacán, 04420" — **sin "int. 2" visible en Maps**. No es
  contradicción: el interior 2 viene de su propia web; Maps simplemente
  no lo muestra.

### Instagram y email — se conservan (fuente: web oficial)

- La ficha de Google Maps **NO enlaza web ni redes sociales** de esta
  clínica. Eso NO es motivo para quitarlos: Instagram
  (https://www.instagram.com/clinicadental.cid) y email
  (onix_nancy@hotmail.com) vienen verificados de su **web oficial**
  (https://www.clinicadentalcid.com.mx/), así que se quedan en la demo.
- Recordatorio: esta clínica **SÍ tiene web propia** aunque el Excel la
  listaba sin web — **no es prospecto de venta de web** (ya anotado
  arriba, sin cambios).

## Verificación (build 2026-12-02 ~23:50 CST)

- `npm install` + `npm run build` OK. `dist/` 15 MB, `index.html` 510 KB,
  script al final del body (head 90,629 bytes).
- `dist/index.html`: 0 Gama / 0 teléfonos de Gama / 0 "Desarrollado por" /
  0 "Jairon" / 0 "mioptica" / 0 "maps?q=" / 0 COFEPRIS / 0 Facebook /
  0 "../img/" / 0 doctores de Gama. Placeholders `{{...}}`: solo
  `{{URL_DEMO}}` ×8. Place ID exacto ×1. wa.me/525538384975 ×3.
- `dist/tratamientos/`: 7 páginas, 5× "Clínica Dental CID" c/u, 0 datos de
  #4/G dental; "Materiales de Alta Gama" en caries.html es la frase genérica
  de la plantilla (igual que en #1–#4), no el nombre de la clínica.
- `src/App.tsx` conserva los 5 `{{...DOCTOR}}` del ejemplo COMENTADO de la
  plantilla (igual que #4); no son visibles ni funcionales.
- Assets: 29 referencias locales en `dist/index.html` (hero, imagen/, video/,
  tratamientos/) — todas existen en `dist/` (los 2 "faltantes" del primer
  chequeo eran falsos positivos: `camara%20intraoral.jpg` es el archivo con
  espacio, y los enlaces a tratamientos van sin `.html` por el .htaccess).
  2 videos de arriba (`video/1.mp4`, `2.mp4`) presentes; videos de
  tratamientos y fotos de Tecnología presentes.
- Logo en `dist`: 2 apariciones (header + menú móvil), 0 en hero y 0 en pie.

## Space — RE-PUBLICACIÓN PENDIENTE POR EL COORDINADOR/PADRE

- **NO se re-publicó el Space desde este subagente**: mis herramientas de
  artifact solo exponen `restore` / `share` / `unshare`, sin create ni
  edit/subida de build (igual que #4), y como subagente no puedo operar
  el navegador en vivo. El coordinador debe re-publicar el Space
  existente con el MISMO slug `clinica-dental-cid` usando el build REAL
  de `dist/` ya recompilado y verificado (no una recreación).
- **Verificación visual del Space pendiente** (móvil y escritorio, en vivo,
  por el coordinador): logo real una sola vez en header y legible, sin
  duplicar, sin tapar el titular, 2 videos de arriba reproduciéndose,
  videos de tratamientos, fotos de Tecnología, carrusel de reseñas,
  sección Ubicación con el mapa oficial (pin y nombre de la clínica),
  24 hrs visible, burbuja WhatsApp, sin errores de consola, sin imágenes
  rotas, sin desborde horizontal.
- NOTA HONESTA: si en la auditoría el mapa sale en blanco porque ese
  entorno bloquea google.com, NO es defecto de la demo — es el bloqueo
  del entorno; Jairon debe abrir la sección Ubicación en su teléfono.
- Carpeta de la copia: `~/workspace/clinicas-dentales/demos/07-clinica-dental-cid/`
  (con `dist/` ya compilado y verificado con el mapa oficial;
  `make_logo.py` reproduce el logo).

## Pendiente / para confirmar visualmente

1. **Mapa**: código oficial aplicado en `src/App.tsx` y verificado en
   `dist/` (place ID exacto, 0 `maps?q=`). Falta confirmar VISUALMENTE
   en el Space re-publicado que se ve el pin y "Clínica Dental CID |
   Urgencias 24 hrs". El entorno de auditoría bloquea google.com, así
   que el mapa puede salir en blanco ahí; Jairon debe abrir la sección
   Ubicación en su teléfono.
2. **WhatsApp**: Jairon debe comprobar en su teléfono si 55 3838 4975 tiene
   WhatsApp activo (ver arriba).
3. **Logo en header sobre el hero oscuro**: el logo es transparente con
   texto azul marino; sobre el hero oscuro (parte superior sin scroll) el
   texto "DENTAL CID" se ve con poco contraste (la D rosa sí se ve bien).
   Al hacer scroll el header es blanco y se lee perfecto. Revisar en vivo y,
   si molesta, poner el logo sobre pastilla blanca como #1.
4. **Horario**: Maps dice abierto 24 hrs todos los días; su web dice
   "previa cita" para urgencias. Si Jairon confirma que las urgencias son
   sin cita, quitar ese matiz (no está en la web, solo en DEMO.md).
5. **Email**: onix_nancy@hotmail.com es el Hotmail personal de la doctora
   publicado en su web. Si Jairon prefiere no mostrarlo, se quita la tarjeta
   de Email y la línea del pie.
6. **Segundo teléfono** 55 7166 6172 y doctores (Dra. Nancy Muñoz):
   disponibles en su web por si Jairon quiere agregarlos.
7. `{{URL_DEMO}}` ×8 en `dist/index.html` (+1 en `generate_pages.js`):
   sustituir por el dominio final cuando se suba al hosting.
