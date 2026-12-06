#!/usr/bin/env python3
"""Logo INVENTADO #6 — Consultorio dental Sta Ma (no se encontró logo real
en ninguna fuente: ni en fotos de Maps ni en directorios; ver DEMO.md).

Diseño propio, paleta TURQUESA/TEAL (distinta a #1 azul, #2 óvalo azul/rojo,
#3 morado, #4 diente azul/verde y #5 rosa/magenta):
- Diente blanco con contorno dividido: mitad izquierda #14B8A6, mitad derecha
  #0F766E, y una pequeña sonrisa teal dentro del diente.
- Texto "Sta Ma": "Sta" #14B8A6, "Ma" #0F766E, + "CONSULTORIO DENTAL" debajo
  en gris oscuro #374151.
Supersampleado 3x + LANCZOS para nitidez (misma técnica que #4)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

TEAL = (20, 184, 166)      # #14B8A6 — mitad izquierda del contorno, "Sta"
TEAL_DARK = (15, 118, 110)  # #0F766E — mitad derecha del contorno, "Ma"
WHITE = (255, 255, 255)
GRAY_DARK = (55, 65, 81)    # #374151 — subtítulo
INK = (30, 41, 59)          # #1e293b — textos del OG

BASE = "/home/hatch/workspace/clinicas-dentales/demos/06-consultorio-dental-sta-ma"

def font(path, size):
    return ImageFont.truetype(path, int(size * SS))

def tooth_rgba(size):
    """Diente blanco con contorno teal dividido (izq. claro / der. oscuro)
    y sonrisa teal en el centro. size: lado final en px; devuelve RGBA
    transparente a resolución SS."""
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
    # --- Relleno blanco ---
    fill = Image.new("RGBA", (S, S), WHITE + (255,))
    img.paste(fill, (0, 0), mask)
    # --- Contorno: máscara menos máscara erosionada, mitad teal / mitad teal oscuro ---
    stroke = max(3, int(round(size * 0.027))) * SS  # ~10 px finales
    eroded = mask.filter(ImageFilter.MinFilter(2 * stroke + 1))
    outline = ImageChops.subtract(mask, eroded)
    cx = S // 2
    left = Image.new("L", (S, S), 0)
    ImageDraw.Draw(left).rectangle([0, 0, cx, S], fill=255)
    right = Image.new("L", (S, S), 0)
    ImageDraw.Draw(right).rectangle([cx, 0, S, S], fill=255)
    img.paste(Image.new("RGBA", (S, S), TEAL + (255,)), (0, 0),
              ImageChops.multiply(outline, left))
    img.paste(Image.new("RGBA", (S, S), TEAL_DARK + (255,)), (0, 0),
              ImageChops.multiply(outline, right))
    # --- Sonrisa teal dentro del diente ---
    d = ImageDraw.Draw(img)
    smile_w = max(2, int(round(size * 0.022))) * SS  # ~8 px finales
    d.arc([30*u, 34*u, 70*u, 68*u], start=25, end=155,
          fill=TEAL_DARK + (255,), width=smile_w)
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
tooth = tooth_rgba(370)
canvas.paste(tooth, (40*SS, 25*SS), tooth)
# Texto "Sta Ma" con los 2 teal
x0 = 450 * SS
f_title = font(BOLD, 150)
y_title = 78 * SS
for txt, color in [("Sta ", TEAL), ("Ma", TEAL_DARK)]:
    d.text((x0, y_title), txt, font=f_title, fill=color + (255,))
    x0 += d.textlength(txt, font=f_title)
# Subtítulo con tracking, gris oscuro
f_sub = font(BOLD, 52)
draw_tracked(d, (454*SS, 272*SS), "CONSULTORIO DENTAL", f_sub,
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
lines = ["Av. de Las Torres Eje 6 Sur 462 B Mz42, Col. Zona Urbana Ejidal",
         "Santa María Aztahuacan, Iztapalapa, CDMX 09570  •  55 5642 2927"]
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
