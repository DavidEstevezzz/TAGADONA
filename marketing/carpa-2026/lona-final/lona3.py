"""Lona 2.000 × 1.000 mm · ronda 3: variaciones sobre D1, D3, D4, D5 y la D6 de referencia.
Uso: python3 lona3.py <carpeta_salida>
"""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lona2 as L2
from lona2 import W, H, M, LX, LY, LD, CR, OR, GR, base

LR = LD / 2                                   # radio visible del logo


# ------------------------------------------------------------------ D1 · cuentarrevoluciones grande
def tacometro(R, op=0.45, a0=128, a1=412, roja=62):
    """Escala centrada en el logo; R grande hace que se salga por arriba y cruce las letras por debajo."""
    out = []
    k = R / 300
    for i, a in enumerate(range(a0, a1 + 1, 4)):
        r = math.radians(a); larga = (i % 5 == 0)
        zona = a > a1 - roja
        lo = (26 if larga else 12) * k
        col = OR if zona else CR
        o = op * (1.0 if larga else 0.55) * (1.25 if zona else 1)
        out.append(f'<line x1="{LX + (R - lo) * math.cos(r):.1f}" y1="{LY + (R - lo) * math.sin(r):.1f}" '
                   f'x2="{LX + R * math.cos(r):.1f}" y2="{LY + R * math.sin(r):.1f}" stroke="{col}" '
                   f'stroke-width="{(6 if larga else 3) * k:.1f}" opacity="{min(o, 1):.2f}"/>')
    Ra = R + 16 * k
    def arco(b0, b1, col, sw, o):
        p0 = math.radians(b0); p1 = math.radians(b1); large = 1 if (b1 - b0) > 180 else 0
        return (f'<path d="M{LX + Ra * math.cos(p0):.1f} {LY + Ra * math.sin(p0):.1f} A{Ra:.1f} {Ra:.1f} 0 {large} 1 '
                f'{LX + Ra * math.cos(p1):.1f} {LY + Ra * math.sin(p1):.1f}" fill="none" stroke="{col}" stroke-width="{sw:.1f}" opacity="{o:.2f}"/>')
    out.append(arco(a0, a1 - roja - 2, CR, 2.5 * k, op * 0.6))
    out.append(arco(a1 - roja, a1, OR, 9 * k, min(op * 1.6, 1)))
    # aguja apuntando a la zona roja, por detrás del logo
    na = math.radians(a1 - roja * 0.45)
    out.append(f'<line x1="{LX}" y1="{LY}" x2="{LX + (R - 40 * k) * math.cos(na):.1f}" y2="{LY + (R - 40 * k) * math.sin(na):.1f}" '
               f'stroke="{OR}" stroke-width="{7 * k:.1f}" stroke-linecap="round" opacity="{min(op * 1.5, 1):.2f}"/>')
    return base(deco="".join(out))


# ------------------------------------------------------------------ D3 · huellas, con las esquinas de arriba
def _huella(out, p0, p1, p2, ancho, n, color="#4a403a", fuerza=0.8):
    for i in range(n):
        t = i / (n - 1)
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        dx = 2 * (1 - t) * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0]); dy = 2 * (1 - t) * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1])
        ang = math.degrees(math.atan2(dy, dx)); op = fuerza * (1 - t) ** 1.1 + 0.08
        out.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})" opacity="{op:.2f}">'
                   f'<polygon points="-9,{-ancho / 2} 9,{-ancho / 2 + 10} 9,-4 -9,-14" fill="{color}"/>'
                   f'<polygon points="-9,{ancho / 2} 9,{ancho / 2 - 10} 9,4 -9,14" fill="{color}"/></g>')


def _huellas_abajo(out):
    _huella(out, (-40, 900), (260, 1010), (620, 960), 70, 34)
    _huella(out, (-40, 820), (300, 940), (560, 905), 70, 30)
    _huella(out, (W + 40, 900), (W - 260, 1010), (W - 620, 960), 70, 34)
    _huella(out, (W + 40, 820), (W - 300, 940), (W - 560, 905), 70, 30)


def huellas_cuatro():
    """Derrapes en las cuatro esquinas: arriba entran en diagonal y se cortan antes del logo."""
    out = []; _huellas_abajo(out)
    _huella(out, (-40, 60), (220, -30), (520, 120), 62, 28, fuerza=0.65)
    _huella(out, (-40, 160), (200, 80), (430, 190), 62, 24, fuerza=0.55)
    _huella(out, (W + 40, 60), (W - 220, -30), (W - 520, 120), 62, 28, fuerza=0.65)
    _huella(out, (W + 40, 160), (W - 200, 80), (W - 430, 190), 62, 24, fuerza=0.55)
    return base(encima="".join(out))


def huellas_y_marcas():
    """Huellas abajo y, arriba, marcas de pista: chevrones de frenada que apuntan al logo."""
    out = []; _huellas_abajo(out)
    for side in (-1, 1):
        for i in range(5):
            x = (M + 60 + i * 62) if side < 0 else (W - M - 60 - i * 62)
            op = 0.75 - i * 0.13
            pts = f"{x},{M} {x + side * -28},{M + 45} {x},{M + 90} {x + side * -16},{M + 90} {x + side * -44},{M + 45} {x + side * -16},{M}"
            out.append(f'<polygon points="{pts}" fill="{OR if i == 0 else "#4a403a"}" opacity="{op:.2f}"/>')
        y = M + 125
        x0, x1 = (M, M + 330) if side < 0 else (W - M - 330, W - M)
        out.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="3" fill="{CR}" opacity=".18"/>')
    return base(encima="".join(out))


