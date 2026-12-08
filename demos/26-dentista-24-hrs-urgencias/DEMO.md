# Demo #26 — Dentista 24 hrs (Urgencias)

- **Space:** ✅ publicado, slug `dentista-24-hrs-urgencias`. Verificación SUCCEEDED móvil y escritorio: binarios byte por byte idénticos a dist/; hero, logo una vez en header (círculo grafito + cruz roja), burbuja de WhatsApp, Ubicación con dirección y teléfono SIN horario (correcto); mapa en blanco solo en auditoría por bloqueo de google.com — pin/nombre por confirmar por Jairon.
- **Fecha:** 2026-12-07
- **Base:** copia de la demo #21 (verificada limpia)

## Datos verificados
- **Nombre en Maps:** Dentista 24 hrs (Urgencias)
- **Rating:** 4.8 (Excel 121; exa.ai 4.8/119; twopos 4.9/117).
- **Teléfono:** 55 2509 5601 — Excel, ficha, exa.ai y dentists10 coinciden.
- **WhatsApp:** wa.me/525525095601 (mismo número; sin verificar en el teléfono).
- **Dirección:** C. Xochitl 8, Col. San Pablo Tepetlapa, **Coyoacán** (NO Tlalpan — el Excel estaba mal), CDMX 04620. Confirmado en la ficha y en 3 directorios.
- **Coordenadas:** 19.320833, -99.140435.
- **Horario:** la ficha de Maps NO trae horario → **horario eliminado por completo** (tarjeta Horario, div del pie, JSON-LD `openingHoursSpecification` e import `Clock`; 0 "Horario" / 0 "openingHours" en dist). NOTA: los directorios (exa.ai, andymap, twopos, mexicodentistas) dicen abierto 24 horas todos los días — se registra aquí por si Jairon quiere ponerlo; NO se inventó en la página.
- **Web:** ninguna. Sin redes sociales. El "Booking: luisceron.com" de exa.ai es el sitio personal de reservas del dentista, NO web de la clínica — no se incluyó.
- **Logo:** INVENTADO — sin logo real en Maps ni en la web. Círculo grafito #374151 con diente blanco + cruz roja #DC2626 (urgencias), "Dentista 24 hrs" / "URGENCIAS • COYOACÁN". Solo en el header.
- **Place ID:** 0x85ce015f34a1fb45:0xa442270b7c7598b8

## Mapa — CORRECCIÓN del iframe
- El iframe oficial copiado en vivo 2026-12-07 traía un ERROR: su src decía el place ID de la #24 RehabilitArte (0x85ce01cd104dffe9:0x9029f0602e924a39). Sus coordenadas (19.320859, -99.1404591) y su nombre (2sDentista 24 hrs (Urgencias)) sí eran los correctos de la #26.
- Se corrigió SOLO el place ID dentro del src por 0x85ce015f34a1fb45%3A0xa442270b7c7598b8 (el de su ficha). Todo lo demás del iframe se usó tal cual. Verificado exacto en `dist/index.html`.

## Qué se quitó
- Horario completo (ver arriba).
- Sección de Facebook del pie (no tiene Facebook) y su import.

## Verificación de dist
- 0 "kököa", 0 "Zacahuitzco", 0 "03550", 0 "Gama", 0 "Desarrollado por", 0 "Jairon", 0 "mioptica.org", 0 "maps?q=".
- `{{URL_DEMO}}` ×8. Place ID corregido exacto. Teléfono ×4, wa.me ×10. Burbuja de WhatsApp presente. 2 videos superiores, videos de tratamientos, fotos de Tecnología y carrusel de testimonios intactos.

## Pendiente (solo Jairon)
- Probar el WhatsApp 55 2509 5601 en su teléfono.
- Confirmar visualmente el pin y el nombre en la sección Ubicación del Space (ojo: verificar que apunte a C. Xochitl 8, Coyoacán).
- Decidir si se pone el horario "24 horas" de los directorios o se deja sin horario.
- Precio de venta y URL definitiva de hosting (OG/canonical siguen en `{{URL_DEMO}}`).
