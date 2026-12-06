#!/usr/bin/env python3
"""Logo REAL #2 — Clinica Dental Dent's, recreado de la fachada real.

Fuente: foto principal de Google Maps (fachada de la clinica), revision
visual en vivo por el coordinador 2026-12-02 22:10 CST: ovalo grande con
"Dent'S" en azul y rojo, "CLINICA DENTAL" debajo y un diente a la izquierda.
Sustituye al logo inventado verde esmeralda (regla de Jairon: buscar el
logo real y ponerlo). Sin verde en ningun lado.
Tecnica: PIL, supersampleo 3x + LANCZOS, canvas 1516x420, fondo transparente
(mismo patron que make_logo.py de la demo #4)."""
from PIL import Image, ImageDraw, ImageFont

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

BLUE = (30, 64, 175)    # #1e40af — "Dent" + diente + borde del ovalo
RED = (220, 38, 38)     # #dc2626 — "'S"
WHITE = (255, 255, 255)
BLUE_DARK = (23, 37, 84)  # #172554 — fondo OG (degradado)
BLUE_MID = (30, 58, 138)  # #1e3a8a — fondo OG (degradado)

def font(size):
    return ImageFont.truetype(BOLD, int(size * SS))

def tooth_layer(size, fill):
    """Diente azul con brillo blanco, sobre fondo transparente.
    size: lado del cuadrado del diente."""
    S = size * SS
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    u = S / 100.0
    # Corona: dos lobulos + cuerpo
    d.ellipse([14*u, 8*u, 52*u, 50*u], fill=fill + (255,))
    d.ellipse([48*u, 8*u, 86*u, 50*u], fill=fill + (255,))
    d.rounded_rectangle([15*u, 26*u, 85*u, 74*u], radius=14*u, fill=fill + (255,))
    # Raices: dos rectangulos redondeados inclinados
    for cx, ang in [(33, 12), (67, -12)]:
        root = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        rd = ImageDraw.Draw(root)
        rd.rounded_rectangle([(cx-11)*u, 58*u, (cx+11)*u, 96*u], radius=10*u,
                             fill=fill + (255,))
        root = root.rotate(ang, center=(cx*u, 60*u), resample=Image.BICUBIC)
        layer = Image.alpha_composite(layer, root)
    # Brillo blanco: pequeno y suave arriba a la izquierda de la corona
    shine = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shine)
    sd.ellipse([27*u, 16*u, 39*u, 28*u], fill=WHITE + (220,))
    shine = shine.rotate(-25, center=(33*u, 22*u), resample=Image.BICUBIC)
    layer = Image.alpha_composite(layer, shine)
    return layer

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

BASE = "/home/hatch/workspace/clinicas-dentales/demos/02-clinica-dental-dents"

# ---------- Logo principal 1516x420 ----------
canvas = Image.new("RGBA", (W*SS, H*SS), (0, 0, 0, 0))
d = ImageDraw.Draw(canvas)
# Ovalo horizontal grande: fondo blanco, borde azul grueso
d.ellipse([10*SS, 10*SS, (W-10)*SS, (H-10)*SS],
          fill=WHITE + (255,), outline=BLUE + (255,), width=10*SS)
# Diente azul a la izquierda: 210 px en (150,105) — cabe ENTERO dentro
# del ovalo (el de 300 px se salia por arriba-izquierda y por abajo)
tooth = tooth_layer(210, BLUE)
canvas.paste(tooth, (150*SS, 105*SS), tooth)
d = ImageDraw.Draw(canvas)
# Textos: bloque centrado en la zona derecha del ovalo (x 400..1400).
# Titulo 175 px (el de 200 px empujaba el subtitulo contra la curva
# inferior derecha del ovalo y la "L" final quedaba tapada por el borde)
f_title = font(175)
title = "Dent\u2019s"  # Dent's con apostrofo tipografico
bb = d.textbbox((0, 0), title, font=f_title)
tw = bb[2] - bb[0]
# "Dent" azul + "'S" rojo: medir por partes para pintar en dos colores
f_t = font(175)
bb_dent = d.textbbox((0, 0), "Dent", font=f_t)
w_dent = bb_dent[2] - bb_dent[0]
bb_s = d.textbbox((0, 0), "\u2019s", font=f_t)
w_s = bb_s[2] - bb_s[0]
tw = w_dent + w_s
region_x0, region_x1 = 400*SS, 1400*SS
x_block = region_x0 + (region_x1 - region_x0 - tw) // 2
y_title = 88*SS
d.text((x_block - bb_dent[0], y_title - bb_dent[1]), "Dent", font=f_t,
       fill=BLUE + (255,))
d.text((x_block + w_dent - bb_s[0], y_title - bb_s[1]), "\u2019s", font=f_t,
       fill=RED + (255,))
# Subtitulo "CLINICA DENTAL" en azul, tracking amplio, mismo ancho que el titulo
f_sub = font(50)
sub = "CLINICA DENTAL"
nat = sum(d.textlength(ch, font=f_sub) for ch in sub)
track = (tw - nat) / max(len(sub) - 1, 1)
draw_tracked(d, (x_block, 283*SS), sub, f_sub, BLUE + (255,), track)
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- Favicon 512x512: miniatura del ovalo + diente, sin texto ----------
fav = Image.new("RGBA", (512*SS, 512*SS), (0, 0, 0, 0))
fd = ImageDraw.Draw(fav)
fd.ellipse([8*SS, 8*SS, 504*SS, 504*SS],
           fill=WHITE + (255,), outline=BLUE + (255,), width=14*SS)
tooth512 = tooth_layer(330, BLUE)
fav.paste(tooth512, (91*SS, 91*SS), tooth512)
fav = fav.resize((512, 512), Image.LANCZOS)
fav.save(BASE + "/public/favicon.png")
print("favicon.png", fav.size)

# ---------- OG image 1200x630: fondo azul, logo nuevo + direccion + telefono ----------
OW, OH = 1200, 630
og = Image.new("RGB", (OW*SS, OH*SS), BLUE_DARK)
od = ImageDraw.Draw(og)
for y in range(OH*SS):
    t = y / max(OH*SS - 1, 1)
    r = int(BLUE[0] + (BLUE_MID[0]-BLUE[0]) * t)
    g = int(BLUE[1] + (BLUE_MID[1]-BLUE[1]) * t)
    b = int(BLUE[2] + (BLUE_MID[2]-BLUE[2]) * t)
    od.line([(0, y), (OW*SS, y)], fill=(r, g, b))
lg = logo.copy()
lg_w = 880
lg_h = int(lg_w * H / W)
lg = lg.resize((lg_w*SS, lg_h*SS), Image.LANCZOS)
og.paste(lg, ((OW-lg_w)//2*SS, 58*SS), lg)
for i, line in enumerate(["Viveros 5, Sta. Mar\u00eda Aztahuacan, Iztapalapa, CDMX 09500",
                          "55 1546 8480"]):
    size = 46 if i == 0 else 52
    f_og = font(size)
    bb = od.textbbox((0, 0), line, font=f_og)
    tw2 = bb[2] - bb[0]
    while tw2 > 1120*SS:  # encoger si no cabe
        size -= 2
        f_og = font(size)
        bb = od.textbbox((0, 0), line, font=f_og)
        tw2 = bb[2] - bb[0]
    od.text(((OW*SS-tw2)//2 - bb[0], (428+i*64)*SS - bb[1]), line,
            font=f_og, fill=WHITE)
og = og.resize((OW, OH), Image.LANCZOS)
og.save(BASE + "/public/og-image.jpg", quality=92)
print("og-image.jpg", og.size)
