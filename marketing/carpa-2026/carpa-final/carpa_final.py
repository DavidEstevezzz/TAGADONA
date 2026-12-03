"""Arte final de la carpa piano 3 × 3 (4 caras distintas) sobre la plantilla de ChatGPT (escala 1:10).

Se conserva de la plantilla: cara negra, cúspide, cenefa, guías (trazos amarillos), tamaño de página y el
logo vectorial original (escalado a 80 cm). Se rehace en cada página:
  · Franja naranja a todo el ancho en la base de la cúspide.
  · Logo de 80 cm (80 mm en la plantilla), centrado.
  · Estela naranja envolvente, horizontal en cada esquina (uniones limpias):
      frente: sale de la bandera → esquina 1|2 a Y_A · lateral dcho.: Y_A → Y_B · trasera: Y_B → Y_A ·
      lateral izdo.: Y_A → entra en la bandera de cierre (espejo exacto de la salida del frente).
  · Banderas: la del frente inclinada a la derecha (como su pared izquierda) y la del lateral izquierdo en
    espejo, inclinada a la izquierda (como su pared derecha); se encuentran simétricas en la esquina.
  · Cenefas: TAGADONA RACING (frente y trasera) y COMPRAVENTA DE MOTOS (laterales), tipografía común.
  · Web «tagadonaracing.es» en crema solo en el lateral derecho.
Todo en CMYK; naranja de marca.

Uso: python3 carpa_final.py <plantilla.pdf> <salida.pdf> <carpeta_png>
"""
import math, re, sys
from pathlib import Path
import numpy as np
import pikepdf
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tipografia as T

SRC, OUT, PNG = sys.argv[1], sys.argv[2], Path(sys.argv[3]); PNG.mkdir(parents=True, exist_ok=True)
K = 72 / 25.4
NEGRO_TXT = "0.752941 0.709804 0.631373 0.886275 k"
CREMA_K = "0.043137 0.066667 0.109804 0 k"
NAR_K = " ".join(f"{v:g}" for v in T.NARANJA_CMYK) + " k"
VIEJOS_NAR = ["0.20392157 0.59215686 0.95686275 0.098039216", "0.117647 0.596078 0.92549 0.019608"]

pdf = pikepdf.open(SRC)
p0 = pdf.pages[0]
PH = float(p0.MediaBox[3])
s0, s1 = [x.read_bytes().decode("latin1") for x in p0.obj.Contents]
for v in VIEJOS_NAR:
    s0 = s0.replace(v + " k", NAR_K).replace(v + " K", NAR_K.replace(" k", " K"))
    s1 = s1.replace(v + " k", NAR_K).replace(v + " K", NAR_K.replace(" k", " K"))

# --- trocear el contenido original
i_flag = s0.index(CREMA_K)                          # primera celda de la bandera
i_txt = s0.index(NEGRO_TXT)                          # primer trazado de texto
fin_txt = s0.index("\nf*", s0.index(NEGRO_TXT, i_txt + 10)) + 3
base_ = s0[:i_flag]                                  # recorte, cúspide, cara y cenefa
guias = s0[fin_txt:]                                 # guías de la plantilla (trazos)
base_ = base_.replace("BT\n/F1 12 Tf\n14.4 TL\nET\n", "")
qbal = lambda t: len(re.findall(r"(?<![\w/])q(?![\w])", t)) - len(re.findall(r"(?<![\w/])Q(?![\w])", t))
assert qbal(s1) == 0 and qbal(s0) == 0
s1_logo = s1
cierre = "Q\n" * (-qbal(s0[i_flag:fin_txt]))            # grupos que se cerraban dentro de lo sustituido
assert qbal(base_) + qbal(cierre) + qbal(guias) == 0

# --- geometría (mm, y hacia abajo) leída de los trazados de la cara y la cúspide
def pdf_paths(block):
    """Convierte los subtrayectos de un bloque de contenido (pt, y arriba) en listas de puntos mm."""
    toks = re.findall(r"-?\d+\.?\d*|[a-zA-Z*]+", block)
    st, polys, cur, cm = [], [], [], None
    for t in toks:
        if re.match(r"-?\d", t): st.append(float(t)); continue
        if t == "m": cur = [(st[-2], st[-1])]; polys.append(cur)
        elif t == "l": cur.append((st[-2], st[-1]))
        elif t == "c":
            p0_ = np.array(cur[-1]); a, b, c = np.array(st[-6:-4]), np.array(st[-4:-2]), np.array(st[-2:])
            for u in np.linspace(0, 1, 200)[1:]:
                cur.append(tuple((1 - u) ** 3 * p0_ + 3 * (1 - u) ** 2 * u * a + 3 * (1 - u) * u * u * b + u ** 3 * c))
        st = []
    return [[(x / K, (PH - y) / K) for x, y in p] for p in polys]
