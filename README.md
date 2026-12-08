# Páginas web demo para clínicas dentales (CDMX)

Repositorio con las páginas web demo ya hechas para clínicas dentales de la Ciudad de México que **no tienen página web propia**. La idea es mandarles la página ya terminada (enlace demo) en lugar de preguntarles si quieren una.

Cada demo es una copia de la misma plantilla (basada en la página de Clínica Dental Gama), cambiando solo el logo y la información específica de cada clínica: nombre, teléfono, dirección, horarios, mapa de Google y WhatsApp. La página es exactamente la misma en todas.

## Contenido

- `plantilla-generica/` — plantilla limpia, sin datos de ninguna clínica. Es la base para crear nuevas demos.
- `demos/01-.../` a `demos/27-.../` — las 23 demos terminadas. Cada carpeta trae el código fuente (`src/`, `public/`, `package.json`, `vite.config.ts`, `index.html`) **y** su carpeta `dist/` ya compilada, que es lo que se sube al hosting.

## Las 23 demos

| # | Clínica | Teléfono | Carpeta |
|---|---------|----------|---------|
| 01 | Consultorio médico y Dental Insurgentes Suc Iztapalapa | 55 6747 8316 | `demos/01-consultorio-dental-insurgentes-iztapalapa/` |
| 02 | Clinica Dental Dent's | 55 1546 8480 | `demos/02-clinica-dental-dents/` |
| 03 | Clínica Dental Plaza | 55 3024 3035 | `demos/03-clinica-dental-plaza/` |
| 04 | G dental Clinica Odontologica | 55 2237 1567 | `demos/04-g-dental-clinica-odontologica/` |
| 05 | Dentista - Clínica Dental - Smile Factory Iztapalapa | 55 3467 6722 * | `demos/05-smile-factory-iztapalapa/` |
| 06 | Consultorio dental Sta Ma | 55 5642 2927 | `demos/06-consultorio-dental-sta-ma/` |
| 07 | Clínica Dental CID \| Urgencias 24 hrs | 55 3838 4975 | `demos/07-clinica-dental-cid/` |
| 08 | ORTHO STAR DENTAL | 55 3398 4874 | `demos/08-ortho-star-dental/` |
| 09 | Clinica Dental Dent's 2 | 55 7041 5360 | `demos/09-clinica-dental-dents-2/` |
| 10 | Clínica Dental Salud Total | 55 8652 6162 | `demos/10-clinica-dental-salud-total/` |
| 11 | CONSULTORIO DENTAL | 55 3240 5253 | `demos/11-consultorio-dental/` |
| 12 | Clínica Dental "Santa Teresa" | 55 7159 3805 | `demos/12-clinica-dental-santa-teresa/` |
| 13 | Consultorio dental deicio dens | 55 5642 4262 | `demos/13-consultorio-dental-deicio-dens/` |
| 14 | Dentista. Central de Sonrisas. Plaza Ermita | 55 1641 9475 | `demos/14-central-de-sonrisas-plaza-ermita/` |
| 15 | CLÍNICA DENTAL SONRISA DE ÁNGEL SPA | 55 1794 8273 | `demos/15-clinica-dental-sonrisa-de-angel-spa/` |
| 17 | Clínica Dentale | 55 4132 0335 | `demos/17-clinica-dentale/` |
| 19 | Ciudad Dental | 55 5423 2434 | `demos/19-ciudad-dental/` |
| 20 | Consultorio Dental Vidaldent | 55 3521 1408 | `demos/20-consultorio-dental-vidaldent/` |
| 21 | Clínica Dental kököa | 55 3483 2172 | `demos/21-clinica-dental-kokoa/` |
| 23 | CLINICA INTEGRAL DENTAL | 55 1556 0956 | `demos/23-clinica-integral-dental/` |
| 25 | "El Consul" Dentista Volcanes Tlalpan Ortodoncia | 55 3522 8515 | `demos/25-el-consul-dentista-volcanes-tlalpan-ortodoncia/` |
| 26 | Dentista 24 hrs (Urgencias) | 55 2509 5601 | `demos/26-dentista-24-hrs-urgencias/` |
| 27 | Clinident | 55 3193 4677 | `demos/27-clinident/` |

No hay demos #16, #18, #22 ni #24: #16 Dental Perfect, #22 Club Dental Xaal y #24 RehabilitArte ya tienen web propia; #18 Clínica 32 no se pudo verificar.

\* En la #05 el teléfono para **llamadas** es 55 3467 6722, pero el **WhatsApp** real de la clínica es 55 8643 8900.

Cada demo tiene un archivo `DEMO.md` con lo que se encontró de esa clínica, lo que se quitó por no encontrarse y lo que queda pendiente.

## Cómo compilar una demo

Cada demo es un proyecto React + Vite + TypeScript. Para recompilar una:

```bash
cd demos/01-consultorio-dental-insurgentes-iztapalapa
npm install
npm run build
```

El resultado queda en `dist/`. Ese `dist/` es lo que va al hosting (el JavaScript y el CSS ya van dentro del `index.html`, no hay archivos `.js`/`.css` sueltos).

## Cómo subirlo al hosting

1. Elegir la demo y su carpeta `dist/`.
2. Antes de subir, sustituir el marcador `{{URL_DEMO}}` por la URL real donde quedará publicada la demo (aparece en `og:url`, `canonical`, `og:image` y en los datos JSON-LD). Se puede hacer en el código fuente y recompilar, o editarlo directamente en `dist/index.html`.
3. Subir **el contenido** de `dist/` (no la carpeta `dist` en sí) a la carpeta del dominio o subdominio en el hosting, por ejemplo por FTP o por el administrador de archivos del hosting.
4. Verificar que la página abre bien, que el mapa muestra el pin de la clínica y que el botón de WhatsApp abre el chat.
5. Ya con la URL real, mandar el enlace a la clínica.

## ⚠️ Advertencias importantes

- **La #07 Clínica Dental CID YA TIENE WEB PROPIA** (https://www.clinicadentalcid.com.mx/). **NO es prospecto: no se le envía la demo.** La carpeta está en el repo solo como referencia, porque ya estaba hecha cuando se descubrió.
- **Los números de WhatsApp están por verificar en el teléfono.** Que el enlace `wa.me/...` abra la página de WhatsApp **no** confirma que el número exista: solo la app de WhatsApp en el teléfono lo confirma. Antes de mandar una demo, probar el botón de WhatsApp de esa demo en el teléfono. Si el número no existe, hay que quitar el botón de WhatsApp y dejar solo "Llamar".
- **Las URLs de vista previa son el marcador `{{URL_DEMO}}`.** Hay que apuntarlas a la URL real del hosting antes de compartir el enlace (ver paso 2 de arriba). No compartir el enlace con el marcador sin sustituir.
- **No hay crédito "Desarrollado por" en ninguna página.** El pie de página muestra solo "© [nombre de la clínica]. Todos los derechos reservados."
