"""Lona 2.000 × 1.000 mm · ronda 2 de diseños.
Base común (la que gustó): fondo casi negro con halo naranja que sale del logo y extremos más oscuros.
Texto unificado: «COMPRAVENTA DE MOTOS» en una sola tipografía (Montserrat Bold Italic), mismo tamaño
y mismo espaciado; solo cambia el color. Web en naranja.

Uso: python3 lona2.py <carpeta_salida>
"""
import math, re, sys, random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tipografia as T

W, H, M = 2000, 1000, 110
LX, LY, LD = 1000, 318, 430                 # logo: centro y diámetro
LOGO = re.search(r"<svg[^>]*>(.*)</svg>", (Path(__file__).resolve().parents[1] / "v2" / "logo-calco.svg").read_text(), re.S).group(1)
CR, OR, BK = T.CREMA_RGB, T.NARANJA_RGB, T.NEGRO_RGB
GR = "#2a2420"                               # gris cálido de los detalles


def logo():
    s = LD / 527
    return f'<g transform="translate({LX - 324.5 * s:.2f} {LY - 324.5 * s:.2f}) scale({s:.5f})">{LOGO}</g>'


def textos():
    """Una sola voz para toda la línea: misma fuente, mismo tamaño, mismo espaciado."""
    full, _ = T.text_paths(T.TITULAR, "COMPRAVENTA DE MOTOS")
    a, _ = T.text_paths(T.TITULAR, "COMPRAVENTA")
    cap = T.bbox(full)[3]
    pf, s = T.place(full, size=100, cx=W / 2, baseline=700, cap=cap)
    w = T.bbox(pf)[2] - T.bbox(pf)[0]
    if w > W - 2 * M - 60:
        pf, s = T.place(full, width=W - 2 * M - 60, cx=W / 2, baseline=700)
    # separar los glifos de «COMPRAVENTA» del resto por posición (misma tipografía, mismo espaciado)
    n_a = sum(1 for op, _ in a if op == 'M')
    subs, cur = [], []
    for o in pf:
        if o[0] == 'M' and cur: subs.append(cur); cur = []
        cur.append(o)
    subs.append(cur)
    xa1 = T.bbox(T.place(a, size=1, left=0, baseline=0)[0])[2]          # ancho relativo de COMPRAVENTA
    x0 = T.bbox(pf)[0]
    ancho_total = T.bbox(T.place(full, size=1, left=0, baseline=0, cap=cap)[0])[2]
    corte = x0 + (T.bbox(pf)[2] - x0) * (T.bbox(T.place(a, size=1, left=0, baseline=0, cap=cap)[0])[2] / ancho_total)
    blanco = [o for sub in subs if T.bbox(sub)[0] < corte for o in sub]
    naranja = [o for sub in subs if T.bbox(sub)[0] >= corte for o in sub]
    web, _ = T.text_paths(T.APOYO, "TAGADONARACING.ES")
    pw, _ = T.place(web, size=30, cx=W / 2, baseline=858)
    rule = f'<rect x="{W / 2 - 190}" y="768" width="380" height="2.5" fill="{OR}" opacity=".6"/>'
    return f'<path d="{T.svg_d(blanco)}" fill="{CR}"/><path d="{T.svg_d(naranja)}" fill="{OR}"/>{rule}<path d="{T.svg_d(pw)}" fill="{OR}"/>'


DEFS = f'''<defs>
<pattern id="carbono" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="10" height="10" fill="#141211"/><rect width="5" height="5" fill="#181514"/><rect x="5" y="5" width="5" height="5" fill="#181514"/></pattern>
<pattern id="hex" width="24" height="41.57" patternUnits="userSpaceOnUse">
  <path d="M12 0l12 6.93v13.86L12 27.71 0 20.78V6.93z M0 34.64l12 6.93 M24 34.64l-12 6.93 M12 27.71v13.86" fill="none" stroke="{GR}" stroke-width="1.6"/></pattern>
<radialGradient id="glow" cx="{LX}" cy="{LY}" r="700" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="{OR}" stop-opacity=".20"/><stop offset=".35" stop-color="{OR}" stop-opacity=".07"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx="1000" cy="460" r="1150" gradientUnits="userSpaceOnUse">
  <stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".65"/></radialGradient>
<linearGradient id="haz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff5e8" stop-opacity=".13"/><stop offset="1" stop-color="#fff5e8" stop-opacity="0"/></linearGradient>
<linearGradient id="estelaL" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="estelaR" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="estelaLo" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{OR}" stop-opacity=".9"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></linearGradient>
<linearGradient id="estelaRo" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{OR}" stop-opacity=".9"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></linearGradient>
<filter id="grano" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix type="saturate" values="0"/>
  <feComponentTransfer><feFuncA type="table" tableValues="0 .06"/></feComponentTransfer><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
</defs>'''


