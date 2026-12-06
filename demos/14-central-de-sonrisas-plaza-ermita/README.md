# Plantilla genérica — Clínica Dental

Plantilla limpia sacada de la mejor página de Jairon (repo
`jayron2605-blip/dental-gama`, React 19 + Vite 7 + Tailwind 4 +
TypeScript). Es la misma página, mismo diseño, servicios y
animaciones, pero **sin ningún dato de la clínica original**.

## Qué se quitó

- Nombre "Dental Gama" / "GAMA" en título, encabezado, pie, textos,
  meta tags, Open Graph y schema JSON-LD.
- **Doctores: sección y array eliminados por completo** (Dra. Tonali,
  Dr. Armando, Dra. Quetzalli, Dra. Dulce, Dr. Jesús Gallardo).
  No se copiaron sus fotos. El botón "Conócenos" del hero ahora
  apunta a la sección de filosofía (Misión / Visión / Valores),
  que sí se conserva. Si una clínica manda sus doctores, en
  `src/App.tsx` hay un ejemplo comentado con el formato para
  volver a crearlos.
- Teléfonos 5557440064 y 5581270542, WhatsApp, email
  dentalgama891@gmail.com, dirección Emilio Elizondo 259 (Iztapalapa,
  CDMX), mapa de Google Maps, web dentalgama.com.mx, Instagram
  @gamaclinicadental, Facebook, aviso COFEPRIS y el crédito
  "Desarrollado por SmartIA Digital" de la página original.
- Testimonios: se quitaron los 15 reales de la clínica original
  (mencionaban a sus doctores y su nombre). Ahora hay 18 genéricos
  sin nombre (solo "Paciente"), sobre atención, doctores amables,
  sin dolor, limpieza, ortodoncia, blanqueamiento, etc. Se pueden
  reemplazar por testimonios reales de cada clínica cuando los tenga.

## Placeholders (buscar y reemplazar por clínica)

| Placeholder | Qué es | Ejemplo |
|---|---|---|
| `{{NOMBRE_CLINICA}}` | Nombre de la clínica | Clínica Dental Sonrisa |
| `{{LOGO}}` | Logo | archivo `src/logo.png` |
| `{{TELEFONO}}` | Teléfono para mostrar | 55 1234 5678 |
| `{{WHATSAPP}}` | WhatsApp, dígitos con lada país, sin `+` ni espacios (para `wa.me/`) | 525512345678 |
| `{{EMAIL}}` | Correo de contacto | contacto@clinica.com |
| `{{DIRECCION}}` | Dirección completa en una línea | Calle 5 #123, Col. Centro, CDMX |
| `{{CIUDAD}}` / `{{ESTADO}}` / `{{CODIGO_POSTAL}}` | Ciudad / estado / CP (solo `index.html`) | — |
| `{{LATITUD}}` / `{{LONGITUD}}` | Coordenadas para el schema (solo `index.html`) | 19.4326 / -99.1332 |
| `{{MAPA_EMBED}}` | URL `src` del iframe OFICIAL de Google Maps de ESA clínica: en su ficha de Google Maps, Compartir → Insertar un mapa, copiar el HTML `<iframe>` con `embed?pb=...` (con el place ID de esa clínica) y pegar aquí SOLO su `src`, tal cual, sin recortar el `pb`. NUNCA usar el mapa genérico por coordenadas `https://www.google.com/maps?q=19.xxx,-99.xxx&output=embed` (no apunta a la ficha real). El iframe de la página ya usa ancho 100% del contenedor; solo cambia el `src` y `referrerPolicy="strict-origin-when-cross-origin"`. | `https://www.google.com/maps/embed?pb=!1m18!...!1s0x85ce...%3A0x...!2sNombre%20Cl%C3%ADnica!5e0!...` |
| `{{HORARIO}}` | Horario en texto | Lunes a Sábado de 9:00 a 20:00 |
| `{{HORA_APERTURA}}` / `{{HORA_CIERRE}}` | Horario para el schema (solo `index.html`) | 09:00 / 20:00 |
| `{{SITIO_WEB}}` | Dominio, sin `/` final | https://clinicaejemplo.com |
| `{{INSTAGRAM}}` | URL del Instagram | https://www.instagram.com/clinica |
| `{{FACEBOOK}}` | URL del Facebook | https://www.facebook.com/clinica |
| `{{ZONA_CIUDAD}}` | Zona / ciudad para la Misión | en el centro de Puebla |
| `{{COFEPRIS}}` | Aviso de publicidad COFEPRIS (si tiene; si no, borrar la línea) | 23090920022A00029 |
| ~~`{{DESARROLLADO_POR}}` / `{{SITIO_DESARROLLADOR}}`~~ | ELIMINADO 2026-12-02 por orden de Jairon: el crédito "Desarrollado por" NO va en el pie de ninguna copia. La línea se quitó por completo del `App.tsx` (pie centrado, solo © + nombre). No volver a ponerlo. | — |
| `{{NOMBRE_DOCTOR}}` etc. | Solo si la clínica manda doctores (ejemplo comentado en `App.tsx`) | — |

