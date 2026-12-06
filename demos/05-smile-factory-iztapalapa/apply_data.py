#!/usr/bin/env python3
"""Aplica los datos de Smile Factory Iztapalapa (#5) sobre la copia de la
plantilla. Cada reemplazo se verifica (conteo exacto); si algo no coincide,
el script falla antes de escribir."""
import re, sys

BASE = "/home/hatch/workspace/clinicas-dentales/demos/05-smile-factory-iztapalapa"
NOMBRE = "Smile Factory Iztapalapa"
FULL = "Dentista - Clínica Dental - Smile Factory Iztapalapa"
DIRECCION = "No. 214, C. 10, Col. Leyes de Reforma 1a Sección, Iztapalapa, CDMX 09310"
TEL = "55 3467 6722"
WA = "525534676722"
HORARIO = ("Lunes a Miércoles de 10:00 a 21:00, Jueves de 10:00 a 20:00, "
           "Viernes de 10:00 a 21:00, Sábado de 9:00 a 14:00, Domingo cerrado")
ZONA = "Leyes de Reforma 1a Sección, Iztapalapa, Ciudad de México"
MAPA = ("https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d3764.3!2d-99.0705346"
        "!3d19.3624413!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd74ea0837df%3A0xe76ac7445e1ce716"
        "!2sSmile%20Factory%20Iztapalapa!5e0!3m2!1ses!2smx!4v1796274480125!5m2!1ses!2smx")

def rep(path, old, new, n=1):
    p = f"{BASE}/{path}"
    s = open(p, encoding="utf-8").read()
    c = s.count(old)
    assert c == n, f"{path}: esperaba {n}x {old[:70]!r}, hay {c}x"
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
    print(f"OK {path}: {old[:50]!r} -> {new[:50]!r} ({n}x)")

# ---------- src/App.tsx ----------
rep("src/App.tsx",
    '// Logo de la clínica: pon el archivo del logo en src/logo.png\n'
    '// o cambia esta constante por su ruta. Placeholder: {{LOGO}}\n'
    'const logo = "{{LOGO}}";',
    'import logoImg from "./logo.png";\n'
    '// Logo INVENTADO de Smile Factory Iztapalapa (no se encontró logo real\n'
    '// en ninguna fuente pública): insignia rosa/magenta con diente blanco\n'
    '// y sonrisa, "Smile Factory" rosa/magenta.\n'
    'const logo = logoImg;')
# imports: sin Mail, Facebook, Instagram (no hay email ni redes verificadas)
rep("src/App.tsx", "  Phone,\n  Mail,\n", "  Phone,\n")
rep("src/App.tsx", "  Users,\n  Facebook,\n  Instagram,\n", "  Users,\n")
# FAQ: teléfono
rep("src/App.tsx", "<strong>{{TELEFONO}}</strong>", f"<strong>{TEL}</strong>")
rep("src/App.tsx", "<strong>{{WHATSAPP}}</strong>", f"<strong>{TEL}</strong>")
# Header: logo único, 36px móvil / 48px escritorio, sin clip ni escalado
rep("src/App.tsx",
    '                alt="{{NOMBRE_CLINICA}} Logo"\n'
    '                fetchPriority="high"\n'
    '                decoding="async"\n'
    '                className="h-[60px] lg:h-[80px] w-auto scale-110 object-contain transition-transform duration-300 hover:scale-125"\n'
    '                style={{ clipPath: "inset(0 0 8px 0)" }}',
    '                alt="Smile Factory Iztapalapa Logo"\n'
    '                fetchPriority="high"\n'
    '                decoding="async"\n'
    '                className="h-9 lg:h-12 w-auto object-contain"')
# Menú móvil
rep("src/App.tsx",
    '                alt="{{NOMBRE_CLINICA}} Logo"\n'
    '                fetchPriority="low"\n'
    '                decoding="async"\n'
    '                loading="lazy"\n'
    '                className="h-10 brightness-200"',
    '                alt="Smile Factory Iztapalapa Logo"\n'
    '                fetchPriority="low"\n'
    '                decoding="async"\n'
    '                loading="lazy"\n'
    '                className="h-9 w-auto object-contain"')
