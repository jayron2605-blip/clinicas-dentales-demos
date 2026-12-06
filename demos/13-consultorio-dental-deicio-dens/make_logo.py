#!/usr/bin/env python3
"""Logo INVENTADO #13 — Consultorio dental deicio dens.

No se encontró logo real de ESTA clínica (en Maps solo Street View, se ve
un taller Castrol). Por la regla de Jairon ("si no tiene logo inventa uno")
se crea uno profesional, distinto a todos los anteriores:
- #1 azul, #2 óvalo azul/rojo, #3 morado, #4 diente azul/verde,
  #5 diente con brackets naranja coral, #6 turquesa, #7 rosa/azul marino,
  #8 azul marino/dorado, #9 escudo verde esmeralda.
Este: CÍRCULO azul petróleo #0F4C5C -> #0A3642 con diente blanco y
sonrisa lima #A3E635, + texto "deicio dens" (petróleo + lima oscuro)
y "CONSULTORIO DENTAL" debajo en gris.

Supersampleado 3x + LANCZOS para nitidez (misma técnica que #4/#9)."""
from PIL import Image, ImageDraw, ImageFont, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

PETROL = (15, 76, 92)        # #0F4C5C
PETROL_DARK = (10, 54, 66)   # #0A3642
PETROL_TEXT = (13, 60, 74)   # #0D3C4A — texto principal
LIME = (163, 230, 53)        # #A3E635 — acento en el icono
LIME_TEXT = (101, 163, 13)   # #65A30D — "dens" (legible sobre blanco)
GRAY_DARK = (55, 65, 81)     # #374151 — subtítulo
WHITE = (255, 255, 255)
INK = (30, 41, 59)

BASE = "/home/hatch/workspace/clinicas-dentales/demos/13-consultorio-dental-deicio-dens"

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

def circle_icon(size):
    """Círculo azul petróleo con degradado, diente blanco y sonrisa lima.
    Devuelve RGBA size*SS."""
    S = size * SS
    grad = Image.new("RGB", (1, S))
    px = grad.load()
    for y in range(S):
        t = y / max(S - 1, 1)
        px[0, y] = tuple(int(PETROL[i] + (PETROL_DARK[i] - PETROL[i]) * t)
                         for i in range(3))
    grad = grad.resize((S, S))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, S - 1, S - 1], fill=255)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    img.paste(grad, (0, 0), mask)
    # Diente blanco centrado, un poco arriba
    tm = tooth_mask(int(size * 0.58))
    tsize = tm.size[0]
    img.paste(Image.new("RGBA", (tsize, tsize), WHITE + (255,)),
              ((S - tsize) // 2, (S - tsize) // 2 - int(6 * SS)), tm)
    # Sonrisa lima: arco grueso bajo el diente
    d = ImageDraw.Draw(img)
    d.arc([int(0.28 * S), int(0.60 * S), int(0.72 * S), int(0.92 * S)],
          start=20, end=160, fill=LIME + (255,), width=int(7 * SS))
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
ic = circle_icon(370)
canvas.paste(ic, (25*SS, 25*SS), ic)
# Texto "deicio dens": "deicio" petróleo, " dens" lima oscuro
x0 = 450 * SS
f_title = font(BOLD, 150)
y_title = 78 * SS
for txt, color in [("deicio", PETROL_TEXT), (" dens", LIME_TEXT)]:
    d.text((x0, y_title), txt, font=f_title, fill=color + (255,))
    x0 += d.textlength(txt, font=f_title)
# Subtítulo con tracking, gris oscuro
f_sub = font(BOLD, 52)
draw_tracked(d, (454*SS, 272*SS), "CONSULTORIO DENTAL", f_sub,
             GRAY_DARK + (255,), 10*SS)
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- Favicon 512x512: solo el círculo con diente ----------
fav = Image.new("RGBA", (512*SS, 512*SS), (0, 0, 0, 0))
ic512 = circle_icon(432)
fav.paste(ic512, (40*SS, 40*SS), ic512)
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
lines = ["Av. México 171, Col. Zacatepec, Iztapalapa, CDMX 09500",
         "55 5642 4262"]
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

# ---------- Logo vectorial src/logo.svg (mismo lockup) ----------
svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1516" height="420" viewBox="0 0 1516 420">
  <defs>
    <linearGradient id="petrol" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0F4C5C"/>
      <stop offset="1" stop-color="#0A3642"/>
    </linearGradient>
  </defs>
  <circle cx="210" cy="210" r="185" fill="url(#petrol)"/>
  <g transform="translate(103,116) scale(2.14)">
    <path d="M50 12 C38 4 20 6 16 22 C12 38 20 52 24 66 C27 77 30 92 36 92 C42 92 40 78 44 70 C46 66 48 66 50 66 C52 66 54 66 56 70 C60 78 58 92 64 92 C70 92 73 77 76 66 C80 52 88 38 84 22 C80 6 62 4 50 12 Z" fill="#ffffff"/>
  </g>
  <path d="M 152 318 A 82 82 0 0 0 268 318" fill="none" stroke="#A3E635" stroke-width="14" stroke-linecap="round"/>
  <text x="450" y="205" font-family="Noto Sans, Arial, sans-serif" font-size="150" font-weight="bold" fill="#0D3C4A">deicio<tspan fill="#65A30D"> dens</tspan></text>
  <text x="454" y="320" font-family="Noto Sans, Arial, sans-serif" font-size="52" font-weight="bold" letter-spacing="10" fill="#374151">CONSULTORIO DENTAL</text>
</svg>
"""
open(BASE + "/src/logo.svg", "w").write(svg)
print("logo.svg written")
