"""Arte final del roll-up 85 × 200 de Tagadona Racing sobre la plantilla de Imprivic.

Capas (de abajo arriba, dentro de la capa «Imagen» de la plantilla):
  1. Fondo negro enriquecido (vector, CMYK) a sangre.
  2. «R» geométrica (vector, crema CMYK), reconstruida con rectas limpias y las curvas del cuenco.
  3. Foto de la moto (JPEG CMYK original, sin recomprimir) con máscara suave: solo se ve la moto.
  4. Textos en contornos vectoriales (Montserrat ExtraBold/Bold Italic, OFL), crema y naranja CMYK.
Las capas de guía de la plantilla (Corte, Seguridad, Sangrado, Registro) se conservan tal cual.

Uso: python3 build_rollup.py <plantilla.pdf> <pdf_chatgpt_con_foto.pdf> <carpeta_fuentes> <salida.pdf>
Coordenadas de trabajo en mm sobre la página completa (860,4 × 2.110,4; el corte empieza en 5,2).
"""
import io, sys, zlib
import numpy as np
import pikepdf
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from PIL import Image, ImageDraw, ImageFilter

TEMPLATE, PHOTO_PDF, FONTS, OUT = sys.argv[1:5]
Image.MAX_IMAGE_PIXELS = None
K = 72 / 25.4                      # pt por mm
PW, PH = 2438.794, 5982.102         # página de la plantilla en pt
CUT = 5.2                           # sangrado en mm
BLACK = (0.76, 0.71, 0.64, 0.90)    # igual que el negro de la foto
CREAM = (0.0, 0.02, 0.045, 0.0)     # igual que el crema que trae la foto
ORANGE = (0.09, 0.60, 0.92, 0.01)

# ------------------------------------------------------------------ 1 · geometría de la «R» (mm, y hacia abajo)
SL = 0.335                          # inclinación de la cursiva (dx/dy)
LEG = np.array([0.658, 0.753])      # dirección de la pierna
import json, os
_V = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chatgpt_vectores.json')))[0]['segs']
def _rev(segs):
    """Invierte una lista de tramos ('l'|'c') y la devuelve como operadores L/C."""
    out = []
    for sg in reversed(segs):
        if sg[0] == 'l': out.append(('L', [tuple(sg[1])]))
        else: out.append(('C', [tuple(sg[3]), tuple(sg[2]), tuple(sg[1])]))
    return out
def R_paths():
    """«R» limpia: rectas y curvas del cuenco; solo los cortes contra la moto (faro y rueda)
    siguen la silueta del trazo original. Devuelve subtrayectos ('M'|'L'|'C'|'Z', puntos)."""
    top, ctr_top, ctr_bot, bowl_bot = 360.0, 485.5, 648.0, 770.0
    p1 = [('M', [(-2, top)]), ('L', [(589, top)]),
          ('C', [(612, 359), (630, 360), (643, 363)]),
          ('C', [(735, 383), (824, 430), (824, 508)]),
          ('C', [(824, 640), (760, 735), (714, 750)]),
          ('C', [(670, 765), (620, 770), (579, bowl_bot)]),
          ('L', [(471, bowl_bot)]), ('L', [(555, 867)])]
    p1 += _rev(_V[21:38])                                     # silueta del faro y las tijas
    p1 += [('L', [(322.0, 824.0)]),
           ('L', [(322 + SL * (824 - ctr_bot), ctr_bot)]),
           ('L', [(598, ctr_bot)]),
           ('C', [(645, 648), (679, 615), (679, 578)]),
           ('C', [(679, 535), (645, 488), (605, 486)]),
           ('L', [(599, ctr_top)]), ('L', [(-2, ctr_top)]), ('Z', [])]
    stem = [('M', [(173, 535)]), ('L', [(350, 535)]), ('L', [(61, 1369)])]
    stem += _rev(_V[70:76])                                   # silueta del neumático
    stem += [('L', [(-2, 1450)]), ('L', [(-2, 535 + 175 / SL)]), ('Z', [])]
    return [p1, stem]

