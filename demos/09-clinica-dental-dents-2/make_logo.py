#!/usr/bin/env python3
"""Logo INVENTADO #9 — Clinica Dental Dent's 2.

No se encontró logo real de ESTA clínica en búsquedas ni listados
(ver DEMO.md). Por la regla de Jairon ("si no tiene logo inventa uno")
se crea uno profesional, distinto a todos los anteriores:
- #1 azul, #2 óvalo azul/rojo, #3 morado, #4 diente azul/verde,
  #5 rosa/magenta, #6 turquesa, #7 rojo, #8 azul marino/dorado.
Este: escudo CUADRADO REDONDEADO (no circular ni óvalo) con degradado
verde esmeralda #059669 -> #065F46 y diente blanco, + texto "Dent's 2"
en verde oscuro y "CLÍNICA DENTAL" debajo en gris.

Supersampleado 3x + LANCZOS para nitidez (misma técnica que #4)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

EMERALD = (5, 150, 105)      # #059669
EMERALD_DARK = (6, 95, 70)   # #065F46
EMERALD_DEEP = (6, 78, 59)   # #064E3B — texto principal
GRAY_DARK = (55, 65, 81)     # #374151 — subtítulo
WHITE = (255, 255, 255)
INK = (30, 41, 59)

BASE = "/home/hatch/workspace/clinicas-dentales/demos/09-clinica-dental-dents-2"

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

def shield(size):
    """Escudo cuadrado redondeado con degradado vertical esmeralda
    y diente blanco centrado. Devuelve RGBA size*SS."""
    S = size * SS
    # Degradado vertical #059669 -> #065F46
    grad = Image.new("RGB", (1, S))
    px = grad.load()
    for y in range(S):
        t = y / max(S - 1, 1)
        px[0, y] = tuple(int(EMERALD[i] + (EMERALD_DARK[i] - EMERALD[i]) * t)
                         for i in range(3))
    grad = grad.resize((S, S))
    # Máscara del cuadrado redondeado
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1],
                                           radius=int(S * 0.22), fill=255)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    img.paste(grad, (0, 0), mask)
    # Diente blanco centrado (con leve sombra interior: diente con opacidad)
    tm = tooth_mask(int(size * 0.66))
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
sh = shield(370)
canvas.paste(sh, (25*SS, 25*SS), sh)
# Texto "Dent's 2": "Dent's" verde oscuro, " 2" esmeralda
x0 = 450 * SS
f_title = font(BOLD, 150)
y_title = 78 * SS
for txt, color in [("Dent's", EMERALD_DEEP), (" 2", EMERALD)]:
    d.text((x0, y_title), txt, font=f_title, fill=color + (255,))
    x0 += d.textlength(txt, font=f_title)
# Subtítulo con tracking, gris oscuro
f_sub = font(BOLD, 52)
draw_tracked(d, (454*SS, 272*SS), "CLÍNICA DENTAL", f_sub,
             GRAY_DARK + (255,), 10*SS)
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- Favicon 512x512: solo el escudo con diente ----------
fav = Image.new("RGBA", (512*SS, 512*SS), (0, 0, 0, 0))
sh512 = shield(432)
fav.paste(sh512, (40*SS, 40*SS), sh512)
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
lines = ["Plan de Ayala, Mz. 78 Lt. 23 E, Col. Zona Urbana Ejidal",
         "Santa María Aztahuacan, Iztapalapa, CDMX 09570  •  55 7041 5360"]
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
