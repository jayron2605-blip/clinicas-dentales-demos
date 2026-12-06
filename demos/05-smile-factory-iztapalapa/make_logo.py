#!/usr/bin/env python3
"""Logo INVENTADO #5 — Smile Factory Iztapalapa (no se encontró logo real
en ninguna fuente pública: andymap solo lista 1 foto, sin acceso; exa.ai y
Doctoralia no muestran logo; no hay Facebook/Instagram/web propia).

Diseño: pastilla blanca con insignia cuadrada redondeada en degradado
rosa/magenta (#EC4899 -> #BE185D), diente blanco con sonrisa rosa, y texto
"Smile Factory" ("Smile" rosa #EC4899, "Factory" magenta #BE185D) +
"CLÍNICA DENTAL · IZTAPALAPA" en gris. Distinto a #1 azul, #2 óvalo
azul/rojo, #3 morado y #4 diente azul/verde.
Supersampleado 3x + LANCZOS (misma técnica que #4)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

SS = 3
W, H = 1516, 420
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

PINK = (236, 72, 153)    # #EC4899
MAGENTA = (190, 24, 93)  # #BE185D
DEEP = (157, 23, 77)     # #9D174D — texto "Factory"
GRAY = (100, 116, 139)   # #64748b — subtítulo
WHITE = (255, 255, 255)
INK = (30, 41, 59)       # #1e293b — textos del OG

BASE = "/home/hatch/workspace/clinicas-dentales/demos/05-smile-factory-iztapalapa"

def font(path, size):
    return ImageFont.truetype(path, int(size * SS))

def tooth_mask(S):
    """Silueta de diente (misma construcción que #4): dos lóbulos,
    cuerpo redondeado y dos raíces inclinadas."""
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
    """Insignia cuadrada redondeada con degradado rosa->magenta y
    diente blanco con sonrisa rosa. size: lado final en px."""
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    # Degradado vertical rosa -> magenta, recortado a cuadrado redondeado
    grad = Image.new("RGB", (S, S))
    gd = ImageDraw.Draw(grad)
    for y in range(S):
        t = y / max(S - 1, 1)
        c = tuple(int(PINK[i] + (MAGENTA[i] - PINK[i]) * t) for i in range(3))
        gd.line([(0, y), (S, y)], fill=c)
    r = int(S * 0.22)
    cmask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(cmask).rounded_rectangle([0, 0, S, S], radius=r, fill=255)
    img.paste(Image.new("RGBA", (S, S), (0, 0, 0, 0)), (0, 0))
    base = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    base.paste(grad, (0, 0), cmask)
    img = base
    # Diente blanco
    tm = tooth_mask(int(size * 0.72) * SS)
    tooth = Image.new("RGBA", tm.size, WHITE + (255,))
    tw = tm.size[0]
    img.paste(tooth, ((S - tw)//2, int(S * 0.10)), tm)
    # Sonrisa rosa sobre el diente: arco grueso
    d = ImageDraw.Draw(img)
    u = S / 100.0
    d.arc([30*u, 34*u, 70*u, 62*u], start=25, end=155,
          fill=PINK + (255,), width=int(4.2*u))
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
# Pastilla blanca con borde rosa muy claro
d.rounded_rectangle([6*SS, 6*SS, (W-6)*SS, (H-6)*SS], radius=56*SS,
                    fill=WHITE + (255,), outline=(252, 231, 243, 255),
                    width=3*SS)
bdg = badge(300)
canvas.paste(bdg, (52*SS, 60*SS), bdg)
# Texto "Smile Factory"
x0 = 420 * SS
f_title = font(BOLD, 128)
y_title = 72 * SS
for txt, color in [("Smile ", PINK), ("Factory", DEEP)]:
    d.text((x0, y_title), txt, font=f_title, fill=color + (255,))
    x0 += d.textlength(txt, font=f_title)
# Subtítulo con tracking
f_sub = font(BOLD, 44)
draw_tracked(d, (424*SS, 268*SS), "CLÍNICA DENTAL · IZTAPALAPA", f_sub,
             GRAY + (255,), 7*SS)
logo = canvas.resize((W, H), Image.LANCZOS)
logo.save(BASE + "/src/logo.png")
print("logo.png", logo.size)

# ---------- Favicon 512x512: solo la insignia ----------
fav = badge(512).resize((512, 512), Image.LANCZOS)
fav.save(BASE + "/public/favicon.png")
print("favicon.png", fav.size)

# ---------- OG image 1200x630: fondo claro, logo + dirección + teléfono ----------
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
lines = ["No. 214, C. 10, Col. Leyes de Reforma 1a Sección,",
         "Iztapalapa, CDMX 09310  •  55 3467 6722"]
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
