"""Carpa piano 3 × 3 (arte final de ChatGPT, plantilla a escala 1:10): sustituye SOLO los trazados de
«TAGADONA» y «RACING» de la cenefa por la tipografía común del roll-up (tipografia.py):
  TAGADONA → Montserrat Bold Italic + G de Archivo (text_paths_g)
  RACING   → Archivo Expanded SemiBold Italic (DESTACADO)
Mismo color CMYK, misma línea base y mismo centro que el original; guías, logo, bandera y curva intactos.
También quita una referencia vacía a Helvetica (sin incrustar) que no dibuja nada.

Uso: python3 carpa_tipo.py <entrada.pdf> <salida.pdf>
"""
import re, sys
from pathlib import Path
import pikepdf
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tipografia as T

SRC, OUT = sys.argv[1], sys.argv[2]
K = 72 / 25.4
COLOR = "0.752941 0.709804 0.631373 0.886275 k"

pdf = pikepdf.open(SRC)
page = pdf.pages[0]
PH = float(page.MediaBox[3])
streams = list(page.obj.Contents)
t0 = streams[0].read_bytes().decode("latin1")

# --- 1 · localizar y medir los dos trazados de texto originales (mismo color, consecutivos)
bloques = [m.start() for m in re.finditer(re.escape(COLOR), t0)]
assert len(bloques) == 2, bloques
fin = t0.index("\nf*", bloques[1]) + 3
viejo = t0[bloques[0]:fin]
nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", viejo.replace(COLOR, ""))]
xs, ys = nums[0::2], nums[1::2]
def bb(block):
    v = [float(n) for n in re.findall(r"-?\d+\.?\d*", block.replace(COLOR, ""))]
    return min(v[0::2]) / K, (PH - max(v[1::2])) / K, max(v[0::2]) / K, (PH - min(v[1::2])) / K
b1 = bb(t0[bloques[0]:bloques[1]]); b2 = bb(t0[bloques[1]:fin])
print("original TAGADONA mm", [round(v, 1) for v in b1], " RACING mm", [round(v, 1) for v in b2])

# --- 2 · textos nuevos (mm, y hacia abajo)
base = max(b1[3], b2[3])                         # línea base común
cx = (b1[0] + b2[2]) / 2                         # centro del conjunto original
ancho = (b2[2] - b1[0]) * 1.02                   # mismo ancho total que el original
tg, rc = T.marca_paths()
gap_rel = 0.55                                   # espacio entre palabras: 0,55 de la versal
cap = 20.0
for _ in range(3):
    pt, _s = T.place(tg, size=cap, left=0, baseline=base)
    pr, _s = T.place(rc, size=cap, left=0, baseline=base)
    wt = T.bbox(pt)[2] - T.bbox(pt)[0]; wr = T.bbox(pr)[2] - T.bbox(pr)[0]
    total = wt + gap_rel * cap + wr
    cap *= ancho / total
pt, _ = T.place(tg, size=cap, left=cx - total / 2, baseline=base)
pr, _ = T.place(rc, size=cap, left=cx - total / 2 + wt + gap_rel * cap, baseline=base)
print("nuevo   TAGADONA mm", [round(v, 1) for v in T.bbox(pt)], " RACING mm", [round(v, 1) for v in T.bbox(pr)],
      f" versal {cap:.1f} mm (×10 en la carpa)")


def pdf_path(ops):
    out = []
    for op, pts in ops:
        c = [f"{x * K:.3f} {PH - y * K:.3f}" for x, y in pts]
        out.append({"M": lambda: f"{c[0]} m", "L": lambda: f"{c[0]} l", "C": lambda: f"{c[0]} {c[1]} {c[2]} c", "Z": lambda: "h"}[op]())
    return "\n".join(out)


nuevo = f"{COLOR}\nn\n{pdf_path(pt)}\nf\n{COLOR}\nn\n{pdf_path(pr)}\nf\n"
t0 = t0[:bloques[0]] + nuevo + t0[fin:]
t0 = t0.replace("BT\n/F1 12 Tf\n14.4 TL\nET\n", "", 1)
NARANJA = " ".join(f"{v:g}" for v in T.NARANJA_CMYK)
VIEJOS = ["0.20392157 0.59215686 0.95686275 0.098039216", "0.117647 0.596078 0.92549 0.019608"]
cambios = 0
for i, st in enumerate(streams):
    tx = t0 if i == 0 else st.read_bytes().decode("latin1")
    for v in VIEJOS:
        cambios += tx.count(v + " k") + tx.count(v + " K")
        tx = tx.replace(v + " k", NARANJA + " k").replace(v + " K", NARANJA + " K")
    if i == 0: t0 = tx
    else: st.write(tx.encode("latin1"))
print("naranjas unificados:", cambios)
streams[0].write(t0.encode("latin1"))
if "/Font" in page.Resources:
    del page.Resources["/Font"]
pdf.docinfo["/Title"] = "Tagadona Racing - Carpa piano 3x3 - arte final (tipografía unificada)"
pdf.save(OUT, compress_streams=True)
print("OK", OUT)
