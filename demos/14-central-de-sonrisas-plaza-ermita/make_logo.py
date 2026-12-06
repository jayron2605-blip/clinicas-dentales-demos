#!/usr/bin/env python3
"""Logo REAL #14 — Central de Sonrisas (recreado fielmente).

La ficha de Google Maps muestra el logo real "Central de Sonrisas®":
"Central de" en azul oscuro/negro y "Sonrisas" con cada letra en un
color distinto (rosa, naranja, amarillo, verde, azul). No se inventa
otro logo: se recrea ese mismo como imagen limpia.
- Título: "Central de " azul oscuro #1B2A4A + "Sonrisas" multicolor.
- Subtítulo: "CLÍNICA DENTAL • PLAZA ERMITA" gris oscuro con tracking.
- Fondo transparente; el header es blanco, así que se lee bien. En el
  hero el logo NO aparece (solo en el header, una vez).
- Favicon 512x512: diente azul oscuro sobre pastilla blanca redondeada.
- OG 1200x630: fondo claro, logo centrado + dirección y teléfono reales.

Supersampleado 3x + LANCZOS para nitidez (misma técnica que #1–#13)."""
from PIL import Image, ImageDraw, ImageFont, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

NAVY = (27, 42, 74)        # #1B2A4A — "Central de" (azul oscuro)
GRAY_DARK = (55, 65, 81)   # #374151 — subtítulo
WHITE = (255, 255, 255)
INK = (30, 41, 59)
# Colores de "Sonrisas", una letra cada uno (como el logo real)
SONRISAS_COLORS = [
    (236, 72, 153),   # S rosa #EC4899
    (249, 115, 22),   # o naranja #F97316
    (234, 179, 8),    # n amarillo #EAB308
    (34, 197, 94),    # r verde #22C55E
    (59, 130, 246),   # i azul #3B82F6
    (236, 72, 153),   # s rosa
    (249, 115, 22),   # a naranja
    (234, 179, 8),    # s amarillo
]
SONRISAS_HEX = ["#EC4899", "#F97316", "#EAB308", "#22C55E",
                "#3B82F6", "#EC4899", "#F97316", "#EAB308"]

BASE = "/home/hatch/workspace/clinicas-dentales/demos/14-central-de-sonrisas-plaza-ermita"

def font(path, size):
    return ImageFont.truetype(path, int(size * SS))

def tooth_mask(size):
    """Silueta de diente (máscara L) en un cuadrado size*SS."""
    S = size * SS
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    u = S / 100.0
    md.ellipse([8*u, 6*u, 48*u, 52*u], fill=255)
    md.ellipse([52*u, 6*u, 92*u, 52*u], fill=255)
    md.rounded_rectangle([10*u, 28*u, 90*u, 78*u], radius=12*u, fill=255)
    for cx, ang in [(31, 10), (69, -10)]:
        root = Image.new("L", (S, S), 0)
        rd = ImageDraw.Draw(root)
        rd.rounded_rectangle([(cx-10)*u, 58*u, (cx+10)*u, 97*u],
                             radius=9*u, fill=255)
        root = root.rotate(ang, center=(cx*u, 60*u), resample=Image.BICUBIC)
        mask = ImageChops.lighter(mask, root)
    return mask

def tracked_width(d, text, fnt, tracking):
    w = 0
    for ch in text:
        w += d.textlength(ch, font=fnt) + tracking
    return w - tracking

def draw_tracked(d, xy, text, fnt, fill, tracking):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + tracking

# ---------- Logo principal 1516x420, fondo transparente ----------
canvas = Image.new("RGBA", (W*SS, H*SS), (0, 0, 0, 0))
d = ImageDraw.Draw(canvas)
f_title = font(BOLD, 148)
# Medir el título completo para centrarlo
parts = [("Central de ", NAVY)] + [(ch, SONRISAS_COLORS[i])
                                   for i, ch in enumerate("Sonrisas")]
total_w = sum(d.textlength(t, font=f_title) for t, _ in parts)
x = (W*SS - total_w) / 2
y_title = 62 * SS
for txt, color in parts:
    d.text((x, y_title), txt, font=f_title, fill=color + (255,))
    x += d.textlength(txt, font=f_title)