Regla: **si falta un dato, se deja el hueco y se marca**; nunca se
inventa un teléfono, una dirección ni un doctor.

## Lo que Jairon debe mandar por cada clínica

Nombre, logo (PNG con fondo transparente si se puede), teléfono,
WhatsApp, email, dirección, link de Google Maps, descripción corta,
servicios que sí ofrece, horario, Instagram/Facebook si tiene.
Opcional: doctores (nombre, especialidad, universidad, cédula, foto),
testimonios reales y aviso COFEPRIS.

## Archivos que faltan (assets, no incluidos: pesan mucho)

La plantilla es solo código. Antes de compilar, poner en `public/`:

- `public/favicon.png`, `public/og-image.jpg` (1200×630, vista previa de
  WhatsApp: se genera por clínica a partir de su logo — pastilla del logo
  centrada + dirección y teléfono verificados —, NO es foto genérica;
  `og:image` apunta a `{{SITIO_WEB}}/og-image.jpg`)
- `public/hero-custom.jpg`, `public/hero-desktop.webp`,
  `public/hero-mobile.webp` (`hero-custom-opt.jpg` ya no se usa:
  el preload ahora es el `.webp` por dispositivo)
- `public/imagen/*.webp` (limpieza, blanqueamiento, caries,
  ortodoncia, extracción, endodoncia, coronas) y
  `public/imagen/thumbnails/*.webp`
- `public/video/*.mp4` (los de tratamientos y `1.mp4`, `2.mp4`)
- `public/imagen/radiografia.jpg`, `camara intraoral.jpg`,
  `lacer.jpg`, `escaner.jpg` (sección Tecnología)
- Las páginas de tratamientos se generan con
  `node scripts/generate_pages.js` → `public/tratamientos/*.html`

Las imágenes genéricas de tratamientos del repo original se pueden
reutilizar; **las fotos de doctores y de la clínica NO**.

## Cómo compilar

```bash
npm install
npm run build   # genera dist/ (un solo index.html por vite-plugin-singlefile)
npm run dev     # vista previa local
```

## Verificación (2026-12-02)

Buscados en todo el código: `Gama`, `5557440064`, `557440064`,
`581270542`, `Emilio Elizondo`, `dentalgama`, `Tonali`, `Armando`,
`Quetzalli`, `Dulce`, `Gallardo`, `gamaclinicadental`,
`smartiadigital`, `23090920022`, `Iztapalapa`, `09578`.

Resultado: **cero coincidencias**, salvo una: `generate_pages.js:93`
dice "Materiales de Alta Gama", que es una frase genérica
("materiales de alta gama") y no el nombre de la clínica; se dejó
a propósito.

## Optimizaciones de velocidad (Essenza, aplicadas 2026-12-02)

Las mismas 6 que se midieron en la copia "Essenza". No se tocó la
calidad de ninguna foto ni video: no se recomprimió nada.

1. **Fuera los PNG sin usar.** Las 7 imágenes de tratamientos
   existían como PNG de ~9.5 MB cada una (~66 MB) en el repo
   original y ninguna se usa: el código solo referencia `.webp`.
   No están en la plantilla ni en `dist/` (verificado: 0 PNG de
   tratamientos; solo `src/logo.png`, que es un placeholder).
2. **Videos con carga perezosa real.** `VideoCard` (`src/App.tsx`)
   ahora usa `preload="none"` (antes `metadata`, y `auto` en los 2
   videos de arriba por `autoLoad={true}`, ya eliminado). El `src`
   solo se asigna cuando la tarjeta entra en pantalla
   (`IntersectionObserver`, 200 px de margen) y se pausa al salir;
   el póster es la miniatura `.webp` (5-8 KB). Meta: 0 peticiones
   MP4 al cargar y nada de negro antes de reproducir.
3. **Script fuera del `<head>`.** `vite-plugin-singlefile` metía
   los ~370 KB de JS inline en el `<head>` (el `<head>` medía
   455,747 bytes). Un plugin propio en `vite.config.ts`
   (`moveScriptsToBody`, hook `closeBundle`) mueve el script al
   final del `<body>` en cada build. Ahora el `<head>` mide
   **97,002 bytes** (meta + JSON-LD + CSS) y el script va después
   de `<div id="root">`. El `<style>` y el JSON-LD se quedan en el
   `<head>`. Nota Vite: los scripts `type="module"` ya son
   diferidos por defecto; el beneficio aquí es que el parser no
   mastica 370 KB de JS antes de pintar, y el CSS queda primero.
