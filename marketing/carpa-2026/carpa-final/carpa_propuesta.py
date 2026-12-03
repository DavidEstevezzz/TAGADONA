"""Maqueta de propuesta (NO arte final) de las 4 caras de la carpa piano 3 × 3, desplegadas en el orden en
que se ven al rodearla: Frente → Lateral dcho. → Trasera → Lateral izdo. (→ vuelve al Frente).
Geometría tomada del arte final de ChatGPT (escala 1:10, mm). Cambios propuestos:
  · Cúspide con línea fina naranja en la base.
  · Logo de 80 cm (80 mm en la plantilla 1:10).
  · Estela naranja envolvente: sale de la bandera del frente y da la vuelta a la carpa; en cada esquina
    entra a la misma altura a la que salió, cambia de recorrido en cada cara y se afila hasta
    desaparecer justo antes de volver a la salida.
  · Cenefas alternas: TAGADONA RACING (frente y trasera) / COMPRAVENTA DE MOTOS (laterales).
  · Web en crema abajo a la derecha del triángulo negro, solo en los laterales.

Uso: python3 carpa_propuesta.py <carpeta_salida>
"""
import json, math, re, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tipografia as T

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
GEO = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
NEGRO, NAR, CREMA = "#171512", "#E0782C", "#F3E9DC"
LOGO = re.search(r"<svg[^>]*>(.*)</svg>", (Path(__file__).resolve().parents[1] / "v2" / "logo-calco.svg").read_text(), re.S).group(1)


def path_d(segs):
    d, last = "", None
    for s in segs:
        if s[0] == "L":
            if last != s[1]: d += "M%.2f %.2f" % tuple(s[1])
            d += "L%.2f %.2f" % tuple(s[2]); last = s[2]
        elif s[0] == "C":
            if last != s[1]: d += "M%.2f %.2f" % tuple(s[1])
            d += "C%.2f %.2f %.2f %.2f %.2f %.2f" % (*s[2], *s[3], *s[4]); last = s[4]
        elif s[0] == "R":
            x0, y0, x1, y1 = s[1]; d += f"M{x0} {y0}H{x1}V{y1}H{x0}Z"
        elif s[0] == "Q":
            p = s[1]; d += "M" + "L".join("%.2f %.2f" % tuple(q) for q in p) + "Z"
    return d + "Z"


def find(bbox, fill=None, stroke=False):
    for o in GEO:
        if all(abs(a - b) < 0.3 for a, b in zip(o["bbox"], bbox)) and (bool(o["stroke"]) == stroke):
            return o
    raise KeyError(bbox)


CARA = find([60.8, 104.7, 367.8, 257.0]); CUSP = find([185.1, 59.6, 243.6, 99.6]); CEN = find([60.8, 262.8, 367.8, 310.8])
FLAG = [o for o in GEO if o["fill"] and abs(o["fill"][0] - 0.95) < 0.02 and o["bbox"][1] > 230]
CARA_D, CUSP_D = path_d(CARA["segs"]), path_d(CUSP["segs"])
XL, XR, YT, YB = 60.8, 367.8, 104.7, 257.0
CX = (XL + XR) / 2

# borde de la cara: x izquierda/derecha para cada altura (muestreando el contorno)
pts = []
for s in CARA["segs"]:
    if s[0] == "L": pts += [s[1], s[2]]
    elif s[0] == "C":
        p0, p1, p2, p3 = map(np.array, s[1:])
        pts += [tuple((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3) for t in np.linspace(0, 1, 60)]
pts = np.array(pts)
def borde(y, lado):
    sel = pts[np.abs(pts[:, 1] - y) < 0.8]
    if not len(sel): sel = pts[np.argsort(np.abs(pts[:, 1] - y))[:4]]
    return sel[:, 0].min() if lado < 0 else sel[:, 0].max()


def estela(p0, c1, c2, p3, w0, w1, n=80):
    """Banda naranja a lo largo de una Bézier cúbica, con grosor que pasa de w0 a w1 (mm)."""
    P = [np.array(v, float) for v in (p0, c1, c2, p3)]
    up, dn = [], []
    for i in range(n + 1):
        t = i / n
        q = (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t * t * P[2] + t ** 3 * P[3]
        d = 3 * (1 - t) ** 2 * (P[1] - P[0]) + 6 * (1 - t) * t * (P[2] - P[1]) + 3 * t * t * (P[3] - P[2])
        nrm = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-9)
        w = (w0 + (w1 - w0) * t) / 2
        up.append(q + nrm * w); dn.append(q - nrm * w)
    poly = up + dn[::-1]
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in poly) + "Z"


def logo(cx, cy, d):
    s = d / 527
    return f'<g transform="translate({cx - 324.5 * s:.2f} {cy - 324.5 * s:.2f}) scale({s:.5f})">{LOGO}</g>'


# --- bandera de cuadros (misma geometría que la de ChatGPT) y su continuación al otro lado de la esquina
CW, CH, SLANT, PER = 11.64, 8.47, 8.11, 23.28
def celdas(x_min, x_max, filas_ext, dx=0.0):
    """Celdas crema del patrón infinito del frente con x (coordenadas del frente) en [x_min, x_max] por
    fila; dx traslada a otra cara (p. ej. +307 para la cara anterior)."""
    out = []
    for r, (lo, hi) in enumerate(filas_ext):
        yb = 257.06 - CH * r; yt = yb - CH
        x0 = 66.67 + r * (SLANT + CW)
        k0 = math.floor((lo - x0) / PER) - 1
        for k in range(k0, k0 + 30):
            x = x0 + k * PER
            if x > hi: break
            if x + CW + SLANT < lo: continue
            out.append(f'<polygon points="{x + dx:.2f},{yb:.2f} {x + CW + dx:.2f},{yb:.2f} {x + CW + SLANT + dx:.2f},{yt:.2f} {x + SLANT + dx:.2f},{yt:.2f}" fill="{CREMA}"/>')
    return "".join(out)