def base(carbono=True, deco="", encima=""):
    s = f'<rect width="{W}" height="{H}" fill="{BK}"/>'
    if carbono: s += f'<rect width="{W}" height="{H}" fill="url(#carbono)"/>'
    s += f'<rect width="{W}" height="{H}" fill="#fff" filter="url(#grano)"/>'
    s += f'<rect width="{W}" height="{H}" fill="url(#glow)"/>'
    s += deco
    s += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    s += encima
    return s


# ------------------------------------------------------------------ diseños
def tacometro():
    R1, R2, out = 262, 292, []
    a0, a1 = 135, 405                                         # abierto por abajo (no toca el texto)
    for k, a in enumerate(range(a0, a1 + 1, 5)):
        r = math.radians(a); largo = (k % 6 == 0)
        ri = R1 - (14 if largo else 0)
        roja = a > a1 - 55
        col = OR if roja else CR
        op = 0.85 if largo else 0.35
        out.append(f'<line x1="{LX + ri * math.cos(r):.1f}" y1="{LY + ri * math.sin(r):.1f}" x2="{LX + R2 * math.cos(r):.1f}" y2="{LY + R2 * math.sin(r):.1f}" stroke="{col}" stroke-width="{4 if largo else 2.2}" opacity="{op}"/>')
    ra, rb = math.radians(a1 - 55), math.radians(a1)
    out.append(f'<path d="M{LX + 305 * math.cos(ra):.1f} {LY + 305 * math.sin(ra):.1f} A305 305 0 0 1 {LX + 305 * math.cos(rb):.1f} {LY + 305 * math.sin(rb):.1f}" fill="none" stroke="{OR}" stroke-width="6"/>')
    ra, rb = math.radians(a0), math.radians(a1 - 58)
    out.append(f'<path d="M{LX + 305 * math.cos(ra):.1f} {LY + 305 * math.sin(ra):.1f} A305 305 0 1 1 {LX + 305 * math.cos(rb):.1f} {LY + 305 * math.sin(rb):.1f}" fill="none" stroke="{CR}" stroke-width="2" opacity=".35"/>')
    lados = "".join(f'<rect x="{x}" y="{LY - 2}" width="{w}" height="3" fill="{CR}" opacity="{o}"/>' for x, w, o in ((M, 520, .12), (W - M - 520, 520, .12)))
    return base(deco="".join(out) + lados)


def focos():
    hz = ""
    for x, w in ((560, 120), (1000, 150), (1440, 120)):
        hz += f'<polygon points="{x - w / 2},0 {x + w / 2},0 {x + w * 2.6},{H} {x - w * 2.6},{H}" fill="url(#haz)"/>'
        hz += f'<rect x="{x - w / 2 - 10}" y="0" width="{w + 20}" height="14" fill="#3a332e"/><rect x="{x - w / 2}" y="14" width="{w}" height="4" fill="#fff5e8" opacity=".6"/>'
    suelo = f'<rect x="0" y="{H - 60}" width="{W}" height="2" fill="{CR}" opacity=".08"/>'
    return base(deco=hz + suelo)


def huellas():
    """Dos marcas de neumático curvas desde las esquinas inferiores (como una frenada), sin tocar el texto."""
    rnd = random.Random(3); out = []
    def huella(p0, p1, p2, ancho, n):
        for i in range(n):
            t = i / (n - 1)
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
            dx = 2 * (1 - t) * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0]); dy = 2 * (1 - t) * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1])
            ang = math.degrees(math.atan2(dy, dx)); op = 0.8 * (1 - t) ** 1.1 + 0.08
            out.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})" opacity="{op:.2f}">'
                       f'<polygon points="-9,{-ancho / 2} 9,{-ancho / 2 + 10} 9,-4 -9,-14" fill="#4a403a"/>'
                       f'<polygon points="-9,{ancho / 2} 9,{ancho / 2 - 10} 9,4 -9,14" fill="#4a403a"/></g>')
    huella((-40, 900), (260, 1010), (620, 960), 70, 34)
    huella((-40, 820), (300, 940), (560, 905), 70, 30)
    huella((W + 40, 900), (W - 260, 1010), (W - 620, 960), 70, 34)
    huella((W + 40, 820), (W - 300, 940), (W - 560, 905), 70, 30)
    return base(encima="".join(out))