def chat_R_paths():
    """«R» del PDF de ChatGPT (para saber dónde la foto lleva restos de la R antigua)."""
    subs, cur, last = [], [], None
    for sg in _V:
        if sg[0] not in 'lc': continue
        if last is None or abs(last[0] - sg[1][0]) > .01 or abs(last[1] - sg[1][1]) > .01:
            if cur: subs.append(cur + [('Z', [])])
            cur = [('M', [tuple(sg[1])])]
        cur.append(('L', [tuple(sg[2])]) if sg[0] == 'l' else ('C', [tuple(sg[2]), tuple(sg[3]), tuple(sg[4])]))
        last = sg[-1]
    subs.append(cur + [('Z', [])])
    return subs

# ------------------------------------------------------------------ 2 · textos en contornos
class Rec(BasePen):
    def __init__(self, gs): super().__init__(gs); self.ops = []
    def _moveTo(self, p): self.ops.append(('M', [p]))
    def _lineTo(self, p): self.ops.append(('L', [p]))
    def _curveToOne(self, a, b, c): self.ops.append(('C', [a, b, c]))
    def _closePath(self): self.ops.append(('Z', []))

def text_paths(fontfile, text, ls=0.0):
    """Contornos en unidades de fuente (y hacia arriba), con kerning de HarfBuzz. ls en em."""
    blob = hb.Blob.from_file_path(fontfile); face = hb.Face(blob); font = hb.Font(face)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font, buf, {"kern": True})
    tt = TTFont(fontfile); gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); upm = tt['head'].unitsPerEm
    x, ops = 0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen = Rec(gs); gs[order[info.codepoint]].draw(pen)
        for op, pts in pen.ops: ops.append((op, [(px + x + pos.x_offset, py + pos.y_offset) for px, py in pts]))
        x += pos.x_advance + ls * upm
    return ops, upm

def place(ops, upm, *, size=None, width=None, left=None, right=None, top=None, baseline=None):
    """Escala y coloca un texto (mm, y abajo). size = altura de versal medida."""
    xs = [p[0] for _, pts in ops for p in pts]; ys = [p[1] for _, pts in ops for p in pts]
    bx0, bx1, cap = min(xs), max(xs), max(ys)
    s = (width / (bx1 - bx0)) if width else size / cap
    ox = (left - bx0 * s) if left is not None else (right - bx1 * s)
    oy = baseline if baseline is not None else top + cap * s
    return [(op, [(ox + px * s, oy - py * s) for px, py in pts]) for op, pts in ops], cap * s

# ------------------------------------------------------------------ 3 · PDF: operadores
def path_ops(sub):
    out = []
    for op, pts in sub:
        c = [f"{x * K:.3f} {PH - y * K:.3f}" for x, y in pts]
        out.append({'M': lambda: f"{c[0]} m", 'L': lambda: f"{c[0]} l", 'C': lambda: f"{c[0]} {c[1]} {c[2]} c", 'Z': lambda: "h"}[op]())
    return "\n".join(out)
def fill(paths, cmyk, evenodd=False):
    return f"{' '.join(f'{v:.4f}' for v in cmyk)} k\n" + "\n".join(path_ops(p) for p in paths) + ("\nf*" if evenodd else "\nf") + "\n"

# ------------------------------------------------------------------ 4 · máscara de la moto
src = pikepdf.open(PHOTO_PDF)
img_obj = None
for name, xo in src.pages[0].Resources.XObject.items():
    stack = [xo]
    while stack:
        o = stack.pop()
        if o.get('/Subtype') == '/Image': img_obj = o
        elif o.get('/Subtype') == '/Form': stack += list(o.get('/Resources', {}).get('/XObject', {}).values())
