#!/usr/bin/env python3
"""Logo REAL #5 — Smile Factory Iztapalapa, recreado del logo real.

Fuente: foto del logo en Google Maps (revision visual en vivo por el
coordinador 2026-12-02 ~23:53 CST): un diente con brackets de ortodoncia
y el texto "SMILE FACTORY CREANDO SONRISAS". Sustituye al logo rosa/magenta
INVENTADO (make_logo.py queda como registro de esa version).
Diseno: pastilla blanca con insignia cuadrada redondeada en degradado
naranja coral (#F97316 -> #EA580C), diente blanco con brackets metalicos
(alambre + 3 brackets con ligadura naranja) y texto "SMILE FACTORY"
("SMILE" naranja #EA580C, "FACTORY" pizarra #1E293B) + "CREANDO SONRISAS"
en gris. Paleta distinta a #1 azul, #2 ovalo azul/rojo, #3 morado,
#4 azul/verde, #6 turquesa, #7 rosa D-cepillo, #8 azul marino/dorado y
#9 esmeralda.
COLORES NO VERIFICABLES POR TEXTO: solo el diseno (diente con brackets +
texto) esta confirmado por la revision visual; los tonos exactos del logo
real no se pudieron verificar y esta paleta es una recreacion limpia.
Tecnica: PIL, supersampleo 3x + LANCZOS (misma que #2/#4)."""
from PIL import Image, ImageDraw, ImageFont, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

ORANGE = (249, 115, 22)   # #F97316
ORANGE_D = (234, 88, 12)  # #EA580C
SLATE = (30, 41, 59)      # #1E293B — texto "FACTORY"
GRAY = (100, 116, 139)    # #64748b — subtitulo
WHITE = (255, 255, 255)
INK = (30, 41, 59)        # textos del OG
STEEL = (148, 163, 184)   # #94A3B8 — alambre y borde de brackets
STEEL_L = (226, 232, 240) # #E2E8F0 — relleno de brackets

BASE = "/home/hatch/workspace/clinicas-dentales/demos/05-smile-factory-iztapalapa"

def font(path, size):
    return ImageFont.truetype(path, int(size * SS))

def tooth_mask(S):
    """Silueta de diente (misma construccion que #4/#5 inventado): dos
    lobulos, cuerpo redondeado y dos raices inclinadas."""
    u = S / 100.0
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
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