def estelas():
    """Estelas de luz que salen del logo hacia los lados (velocidad), más finas y tenues al alejarse."""
    out = []; rnd = random.Random(8)
    for side in (-1, 1):
        for i in range(16):
            y = LY - 170 + i * 22 + rnd.uniform(-6, 6)
            x0 = LX + side * (250 + rnd.uniform(-10, 30))
            L = rnd.uniform(380, 720); h = rnd.choice((2, 2, 3, 4, 6))
            naranja = rnd.random() < 0.18
            grad = ('estelaRo' if naranja else 'estelaR') if side > 0 else ('estelaLo' if naranja else 'estelaL')
            x = x0 if side > 0 else x0 - L
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{L:.1f}" height="{h}" fill="url(#{grad})"/>')
    return base(deco="".join(out))


def paddock():
    """Marcos angulares en las esquinas, con panal de carbono dentro, al estilo de los paneles de equipo."""
    def esquina(flip_x, flip_y):
        sx, sy = (-1 if flip_x else 1), (-1 if flip_y else 1)
        ox, oy = (W if flip_x else 0), (H if flip_y else 0)
        P = lambda x, y: f"{ox + sx * x:.1f},{oy + sy * y:.1f}"
        tri = f'<polygon points="{P(0, 0)} {P(360, 0)} {P(300, 60)} {P(60, 60)} {P(60, 240)} {P(0, 300)}" fill="url(#hex)" opacity=".9"/>'
        marco = f'<polyline points="{P(M - 40, M + 150)} {P(M - 40, M - 20)} {P(M - 20, M - 40)} {P(M + 230, M - 40)}" fill="none" stroke="{OR}" stroke-width="6"/>'
        marco += f'<polyline points="{P(M - 22, M + 90)} {P(M - 22, M - 6)} {P(M - 6, M - 22)} {P(M + 120, M - 22)}" fill="none" stroke="{CR}" stroke-width="2.4" opacity=".5"/>'
        return tri + marco
    deco = esquina(0, 0) + esquina(1, 0) + esquina(0, 1) + esquina(1, 1)
    cuad = "".join(f'<rect x="{M + 40 + j * 22}" y="{LY - 22 + i * 22}" width="22" height="22" fill="{GR}"/>' for i in range(2) for j in range(8) if (i + j) % 2)
    cuad += "".join(f'<rect x="{W - M - 40 - (j + 1) * 22}" y="{LY - 22 + i * 22}" width="22" height="22" fill="{GR}"/>' for i in range(2) for j in range(8) if (i + j) % 2)
    return base(deco=deco + cuad)


def bandera():
    """Bandera a cuadros que ondea desde dos esquinas opuestas y se funde con el fondo."""
    out = []
    def malla(ox, oy, sx, sy):
        n, m, c = 16, 9, 34
        for i in range(m):
            for j in range(n):
                if (i + j) % 2: continue
                pts = []
                for di, dj in ((0, 0), (0, 1), (1, 1), (1, 0)):
                    u, v = (j + dj) * c, (i + di) * c
                    w = 22 * math.sin(u / 95 + v / 160)
                    pts.append((ox + sx * (u + 0.25 * v), oy + sy * (v + w)))
                d = math.hypot(j / n, i / m)
                op = max(0, 0.85 - d * 0.95)
                if op > 0.02:
                    out.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="#3e3530" opacity="{op:.2f}"/>')
    malla(-20, -20, 1, 1); malla(W + 20, H + 20, -1, -1)
    filo = f'<line x1="{M}" y1="{H - M + 30}" x2="{M + 260}" y2="{H - M + 30}" stroke="{OR}" stroke-width="5"/><line x1="{W - M - 260}" y1="{M - 30}" x2="{W - M}" y2="{M - 30}" stroke="{OR}" stroke-width="5"/>'
    return base(encima="".join(out) + filo)


DISENOS = [("D1-tacometro", "Cuentarrevoluciones", tacometro), ("D2-focos", "Focos de taller", focos),
           ("D3-huellas", "Huellas de frenada", huellas), ("D4-estelas", "Estelas de velocidad", estelas),
           ("D5-paddock", "Marcos de paddock", paddock), ("D6-bandera", "Bandera ondeando", bandera)]
if __name__ == '__main__':
  OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
  TXT = textos()
  for slug, _, fn in DISENOS:
      svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEFS}{fn()}{logo()}{TXT}</svg>'
      (OUT / f"lona2-{slug}.svg").write_text(svg)
  print("OK", len(DISENOS))