ANCHO = XR - XL                                    # 307 mm: desplazamiento entre caras contiguas
FLAG_FRENTE = celdas(0, 180, [(0, 160), (0, 157), (0, 130)])
# en el lateral izquierdo, la misma bandera continúa antes de la esquina (escalonada al revés)
FLAG_CIERRE = celdas(XL - 120, XL + 2, [(XL - 118, XL + 2), (XL - 104, XL + 2), (XL - 80, XL + 2)], dx=ANCHO)

# alturas de la estela en cada esquina (mm desde arriba) · curvas tendidas, horizontales en las esquinas
Y12, Y23, Y34 = 223, 216, 226
W_E = 4.6
CARAS = [
    dict(nombre="1 · Frente", cenefa="marca", web=False, flag=FLAG_FRENTE,
         estela=[((176, 252.5), (236, 238), (300, Y12), (borde(Y12, 1) + 3, Y12), W_E, W_E)]),
    dict(nombre="2 · Lateral derecho", cenefa="compraventa", web=True, flag="",
         estela=[((borde(Y12, -1) - 3, Y12), (150, Y12 + 13), (280, Y23 + 15), (borde(Y23, 1) + 3, Y23), W_E, W_E)]),
    dict(nombre="3 · Trasera", cenefa="marca", web=False, flag="",
         estela=[((borde(Y23, -1) - 3, Y23), (150, Y23 + 16), (280, Y34 + 12), (borde(Y34, 1) + 3, Y34), W_E, W_E)]),
    dict(nombre="4 · Lateral izquierdo", cenefa="compraventa", web=True, web_y=224, flag=FLAG_CIERRE,
         estela=[((borde(Y34, -1) - 3, Y34), (120, Y34 + 6), (190, 252.5), (252, 252.5), W_E, W_E)]),
]


def cenefa_txt(tipo):
    if tipo == "marca":
        tg, rc = T.marca_paths()
        cap, gap = 16.3, 0.55
        pt, _ = T.place(tg, size=cap, left=0, baseline=297.5); pr, _ = T.place(rc, size=cap, left=0, baseline=297.5)
        wt = T.bbox(pt)[2] - T.bbox(pt)[0]; wr = T.bbox(pr)[2] - T.bbox(pr)[0]; tot = wt + gap * cap + wr
        pt, _ = T.place(tg, size=cap, left=CX - tot / 2, baseline=297.5)
        pr, _ = T.place(rc, size=cap, left=CX - tot / 2 + wt + gap * cap, baseline=297.5)
        return f'<path d="{T.svg_d(pt)}" fill="{NEGRO}"/><path d="{T.svg_d(pr)}" fill="{NEGRO}"/>'
    ops, _ = T.text_paths(T.TITULAR_FUERTE, "COMPRAVENTA DE MOTOS")
    p, _ = T.place(ops, width=265, cx=CX, baseline=294.5)
    return f'<path d="{T.svg_d(p)}" fill="{NEGRO}"/>'


def web_txt(base=249):
    ops, _ = T.text_paths(T.APOYO, "tagadonaracing.es")
    xs_ = T.bbox(ops); k_ = 9.0 / (xs_[3] - 0)   # 9 mm de alto de ascendente (≈ 9 cm reales)
    p, _ = T.place(ops, size=9.0, right=borde(base - 1, 1) - 14, baseline=base)
    return f'<path d="{T.svg_d(p)}" fill="{CREMA}"/>'


def cara(c):
    s = f'<path d="{CARA_D}" fill="{NEGRO}"/><path d="{CUSP_D}" fill="{NEGRO}"/>'
    s += (f'<clipPath id="cu{c["nombre"][0]}"><path d="{CUSP_D}"/></clipPath>'
          f'<rect x="180" y="{99.6 - 3.2}" width="70" height="3.2" fill="{NAR}" clip-path="url(#cu{c["nombre"][0]})"/>')   # franja de la cúspide
    s += f'<clipPath id="cc{c["nombre"][0]}"><path d="{CARA_D}"/></clipPath><g clip-path="url(#cc{c["nombre"][0]})">'
    s += c["flag"]
    for e in c["estela"]:
        s += f'<path d="{estela(*e)}" fill="{NAR}"/>'
    s += "</g>"
    s += logo(CX, 176, 80)
    if c["web"]: s += web_txt(c.get("web_y", 249))
    s += f'<path d="{path_d(CEN["segs"])}" fill="{NAR}"/>' + cenefa_txt(c["cenefa"])
    return s


W1 = XR - XL + 8
partes = []
for i, c in enumerate(CARAS):
    ox = i * W1 - XL + 4
    partes.append(f'<g transform="translate({ox:.1f} 0)">{cara(c)}'
                  f'<text x="{CX}" y="40" font-family="Montserrat, sans-serif" font-size="9" font-weight="700" fill="#444" text-anchor="middle">{c["nombre"]}</text></g>')
    if i: partes.append(f'<line x1="{i * W1:.1f}" y1="50" x2="{i * W1:.1f}" y2="318" stroke="#999" stroke-width=".5" stroke-dasharray="3 3"/>')
Wt = W1 * 4 + 8
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wt:.1f} 325" width="{Wt * 4:.0f}" height="1300">'
       f'<rect width="100%" height="100%" fill="#ffffff"/>{"".join(partes)}</svg>')
(OUT / "carpa-propuesta-4-caras.svg").write_text(svg)
print("OK")
