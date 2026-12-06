#!/usr/bin/env python3
"""Logo INVENTADO #12 — Clínica Dental Santa Teresa.

No se encontró logo propio: solo el letrero luminoso
"CLINICA DENTAL / SANTA TERESA". Por la regla de Jairon
("si no tiene logo inventa uno") se crea uno profesional,
distinto a todos los anteriores:
- #1 azul, #2 óvalo azul/rojo, #3 morado, #4 diente azul/verde,
  #5 diente con brackets naranja coral, #6 turquesa, #7 rosa/azul
  marino, #8 azul marino/dorado, #9 escudo cuadrado verde esmeralda.
Este: MEDALLÓN CIRCULAR TERRACOTA cálido (#EA580C -> #9A3412)
con diente blanco, + texto "Santa Teresa" en terracota oscuro
y "CLÍNICA DENTAL" debajo en gris.

Supersampleado 3x + LANCZOS para nitidez (misma técnica que #4/#9)."""
from PIL import Image, ImageDraw, ImageFont, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

TERRA = (234, 88, 12)       # #EA580C
TERRA_DARK = (154, 52, 18)  # #9A3412
TERRA_DEEP = (124, 45, 18)  # #7C2D12 — texto principal
GRAY_DARK = (55, 65, 81)    # #374151 — subtítulo
WHITE = (255, 255, 255)
INK = (30, 41, 59)

BASE = "/home/hatch/workspace/clinicas-dentales/demos/12-clinica-dental-santa-teresa"

def font(path, size):
    return ImageFont.truetype(path, int(size * SS))

def tooth_mask(size):
    """Silueta de diente (máscara L) en un cuadrado size*SS."""
    S = size * SS
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    u = S / 100.0
    md.ellipse([8*u, 6*u, 48*u, 52*u], fill=255)   # lóbulo izquierdo
    md.ellipse([52*u, 6*u, 92*u, 52*u], fill=255)  # lóbulo derecho
    md.rounded_rectangle([10*u, 28*u, 90*u, 78*u], radius=12*u, fill=255)
    for cx, ang in [(31, 10), (69, -10)]:          # raíces
        root = Image.new("L", (S, S), 0)
        rd = ImageDraw.Draw(root)
        rd.rounded_rectangle([(cx-10)*u, 58*u, (cx+10)*u, 97*u],
                             radius=9*u, fill=255)
        root = root.rotate(ang, center=(cx*u, 60*u), resample=Image.BICUBIC)
        mask = ImageChops.lighter(mask, root)
    return mask

def medallion(size):
    """Medallón circular con degradado vertical terracota
    y diente blanco centrado. Devuelve RGBA size*SS."""
    S = size * SS
    grad = Image.new("RGB", (1, S))
    px = grad.load()
    for y in range(S):
        t = y / max(S - 1, 1)
        px[0, y] = tuple(int(TERRA[i] + (TERRA_DARK[i] - TERRA[i]) * t)
                         for i in range(3))
    grad = grad.resize((S, S))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, S - 1, S - 1], fill=255)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    img.paste(grad, (0, 0), mask)
    # Anillo interior fino blanco semitransparente
    ring = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    rd.ellipse([int(S*0.045), int(S*0.045), int(S*0.955), int(S*0.955)],
               outline=WHITE + (90,), width=int(4*SS))
    img = Image.alpha_composite(img, ring)
    tm = tooth_mask(int(size * 0.62))
    tsize = tm.size[0]
    img.paste(Image.new("RGBA", (tsize, tsize), WHITE + (255,)),
              ((S - tsize) // 2, (S - tsize) // 2), tm)
    return img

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
med = medallion(370)
canvas.paste(med, (25*SS, 25*SS), med)
# Texto "Santa Teresa" con auto-ajuste para que quepa (x=450..1476)
x0 = 450 * SS
max_w = (W - 450 - 40) * SS
size = 140
f_title = font(BOLD, size)
while d.textlength("Santa Teresa", font=f_title) > max_w and size > 60:
    size -= 5
    f_title = font(BOLD, size)
print("title font size:", size)
y_title = 78 * SS
d.text((x0, y_title), "Santa Teresa", font=f_title, fill=TERRA_DEEP + (255,))
# Subtítulo con tracking, gris oscuro
f_sub = font(BOLD, 52)
draw_tracked(d, (454*SS, 272*SS), "CLÍNICA DENTAL", f_sub,
             GRAY_DARK + (255,), 10*SS)
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- Favicon 512x512: solo el medallón con diente ----------
fav = Image.new("RGBA", (512*SS, 512*SS), (0, 0, 0, 0))
med512 = medallion(432)
fav.paste(med512, (40*SS, 40*SS), med512)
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
lg_w = 880
lg_h = int(lg_w * H / W)
lg = logo.resize((lg_w*SS, lg_h*SS), Image.LANCZOS)
og.paste(lg, ((OW - lg_w)//2 * SS, 62*SS), lg)
lines = ["Cayetano Andrade 52, Col. Zona Urbana Ejidal",
         "Santa Martha Acatitla Sur, Iztapalapa, CDMX 09510  •  55 7159 3805"]
f_og = font(BOLD, 42)
for i, line in enumerate(lines):
    f = f_og
    bb = od.textbbox((0, 0), line, font=f)
    while bb[2] - bb[0] > 1120 * SS:  # auto-ajuste si no cabe
        f = ImageFont.truetype(BOLD, int(f.size * 0.95))
        bb = od.textbbox((0, 0), line, font=f)
    tw = bb[2] - bb[0]
    od.text(((OW*SS - tw)/2 - bb[0], (392 + i*62)*SS - bb[1]),
            line, font=f, fill=INK)
og = og.resize((OW, OH), Image.LANCZOS)
og.save(BASE + "/public/og-image.jpg", quality=92)
print("og-image.jpg", og.size)

# ---------- SVG vectorial del mismo lockup ----------
svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1516" height="420" viewBox="0 0 1516 420">
  <defs>
    <linearGradient id="terra" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#EA580C"/>
      <stop offset="1" stop-color="#9A3412"/>
    </linearGradient>
  </defs>
  <!-- Medallón circular terracota + diente blanco -->
  <g transform="translate(25,25)">
    <circle cx="185" cy="185" r="185" fill="url(#terra)"/>
    <circle cx="185" cy="185" r="168" fill="none" stroke="#ffffff" stroke-opacity="0.35" stroke-width="4"/>
    <path fill="#ffffff" transform="translate(70,70) scale(2.3)" d="M50 18 C38 6 18 8 16 26 C14 40 22 48 24 62 C26 76 22 88 26 94 C30 98 36 92 37 78 C38 66 42 60 50 60 C58 60 62 66 63 78 C64 92 70 98 74 94 C78 88 74 76 76 62 C78 48 86 40 84 26 C82 8 62 6 50 18 Z"/>
  </g>
  <!-- Texto: "Santa Teresa" terracota oscuro -->
  <text x="450" y="205" font-family="Noto Sans, Arial, sans-serif" font-size="125" font-weight="700" fill="#7C2D12">Santa Teresa</text>
  <text x="454" y="325" font-family="Noto Sans, Arial, sans-serif" font-size="52" font-weight="700" letter-spacing="10" fill="#374151">CLÍNICA DENTAL</text>
</svg>
'''
open(BASE + "/src/logo.svg", "w").write(svg)
print("logo.svg written")
