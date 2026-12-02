"""Arte final de la lona 200 × 100 cm (diseño D6 · bandera ondeando) según LonasXXL:
PDF a escala 1:1, corte cuadrado/rectangular SIN sangrado (2.000 × 1.000 mm exactos), sin marcas.
  · Fondo y decoración: imagen CMYK a 150 ppp (ISO Coated v2 / FOGRA39), sin recomprimir en exceso.
  · Logo y textos: vectoriales en CMYK.
  · Lo importante queda dentro del margen de 110 mm (ojales a 25 mm del borde + refuerzo).

Uso: python3 lona_pdf.py <salida.pdf> [carpeta_temporal]
"""
import io, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
import pikepdf
from PIL import Image, ImageCms

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import lona2 as L2
import tipografia as T

OUT = Path(sys.argv[1]); TMP = Path(sys.argv[2] if len(sys.argv) > 2 else tempfile.mkdtemp())
TMP.mkdir(parents=True, exist_ok=True)
W, H = L2.W, L2.H
PPP = 150
PXMM = PPP / 25.4
K = 72 / 25.4
PW, PH = W * K, H * K
ICC = str(HERE.parent / "color" / "ISOcoated_v2_eci.icc")
Image.MAX_IMAGE_PIXELS = None

# ------------------------------------------------------------------ 1 · fondo rasterizado por franjas (Chromium)
rule = f'<rect x="{W / 2 - 190}" y="768" width="380" height="2.5" fill="{L2.OR}" opacity=".6"/>'
fondo = L2.DEFS + L2.bandera() + rule
TIRAS = 5
alto = H / TIRAS
pngs = []
js = TMP / "rast.js"
js.write_text("""
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [svgdir, n, wpx, hpx] = process.argv.slice(2);
  const b = await chromium.launch();
  for (let i = 0; i < +n; i++) {
    const p = await b.newPage({ viewport: { width: +wpx, height: +hpx } });
    const svg = fs.readFileSync(`${svgdir}/tira${i}.svg`, 'utf8');
    await p.setContent(`<html><body style="margin:0;background:#000">${svg}</body></html>`);
    await p.waitForTimeout(400);
    await p.screenshot({ path: `${svgdir}/tira${i}.png` });
    await p.close();
  }
  await b.close();
})();
""")
wpx, hpx = round(W * PXMM), round(alto * PXMM)
for i in range(TIRAS):
    y0 = i * alto
    (TMP / f"tira{i}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {W} {alto}" width="{wpx}" height="{hpx}" '
        f'preserveAspectRatio="none" style="display:block">{fondo}</svg>')
subprocess.run(["node", str(js), str(TMP), str(TIRAS), str(wpx), str(hpx)], check=True)
rgb = np.vstack([np.asarray(Image.open(TMP / f"tira{i}.png").convert("RGB")) for i in range(TIRAS)])
rgb_img = Image.fromarray(rgb)

# ------------------------------------------------------------------ 2 · conversión a CMYK (FOGRA39, perceptual)
srgb = ImageCms.createProfile("sRGB")
xf = ImageCms.buildTransform(srgb, ImageCms.getOpenProfile(ICC), "RGB", "CMYK", renderingIntent=ImageCms.Intent.PERCEPTUAL)
cmyk = ImageCms.applyTransform(rgb_img, xf)
c = np.asarray(cmyk).astype(np.float32)
tac = c.sum(2).max() / 255 * 100
buf = io.BytesIO(); cmyk.save(buf, "JPEG", quality=94, subsampling=0)
jpg = buf.getvalue()


def to_cmyk(hexcol):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    px = ImageCms.applyTransform(Image.new("RGB", (1, 1), (r, g, b)), xf).getpixel((0, 0))
    return tuple(round(v / 255, 4) for v in px)


