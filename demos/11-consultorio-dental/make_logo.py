#!/usr/bin/env python3
"""Logo INVENTADO #11 — CONSULTORIO DENTAL.

No se encontró logo real de ESTA clínica (solo foto Street View de un
edificio verde, sin rótulo con logo). Por la regla de Jairon ("si no tiene
logo inventa uno") se crea uno profesional, distinto a todos los anteriores:
- #1 azul, #2 óvalo azul/rojo, #3 morado, #4 diente azul/verde,
  #5 diente con brackets naranja coral, #6 turquesa, #7 rosa/azul marino,
  #8 azul marino/dorado, #9 escudo verde esmeralda.
Este: CÍRCULO burdeos/vino (#881337 -> #4C0519) con anillo dorado
y diente blanco, + texto "CONSULTORIO" en vino oscuro y "DENTAL"
debajo en dorado con tracking.

Supersampleado 3x + LANCZOS para nitidez (misma técnica que #4/#9)."""
from PIL import Image, ImageDraw, ImageFont, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

WINE = (136, 19, 55)        # #881337
WINE_DARK = (76, 5, 25)     # #4C0519
WINE_DEEP = (76, 5, 25)     # texto principal
GOLD = (180, 83, 9)         # #B45309 — subtítulo
GOLD_RING = (212, 175, 55)  # #D4AF37 — anillo del círculo
WHITE = (255, 255, 255)
INK = (30, 41, 59)

BASE = "/home/hatch/workspace/clinicas-dentales/demos/11-consultorio-dental"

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

def badge(size):
    """Círculo burdeos con degradado vertical, anillo dorado y diente
    blanco centrado. Devuelve RGBA size*SS."""
    S = size * SS
    # Degradado vertical #881337 -> #4C0519
    grad = Image.new("RGB", (1, S))
    px = grad.load()
    for y in range(S):
        t = y / max(S - 1, 1)
        px[0, y] = tuple(int(WINE[i] + (WINE_DARK[i] - WINE[i]) * t)
                         for i in range(3))
    grad = grad.resize((S, S))
    # Máscara del círculo
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, S - 1, S - 1], fill=255)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    img.paste(grad, (0, 0), mask)
    # Anillo dorado
    d = ImageDraw.Draw(img)
    ring = int(S * 0.028)
    d.ellipse([ring, ring, S - 1 - ring, S - 1 - ring],
              outline=GOLD_RING + (255,), width=int(S * 0.022))
    # Diente blanco centrado
    tm = tooth_mask(int(size * 0.60))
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
bd = badge(370)
canvas.paste(bd, (25*SS, 25*SS), bd)
# Texto "CONSULTORIO" en vino oscuro, auto-ajuste si no cabe
x0 = 450 * SS
size = 150
f_title = font(BOLD, size)
while d.textlength("CONSULTORIO", font=f_title) > 1040 * SS and size > 80:
    size -= 5
    f_title = font(BOLD, size)
y_title = 78 * SS
d.text((x0, y_title), "CONSULTORIO", font=f_title, fill=WINE_DEEP + (255,))
print("title size:", size)
# Subtítulo "DENTAL" dorado con tracking
f_sub = font(BOLD, 52)
draw_tracked(d, (454*SS, 272*SS), "DENTAL", f_sub,
             GOLD + (255,), 40*SS)
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- Favicon 512x512: solo el círculo con diente ----------
fav = Image.new("RGBA", (512*SS, 512*SS), (0, 0, 0, 0))
bd512 = badge(432)
fav.paste(bd512, (40*SS, 40*SS), bd512)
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
lines = ["Anillo de Circunvalacion 34A, Iztapalapa, CDMX 09570",
         "55 3240 5253"]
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