# Hero: alt + SIN bloque de logo (hero empieza directo con el titular)
rep("src/App.tsx",
    '              alt="{{NOMBRE_CLINICA}} - Equipo Dental de Vanguardia"',
    '              alt="Smile Factory Iztapalapa - Equipo Dental de Vanguardia"')
rep("src/App.tsx",
    '''            <div className="hero-animate flex justify-center mb-10">
              <div className="relative group">
                {/* Simplified Ultra-Glow for Performance */}
                <div className="absolute inset-[-20%] bg-gradient-to-r from-white/60 via-cyan-200/40 to-white/60 blur-[60px] rounded-full animate-float1" />
                <img
                  src={logo}
                  alt="{{NOMBRE_CLINICA}} Logo"
                  fetchPriority="high"
                  decoding="async"
                  className="relative z-10 h-40 sm:h-60 w-auto drop-shadow-[0_0_40px_rgba(255,255,255,0.6)] brightness-110 transition-transform duration-500 hover:scale-105"
                />
              </div>
            </div>

''', '')
# Dirección (sección Ubicación, línea suelta)
rep("src/App.tsx", "            {{DIRECCION}}\n", f"            {DIRECCION}\n")
# Misión (2 ocurrencias: texto visible + aria/oculto)
rep("src/App.tsx", "Somos {{NOMBRE_CLINICA}}, un gran equipo de profesionales en\n",
    f"Somos {NOMBRE}, un gran equipo de profesionales en\n", n=2)
rep("src/App.tsx", "                    {{ZONA_CIUDAD}}. Nuestra misión es ser\n",
    f"                    {ZONA}. Nuestra misión es ser\n", n=2)
# Tarjetas de contacto (Ubicación)
rep("src/App.tsx", '                    "{{DIRECCION}}",\n', f'                    "{DIRECCION}",\n')
rep("src/App.tsx", '                  lines: ["{{HORARIO}}"],\n', f'                  lines: ["{HORARIO}"],\n')
rep("src/App.tsx", '                    "☎️ {{TELEFONO}}",\n', f'                    "☎️ {TEL}",\n')
rep("src/App.tsx", "                      {{WHATSAPP}}\n", f"                      {WA}\n")
# Quitar tarjeta de Email
rep("src/App.tsx",
    '''                {
                  icon: Mail,
                  title: "Email",
                  lines: ["{{EMAIL}}"],
                  color: "from-pink-400 to-rose-500",
                },
''', '')
# Mapa oficial + referrerPolicy
rep("src/App.tsx", '                src="{{MAPA_EMBED}}"\n', f'                src="{MAPA}"\n')
rep("src/App.tsx", '                referrerPolicy="no-referrer-when-downgrade"\n',
    '                referrerPolicy="strict-origin-when-cross-origin"\n')
# Pie: logo imagen -> texto (como #4)
rep("src/App.tsx",
    '''                <img
                  src={logo}
                  alt="{{NOMBRE_CLINICA}} Logo"
                  loading="lazy"
                  fetchPriority="low"
                  decoding="async"
                  className="h-20 sm:h-28 mb-4 sm:mb-5 brightness-200 object-contain mx-auto lg:mx-0"
                />
''',
    '''                <div className="mb-4 sm:mb-5">
                  <p className="font-display text-2xl font-bold text-white leading-tight">
                    Smile Factory Iztapalapa
                  </p>
                  <p className="text-dental-300 text-[11px] sm:text-xs tracking-[0.2em] font-semibold">
                    CLÍNICA DENTAL
                  </p>
                </div>
''')
# Pie: quitar botones Facebook/Instagram y COFEPRIS (dejar el div vacío, como #4)
rep("src/App.tsx",
    '''                  <div className="flex gap-3 justify-center lg:justify-start">
                    {[
                      {
                        Icon: Facebook,
                        href: "{{FACEBOOK}}",
                      },
                      {
                        Icon: Instagram,
                        href: "{{INSTAGRAM}}",
                      },
                    ].map(({ Icon, href }, i) => (
                      <a
                        key={i}
                        href={href}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="w-11 h-11 sm:w-12 sm:h-12 glass hover:bg-dental-600 hover:border-dental-500 rounded-xl flex items-center justify-center text-white/60 hover:text-white transition-all duration-300 hover:-translate-y-1"
                      >
                        <Icon size={22} />
                      </a>
                    ))}
                  </div>
                  <p className="text-white/40 text-xs sm:text-base tracking-wider italic text-center lg:text-left leading-relaxed">
                    Aviso de Publicidad COFEPRIS: {{COFEPRIS}}
                  </p>
''', '')
# Pie: contacto
rep("src/App.tsx", "                    📍 {{DIRECCION}}\n", f"                    📍 {DIRECCION}\n")
rep("src/App.tsx", '                  <p className="flex items-center gap-2">☎️ {{TELEFONO}}</p>\n',
    f'                  <p className="flex items-center gap-2">☎️ {TEL}</p>\n')