# Subtítulo con tracking, centrado
f_sub = font(BOLD, 46)
sub = "CLÍNICA DENTAL • PLAZA ERMITA"
sub_w = tracked_width(d, sub, f_sub, 9*SS)
draw_tracked(d, ((W*SS - sub_w)/2, 268*SS), sub, f_sub,
             GRAY_DARK + (255,), 9*SS)
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- Favicon 512x512: pastilla blanca + diente azul oscuro ----------
fav = Image.new("RGBA", (512*SS, 512*SS), (0, 0, 0, 0))
fd = ImageDraw.Draw(fav)
fd.rounded_rectangle([20*SS, 20*SS, 492*SS, 492*SS], radius=110*SS,
                     fill=WHITE + (255,))
tm = tooth_mask(330)
fav.paste(Image.new("RGBA", tm.size, NAVY + (255,)),
          ((512*SS - tm.size[0])//2, (512*SS - tm.size[1])//2 - 10*SS), tm)
# Sonrisa blanca recortada en el diente
smile = Image.new("L", (512*SS, 512*SS), 0)
sd = ImageDraw.Draw(smile)
sd.arc([150*SS, 150*SS, 362*SS, 330*SS], start=25, end=155,
       fill=255, width=26*SS)
fav.paste(Image.new("RGBA", (512*SS, 512*SS), WHITE + (255,)),
          (0, 0), smile)
fav = fav.resize((512, 512), Image.LANCZOS)
fav.save(BASE + "/public/favicon.png")
print("favicon.png", fav.size)

# ---------- OG image 1200x630: fondo claro, logo + dirección + teléfono ----------
OW, OH = 1200, 630
og = Image.new("RGB", (OW*SS, OH*SS), (255, 255, 255))
od = ImageDraw.Draw(og)
for y in range(OH*SS):
    t = y / max(OH*SS - 1, 1)
    c = int(255 + (241 - 255) * t)
    od.line([(0, y), (OW*SS, y)],
            fill=(c, c + 1 if c < 254 else 255, 248 if c > 248 else c + 7))
lg_w = 920
lg_h = int(lg_w * H / W)
lg = logo.resize((lg_w*SS, lg_h*SS), Image.LANCZOS)
og.paste(lg, ((OW - lg_w)//2 * SS, 58*SS), lg)
lines = ["Ermita Iztapalapa 3417, Col. Xalpa, Iztapalapa, CDMX 09640",
         "Plaza Ermita Iztapalapa  •  55 1641 9475"]
f_og = font(BOLD, 42)
for i, line in enumerate(lines):
    f = f_og
    bb = od.textbbox((0, 0), line, font=f)
    while bb[2] - bb[0] > 1120 * SS:
        f = ImageFont.truetype(BOLD, int(f.size * 0.95))
        bb = od.textbbox((0, 0), line, font=f)
    tw = bb[2] - bb[0]
    od.text(((OW*SS - tw)/2 - bb[0], (392 + i*62)*SS - bb[1]),
            line, font=f, fill=INK)
og = og.resize((OW, OH), Image.LANCZOS)
og.save(BASE + "/public/og-image.jpg", quality=92)
print("og-image.jpg", og.size)

# ---------- SVG con la misma composición ----------
tspans = ('<tspan fill="#1B2A4A">Central de </tspan>' +
          "".join(f'<tspan fill="{SONRISAS_HEX[i]}">{ch}</tspan>'
                  for i, ch in enumerate("Sonrisas")))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1516 420" width="1516" height="420" role="img" aria-label="Central de Sonrisas">
  <text x="758" y="205" text-anchor="middle" font-family="Noto Sans, Arial, sans-serif" font-size="148" font-weight="700" textLength="1400" lengthAdjust="spacingAndGlyphs">{tspans}</text>
  <text x="758" y="330" text-anchor="middle" font-family="Noto Sans, Arial, sans-serif" font-size="46" font-weight="700" letter-spacing="9" fill="#374151">CLÍNICA DENTAL • PLAZA ERMITA</text>
</svg>
'''
open(BASE + "/src/logo.svg", "w").write(svg)
print("logo.svg escrito")
