"""Lona 2.000 × 1.000 mm de Tagadona Racing (sin sangrado; margen de trabajo 110 mm por los ojales).
Genera SVG en mm por variante y vistas previas PNG. Base: la variante C de ChatGPT (logo centrado,
«COMPRAVENTA DE MOTOS» y la web debajo), con la tipografía común (tipografia.py) y textura.

Uso: python3 lona.py <carpeta_salida>
"""
import math, re, sys, random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tipografia as T

W, H, M = 2000, 1000, 110
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
LOGO = re.search(r"<svg[^>]*>(.*)</svg>", (Path(__file__).resolve().parents[1] / "v2" / "logo-calco.svg").read_text(), re.S).group(1)
CR, OR, BK = T.CREMA_RGB, T.NARANJA_RGB, T.NEGRO_RGB
TRI = "#241f1c"                       # gris cálido de los triángulos y cuadros (como en la C)


def logo(cx, cy, d):
    s = d / 527
    return f'<g transform="translate({cx - 324.5 * s:.2f} {cy - 324.5 * s:.2f}) scale({s:.5f})">{LOGO}</g>'


# ------------------------------------------------------------------ textos (comunes a todas las variantes)
def textos(web_color=OR):
    a, _ = T.text_paths(T.TITULAR, "COMPRAVENTA")
    b, _ = T.text_paths(T.DESTACADO, "DE MOTOS")
    # misma altura de versal (105 mm) y conjunto centrado
    capA = T.bbox(a)[3]; capB = T.bbox(b)[3]
    hA = 108
    pa, sa = T.place(a, size=hA, left=0, baseline=700)
    pb, sb = T.place(b, size=hA, left=0, baseline=700)
    wa = T.bbox(pa)[2] - T.bbox(pa)[0]; wb = T.bbox(pb)[2] - T.bbox(pb)[0]
    gap = 44
    total = wa + gap + wb
    if total > W - 2 * M - 40:                      # ajustar al ancho útil
        k = (W - 2 * M - 40) / total; hA *= k
        pa, sa = T.place(a, size=hA, left=0, baseline=700); pb, sb = T.place(b, size=hA, left=0, baseline=700)
        wa = T.bbox(pa)[2] - T.bbox(pa)[0]; wb = T.bbox(pb)[2] - T.bbox(pb)[0]; gap *= k; total = wa + gap + wb
    x0 = (W - total) / 2
    pa, _ = T.place(a, size=hA, left=x0, baseline=700)
    pb, _ = T.place(b, size=hA, left=x0 + wa + gap, baseline=700)
    web, _ = T.text_paths(T.APOYO, "tagadonaracing.es".upper())
    pw, _ = T.place(web, size=30, cx=W / 2, baseline=858)
    rule = f'<rect x="{W / 2 - 190}" y="768" width="380" height="2.5" fill="{OR}" opacity=".55"/>'
    return (f'<path d="{T.svg_d(pa)}" fill="{CR}"/><path d="{T.svg_d(pb)}" fill="{OR}"/>' + rule +
            f'<path d="{T.svg_d(pw)}" fill="{web_color}"/>'), hA


# ------------------------------------------------------------------ texturas
DEFS = f'''<defs>
<pattern id="carbono" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="10" height="10" fill="{BK}"/>
  <rect x="0" y="0" width="5" height="10" fill="url(#cv)"/>
  <rect x="5" y="0" width="5" height="10" fill="url(#ch)" transform="translate(0 5)"/>
  <rect x="5" y="-5" width="5" height="10" fill="url(#ch)"/>
</pattern>
<linearGradient id="cv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1816"/><stop offset=".5" stop-color="#16131.2"/><stop offset="1" stop-color="#100e0d"/></linearGradient>
<linearGradient id="ch" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#191614"/><stop offset="1" stop-color="#0f0d0c"/></linearGradient>
<radialGradient id="glow" cx="1000" cy="330" r="620" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="{OR}" stop-opacity=".16"/><stop offset=".45" stop-color="{OR}" stop-opacity=".05"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx="1000" cy="500" r="1150" gradientUnits="userSpaceOnUse">
  <stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<filter id="grano" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4" result="n"/>
  <feColorMatrix type="saturate" values="0"/>
  <feComponentTransfer><feFuncA type="table" tableValues="0 .07"/></feComponentTransfer>
  <feComposite in2="SourceGraphic" operator="in"/>
</filter>
</defs>'''.replace("#16131.2", "#161312")


def fondo(textura):
    s = f'<rect width="{W}" height="{H}" fill="{BK}"/>'
    if textura == 'carbono':
        s += f'<rect width="{W}" height="{H}" fill="url(#carbono)" opacity=".9"/>'
    s += f'<rect width="{W}" height="{H}" fill="#fff" filter="url(#grano)"/>'
    s += f'<rect width="{W}" height="{H}" fill="url(#glow)"/><rect width="{W}" height="{H}" fill="url(#vig)"/>'
    return s


def cuadros(x, y, cell, filas, cols, sentido, seed, color=TRI, acento=None):
    """Bandera de cuadros que se deshace: celdas alternas cuya opacidad y tamaño caen con la distancia."""
    rnd = random.Random(seed); out = []
    for i in range(filas):
        for j in range(cols):
            if (i + j) % 2: continue
            t = j / max(cols - 1, 1)                       # 0 junto al origen, 1 lejos
            if rnd.random() < t * 0.55: continue
            k = 1 - 0.45 * t
            a = 0.95 - 0.8 * t
            cxp = x + sentido * (j * cell + cell / 2); cyp = y + i * cell + cell / 2
            sz = cell * k
            col = acento if (acento and rnd.random() < 0.10 and t < 0.5) else color
            out.append(f'<rect x="{cxp - sz / 2:.1f}" y="{cyp - sz / 2:.1f}" width="{sz:.1f}" height="{sz:.1f}" fill="{col}" opacity="{a:.2f}"/>')
    return "".join(out)