W, H = int(img_obj.Width), int(img_obj.Height)
photo = pikepdf.PdfImage(img_obj).as_pil_image()
lum = np.asarray(photo.convert('RGB').resize((W // 2, H // 2), Image.LANCZOS).convert('L'), dtype=np.float32)
h2, w2 = lum.shape; sx, sy = w2 / 860.4, h2 / 2110.4
def flatten(sub, n=24):
    pts, cur = [], None
    for op, ps in sub:
        if op in 'ML': cur = ps[0]; pts.append(cur)
        elif op == 'C':
            p0, (p1, p2, p3) = np.array(cur), map(np.array, ps)
            for t in np.linspace(0, 1, n)[1:]:
                pts.append(tuple((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3))
            cur = ps[2]
    return [(x * sx, y * sy) for x, y in pts]
black_l = float(np.median(lum[int(300 * sy):int(320 * sy), int(400 * sx):int(800 * sx)]))
# En la foto de ChatGPT la «R» está pintada de negro salvo dos cuñas crema junto al faro y la rueda.
rimg = Image.new('L', (w2, h2), 0); dr = ImageDraw.Draw(rimg)
for sub in R_paths(): dr.polygon(flatten(sub), fill=255)
inR = np.asarray(rimg, dtype=np.float32) / 255
nearR = np.asarray(rimg.filter(ImageFilter.MaxFilter(19)), dtype=np.float32) / 255     # ~3 mm alrededor
ss = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)
moto = ss(lum, black_l + 7, black_l + 22)            # todo lo que no es negro de fondo
creamlike = ss(lum, 200, 222)                        # restos crema de la «R» antigua
cimg = Image.new('L', (w2, h2), 0); dc = ImageDraw.Draw(cimg)
for sub in chat_R_paths(): dc.polygon(flatten(sub), fill=255)
inChat0 = np.asarray(cimg, dtype=np.float32) / 255
inChat = np.asarray(cimg.filter(ImageFilter.MaxFilter(5)), dtype=np.float32) / 255
# la foto trae un filo oscuro justo en el borde de la R antigua: se elimina en ~2 mm alrededor
edgeDark = np.asarray(cimg.filter(ImageFilter.MaxFilter(13)), dtype=np.float32) / 255 * (1 - ss(lum, 60, 110))
m0 = moto * (1 - creamlike * nearR) * (1 - inChat)   # la R antigua de la foto queda tapada; la pone el vector
# Zonas de contacto R–moto (bajo el faro y junto al neumático): ahí la foto ya trae el crema de la R
# pegado a la moto, así que se muestra tal cual para no dejar un filo negro entre ambas.
zimg = Image.new('L', (w2, h2), 0); dz = ImageDraw.Draw(zimg)
lt, rt = np.array([322.0, 824.0]), np.array([471.0, 770.0])
_n = (rt - lt) / np.linalg.norm(rt - lt); lt, rt = lt + _n * 6, rt - _n * 6        # 6 mm dentro de cada borde
dz.polygon([(x * sx, y * sy) for x, y in (tuple(lt), tuple(rt), tuple(rt + LEG * 260), tuple(lt + LEG * 260))], fill=255)
dz.polygon([(x * sx, y * sy) for x, y in ((8, 1250), (140, 1250), (95, 1520), (8, 1520))], fill=255)
zone = np.asarray(zimg.filter(ImageFilter.GaussianBlur(4)), dtype=np.float32) / 255 * (1 - inChat)
zone = zone * (1 - edgeDark)
m0 = np.maximum(m0 * (1 - edgeDark), zone)
b = Image.fromarray((m0 > .5).astype(np.uint8) * 255)
opened = b.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))     # quita hilos < ~1,7 mm
keep = np.asarray(opened.filter(ImageFilter.MaxFilter(7)), dtype=np.float32) / 255
mask = np.maximum(m0 * keep, zone)
mask[: int(270 * sy), :] = 0                                                      # franja del título
mask[int(1915 * sy):, int(420 * sx):] = 0                                         # texto fantasma de la foto
mask = np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7)))
Image.fromarray(mask).save(OUT.replace('.pdf', '-mascara.png'))

