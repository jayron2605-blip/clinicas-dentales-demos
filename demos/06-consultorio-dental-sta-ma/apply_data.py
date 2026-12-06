#!/usr/bin/env python3
"""Aplica los datos verificados de Consultorio dental Sta Ma (#6) a la copia
de la plantilla. Sin horario verificado en ninguna fuente -> se QUITA la
tarjeta de Horario, la línea 🕐 del pie y openingHours del JSON-LD.
Sin email / Facebook / Instagram verificados -> se QUITAN esas secciones.
WhatsApp 525556422927 se pone tal cual (Excel: 'Por verificar')."""
import re, sys

BASE = "/home/hatch/workspace/clinicas-dentales/demos/06-consultorio-dental-sta-ma"
NOMBRE = "Consultorio dental Sta Ma"
DIRECCION = "Av. de Las Torres Eje 6 Sur 462 B Mz42, Col. Zona Urbana Ejidal Santa María Aztahuacan, Iztapalapa, CDMX 09570"
ZONA = "Zona Urbana Ejidal Santa María Aztahuacan, Iztapalapa, Ciudad de México"
TEL = "55 5642 2927"
WA = "525556422927"
MAPA = ("https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d3764.3!2d-99.0245199!3d19.3577216!"
        "3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x85d1fd455d2c34b5%3A0xb8106509c7082f8a!"
        "2sConsultorio%20dental%20Sta%20Ma!5e0!3m2!1ses!2smx!4v1796274480125!5m2!1ses!2smx")

def rep(path, old, new, count=None):
    with open(path, encoding="utf-8") as f:
        s = f.read()
    n = s.count(old)
    if count is not None and n != count:
        print(f"ERROR {path}: '{old[:60]}...' aparece {n}x, esperaba {count}x")
        sys.exit(1)
    if n == 0:
        print(f"ERROR {path}: no encontrado: '{old[:80]}...'")
        sys.exit(1)
    s = s.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print(f"  {path.split('/')[-1]}: {n}x <- {old[:50]!r}")

app = BASE + "/src/App.tsx"
print("App.tsx:")
# 1. Logo: import real
rep(app, """import { motion, AnimatePresence } from "framer-motion";
// Logo de la clínica: pon el archivo del logo en src/logo.png
// o cambia esta constante por su ruta. Placeholder: {{LOGO}}
const logo = "{{LOGO}}";""",
"""import { motion, AnimatePresence } from "framer-motion";
import logoImg from "./logo.png";
// Logo INVENTADO de la clínica (no se encontró logo real en ninguna fuente):
// diente blanco con contorno teal #14B8A6/#0F766E y sonrisa + "Sta Ma".
const logo = logoImg;""", 1)
# 2. Quitar imports sin uso (Mail, Facebook, Instagram)
rep(app, "  Mail,\n", "", 1)
rep(app, "  Facebook,\n", "", 1)
rep(app, "  Instagram,\n", "", 1)
# 3. Teléfono / WhatsApp (orden: primero el wa.me con prefijo 52)
rep(app, "52{{WHATSAPP}}", WA, 2)
rep(app, "<strong>{{WHATSAPP}}</strong>", f"<strong>{TEL}</strong>", 1)
rep(app, "{{WHATSAPP}}", WA, 2)  # tarjeta Teléfono + pie Contacto
rep(app, "{{TELEFONO}}", TEL, 3)
# 4. Nombre / dirección / zona
rep(app, "{{NOMBRE_CLINICA}}", NOMBRE, 8)
rep(app, "{{DIRECCION}}", DIRECCION, 3)
rep(app, "{{ZONA_CIUDAD}}", ZONA, 2)
# 5. Header logo: 36px móvil / 48px escritorio, sin scale ni clip
rep(app, """                className="h-[60px] lg:h-[80px] w-auto scale-110 object-contain transition-transform duration-300 hover:scale-125"
                style={{ clipPath: "inset(0 0 8px 0)" }}""",
"""                className="h-9 lg:h-12 w-auto object-contain" """, 1)
# 6. Menú móvil: logo sin brightness-200
rep(app, """                className="h-10 brightness-200"
""", """                className="h-9 w-auto object-contain"
""", 1)
# 7. Quitar logo del hero (empieza directo con el titular)
rep(app, """            <div className="hero-animate flex justify-center mb-10">
              <div className="relative group">
                {/* Simplified Ultra-Glow for Performance */}
                <div className="absolute inset-[-20%] bg-gradient-to-r from-white/60 via-cyan-200/40 to-white/60 blur-[60px] rounded-full animate-float1" />
                <img
                  src={logo}
                  alt="Consultorio dental Sta Ma Logo"
                  fetchPriority="high"
                  decoding="async"
                  className="relative z-10 h-40 sm:h-60 w-auto drop-shadow-[0_0_40px_rgba(255,255,255,0.6)] brightness-110 transition-transform duration-500 hover:scale-105"
                />
              </div>
            </div>

""", "", 1)
# 8. Quitar tarjeta de Horario (sin horario verificado) y de Email
rep(app, """                {
                  icon: Clock,
                  title: "Horario",
                  lines: ["{{HORARIO}}"],
                  color: "from-violet-400 to-purple-500",
                },
""", "", 1)
rep(app, """                {
                  icon: Mail,
                  title: "Email",
                  lines: ["{{EMAIL}}"],
                  color: "from-pink-400 to-rose-500",
                },
""", "", 1)
# 9. Mapa oficial (patrón embed?pb= con su place ID)
rep(app, "{{MAPA_EMBED}}", MAPA, 1)
rep(app, 'referrerPolicy="no-referrer-when-downgrade"',
    'referrerPolicy="strict-origin-when-cross-origin"', 1)