def badge(size):
    """Insignia cuadrada redondeada con degradado naranja->naranja oscuro
    y diente blanco con brackets de ortodoncia. size: lado final en px."""
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    grad = Image.new("RGB", (S, S))
    gd = ImageDraw.Draw(grad)
    for y in range(S):
        t = y / max(S - 1, 1)
        c = tuple(int(ORANGE[i] + (ORANGE_D[i] - ORANGE[i]) * t)
                  for i in range(3))
        gd.line([(0, y), (S, y)], fill=c)
    r = int(S * 0.22)
    cmask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(cmask).rounded_rectangle([0, 0, S, S], radius=r, fill=255)
    base = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    base.paste(grad, (0, 0), cmask)
    img = base
    # Diente blanco
    tm = tooth_mask(int(size * 0.72) * SS)
    tooth = Image.new("RGBA", tm.size, WHITE + (255,))
    tw = tm.size[0]
    img.paste(tooth, ((S - tw)//2, int(S * 0.10)), tm)
    # Brackets: alambre horizontal + 3 brackets cuadrados con ligadura
    d = ImageDraw.Draw(img)
    u = S / 100.0
    wire_y = 42 * u
    d.line([(20*u, wire_y), (80*u, wire_y)], fill=STEEL + (255,),
           width=int(2.2*u))
    for cx in (31, 50, 69):
        bx0, by0 = (cx - 5.5)*u, 36.5*u
        bx1, by1 = (cx + 5.5)*u, 47.5*u
        d.rounded_rectangle([bx0, by0, bx1, by1], radius=1.8*u,
                            fill=STEEL_L + (255,), outline=STEEL + (255,),
                            width=int(1.2*u))
        # Ligadura naranja en el centro de cada bracket
        d.ellipse([(cx-2.2)*u, (40.3)*u, (cx+2.2)*u, (44.7)*u],
                  fill=ORANGE_D + (255,))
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

# ---------- Logo principal 1516x420, pastilla blanca ----------
canvas = Image.new("RGBA", (W*SS, H*SS), (0, 0, 0, 0))
d = ImageDraw.Draw(canvas)
d.rounded_rectangle([6*SS, 6*SS, (W-6)*SS, (H-6)*SS], radius=56*SS,
                    fill=WHITE + (255,), outline=(255, 237, 213, 255),
                    width=3*SS)
bdg = badge(300)
canvas.paste(bdg, (52*SS, 60*SS), bdg)
# Texto "SMILE FACTORY" (se encoge si no cabe hasta x=1480)
x0 = 420 * SS
f_title = font(BOLD, 128)
while True:
    w_smile = d.textlength("SMILE ", font=f_title)
    w_factory = d.textlength("FACTORY", font=f_title)
    if x0 + w_smile + w_factory <= 1480 * SS or f_title.size <= 60 * SS:
        break
    f_title = ImageFont.truetype(BOLD, int(f_title.size * 0.95))
y_title = 72 * SS
d.text((x0, y_title), "SMILE ", font=f_title, fill=ORANGE_D + (255,))
d.text((x0 + w_smile, y_title), "FACTORY", font=f_title,
       fill=SLATE + (255,))
# Subtitulo con tracking
f_sub = font(BOLD, 44)
draw_tracked(d, (424*SS, 268*SS), "CREANDO SONRISAS", f_sub,
             GRAY + (255,), 7*SS)
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- SVG (mismo lockup en vector) ----------
tooth_path = ("M 55 45 C 55 12 105 2 145 14 C 160 19 172 28 178 40 "
    "C 184 28 196 19 211 14 C 251 2 301 12 301 45 C 311 85 306 145 291 205 "
    "C 281 250 266 295 251 335 C 241 360 231 372 216 372 C 201 372 196 352 "
    "196 322 C 196 302 196 292 191 277 C 186 262 170 262 165 277 "
    "C 160 292 160 302 160 322 C 160 352 155 372 140 372 C 125 372 115 360 "
    "105 335 C 90 295 75 250 65 205 C 50 145 45 85 55 45 Z")
# Brackets en coords del diente escalado (translate 43,30 scale 0.59 sobre
# un diente de 356 px): alambre y=~150, brackets centrados x=~110/178/246.
brackets = ""
for cx in (110, 178, 246):
    brackets += (f'<rect x="{cx-19}" y="130" width="38" height="38" rx="6" '
                 f'fill="#E2E8F0" stroke="#94A3B8" stroke-width="4"/>'
                 f'<circle cx="{cx}" cy="149" r="8" fill="#EA580C"/>')
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1516 420">
  <!-- Logo REAL de Smile Factory Iztapalapa (demo #5), recreado del logo
       real en Google Maps: diente con brackets + "SMILE FACTORY" +
       "CREANDO SONRISAS". Paleta naranja coral + pizarra (colores exactos
       no verificables por texto; ver make_logo_real.py). -->
  <defs>
    <linearGradient id="orangeGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#F97316"/>
      <stop offset="1" stop-color="#EA580C"/>
    </linearGradient>
    <path id="tooth" d="{tooth_path}"/>
  </defs>
  <rect x="6" y="6" width="1504" height="408" rx="56" fill="#ffffff" stroke="#ffedd5" stroke-width="3"/>
  <g transform="translate(52,60)">
    <rect x="0" y="0" width="300" height="300" rx="66" fill="url(#orangeGrad)"/>
    <g transform="translate(43,30) scale(0.59)">
      <use href="#tooth" fill="#ffffff"/>
      <line x1="72" y1="149" x2="284" y2="149" stroke="#94A3B8" stroke-width="8"/>
      {brackets}
    </g>
  </g>
  <text x="420" y="200" font-family="Noto Sans, Arial, sans-serif" font-size="128" font-weight="700"><tspan fill="#EA580C">SMILE </tspan><tspan fill="#1E293B">FACTORY</tspan></text>
  <text x="424" y="300" font-family="Noto Sans, Arial, sans-serif" font-size="44" font-weight="700" fill="#64748b" letter-spacing="7">CREANDO SONRISAS</text>
</svg>
"""
open(BASE + "/src/logo.svg", "w").write(svg)
print("logo.svg escrito")

# ---------- Favicon 512x512: solo la insignia ----------
fav = badge(512).resize((512, 512), Image.LANCZOS)
fav.save(BASE + "/public/favicon.png")
print("favicon.png", fav.size)

# ---------- OG image 1200x630: fondo claro, logo + direccion + telefono ---
OW, OH = 1200, 630
og = Image.new("RGB", (OW*SS, OH*SS), (255, 255, 255))
od = ImageDraw.Draw(og)
for y in range(OH*SS):
    t = y / max(OH*SS - 1, 1)
    c = int(255 + (243 - 255) * t)
    od.line([(0, y), (OW*SS, y)], fill=(c, 242 if c > 242 else c, 247))
lg_w = 880
lg_h = int(lg_w * H / W)
lg = logo.resize((lg_w*SS, lg_h*SS), Image.LANCZOS)
og.paste(lg, ((OW - lg_w)//2 * SS, 62*SS), lg)
lines = ["No. 214, C. 10, Col. Leyes de Reforma 1a Secci\u00f3n,",
         "Iztapalapa, CDMX 09310  \u2022  55 3467 6722"]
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
