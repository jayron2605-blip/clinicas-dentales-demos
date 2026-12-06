#!/usr/bin/env python3
"""Logo #8 — ORTHO STAR DENTAL (INVENTADO, no se encontró logo real).

No se encontró logo real de la clínica en ninguna fuente pública
(búsquedas web 2026-12-02/03: exa.ai, clinicascerca.com, dentistamexico.com;
sin Facebook/Instagram/web propia). Por la regla de Jairon se crea uno
profesional con su nombre.

Paleta AZUL MARINO + DORADO (distinta a #1 azul claro, #2 óvalo azul/rojo,
#3 morado, #4 diente azul/verde, #5 rosa/magenta, #6 turquesa, #7 rojo):
  NAVY #1E3A8A — estrella? no: diente azul marino dentro de estrella dorada
  GOLD #F59E0B — estrella de 5 puntas
Diseño: estrella dorada grande con un diente azul marino centrado dentro
("Ortho Star" = ortodoncia + estrella). Texto: "ORTHO STAR" azul marino
bold + "DENTAL" dorado con tracking ancho debajo.

Supersampleado 3x + LANCZOS (misma técnica que #4).
Archivos: src/logo.png (1516x420, transparente), src/logo.svg (mismo lockup),
public/favicon.png (512x512, solo estrella+diente), public/og-image.jpg
(1200x630, logo centrado + dirección y teléfono verificados).
"""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

NAVY = (30, 58, 138)    # #1E3A8A
GOLD = (245, 158, 11)   # #F59E0B
WHITE = (255, 255, 255)
INK = (30, 41, 59)
GRAY = (100, 116, 139)

BASE = "/home/hatch/workspace/clinicas-dentales/demos/08-ortho-star-dental"


def font(path, size):
    return ImageFont.truetype(path, int(size * SS))


def star_points(cx, cy, r_outer, r_inner, rot=-90):
    pts = []
    for i in range(10):
        r = r_outer if i % 2 == 0 else r_inner
        ang = math.radians(rot + i * 36)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def tooth_mask(S):
    """Silueta de diente (máscara L) en un cuadrado S x S, técnica #4."""
    u = S / 100.0
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([8*u, 6*u, 48*u, 52*u], fill=255)    # lóbulo izquierdo
    md.ellipse([52*u, 6*u, 92*u, 52*u], fill=255)   # lóbulo derecho
    md.rounded_rectangle([10*u, 28*u, 90*u, 78*u], radius=12*u, fill=255)
    for cx, ang in [(31, 10), (69, -10)]:           # raíces
        root = Image.new("L", (S, S), 0)
        rd = ImageDraw.Draw(root)
        rd.rounded_rectangle([(cx-10)*u, 58*u, (cx+10)*u, 97*u],
                             radius=9*u, fill=255)
        root = root.rotate(ang, center=(cx*u, 60*u), resample=Image.BICUBIC)
        mask = ImageChops.lighter(mask, root)
    return mask