cara_blk = base_[base_.index("0.717647 0.690196 0.623529 0.85098 k"):]
polys = pdf_paths(cara_blk[:cara_blk.index(NAR_K)])
polys.sort(key=lambda p: -(max(x for x, _ in p) - min(x for x, _ in p)))
CARA = np.array(polys[0]); CUSP = np.array([p for p in polys if min(y for _, y in p) < 70][0])
XL, XR = CARA[:, 0].min(), CARA[:, 0].max(); CX = (XL + XR) / 2
print("cara mm", round(XL, 1), round(XR, 1), "cúspide y", round(CUSP[:, 1].min(), 1), round(CUSP[:, 1].max(), 1))

def borde(y, lado):
    """x del borde inclinado de la cara a la altura y (interpolando el contorno)."""
    lado_pts = CARA[(CARA[:, 0] < CX) if lado < 0 else (CARA[:, 0] > CX)]
    lado_pts = lado_pts[(lado_pts[:, 1] > 104) & (lado_pts[:, 1] < 253)]
    o = np.argsort(lado_pts[:, 1])
    return float(np.interp(y, lado_pts[o, 1], lado_pts[o, 0]))

# --- utilidades PDF
P = lambda x, y: f"{x * K:.3f} {PH - y * K:.3f}"
def poly_ops(pts): return f"{P(*pts[0])} m\n" + "\n".join(f"{P(*q)} l" for q in pts[1:]) + "\nh\n"
def ops_path(ops):
    out = []
    for op, pts in ops:
        c = [P(*q) for q in pts]
        out.append({"M": lambda: f"{c[0]} m", "L": lambda: f"{c[0]} l", "C": lambda: f"{c[0]} {c[1]} {c[2]} c", "Z": lambda: "h"}[op]())
    return "\n".join(out) + "\n"
def clip(pts): return "q\n" + poly_ops(pts) + "W n\n"

# --- banderas
CW, CH, SLANT, PER = 11.64, 8.47, 8.11, 23.28
def bandera(espejo=False):
    out = []
    for r, hi in enumerate((160, 157, 130)):
        yb = 257.06 - CH * r; yt = yb - CH; x0 = 66.67 + r * (SLANT + CW)
        for k in range(-3, 12):
            x = x0 + k * PER
            if x > hi or x + CW + SLANT < XL - 1: continue
            q = [(x, yb), (x + CW, yb), (x + CW + SLANT, yt), (x + SLANT, yt)]
            if espejo: q = [(2 * CX - a, b) for a, b in q]
            out.append(q)
    return CREMA_K + "\n" + "".join(poly_ops(q) + "f\n" for q in out)

# --- estela
def estela(p0, c1, c2, p3, w=4.6, n=120):
    Pt = [np.array(v, float) for v in (p0, c1, c2, p3)]
    up, dn = [], []
    for i in range(n + 1):
        t = i / n
        q = (1 - t) ** 3 * Pt[0] + 3 * (1 - t) ** 2 * t * Pt[1] + 3 * (1 - t) * t * t * Pt[2] + t ** 3 * Pt[3]
        d = 3 * (1 - t) ** 2 * (Pt[1] - Pt[0]) + 6 * (1 - t) * t * (Pt[2] - Pt[1]) + 3 * t * t * (Pt[3] - Pt[2])
        nr = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-9)
        up.append(tuple(q + nr * w / 2)); dn.append(tuple(q - nr * w / 2))
    return NAR_K + "\n" + poly_ops(up + dn[::-1]) + "f\n"
Y_A, Y_B = 228.0, 223.0
TIP = (176.0, 252.5)                                     # punta de la bandera del frente
F1 = (TIP, (236, 238), (300, Y_A), (borde(Y_A, 1) + 6, Y_A))
mir = lambda seg: tuple((2 * CX - x, y) for x, y in reversed(seg))
F4 = mir(F1)                                             # cierre: espejo exacto de la salida
F2 = ((borde(Y_A, -1) - 6, Y_A), (165, Y_A), (265, Y_B), (borde(Y_B, 1) + 6, Y_B))
F3 = mir(F2)