# ------------------------------------------------------------------ 3 · vectores: logo y textos
def svg_path_to_pdf(d, tx=lambda x, y: (x, y)):
    toks = re.findall(r"[MLCZ]|-?\d+(?:\.\d+)?", d)
    out, i, cmd = [], 0, None
    def P():
        nonlocal i
        x, y = float(toks[i]), float(toks[i + 1]); i += 2
        X, Y = tx(x, y)
        return f"{X * K:.3f} {PH - Y * K:.3f}"
    while i < len(toks):
        t = toks[i]
        if t in "MLCZ":
            cmd = t; i += 1
            if t == "Z": out.append("h"); continue
        if cmd == "M": out.append(f"{P()} m"); cmd = "L"
        elif cmd == "L": out.append(f"{P()} l")
        elif cmd == "C": out.append(f"{P()} {P()} {P()} c")
    return "\n".join(out)


def k_op(cmyk4): return " ".join(f"{v:.4f}" for v in cmyk4) + " k\n"


ops = []
# logo (calco provisional del sello): rellenos con su color, en el orden del SVG
s = L2.LD / 527; ox, oy = L2.LX - 324.5 * s, L2.LY - 324.5 * s
LOGO_CMYK = {"#ffffff": (0, 0, 0, 0), "#1f2315": to_cmyk("#1f2315"), "#d97a28": T.NARANJA_CMYK}
for fill, d in re.findall(r'<path fill="(#[0-9a-fA-F]{6})"[^>]*d="([^"]+)"', L2.LOGO):
    ops.append(k_op(LOGO_CMYK[fill.lower()]) + svg_path_to_pdf(d, lambda x, y: (ox + s * x, oy + s * y)) + "\nf*\n")
# textos: COMPRAVENTA (crema), DE MOTOS (naranja), web (naranja)
txt = L2.textos()
paths = re.findall(r'<path d="([^"]+)" fill="(#[0-9A-Fa-f]{6})"/>', txt)
col = {T.CREMA_RGB.lower(): T.CREMA_CMYK, T.NARANJA_RGB.lower(): T.NARANJA_CMYK}
for d, fill in paths:
    ops.append(k_op(col[fill.lower()]) + svg_path_to_pdf(d) + "\nf\n")

# ------------------------------------------------------------------ 4 · PDF
pdf = pikepdf.new()
page = pdf.add_blank_page(page_size=(PW, PH))
img = pdf.make_stream(jpg, Type=pikepdf.Name.XObject, Subtype=pikepdf.Name.Image, Width=rgb.shape[1], Height=rgb.shape[0],
                      ColorSpace=pikepdf.Name.DeviceCMYK, BitsPerComponent=8, Filter=pikepdf.Name.DCTDecode,
                      Decode=pikepdf.Array([1, 0] * 4))
page.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary(Fondo=img))
content = f"q\n{PW:.3f} 0 0 {PH:.3f} 0 0 cm\n/Fondo Do\nQ\nq\n" + "".join(ops) + "Q\n"
page.Contents = pdf.make_stream(content.encode("latin1"))
for box in ("/MediaBox", "/CropBox", "/TrimBox", "/BleedBox"):
    page.obj[box] = pikepdf.Array([0, 0, PW, PH])
icc = pdf.make_stream(Path(ICC).read_bytes(), N=4)
pdf.Root.OutputIntents = pikepdf.Array([pikepdf.Dictionary(Type=pikepdf.Name.OutputIntent, S=pikepdf.Name.GTS_PDFX,
                                                            OutputConditionIdentifier="FOGRA39", Info="ISO Coated v2 (ECI)",
                                                            DestOutputProfile=icc)])
pdf.docinfo["/Title"] = "Tagadona Racing - Lona PVC 200 x 100 cm - arte final"
pdf.docinfo["/Creator"] = "Tagadona Racing"
pdf.save(OUT, compress_streams=True)
print("OK", OUT, f"fondo {rgb.shape[1]}x{rgb.shape[0]} px a {PPP} ppp, TAC máx {tac:.0f} %, vectores {len(ops)}")