# ------------------------------------------------------------------ D4 · estelas que siguen la circunferencia del logo
def estelas_circulo(sep=95, largo=(420, 700), n=19):
    out = []; rnd = random.Random(8)
    Rc = LR + sep
    for side in (-1, 1):
        for i in range(n):
            dy = -Rc * 0.92 + i * (Rc * 0.92 + Rc * 0.78) / (n - 1) + rnd.uniform(-4, 4)   # abajo se para antes del texto
            x_in = math.sqrt(max(Rc ** 2 - dy ** 2, 0))                 # en el centro, más lejos; arriba/abajo, más cerca
            Lg = rnd.uniform(*largo) * (0.55 + 0.45 * x_in / Rc)
            h = rnd.choice((2, 2, 3, 3, 4, 6))
            nar = rnd.random() < 0.18
            grad = ('estelaRo' if nar else 'estelaR') if side > 0 else ('estelaLo' if nar else 'estelaL')
            x0 = LX + side * x_in
            x = x0 if side > 0 else x0 - Lg
            out.append(f'<rect x="{x:.1f}" y="{LY + dy:.1f}" width="{Lg:.1f}" height="{h}" fill="url(#{grad})"/>')
    return base(deco="".join(out))


# ------------------------------------------------------------------ D5 · dos replanteamientos
def dorsal():
    """Marco fino de dorsal de carreras a todo el contorno (dentro del margen), con esquinas en chaflán
    naranja y una pestaña de cuadros arriba en el centro."""
    c, x0, y0, x1, y1 = 34, M - 50, M - 50, W - M + 50, H - M + 50
    pts = f"{x0 + c},{y0} {x1 - c},{y0} {x1},{y0 + c} {x1},{y1 - c} {x1 - c},{y1} {x0 + c},{y1} {x0},{y1 - c} {x0},{y0 + c}"
    s = f'<polygon points="{pts}" fill="none" stroke="{CR}" stroke-width="2.4" opacity=".28"/>'
    for (ax, ay, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        s += (f'<polyline points="{ax},{ay + sy * (c + 90)} {ax},{ay + sy * c} {ax + sx * c},{ay} {ax + sx * (c + 140)},{ay}" '
              f'fill="none" stroke="{OR}" stroke-width="7"/>')
    tab = "".join(f'<rect x="{W / 2 - 154 + j * 22}" y="{y0 - 11 + i * 11}" width="22" height="11" fill="{GR if (i + j) % 2 else "#5a4e46"}"/>'
                  for i in range(2) for j in range(14))
    return base(deco=s + tab)


def rejilla():
    """Malla hexagonal que nace en los laterales y se desvanece hacia el centro, con filos naranjas."""
    s = ('<linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="1"/>'
         '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         '<linearGradient id="fadeR" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="1"/>'
         '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         '<mask id="mL"><rect x="0" y="0" width="560" height="1000" fill="url(#fadeL)"/></mask>'
         '<mask id="mR"><rect x="1440" y="0" width="560" height="1000" fill="url(#fadeR)"/></mask>')
    s += '<rect x="0" y="0" width="560" height="1000" fill="url(#hex2)" mask="url(#mL)"/>'
    s += '<rect x="1440" y="0" width="560" height="1000" fill="url(#hex2)" mask="url(#mR)"/>'
    s += f'<rect x="{M - 60}" y="{LY - 150}" width="7" height="300" fill="{OR}"/><rect x="{W - M + 53}" y="{LY - 150}" width="7" height="300" fill="{OR}"/>'
    defs = (f'<defs><pattern id="hex2" width="36" height="62.35" patternUnits="userSpaceOnUse">'
            f'<path d="M18 0l18 10.39v20.78L18 41.57 0 31.17V10.39z M0 51.96l18 10.39 M36 51.96l-18 10.39 M18 41.57v20.78" '
            f'fill="none" stroke="#4a403a" stroke-width="2.4"/></pattern></defs>')
    return base(deco=defs + s)


DISENOS = [
    ("D1a-tacometro-420", "D1 · Cuentarrevoluciones · radio 420 mm", lambda: tacometro(420, 0.50)),
    ("D1b-tacometro-560", "D1 · Cuentarrevoluciones · radio 560 mm", lambda: tacometro(560, 0.42)),
    ("D1c-tacometro-720", "D1 · Cuentarrevoluciones · radio 720 mm", lambda: tacometro(720, 0.36)),
    ("D3a-huellas-4-esquinas", "D3 · Huellas en las cuatro esquinas", huellas_cuatro),
    ("D3b-huellas-y-chevrones", "D3 · Huellas y chevrones de frenada", huellas_y_marcas),
    ("D4a-estelas-circulo", "D4 · Estelas siguiendo el logo", lambda: estelas_circulo(95)),
    ("D5a-dorsal", "D5 · Marco de dorsal", dorsal),
    ("D5b-rejilla", "D5 · Rejilla hexagonal lateral", rejilla),
    ("D6-bandera", "D6 · Bandera ondeando (referencia)", L2.bandera),
]

if __name__ == '__main__':
    OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
    TXT = L2.textos()
    for slug, _, fn in DISENOS:
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{L2.DEFS}{fn()}{L2.logo()}{TXT}</svg>'
        (OUT / f"lona3-{slug}.svg").write_text(svg)
    (OUT / "nombres.txt").write_text("\n".join(f"{s}|{n}" for s, n, _ in DISENOS))
    print("OK", len(DISENOS))