def icon_rgba(size):
    """Estrella dorada + diente azul marino dentro. size: lado final px."""
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = cy = S / 2
    d.polygon(star_points(cx, cy, 0.48*S, 0.20*S), fill=GOLD + (255,))
    # diente azul centrado, ligeramente más chico que la estrella
    t = int(0.52 * S)
    mask = tooth_mask(t)
    tooth = Image.new("RGBA", (t, t), NAVY + (255,))
    img.paste(tooth, ((S - t)//2, (S - t)//2 + int(0.02*S)), mask)
    return img


def draw_tracked(draw, x, y, text, fnt, fill, tracking):
    """Dibuja texto con tracking manual; devuelve el ancho total."""
    total = 0
    widths = []
    for ch in text:
        w = draw.textlength(ch, font=fnt)
        widths.append(w)
        total += w + tracking
    total -= tracking
    cx = x
    for ch, w in zip(text, widths):
        draw.text((cx, y), ch, font=fnt, fill=fill + (255,))
        cx += w + tracking
    return total


# ---------------- logo.png (1516 x 420, transparente) ----------------
CW, CH = W * SS, H * SS
canvas = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
ICON = 380  # lado final del icono
icon = icon_rgba(ICON)
canvas.paste(icon, (int(20*SS), (CH - ICON*SS)//2), icon)

d = ImageDraw.Draw(canvas)
TX = int(440 * SS)          # inicio del texto
f1 = font(BOLD, 138)        # "ORTHO STAR"
f2 = font(BOLD, 92)         # "DENTAL"
d.text((TX, int(58*SS)), "ORTHO STAR", font=f1, fill=NAVY + (255,))
draw_tracked(d, TX, int(238*SS), "DENTAL", f2, GOLD, tracking=int(38*SS))

logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(f"{BASE}/src/logo.png")
print("logo.png:", logo.size)

# ---------------- logo.svg (mismo lockup) ----------------
star_pts = " ".join(f"{x:.1f},{y:.1f}"
                    for x, y in star_points(200, 210, 182, 76))
# diente simplificado en SVG: dos lóbulos + cuerpo + raíces (path)
tooth_path = ("M155,150 C155,120 175,105 195,118 C205,125 210,135 210,150 "
              "L210,175 C210,205 200,235 190,258 C185,270 175,268 172,255 "
              "L168,215 C166,200 160,195 155,205 L150,248 C148,262 138,264 "
              "133,252 C124,228 118,200 118,172 L118,150 C118,132 135,118 "
              "155,150 Z")
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1516" height="420" viewBox="0 0 1516 420">
  <polygon points="{star_pts}" fill="#F59E0B"/>
  <path d="{tooth_path}" fill="#1E3A8A"/>
  <text x="440" y="205" font-family="Arial, Helvetica, sans-serif" font-size="138" font-weight="bold" fill="#1E3A8A">ORTHO STAR</text>
  <text x="440" y="330" font-family="Arial, Helvetica, sans-serif" font-size="92" font-weight="bold" letter-spacing="38" fill="#F59E0B">DENTAL</text>
</svg>
"""
open(f"{BASE}/src/logo.svg", "w").write(svg)
print("logo.svg escrito")

# ---------------- favicon.png (512 x 512, solo icono) ----------------
fav = icon_rgba(512).resize((512, 512), Image.LANCZOS)
fav.save(f"{BASE}/public/favicon.png")
print("favicon.png:", fav.size)

# ---------------- og-image.jpg (1200 x 630) ----------------
OW, OH = 1200, 630
og = Image.new("RGB", (OW, OH), (255, 255, 255))
od = ImageDraw.Draw(og)
# franja dorada fina arriba y abajo
od.rectangle([0, 0, OW, 10], fill=GOLD)
od.rectangle([0, OH-10, OW, OH], fill=GOLD)
lg = logo.resize((880, int(880*420/1516)), Image.LANCZOS)
og.paste(lg, ((OW - lg.width)//2, 92), lg)
f_addr = ImageFont.truetype(REG, 32)
f_tel = ImageFont.truetype(BOLD, 40)
t1 = "Av. de las Torres 3-60 lote, Col. San Miguel Teotongo"
t1b = "Iztapalapa, CDMX 09630"
t2 = "55 3398 4874"
w1 = od.textlength(t1, font=f_addr)
w1b = od.textlength(t1b, font=f_addr)
w2 = od.textlength(t2, font=f_tel)
od.text(((OW-w1)/2, 415), t1, font=f_addr, fill=GRAY)
od.text(((OW-w1b)/2, 455), t1b, font=f_addr, fill=GRAY)
od.text(((OW-w2)/2, 505), t2, font=f_tel, fill=NAVY)
og.save(f"{BASE}/public/og-image.jpg", quality=90)
print("og-image.jpg:", og.size)