rep("src/App.tsx", "                    {{WHATSAPP}}\n", f"                    {WA}\n")
rep("src/App.tsx", "                  <p>✉️ {{EMAIL}}</p>\n", "")
rep("src/App.tsx", "                    <p>🕐 {{HORARIO}}</p>\n", f"                    <p>🕐 {HORARIO}</p>\n")
# Nombre visible restante en App.tsx (© del pie)
rep("src/App.tsx", "{{NOMBRE_CLINICA}}", NOMBRE, n=1)
# WhatsApp flotante (2x)
rep("src/App.tsx", "https://wa.me/52{{WHATSAPP}}?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.",
    f"https://wa.me/{WA}?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita.", n=2)

# ---------- index.html ----------
rep("index.html",
    "<title>{{NOMBRE_CLINICA}} — Clínica Dental Premium</title>",
    f"<title>{FULL}</title>")
rep("index.html",
    '<meta name="description" content="Clínica dental en {{CIUDAD}}, {{ESTADO}}: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en {{DIRECCION}}." />',
    f'<meta name="description" content="Clínica dental en Leyes de Reforma 1a Sección, Iztapalapa, CDMX: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en No. 214, C. 10." />')
rep("index.html",
    """    <!-- {{SITIO_WEB}} = dominio final SIN / final. Se apunta DESPUÉS, cuando
         la demo se suba al hosting (og:url, canonical, og:image, twitter:image,
         JSON-LD url/image). No inventar dominio ni usar la URL del Space.
         og-image.jpg (1200x630) se genera por clínica a partir de su logo
         (ver README: public/og-image.jpg). Sin dominio real, WhatsApp no
         resuelve og:image. -->""",
    """    <!-- URL DEFINITIVA PENDIENTE: sustituir {{URL_DEMO}} por el dominio final
         cuando se suba al hosting (se apunta después). NO poner aquí
         la URL del Space ni inventar un dominio. Sin URL real, WhatsApp no
         puede resolver og:image; con el dominio puesto, la vista previa sale
         con título, descripción y logo. -->""")
rep("index.html", '<meta property="og:url" content="{{SITIO_WEB}}/" />',
    '<meta property="og:url" content="{{URL_DEMO}}/" />')
rep("index.html", '<meta property="og:title" content="{{NOMBRE_CLINICA}} — Clínica Dental Premium" />',
    f'<meta property="og:title" content="{FULL}" />')
rep("index.html",
    '<meta property="og:description" content="Clínica dental en {{CIUDAD}}, {{ESTADO}}: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en {{DIRECCION}}." />',
    '<meta property="og:description" content="Clínica dental en Leyes de Reforma 1a Sección, Iztapalapa, CDMX: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en No. 214, C. 10." />')
rep("index.html", '<meta property="og:image" content="{{SITIO_WEB}}/og-image.jpg" />',
    '<meta property="og:image" content="{{URL_DEMO}}/og-image.jpg" />')
rep("index.html", '<meta property="og:image:secure_url" content="{{SITIO_WEB}}/og-image.jpg" />',
    '<meta property="og:image:secure_url" content="{{URL_DEMO}}/og-image.jpg" />')
rep("index.html", '<meta property="og:type" content="website" />',
    '<meta property="og:type" content="website" />\n    <meta property="og:locale" content="es_MX" />')
rep("index.html", '<meta name="twitter:title" content="{{NOMBRE_CLINICA}} — Clínica Dental Premium" />',
    f'<meta name="twitter:title" content="{FULL}" />')
rep("index.html",
    '<meta name="twitter:description" content="Clínica dental en {{CIUDAD}}, {{ESTADO}}: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en {{DIRECCION}}." />',
    '<meta name="twitter:description" content="Clínica dental en Leyes de Reforma 1a Sección, Iztapalapa, CDMX: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en No. 214, C. 10." />')