def lineas_dobles(x, y, w, sentido):
    x0 = x if sentido > 0 else x - w
    return (f'<rect x="{x0}" y="{y}" width="{w}" height="7" fill="{OR}"/>'
            f'<rect x="{x0 + (0 if sentido > 0 else w * 0.35)}" y="{y + 15}" width="{w * 0.65}" height="2.5" fill="{OR}" opacity=".6"/>')


def triangulo_esquina(esq, a, b, filo=True):
    if esq == 'si':
        p = f"0,0 {a},0 0,{b}"; l = (a, 0, 0, b)
    else:
        p = f"{W},{H} {W - a},{H} {W},{H - b}"; l = (W - a, H, W, H - b)
    s = f'<polygon points="{p}" fill="{TRI}"/>'
    if filo:   # filo naranja paralelo a la hipotenusa, 16 mm hacia dentro
        x1, y1, x2, y2 = l
        nx, ny = (y2 - y1), -(x2 - x1); n = math.hypot(nx, ny); nx, ny = nx / n * 16, ny / n * 16
        if esq != 'si': nx, ny = -nx, -ny
        s += f'<line x1="{x1 + nx:.1f}" y1="{y1 + ny:.1f}" x2="{x2 + nx:.1f}" y2="{y2 + ny:.1f}" stroke="{OR}" stroke-width="4"/>'
    return s


# ------------------------------------------------------------------ variantes
def variante(nombre):
    txt, _ = textos()
    lg = logo(1000, 318, 430)
    if nombre == 'C-original-tipografia':        # la C tal cual, solo con la tipografía nueva y la web naranja
        deco = (f'<polygon points="0,0 285,0 0,235" fill="{TRI}"/><polygon points="{W},{H} {W - 290},{H} {W},{H - 287}" fill="{TRI}"/>'
                f'<rect x="86" y="112" width="304" height="6" fill="{OR}"/><rect x="1610" y="880" width="306" height="6" fill="{OR}"/>'
                + cuadros(118, 340, 36, 2, 5, 1, 1) + cuadros(1882, 340, 36, 2, 5, -1, 2))
        return f'<rect width="{W}" height="{H}" fill="{BK}"/>' + deco + lg + txt
    if nombre == 'C1-carbono-bandera':
        deco = (triangulo_esquina('si', 330, 270) + triangulo_esquina('id', 330, 300) +
                lineas_dobles(370, M + 4, 300, 1) + lineas_dobles(W - 370, H - M - 22, 300, -1) +
                cuadros(M, 300, 30, 4, 11, 1, 3, acento=OR) + cuadros(W - M, 300, 30, 4, 11, -1, 4, acento=OR))
        return fondo('carbono') + deco + lg + txt
    if nombre == 'C2-carbono-velocidad':
        # haces de velocidad solo en dos esquinas (x + y = c), lejos del texto
        cs = [210, 250, 290, 330, 370]
        vel = "".join(f'<line x1="{c}" y1="0" x2="0" y2="{c}" stroke="{TRI}" stroke-width="{16 - i * 2.6:.1f}"/>' for i, c in enumerate(cs))
        vel2 = "".join(f'<line x1="{W - c}" y1="{H}" x2="{W}" y2="{H - c}" stroke="{TRI}" stroke-width="{16 - i * 2.6:.1f}"/>' for i, c in enumerate(cs))
        deco = (f'<g opacity=".95">{vel}{vel2}</g>' +
                f'<line x1="410" y1="0" x2="0" y2="410" stroke="{OR}" stroke-width="5"/>'
                f'<line x1="{W - 410}" y1="{H}" x2="{W}" y2="{H - 410}" stroke="{OR}" stroke-width="5"/>' +
                cuadros(M + 260, 330, 30, 3, 6, 1, 5) + cuadros(W - M - 260, 330, 30, 3, 6, -1, 6))
        return fondo('carbono') + deco + lg + txt
    if nombre == 'C3-grano-meta':
        franja = "".join(f'<rect x="{i * 25}" y="{H - 50 + (i % 2) * 25}" width="25" height="25" fill="{TRI}"/>' for i in range(int(W / 25)))
        franja += "".join(f'<rect x="{i * 25}" y="{(i % 2) * 25}" width="25" height="25" fill="{TRI}"/>' for i in range(int(W / 25)))
        deco = (franja + f'<rect x="0" y="54" width="{W}" height="3" fill="{OR}" opacity=".8"/><rect x="0" y="{H - 57}" width="{W}" height="3" fill="{OR}" opacity=".8"/>' +
                cuadros(M + 20, 330, 32, 3, 8, 1, 7, acento=OR) + cuadros(W - M - 20, 330, 32, 3, 8, -1, 8, acento=OR))
        return fondo('grano') + deco + lg + txt
    raise ValueError(nombre)


VARIANTES = ['C-original-tipografia', 'C1-carbono-bandera', 'C2-carbono-velocidad', 'C3-grano-meta']
for v in VARIANTES:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{DEFS}{variante(v)}</svg>'
    (OUT / f"lona-{v}.svg").write_text(svg)
print("OK", [str(OUT / f"lona-{v}.svg") for v in VARIANTES])
