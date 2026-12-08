# Demo #25 — "El Consul" Dentista Volcanes Tlalpan Ortodoncia

- **Space:** ✅ publicado, slug `el-consul-dentista-volcanes-tlalpan-ortodoncia`. Verificación SUCCEEDED móvil y escritorio: binarios idénticos (md5) a dist/; hero, logo una vez en header, Tratamientos/Tecnología/Opiniones/Ubicación completas al hacer scroll (animación de aparición del diseño original); pie con Facebook e Instagram; mapa en blanco solo en auditoría por bloqueo de google.com — pin/nombre por confirmar por Jairon.
- **Fecha:** 2026-12-07
- **Base:** copia de la demo #21 (verificada limpia)

## Datos verificados
- **Nombre en Maps:** "El Consul" Dentista Volcanes Tlalpan Ortodoncia
- **Rating:** ficha 5.0 (1 opinión) vs Excel 4.8 (24). Se usa el valor de Maps en la ficha; la página no muestra rating, así que no hay conflicto visible. Diferencia anotada aquí.
- **Teléfono:** 55 3522 8515 — Excel, ficha y Facebook coinciden.
- **WhatsApp:** wa.me/525535228515 (mismo número; sin verificar en el teléfono).
- **Dirección:** Volcán Cofre de Perote 9, Tlalpan, CDMX 14440 (Excel, ficha y Facebook coinciden).
- **Coordenadas:** 19.270116, -99.175911.
- **Horario:** CONFIRMADO idéntico en su Facebook y en el directorio: Dom 9–21, Lun–Mar 9–17, Mié 9–21, Jue–Vie 8–21, Sáb 9–21. (Re-confirmado en business.facebook.com 2026-12-07.)
- **Web:** ninguna. **Facebook:** https://www.facebook.com/1969177426738020 (incluido en pie y JSON-LD). **Instagram:** https://www.instagram.com/elconsul2020 (cuenta real, incluida en pie y JSON-LD; import `Instagram` añadido a lucide-react).
- **Descripción propia (para meta description):** diagnóstico temprano de lesiones en cavidad bucal, odontología integral, cirugía maxilofacial, prevención en caries, atención al paciente oncológico.
- **Logo:** INVENTADO — sin logo real visible en Maps; la foto de perfil de su Facebook no se pudo descargar. Pastilla azul rey #1D4ED8 con diente blanco, texto "El Consul" / "DENTISTA • VOLCANES TLALPAN" (el nombre completo aparece en título, hero y pie). Solo en el header.
- **Place ID:** 0x85ce017d19784a8d:0xa3a0ed7739aef82a

## Mapa
- Iframe OFICIAL copiado en vivo del diálogo Compartir > Insertar un mapa (navegador de escritorio, 2026-12-07), aplicado tal cual en `src/App.tsx` y verificado exacto en `dist/index.html`.

## Qué se quitó
- Nada: tiene Facebook e Instagram, ambos incluidos. La página es idéntica a la plantilla salvo logo e info específica.

## Verificación de dist
- 0 "kököa", 0 "Zacahuitzco", 0 "03550", 0 "Gama", 0 "Desarrollado por", 0 "Jairon", 0 "mioptica.org", 0 "maps?q=".
- `{{URL_DEMO}}` ×8. Place ID exacto. Teléfono ×4, wa.me ×10. Instagram ×2 y Facebook ×2 en dist (pie + JSON-LD sameAs). Burbuja de WhatsApp presente. 2 videos superiores, videos de tratamientos, fotos de Tecnología y carrusel de testimonios intactos.

## Pendiente (solo Jairon)
- Probar el WhatsApp 55 3522 8515 en su teléfono.
- Confirmar visualmente el pin y el nombre en la sección Ubicación del Space.
- Precio de venta y URL definitiva de hosting (OG/canonical siguen en `{{URL_DEMO}}`).
