#!/usr/bin/env python3
"""Logo REAL RECREADO #10 — Clínica Dental Salud Total.

Logo real visto en Google Maps (ficha de la clínica, revisión visual
2026-12-03 01:37-01:40 CST): "CLINICA DENTAL Salud TOTAL" — "CLINICA" en
teal, "DENTAL" en negro grueso, "Salud" en cursiva morada, "TOTAL" en
negro, junto a un diente de colores con flores. NO es inventado: es una
recreación limpia de ese lockup (no se descargó imagen del logo).

Paleta: teal #0D9488, negro #111827, morado #7C3AED, diente degradado
teal -> azul -> morado con flores rosa/amarilla/morada.

Supersampleado 3x + LANCZOS para nitidez (misma técnica que #4/#9)."""
from PIL import Image, ImageDraw, ImageFont, ImageChops
import math

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SERIF_BI = "/usr/share/fonts/truetype/noto/NotoSerif-BoldItalic.ttf"

TEAL = (13, 148, 136)      # #0D9488 — "CLINICA"
BLACK = (17, 24, 39)       # #111827 — "DENTAL" / "TOTAL"
PURPLE = (124, 58, 237)    # #7C3AED — "Salud"
INK = (30, 41, 59)
WHITE = (255, 255, 255)

BASE = "/home/hatch/workspace/clinicas-dentales/demos/10-clinica-dental-salud-total"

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

def flower(img, cx, cy, r, petal, center):
    """Flor de 5 pétalos (círculos) con centro blanco."""
    d = ImageDraw.Draw(img)
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        px = cx + int(0.62 * r * math.cos(a))
        py = cy + int(0.62 * r * math.sin(a))
        d.ellipse([px - int(0.55*r), py - int(0.55*r),
                   px + int(0.55*r), py + int(0.55*r)], fill=petal + (255,))
    d.ellipse([cx - int(0.34*r), cy - int(0.34*r),
               cx + int(0.34*r), cy + int(0.34*r)], fill=center + (255,))

def tooth_icon(size):
    """Diente con degradado teal->azul->morado y 3 flores.
    Devuelve RGBA size*SS."""
    S = size * SS
    # Degradado vertical teal -> azul -> morado
    grad = Image.new("RGB", (1, S))
    px = grad.load()
    stops = [(0.0, (20, 184, 166)), (0.5, (59, 130, 246)),
             (1.0, (139, 92, 246))]
    for y in range(S):
        t = y / max(S - 1, 1)
        for i in range(len(stops) - 1):
            t0, c0 = stops[i]
            t1, c1 = stops[i + 1]
            if t0 <= t <= t1:
                f = (t - t0) / max(t1 - t0, 1e-6)
                px[0, y] = tuple(int(c0[j] + (c1[j] - c0[j]) * f)
                                 for j in range(3))
                break
    grad = grad.resize((S, S))
    tm = tooth_mask(int(size * 0.80))
    tsize = tm.size[0]
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    tooth = Image.new("RGBA", (tsize, tsize), (0, 0, 0, 0))
    tooth.paste(grad.resize((tsize, tsize)), (0, 0), tm)
    img.paste(tooth, ((S - tsize) // 2, (S - tsize) // 2), tooth)
    # Flores: rosa arriba-derecha, amarilla abajo-izquierda, morada arriba-izquierda
    u = S / 100.0
    flower(img, int(84*u), int(16*u), int(11*u), (236, 72, 153), (255, 255, 255))
    flower(img, int(12*u), int(78*u), int(9*u), (245, 158, 11), (255, 255, 255))
    flower(img, int(16*u), int(14*u), int(7*u), (168, 85, 247), (255, 255, 255))
    return img

# ---------- Logo principal 1516x420, fondo transparente ----------
canvas = Image.new("RGBA", (W*SS, H*SS), (0, 0, 0, 0))
d = ImageDraw.Draw(canvas)
icon = tooth_icon(360)
canvas.paste(icon, (20*SS, 30*SS), icon)

# Línea 1: "CLINICA" teal + " DENTAL" negro, Noto Sans Bold 118
x0 = 430 * SS
f1 = font(BOLD, 118)
y1 = 62 * SS
for txt, color in [("CLINICA", TEAL), (" DENTAL", BLACK)]:
    d.text((x0, y1), txt, font=f1, fill=color + (255,))
    x0 += d.textlength(txt, font=f1)
# Línea 2: "Salud" morada cursiva (serif bold italic) + " TOTAL" negro
x0 = 434 * SS
f2a = font(SERIF_BI, 128)
f2b = font(BOLD, 118)
y2 = 208 * SS
d.text((x0, y2), "Salud", font=f2a, fill=PURPLE + (255,))
x0 += d.textlength("Salud", font=f2a) + 18 * SS
d.text((x0, y2 + 6*SS), "TOTAL", font=f2b, fill=BLACK + (255,))
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- Favicon 512x512: solo el diente con flores ----------
fav = Image.new("RGBA", (512*SS, 512*SS), (0, 0, 0, 0))
ic512 = tooth_icon(440)
fav.paste(ic512, (36*SS, 36*SS), ic512)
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
lines = ["Av. Tlahuac 6266-int.1, Col. Santiago Zapotitlan, Tláhuac, CDMX 13300",
         "55 8652 6162"]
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

# ---------- SVG del mismo lockup (vector, para referencia) ----------
svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1516" height="420" viewBox="0 0 1516 420">
  <defs>
    <linearGradient id="tooth" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#14B8A6"/><stop offset=".5" stop-color="#3B82F6"/><stop offset="1" stop-color="#8B5CF6"/>
    </linearGradient>
  </defs>
  <g transform="translate(30,45) scale(3.3)">
    <path fill="url(#tooth)" d="M50 8 C30 8 22 22 22 38 C22 52 26 62 30 78 C32 86 38 86 40 78 C42 66 44 60 50 60 C56 60 58 66 60 78 C62 86 68 86 70 78 C74 62 78 52 78 38 C78 22 70 8 50 8 Z"/>
    <circle cx="88" cy="14" r="7" fill="#EC4899"/><circle cx="88" cy="14" r="2.6" fill="#fff"/>
    <circle cx="10" cy="80" r="6" fill="#F59E0B"/><circle cx="10" cy="80" r="2.2" fill="#fff"/>
    <circle cx="12" cy="12" r="5" fill="#A855F7"/><circle cx="12" cy="12" r="1.9" fill="#fff"/>
  </g>
  <text x="430" y="172" font-family="Noto Sans, sans-serif" font-weight="700" font-size="118"><tspan fill="#0D9488">CLINICA</tspan><tspan fill="#111827"> DENTAL</tspan></text>
  <text x="434" y="330" font-family="Noto Serif, serif" font-weight="700" font-style="italic" font-size="128" fill="#7C3AED">Salud</text>
  <text x="742" y="336" font-family="Noto Sans, sans-serif" font-weight="700" font-size="118" fill="#111827">TOTAL</text>
</svg>
"""
open(BASE + "/src/logo.svg", "w").write(svg)
print("logo.svg written")
