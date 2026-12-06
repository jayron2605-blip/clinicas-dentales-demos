#!/usr/bin/env python3
"""Logo REAL #4 — G dental Clinica Odontologica, recreado de la Foto 3 de
su ficha de Google Maps (mayo 2018; revisión visual en vivo por el
coordinador 2026-12-02 22:10 CST).

Diseño original: diente gris estilizado con contorno dividido (mitad azul,
mitad verde), cruzado en diagonal por un alambre fino de ortodoncia azul
con un bracket pequeño en el centro, y el texto "G. Dental" — "G." azul,
"D" verde, "ental" azul — con "CLÍNICA ODONTOLÓGICA" debajo en gris oscuro.

NADA naranja: el logo naranja/coral inventado anterior queda sustituido.
Supersampleado 3x + LANCZOS para nitidez (misma técnica que antes)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

BLUE = (37, 99, 235)    # #2563eb — "G." y "ental", mitad izquierda del contorno, alambre
GREEN = (22, 163, 74)   # #16a34a — "D", mitad derecha del contorno
GRAY_FILL = (209, 213, 219)  # #d1d5db — relleno del diente
GRAY_DARK = (55, 65, 81)     # #374151 — subtítulo
WHITE = (255, 255, 255)
INK = (30, 41, 59)           # #1e293b — textos del OG

BASE = "/home/hatch/workspace/clinicas-dentales/demos/04-g-dental-clinica-odontologica"

def font(path, size):
    return ImageFont.truetype(path, int(size * SS))

def tooth_rgba(size):
    """Diente gris con contorno azul (izquierda) / verde (derecha),
    alambre azul en diagonal y bracket blanco en el centro.
    size: lado final en px; devuelve RGBA transparente a resolución SS
    (size*SS px) para componer sobre canvas supersampleados."""
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    u = S / 100.0
    # --- Silueta del diente en máscara ---
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([8*u, 6*u, 48*u, 52*u], fill=255)   # lóbulo izquierdo
    md.ellipse([52*u, 6*u, 92*u, 52*u], fill=255)  # lóbulo derecho
    md.rounded_rectangle([10*u, 28*u, 90*u, 78*u], radius=12*u, fill=255)  # cuerpo
    for cx, ang in [(31, 10), (69, -10)]:          # raíces
        root = Image.new("L", (S, S), 0)
        rd = ImageDraw.Draw(root)
        rd.rounded_rectangle([(cx-10)*u, 58*u, (cx+10)*u, 97*u],
                             radius=9*u, fill=255)
        root = root.rotate(ang, center=(cx*u, 60*u), resample=Image.BICUBIC)
        mask = ImageChops.lighter(mask, root)
    # --- Relleno gris ---
    fill = Image.new("RGBA", (S, S), GRAY_FILL + (255,))
    img.paste(fill, (0, 0), mask)
    # --- Contorno: máscara menos máscara erosionada, mitad azul / mitad verde ---
    stroke = max(3, int(round(size * 0.027))) * SS  # ~10 px finales
    eroded = mask.filter(ImageFilter.MinFilter(2 * stroke + 1))
    outline = ImageChops.subtract(mask, eroded)
    cx = S // 2
    left = Image.new("L", (S, S), 0)
    ImageDraw.Draw(left).rectangle([0, 0, cx, S], fill=255)
    right = Image.new("L", (S, S), 0)
    ImageDraw.Draw(right).rectangle([cx, 0, S, S], fill=255)
    img.paste(Image.new("RGBA", (S, S), BLUE + (255,)), (0, 0),
              ImageChops.multiply(outline, left))
    img.paste(Image.new("RGBA", (S, S), GREEN + (255,)), (0, 0),
              ImageChops.multiply(outline, right))
    # --- Alambre azul en diagonal + bracket ---
    d = ImageDraw.Draw(img)
    wire_w = max(2, int(round(size * 0.024))) * SS  # ~9 px finales
    d.line([(22*u, 28*u), (78*u, 72*u)], fill=BLUE + (255,), width=wire_w)
    # Bracket: cuadrado blanco con borde azul, centrado en el diente
    b = 6.5 * u
    bw = max(2, int(round(size * 0.016))) * SS      # ~6 px finales
    d.rectangle([(50*u - b), (50*u - b), (50*u + b), (50*u + b)],
                fill=WHITE + (255,), outline=BLUE + (255,), width=bw)
    # El alambre pasa por dentro del bracket
    d.line([(42.1*u, 43.8*u), (57.9*u, 56.2*u)], fill=BLUE + (255,), width=wire_w)
    return img  # tamaño S = size*SS; el llamador reduce al final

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
tooth = tooth_rgba(370)
canvas.paste(tooth, (40*SS, 25*SS), tooth)
# Texto "G. Dental" con los 3 colores del original
x0 = 450 * SS
f_title = font(BOLD, 150)
y_title = 78 * SS
for txt, color in [("G.", BLUE), ("D", GREEN), ("ental", BLUE)]:
    d.text((x0, y_title), txt, font=f_title, fill=color + (255,))
    x0 += d.textlength(txt, font=f_title)
# Subtítulo con tracking, gris oscuro
f_sub = font(BOLD, 52)
draw_tracked(d, (454*SS, 272*SS), "CLÍNICA ODONTOLÓGICA", f_sub,
             GRAY_DARK + (255,), 10*SS)
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- Favicon 512x512: solo el diente, fondo transparente ----------
fav = Image.new("RGBA", (512*SS, 512*SS), (0, 0, 0, 0))
tooth512 = tooth_rgba(432)
fav.paste(tooth512, (40*SS, 40*SS), tooth512)
fav = fav.resize((512, 512), Image.LANCZOS)
fav.save(BASE + "/public/favicon.png")
print("favicon.png", fav.size)

# ---------- OG image 1200x630: fondo claro, logo + dirección + teléfono ----------
OW, OH = 1200, 630
og = Image.new("RGB", (OW*SS, OH*SS), (255, 255, 255))
od = ImageDraw.Draw(og)
# Degradado vertical muy suave blanco -> gris azulado claro
for y in range(OH*SS):
    t = y / max(OH*SS - 1, 1)
    c = int(255 + (241 - 255) * t)
    od.line([(0, y), (OW*SS, y)], fill=(c, c + 1 if c < 254 else 255, 248 if c > 248 else c + 7))
# Logo centrado
lg_w = 880
lg_h = int(lg_w * H / W)
lg = logo.resize((lg_w*SS, lg_h*SS), Image.LANCZOS)
og.paste(lg, ((OW - lg_w)//2 * SS, 62*SS), lg)
# Dirección (2 líneas) + teléfono, centrados, azul oscuro
lines = ["Jesús Morales 14, Col. San Sebastián Tecoloxtitla,",
         "Iztapalapa, CDMX 09520  •  55 2237 1567"]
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
