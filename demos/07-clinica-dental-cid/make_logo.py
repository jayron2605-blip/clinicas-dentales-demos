#!/usr/bin/env python3
"""Logo Clinica Dental CID - recreacion fiel del logo real.

Logo real (visto en https://clinicadentalcid.com.mx/ , 2026-12-02):
D rosa/magenta formada por un cepillo de dientes (cerdas horizontales
en la parte superior del tallo), "DENTAL CID" en azul marino,
"Servicio Dental 24 hrs." en rosa cursiva.
Adaptado a formato horizontal (icono a la izquierda, texto a la derecha)
como los logos de las demos #1-#4, para el header de 36/48 px.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

BASE = os.path.expanduser("~/workspace/clinicas-dentales/demos/07-clinica-dental-cid")
PINK = (236, 24, 119, 255)      # #EC1877 rosa/magenta del logo real
NAVY = (27, 42, 74, 255)        # #1B2A4A azul marino del texto real
WHITE = (255, 255, 255, 255)

SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def draw_d(draw, cx, cy, rx, ry, stem_x, width, color):
    """Dibujala D: tallo vertical + arco (cepillo). stem_x = x del tallo."""
    top = cy - ry
    bot = cy + ry
    pts = [(stem_x, bot), (stem_x, top)]
    for deg in range(270, 450, 6):  # 270 -> 360/0 -> 90 (por la derecha)
        a = math.radians(deg % 360)
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    pts.append((stem_x, bot))  # cierra la D: barra inferior hasta el tallo
    draw.line(pts, fill=color, width=width, joint="curve")
    # cerdas del cepillo: 4 lineas horizontales dentro de la D, a la
    # derecha del tallo (por debajo de la barra superior, para que se vean)
    bw = max(10, width // 5)
    for i, yy in enumerate([top + 95, top + 120, top + 145, top + 170]):
        x0 = stem_x + width // 2 - 6
        x1 = x0 + int(rx * 0.42) - i * 6
        draw.rounded_rectangle([x0, yy - bw // 2, x1, yy + bw // 2],
                               radius=bw // 2, fill=color)


def text_with_tracking(draw, xy, text, font, fill, tracking=4):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


def make_logo():
    W, H = 1600, 440
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Icono D: centro (215,220), rx 145, ry 160, tallo x=100, grosor 58
    draw_d(d, 215, 220, 145, 160, 100, 58, PINK)

    # Texto "DENTAL CID" azul marino, bold, con tracking
    size = 148
    while size > 60:
        f = ImageFont.truetype(SANS_BOLD, size)
        w = sum(d.textlength(c, font=f) + 4 for c in "DENTAL CID")
        if 400 + w <= W - 30:
            break
        size -= 6
    f = ImageFont.truetype(SANS_BOLD, size)
    asc, desc = f.getmetrics()
    ty = 220 - 92 - asc // 2  # centrado optico con el tagline debajo
    text_with_tracking(d, (400, ty), "DENTAL CID", f, NAVY, tracking=4)

    # Tagline rosa, sans con inclinacion (faux-italica por shear)
    tf = ImageFont.truetype(SANS, 62)
    tag = "Servicio Dental 24 hrs."
    tw = int(d.textlength(tag, font=tf))
    layer = Image.new("RGBA", (tw + 60, 90), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((10, 5), tag, font=tf, fill=PINK)
    # shear: desplaza x en funcion de y (italica)
    shear = 0.22
    layer = layer.transform(
        (tw + 60 + int(90 * shear), 90), Image.AFFINE,
        (1, -shear, shear * 90, 0, 1, 0), resample=Image.BICUBIC)
    img.alpha_composite(layer, (400, ty + asc + 18))
    # recorta margenes transparentes sobrantes
    bbox = img.getbbox()
    img = img.crop(bbox)
    img.save(os.path.join(BASE, "src/logo.png"))
    print("logo.png:", img.size)
    return img


def make_favicon():
    S = 512
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, S, S], radius=112, fill=PINK)
    # D blanca centrada, mas compacta
    draw_d(d, 268, 256, 118, 128, 168, 46, WHITE)
    img.save(os.path.join(BASE, "public/favicon.png"))
    print("favicon.png:", img.size)


def make_og():
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    logo = Image.open(os.path.join(BASE, "src/logo.png"))
    # logo a ~880 px de ancho, centrado
    nw = 880
    nh = int(logo.height * nw / logo.width)
    logo = logo.resize((nw, nh), Image.LANCZOS)
    img.paste(logo, ((W - nw) // 2, 105), logo)
    # linea divisoria rosa
    y = 105 + nh + 45
    d.line([(220, y), (W - 220, y)], fill=(236, 24, 119), width=4)
    f1 = ImageFont.truetype(SANS, 34)
    f2 = ImageFont.truetype(SANS_BOLD, 36)
    f3 = ImageFont.truetype(SANS_BOLD, 34)
    lines = [
        ("Av. Santa Ana 280, int. 2, Col. Ex Ejidos de San Francisco Culhuacan",
         f1, (60, 60, 60)),
        ("Coyoacán, CDMX 04420  ·  Tel. 55 3838 4975", f1, (60, 60, 60)),
        ("Urgencias dentales 24 hrs", f3, PINK[:3]),
    ]
    yy = y + 32
    for txt, f, col in lines:
        tw = d.textlength(txt, font=f)
        d.text(((W - tw) // 2, yy), txt, font=f, fill=col)
        yy += 52
    img.save(os.path.join(BASE, "public/og-image.jpg"), quality=88)
    print("og-image.jpg:", img.size)


def make_svg():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 440">
  <!-- Logo REAL de Clinica Dental CID, recreado de su web oficial
       clinicadentalcid.com.mx (visto 2026-12-02): D rosa formada por un
       cepillo de dientes (cerdas arriba), "DENTAL CID" azul marino,
       "Servicio Dental 24 hrs." rosa. Adaptado a formato horizontal. -->
  <g fill="none" stroke="#EC1877" stroke-width="58" stroke-linecap="round" stroke-linejoin="round">
    <path d="M 100 380 L 100 60 L 215 60 A 145 160 0 0 1 215 380 Z" />
  </g>
  <g stroke="#EC1877" stroke-width="12" stroke-linecap="round">
    <line x1="122" y1="155" x2="183" y2="155" />
    <line x1="122" y1="180" x2="177" y2="180" />
    <line x1="122" y1="205" x2="171" y2="205" />
    <line x1="122" y1="230" x2="165" y2="230" />
  </g>
  <text x="400" y="225" font-family="DejaVu Sans, Arial, sans-serif" font-size="148" font-weight="bold" letter-spacing="4" fill="#1B2A4A">DENTAL CID</text>
  <text x="405" y="315" font-family="DejaVu Sans, Arial, sans-serif" font-size="62" font-style="italic" fill="#EC1877">Servicio Dental 24 hrs.</text>
</svg>
"""
    with open(os.path.join(BASE, "src/logo.svg"), "w") as fh:
        fh.write(svg)
    print("logo.svg escrito")


if __name__ == "__main__":
    make_logo()
    make_favicon()
    make_og()
    make_svg()