rep("index.html", '<meta name="twitter:image" content="{{SITIO_WEB}}/og-image.jpg" />',
    '<meta name="twitter:image" content="{{URL_DEMO}}/og-image.jpg" />')
rep("index.html", '    <link rel="icon" type="image/png" href="{{SITIO_WEB}}/favicon.png" />\n', '')
rep("index.html", '    <link rel="canonical" href="{{SITIO_WEB}}/" />',
    '    <link rel="canonical" href="{{URL_DEMO}}/" />')
rep("index.html", '      "name": "{{NOMBRE_CLINICA}}",\n', f'      "name": "{FULL}",\n')
rep("index.html", '      "image": "{{SITIO_WEB}}/og-image.jpg",\n', '      "image": "{{URL_DEMO}}/og-image.jpg",\n')
rep("index.html", '      "url": "{{SITIO_WEB}}/",\n', '      "url": "{{URL_DEMO}}/",\n')
rep("index.html", '      "telephone": "+{{WHATSAPP}}",\n', f'      "telephone": "+{WA}",\n')
rep("index.html", '        "streetAddress": "{{DIRECCION}}",\n', f'        "streetAddress": "{DIRECCION}",\n')
rep("index.html", '        "addressLocality": "{{CIUDAD}}",\n', '        "addressLocality": "Iztapalapa",\n')
rep("index.html", '        "addressRegion": "{{ESTADO}}",\n', '        "addressRegion": "CDMX",\n')
rep("index.html", '        "postalCode": "{{CODIGO_POSTAL}}",\n', '        "postalCode": "09310",\n')
rep("index.html", '        "latitude": {{LATITUD}},\n', '        "latitude": 19.3624413,\n')
rep("index.html", '        "longitude": {{LONGITUD}}\n', '        "longitude": -99.0705346\n')
rep("index.html",
    '''          "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
          "opens": "{{HORA_APERTURA}}",
          "closes": "{{HORA_CIERRE}}"''',
    '''          "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Friday"],
          "opens": "10:00",
          "closes": "21:00"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": "Thursday",
          "opens": "10:00",
          "closes": "20:00"
        },
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": "Saturday",
          "opens": "09:00",
          "closes": "14:00"''')
rep("index.html", '        "https://wa.me/{{WHATSAPP}}"\n', f'        "https://wa.me/{WA}"\n')

# ---------- scripts/generate_pages.js ----------
rep("scripts/generate_pages.js", "<title>${t.title} | {{NOMBRE_CLINICA}}</title>",
    f"<title>${{t.title}} | {NOMBRE}</title>")
rep("scripts/generate_pages.js", '<meta property="og:title" content="${t.title} - {{NOMBRE_CLINICA}}" />',
    f'<meta property="og:title" content="${{t.title}} - {NOMBRE}" />')
rep("scripts/generate_pages.js",
    '    <meta property="og:image" content="{{SITIO_WEB}}/og-image.jpg" />\n', '')
rep("scripts/generate_pages.js",
    '<span class="font-bold text-2xl text-gray-900 tracking-tight">{{NOMBRE_CLINICA}}</span>',
    f'<span class="font-bold text-2xl text-gray-900 tracking-tight">{NOMBRE}</span>')
rep("scripts/generate_pages.js", 'href="https://wa.me/{{WHATSAPP}}?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita."',
    f'href="https://wa.me/{WA}?text=Hola.%20Me%20gustar%C3%ADa%20agendar%20una%20cita."')
rep("scripts/generate_pages.js", '<span class="font-bold text-2xl">{{NOMBRE_CLINICA}}</span>',
    f'<span class="font-bold text-2xl">{NOMBRE}</span>')
rep("scripts/generate_pages.js",
    '            <p class="text-white/40 text-xs sm:text-sm tracking-wider italic mt-2">Aviso de Publicidad COFEPRIS: {{COFEPRIS}}</p>\n', '')
rep("scripts/generate_pages.js", '<p class="text-gray-400 text-base md:text-lg">© 2026 {{NOMBRE_CLINICA}}. Todos los derechos reservados.</p>',
    f'<p class="text-gray-400 text-base md:text-lg">© 2026 {NOMBRE}. Todos los derechos reservados.</p>')

print("TODAS LAS SUSTITUCIONES OK")