# --- textos
def cenefa(tipo):
    yc = (262.8 + 310.8) / 2
    if tipo == "marca":
        tg, rc = T.marca_paths(); cap = 16.3; gap = 0.55 * cap
        pt, _ = T.place(tg, size=cap, left=0, baseline=0); pr, _ = T.place(rc, size=cap, left=0, baseline=0)
        wt = T.bbox(pt)[2] - T.bbox(pt)[0]; wr = T.bbox(pr)[2] - T.bbox(pr)[0]; tot = wt + gap + wr
        bl = yc + cap / 2
        pt, _ = T.place(tg, size=cap, left=CX - tot / 2, baseline=bl)
        pr, _ = T.place(rc, size=cap, left=CX - tot / 2 + wt + gap, baseline=bl)
        return NEGRO_TXT + "\n" + ops_path(pt) + "f\n" + ops_path(pr) + "f\n"
    ops, _ = T.text_paths(T.TITULAR_FUERTE, "COMPRAVENTA DE MOTOS")
    p, s = T.place(ops, width=264.5, cx=CX, baseline=0)
    cap = T.bbox(p)[3] - T.bbox(p)[1]
    p, _ = T.place(ops, width=264.5, cx=CX, baseline=yc + cap / 2)
    return NEGRO_TXT + "\n" + ops_path(p) + "f\n"
def web():
    ops, _ = T.text_paths(T.APOYO, "tagadonaracing.es")
    p, _ = T.place(ops, size=9.0, right=borde(248, 1) - 14, baseline=249)
    return CREMA_K + "\n" + ops_path(p) + "f\n"

# --- logo: el original, escalado a 80 mm y centrado un poco más arriba
LOGO_C0, LOGO_D0 = (214.35, 179.1), 66.3
LOGO_C1, LOGO_D1 = (CX, 174.0), 80.0
sc = LOGO_D1 / LOGO_D0
cx0, cy0 = LOGO_C0[0] * K, PH - LOGO_C0[1] * K
cx1, cy1 = LOGO_C1[0] * K, PH - LOGO_C1[1] * K
logo = f"q\n{sc:.5f} 0 0 {sc:.5f} {cx1 - sc * cx0:.3f} {cy1 - sc * cy0:.3f} cm\n{s1_logo}\nQ\n"

franja_cusp = clip(CUSP.tolist()) + NAR_K + "\n" + poly_ops([(170, CUSP[:, 1].max() - 3.2), (260, CUSP[:, 1].max() - 3.2), (260, 110), (170, 110)]) + "f\nQ\n"
cara_clip = CARA.tolist()

CARAS = [("1-frente", "Frente", "marca", F1, bandera(False), False),
         ("2-lateral-derecho", "Lateral derecho", "compraventa", F2, "", True),
         ("3-trasera", "Trasera", "marca", F3, "", False),
         ("4-lateral-izquierdo", "Lateral izquierdo", "compraventa", F4, bandera(True), False)]

out = pikepdf.new()
for slug, nombre, cen, est, flag, conweb in CARAS:
    out.pages.append(p0); pg = out.pages[-1]
    contenido = (base_ + cierre                       # cierra el recorte de la cara que deja abierto la plantilla
                 + franja_cusp + clip(cara_clip) + estela(*est) + flag + "Q\n" + logo
                 + (web() if conweb else "") + cenefa(cen) + guias)
    assert qbal(contenido) == 0, (slug, qbal(contenido))
    pg.Contents = out.make_stream(contenido.encode("latin1"))
    if "/Font" in pg.Resources: del pg.Resources["/Font"]
# etiquetas y marcadores de página con la posición de cada cara
out.Root.PageLabels = pikepdf.Dictionary(Nums=pikepdf.Array(
    sum(([i, pikepdf.Dictionary(P=pikepdf.String(f"Cara {i + 1} · {c[1]}"))] for i, c in enumerate(CARAS)), [])))
with out.open_outline() as ol:
    for i, c in enumerate(CARAS):
        ol.root.append(pikepdf.OutlineItem(f"Cara {i + 1} · {c[1]}", i))
out.docinfo["/Title"] = "Tagadona Racing - Carpa piano 3x3 - 4 caras - arte final"
out.save(OUT, compress_streams=True)
print("OK", OUT, len(CARAS), "páginas")
