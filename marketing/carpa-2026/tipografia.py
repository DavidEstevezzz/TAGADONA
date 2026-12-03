"""Sistema tipográfico común de las piezas de Tagadona Racing (roll-up, lona, alfombra, carpa).

Todas las piezas usan las mismas tres voces, convertidas a contornos vectoriales:
  TITULAR    Montserrat Bold Italic + 4,6° de inclinación extra   (TAGADONA, COMPRAVENTA…)
  DESTACADO  Archivo Expanded SemiBold Italic + 4,6°, en naranja   (RACING)
  APOYO      Montserrat SemiBold Italic + 4,6°                     (web, teléfono, lugar)
Fuentes: Google Fonts (licencia OFL), en ./fuentes.
Regla: una misma línea de texto va SIEMPRE en una sola voz (misma fuente, tamaño y espaciado); el
naranja se marca solo con el color. DESTACADO se reserva para palabras sueltas como «RACING».
"""
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

FUENTES = Path(__file__).parent / "fuentes"
SH = 0.08                                     # inclinación extra común (~4,6°)
TITULAR = dict(font=FUENTES / "Montserrat-700Italic.ttf", ls=-0.02)
TITULAR_FUERTE = dict(font=FUENTES / "Montserrat-800Italic.ttf", ls=-0.01)
DESTACADO = dict(font=FUENTES / "Archivo-ExpandedSemiBoldItalic.ttf", ls=0.03)
APOYO = dict(font=FUENTES / "Montserrat-600Italic.ttf", ls=0.04)

CREMA_RGB, NARANJA_RGB, NEGRO_RGB = "#FBF6EF", "#E0782C", "#121010"
CREMA_CMYK = (0.0, 0.02, 0.045, 0.0)
NARANJA_CMYK = (0.09, 0.60, 0.92, 0.01)
NEGRO_CMYK = (0.76, 0.71, 0.64, 0.90)


class _Rec(BasePen):
    def __init__(self, gs): super().__init__(gs); self.ops = []
    def _moveTo(self, p): self.ops.append(('M', [p]))
    def _lineTo(self, p): self.ops.append(('L', [p]))
    def _curveToOne(self, a, b, c): self.ops.append(('C', [a, b, c]))
    def _qCurveToOne(self, a, b):
        p0 = self._getCurrentPoint()
        c1 = (p0[0] + 2 / 3 * (a[0] - p0[0]), p0[1] + 2 / 3 * (a[1] - p0[1]))
        c2 = (b[0] + 2 / 3 * (a[0] - b[0]), b[1] + 2 / 3 * (a[1] - b[1]))
        self.ops.append(('C', [c1, c2, b]))
    def _closePath(self): self.ops.append(('Z', []))


def text_paths(estilo, text, shear=SH):
    """Contornos en unidades de fuente (y hacia arriba), con kerning e inclinación común."""
    fontfile, ls = str(estilo['font']), estilo['ls']
    blob = hb.Blob.from_file_path(fontfile); face = hb.Face(blob); font = hb.Font(face)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font, buf, {"kern": True})
    tt = TTFont(fontfile); gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); upm = tt['head'].unitsPerEm
    x, ops = 0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen = _Rec(gs); gs[order[info.codepoint]].draw(pen)
        for op, pts in pen.ops:
            ops.append((op, [(px + x + pos.x_offset, py + pos.y_offset) for px, py in pts]))
        x += pos.x_advance + ls * upm
    ops = [(op, [(px + shear * py, py) for px, py in pts]) for op, pts in ops]
    return ops, upm


