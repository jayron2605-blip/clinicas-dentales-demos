# Demo #23 — CLINICA INTEGRAL DENTAL

- **Space:** ✅ publicado, slug `clinica-integral-dental`. Verificación SUCCEEDED móvil y escritorio: binarios byte por byte idénticos a dist/; hero con video, logo una vez en header, burbuja de WhatsApp; secciones centrales se ven al hacer scroll (animación de aparición del diseño original, no fallo); mapa en blanco solo en auditoría por bloqueo de google.com — pin/nombre por confirmar por Jairon.
- **Fecha:** 2026-12-07
- **Base:** copia de la demo #21 (verificada limpia)

## Datos verificados
- **Nombre en Maps:** CLINICA INTEGRAL DENTAL
- **Rating:** 3.3 (3 opiniones) — igual en Excel y directorio (exa.ai 3.3/3).
- **Teléfono:** 55 1556 0956 — Excel, exa.ai y andymap coinciden.
- **WhatsApp:** wa.me/525515560956 (mismo número; sin verificar en el teléfono).
- **Dirección:** Benito Juárez 210 Casa 32, Col. Miguel Hidalgo 2da Sección, Tlalpan, CDMX 14250 (Excel, listing y exa.ai coinciden; exa.ai añade "Casa 32").
- **Coordenadas:** 19.282362, -99.194317.
- **Horario:** Lun–Vie 9–21, Sáb 9–14, Dom cerrado (listing, exa.ai y clinicascerca coinciden).
- **Web:** ninguna encontrada. Sin redes sociales encontradas.
- **Logo:** INVENTADO — sin logo real en Maps ni en la web. Pastilla roja #DC2626 con diente blanco, "Clínica Integral Dental" / "CLÍNICA DENTAL • TLALPAN". Solo en el header (36px móvil / 48px escritorio).
- **Place ID:** 0x85cdfe295cd00f55:0x5968bbb0787c848b

## Mapa
- Iframe OFICIAL copiado en vivo del diálogo Compartir > Insertar un mapa (navegador de escritorio, 2026-12-07), aplicado tal cual en `src/App.tsx` y verificado exacto en `dist/index.html`.

## Qué se quitó
- Sección de Facebook del pie (no tiene Facebook) y su import.
- Nada más: la página es idéntica a la plantilla salvo logo e info específica.

## Verificación de dist
- 0 "kököa", 0 "Zacahuitzco", 0 "03550", 0 "Gama", 0 "Desarrollado por", 0 "Jairon", 0 "mioptica.org", 0 "maps?q=".
- `{{URL_DEMO}}` ×8. Place ID exacto. Teléfono ×4, wa.me ×10. Burbuja de WhatsApp presente. 2 videos superiores, videos de tratamientos, fotos de Tecnología y carrusel de testimonios intactos.

## Pendiente (solo Jairon)
- Probar el WhatsApp 55 1556 0956 en su teléfono (¿el número existe?).
- Confirmar visualmente el pin y el nombre "CLINICA INTEGRAL DENTAL" en la sección Ubicación del Space.
- Precio de venta y URL definitiva de hosting (OG/canonical siguen en `{{URL_DEMO}}`).

## Corrección de WhatsApp — 2026-12-07 (aprobado por Jairon)

- **Verificado en vivo en WhatsApp Web (cuenta de Jairon, 2026-12-07):** el número 55 1556 0956 NO existe en WhatsApp. Se buscó otro número en Maps, Facebook, Instagram y directorios y NO se encontró ningún otro número publicado de esta clínica.
- **Cambio:** se quitó el botón flotante de WhatsApp con su burbuja ("¡Hola! 👋 Desde aquí puedes agendar tu cita."), la línea de WhatsApp de la tarjeta de Teléfono en Ubicación y del pie, y el `wa.me` del JSON-LD `sameAs`. La FAQ de emergencias ahora dice solo "línea directa ☎️ 55 1556 0956 para atención por llamada". Queda solo **Llamar**: los teléfonos de la tarjeta y del pie ahora son enlaces `tel:+525515560956`, y el botón de las 7 subpáginas de tratamientos pasó de "Agendar Cita por WhatsApp" a **"Llamar ahora"** con `tel:+525515560956` (mismo botón y posición). El número de teléfono NO cambió.
- **Verificado en `dist/`:** 0 `wa.me`, 0 burbuja de WhatsApp, 9× `tel:+525515560956` (2 en la página principal + 7 tratamientos), `{URL_DEMO}` ×8, 0 "Desarrollado por". NOTA: la palabra "WhatsApp" sigue apareciendo 1× en el texto genérico de un testimonio de la plantilla ("te dan seguimiento por WhatsApp después de la cita") y 2× en comentarios HTML de `index.html` — no es ningún botón ni enlace.
- **Space:** re-publicado con el mismo slug `clinica-integral-dental` (verificación en vivo pendiente).
- **Pendiente:** el repo de GitHub sigue con el botón de WhatsApp viejo hasta que Jairon diga de subirlo.