# 10. Pie: logo imagen -> texto; quitar botones FB/IG + COFEPRIS
rep(app, """                <img
                  src={logo}
                  alt="Consultorio dental Sta Ma Logo"
                  loading="lazy"
                  fetchPriority="low"
                  decoding="async"
                  className="h-20 sm:h-28 mb-4 sm:mb-5 brightness-200 object-contain mx-auto lg:mx-0"
                />""",
"""                <div className="mb-4 sm:mb-5">
                  <p className="font-display text-2xl font-bold text-white leading-tight">
                    Sta Ma
                  </p>
                  <p className="text-dental-300 text-[11px] sm:text-xs tracking-[0.2em] font-semibold">
                    CONSULTORIO DENTAL
                  </p>
                </div>""", 1)
rep(app, """                <div className="flex flex-col items-center lg:items-start gap-4">
                  <div className="flex gap-3 justify-center lg:justify-start">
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
                </div>
""", "", 1)
# 11. Pie Contacto: quitar email y horario
rep(app, "                  <p>✉️ {{EMAIL}}</p>\n", "", 1)
rep(app, """                  <div className="pt-2 mt-2 border-t border-white/5">
                    <p>🕐 {{HORARIO}}</p>
                  </div>
""", "", 1)

idx = BASE + "/index.html"
print("index.html:")
DESC = ("Clínica dental en Zona Urbana Ejidal Santa María Aztahuacan, Iztapalapa, CDMX: "
        "odontología general, limpieza, diagnóstico digital, estética y rehabilitación. "
        "Atención personalizada en Av. de Las Torres Eje 6 Sur 462 B Mz42.")
rep(idx, """    <!-- {{SITIO_WEB}} = dominio final SIN / final. Se apunta DESPUÉS, cuando
         la demo se suba al hosting (og:url, canonical, og:image, twitter:image,
         JSON-LD url/image). No inventar dominio ni usar la URL del Space.
         og-image.jpg (1200x630) se genera por clínica a partir de su logo
         (ver README: public/og-image.jpg). Sin dominio real, WhatsApp no
         resuelve og:image. -->""",
"""    <!-- URL DEFINITIVA PENDIENTE: sustituir {{URL_DEMO}} por el dominio final
         cuando se suba al hosting (se apunta después). NO poner aquí
         la URL del Space ni inventar un dominio. Sin URL real, WhatsApp no
         puede resolver og:image; con el dominio puesto, la vista previa sale
         con título, descripción y logo. -->""", 1)
rep(idx, "{{SITIO_WEB}}", "{{URL_DEMO}}")
rep(idx, "{{NOMBRE_CLINICA}} — Clínica Dental Premium", NOMBRE, 3)
rep(idx, "Clínica dental en {{CIUDAD}}, {{ESTADO}}: odontología general, limpieza, diagnóstico digital, estética y rehabilitación. Atención personalizada en {{DIRECCION}}.", DESC, 3)
rep(idx, "{{WHATSAPP}}", WA, 2)
rep(idx, "{{DIRECCION}}", DIRECCION, 1)
rep(idx, "{{CIUDAD}}", "Iztapalapa", 1)
rep(idx, "{{ESTADO}}", "CDMX", 1)
rep(idx, "{{CODIGO_POSTAL}}", "09570", 1)
rep(idx, "{{LATITUD}}", "19.3577216", 1)
rep(idx, "{{LONGITUD}}", "-99.0245199", 1)
# Quitar openingHoursSpecification (sin horario verificado)
rep(idx, """      "openingHoursSpecification": [
        {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
          "opens": "{{HORA_APERTURA}}",
          "closes": "{{HORA_CIERRE}}"
        }
      ],
""", "", 1)
# Quitar el link de favicon con placeholder; queda el /favicon.png
rep(idx, """    <link rel="icon" type="image/png" href="{{URL_DEMO}}/favicon.png" />
""", "", 1)
# og:locale como en #4
rep(idx, """    <meta property="og:image:type" content="image/jpeg" />
""", """    <meta property="og:image:type" content="image/jpeg" />
    <meta property="og:locale" content="es_MX" />
""", 1)
print("OK")