# ------------------------------------------------------------------ 5 · montaje sobre la plantilla
pdf = pikepdf.open(TEMPLATE)
del pdf.pages[0]                                     # la hoja de instrucciones
page = pdf.pages[0]
im = pdf.copy_foreign(img_obj)
im.SMask = pdf.make_stream(zlib.compress(mask.tobytes(), 9), Type=pikepdf.Name.XObject, Subtype=pikepdf.Name.Image,
                           Width=w2, Height=h2, ColorSpace=pikepdf.Name.DeviceGray, BitsPerComponent=8,
                           Filter=pikepdf.Name.FlateDecode)
page.Resources.XObject = pikepdf.Dictionary(ImMoto=im)

F800 = f"{FONTS}/Montserrat-800Italic.ttf"; F700 = f"{FONTS}/Montserrat-700Italic.ttf"
L, RX = CUT + 45, CUT + 818                             # ejes izquierdo y derecho (corte + margen)
t1, cap1 = place(*text_paths(F800, "TAGADONA"), width=RX - L, left=L, top=CUT + 48)
t2, _ = place(*text_paths(F700, "RACING", ls=.02), size=58, left=L, top=CUT + 48 + cap1 + 34)
t3, _ = place(*text_paths(F800, "COMPRAVENTA"), size=36, right=RX, baseline=CUT + 1828)
t4, _ = place(*text_paths(F800, "DE MOTOS"), size=54, right=RX, top=CUT + 1845)

def split(ops):  # en subtrayectos para el relleno no-cero
    subs, cur = [], []
    for o in ops:
        if o[0] == 'M' and cur: subs.append(cur); cur = []
        cur.append(o)
    if cur: subs.append(cur)
    return subs

art = ("q\n" + f"{' '.join(map(str, BLACK))} k\n0 0 {PW} {PH} re\nf\n"
       + fill(R_paths(), CREAM)
       + fill([[('M', [(322, 824)]), ('L', [(471, 770)]), ('L', tuple([tuple(np.array([471, 770]) + LEG * 260)])),
                ('L', [tuple(np.array([322, 824]) + LEG * 260)]), ("Z", [])]], CREAM)   # base crema bajo el faro
       + f"q\n{PW} 0 0 {PH} 0 0 cm\n/ImMoto Do\nQ\n"
       + fill(split(t1), CREAM) + fill(split(t2), ORANGE) + fill(split(t3), CREAM) + fill(split(t4), CREAM)
       + "Q\n")
c = page.Contents.read_bytes().decode('latin1')
a = c.index('/OC /MC0 BDC'); e = c.index('EMC', c.index('(Frontal)Tj')) + 3
c = c[:a] + "/OC /MC0 BDC\n" + art + "EMC" + c[e:]
# el texto «Área no vista» (capa Registro) usaba la fuente fijada en el bloque que hemos sustituido
c = c.replace("BT\n/GS0 gs\n141.7323", "BT\n/T1_0 1 Tf\n0 0 0 1 k\n/GS0 gs\n141.7323", 1)
page.Contents = pdf.make_stream(c.encode('latin1'))
cut = CUT * K
page.obj.TrimBox = pikepdf.Array([cut, cut, PW - cut, PH - cut])        # corte 850 × 2.100
page.obj.BleedBox = pikepdf.Array([0, 0, PW, PH])                       # sangrado 5 mm
pdf.docinfo['/Title'] = 'Tagadona Racing - Roll-up 85 x 200 - arte final'
pdf.docinfo['/Creator'] = 'Tagadona Racing'
pdf.save(OUT, compress_streams=True)
print('OK', OUT, 'máscara', mask.shape, 'negro L', round(black_l))

# Copia sin las capas de guía (por si la imprenta prefiere solo el arte)
q = pikepdf.open(OUT); pg = q.pages[0]
cc = pg.Contents.read_bytes().decode('latin1')
pg.Contents = q.make_stream((cc[:cc.index('/OC /MC1 BDC')]).encode('latin1'))
q.save(OUT.replace('.pdf', '-sin-guias.pdf'))
print('OK sin guías')