def bbox(ops):
    xs = [p[0] for _, pts in ops for p in pts]; ys = [p[1] for _, pts in ops for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def place(ops, *, size=None, width=None, left=None, right=None, cx=None, top=None, baseline=None, cap=None):
    """Escala y coloca un texto en mm (y hacia abajo). size = altura de versal; cap = altura de versal
    de referencia en unidades de fuente (por defecto, la del propio texto)."""
    x0, _, x1, y1 = bbox(ops)
    cap = cap or y1
    s = (width / (x1 - x0)) if width else size / cap
    if left is not None: ox = left - x0 * s
    elif right is not None: ox = right - x1 * s
    else: ox = cx - (x0 + x1) / 2 * s
    oy = baseline if baseline is not None else top + cap * s
    return [(op, [(ox + px * s, oy - py * s) for px, py in pts]) for op, pts in ops], s


def svg_d(ops):
    out = []
    for op, pts in ops:
        out.append(op + " ".join(f"{x:.2f} {y:.2f}" for x, y in pts))
    return "".join(out)


# G de Archivo para los titulares en Montserrat: la G de Montserrat (con espolón) no casa con la de
# «RACING» (Archivo). Archivo wght 700 / wdth 112 tiene el mismo grosor de trazo que Montserrat Bold.
G_ARCHIVO = FUENTES / "Archivo-G-700-112-Italic.ttf"


def _glyph(fontfile, ch):
    tt = TTFont(str(fontfile)); gs = tt.getGlyphSet(); cmap = tt.getBestCmap(); name = cmap[ord(ch)]
    pen = _Rec(gs); gs[name].draw(pen)
    capH = tt['OS/2'].sCapHeight or tt['head'].unitsPerEm * 0.7
    return pen.ops, gs[name].width, capH, tt['hmtx'][name][1]


def text_paths_g(estilo, text, shear=SH, sustituir="G", fuente=G_ARCHIVO):
    """Como text_paths, pero las letras de `sustituir` se dibujan con la fuente `fuente`, escaladas a la
    misma altura de versal y conservando el espaciado (el ancho extra o de menos desplaza el resto)."""
    fontfile, ls = str(estilo['font']), estilo['ls']
    blob = hb.Blob.from_file_path(fontfile); face = hb.Face(blob); font = hb.Font(face)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font, buf, {"kern": True})
    tt = TTFont(fontfile); gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); upm = tt['head'].unitsPerEm
    capM = tt['OS/2'].sCapHeight
    x, ops = 0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        ch = text[info.cluster]
        if ch in sustituir:
            from fontTools.pens.boundsPen import BoundsPen
            g_ops, adv, capA, lsb = _glyph(fuente, ch)
            k = capM / capA
            m_name = order[info.codepoint]
            bpM = BoundsPen(gs); gs[m_name].draw(bpM); bM = bpM.bounds
            xs = [p[0] for _, pts in g_ops for p in pts]
            gx0, gx1 = min(xs), max(xs)
            # espacio: los lados de Montserrat (sin el kerning propio de su G) + un 10 % de aire extra (su pie derecho invade la A en cursiva)
            m_adv_nokern = gs[m_name].width
            rsb = m_adv_nokern - bM[2]
            for op, pts in g_ops:
                ops.append((op, [(x + bM[0] + (px - gx0) * k, py * k) for px, py in pts]))
            x += bM[0] + (gx1 - gx0) * k + rsb + 0.10 * upm + ls * upm
            continue
        pen = _Rec(gs); gs[order[info.codepoint]].draw(pen)
        for op, pts in pen.ops:
            ops.append((op, [(px + x + pos.x_offset, py + pos.y_offset) for px, py in pts]))
        x += pos.x_advance + ls * upm
    ops = [(op, [(px + shear * py, py) for px, py in pts]) for op, pts in ops]
    return ops, upm


# ------------------------------------------------------------------ marca «TAGADONA RACING» (rótulo)
# Versión rótulo del nombre: las dos palabras con el MISMO grosor de trazo (0,285 de la versal), la
# MISMA altura y el MISMO espacio óptico entre letras (hueco medio 0,31 de la versal en ambas).
#   TAGADONA → Montserrat ExtraBold Italic + G de Archivo (wght 812 / wdth 112)
#   RACING   → Archivo Expanded Italic (wght 772 / wdth 125), tracking −0,03
MARCA_TAGADONA = dict(font=FUENTES / "Montserrat-800Italic.ttf", ls=-0.01)
MARCA_G = FUENTES / "Archivo-G-812-112-Italic.ttf"
MARCA_RACING = dict(font=FUENTES / "Archivo-Expanded-772-Italic.ttf", ls=-0.03)


def marca_paths():
    """Devuelve (ops_tagadona, ops_racing) en unidades de fuente, con la inclinación común."""
    return (text_paths_g(MARCA_TAGADONA, "TAGADONA", fuente=MARCA_G)[0],
            text_paths(MARCA_RACING, "RACING")[0])