4. **Prioridades.** `fetchPriority` + `decoding="async"` en las 9
   `<img>` de `App.tsx` (3 con `high`: logo del header, hero y logo
   del hero; resto `low` + `loading="lazy"`) y en la imagen de
   `generate_pages.js` (10 imágenes en total). `index.html` ya
   tenía preconnect a Google Fonts + `display=swap`; el preload
   ahora es el hero separado por dispositivo (`hero-mobile.webp`
   con `media="(max-width: 768px)"`, `hero-desktop.webp` con
   `media="(min-width: 769px)"`, ambos `fetchpriority="high"`).
   El logo no se precarga: Vite lo mete inline como data URI.
5. **Caché y compresión.** `public/.htaccess` (se copia a `dist/`)
   conserva intactas las reglas originales de quitar `.html` y
   añade, todo bajo `<IfModule>` por si el hosting no tiene los
   módulos: compresión DEFLATE para HTML/CSS/JS/SVG, 30 días de
   caché para imágenes y videos, 7 días para CSS/JS y HTML sin
   caché para que los cambios se vean al instante.
6. **Micro.** `VideoCard` ya era `React.memo`; `TestimonialCarousel`
   ahora también (`memo(...)` en `src/TestimonialCarousel.tsx`),
   porque `App` se re-renderiza al hacer scroll y sin memo el
   carrusel se reconstruía en cada cuadro.

### Assets verificados por MD5 (bajados del repo original, sin recomprimir)

Los 7 `.webp` que usa la página principal (`dist/imagen/`):

| Archivo | Tamaño | MD5 |
|---|---|---|
| limpieza_dental.webp | 423,050 | e2fbdc13b04a71c45ae834de082d6dae |
| blanqueamiento_dental.webp | 509,790 | 4f454ff0adc8957bc12105db8143ae9f |
| eliminacion_de_caries.webp | 486,698 | db3d2d1c5345d0ba6b2133f7f737512b |
| ortodoncia.webp | 537,450 | 4fbafc979c07f15857cf202db3c4cab3 |
| extraccion_dental.webp | 539,932 | 5f45414df762cffbe70750914abfa09a |
| endodoncia.webp | 486,880 | d88ef64e64f318988bfe846c005fd59a |
| coronas_y_protesis.webp | 433,618 | dfa9a2318f3c1bd4a67692c83e462964 |

Los 9 MP4 optimizados (`dist/video/*_opt.mp4`, ya existen en el repo):

| Archivo | Tamaño | MD5 |
|---|---|---|
| 1_opt.mp4 | 76,070 | 70c1072c6f26096dbd25e363b5523754 |
| 2_opt.mp4 | 73,849 | 00f9e1dbc9c499af9972f1161f642774 |
| blanqueamiento_opt.mp4 | 23,511 | ec51d72e598c071d5c14f1b7603c2a27 |
| caries_opt.mp4 | 20,686 | 35c89f3b783836352753b18b86cacff6 |
| endodoncia_opt.mp4 | 314,098 | 19943aaf7b1b54e083eff7fc8f447a41 |
| extraccion_opt.mp4 | 18,103 | 1930452670f18db39f35397ff259f663 |
| limpieza_dental_opt.mp4 | 29,561 | 7630077b32332cdd620824ef65eefc30 |
| ortodoncia_opt.mp4 | 56,420 | a92a2e6a64f4f0eb54a9c78711ad1fbe |
| protesis_opt.mp4 | 38,084 | 6c05f4aaf6427c73ac4ce3caed94a7a4 |

Ojo: `App.tsx` referencia los MP4 completos (`./video/*.mp4`,
~10.7 MB en total), no los `_opt`. Los `_opt` son el mismo
contenido ya optimizado en el repo; cambiar las referencias por
los `_opt` es un paso opcional que baja el peso de video de
~10.7 MB a ~0.68 MB sin recomprimir nada.

### Peso medido (2026-12-02, build verificado)

- Plantilla (solo código, sin assets): `dist/` = **548 KB, 13
  archivos** (`index.html` 468 KB, 7 páginas de tratamientos
  ~9-10 KB c/u, `.htaccess`, 3 `.gitkeep`).
- `<head>` de `index.html`: **455,747 → 97,002 bytes**.
- Con el set completo de assets del repo: ~15.9 MB con los MP4
  completos (≈ la cifra de Essenza: 86 MB → ~16 MB al quitar los
  66 MB de PNG), o ~5.9 MB usando los `_opt.mp4`.
- Los 7 "autoplay" y el "metadata" que aparecen al buscar en
  `dist/index.html` son código de la librería framer-motion
  (opciones de animación) y un nombre de etiqueta SVG; **ningún
  `<video>` tiene autoplay ni `preload="metadata"`** (fuentes
  verificadas con grep: 0 coincidencias).
