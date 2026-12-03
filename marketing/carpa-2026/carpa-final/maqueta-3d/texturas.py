"""Texturas de la maqueta 3D a partir del PDF de 4 caras renderizado SIN guías (CARPA_SIN_GUIAS=1).
Uso: python3 texturas.py <carpeta con t-1.png … t-4.png a 250 ppp> <carpeta de salida>
Las caras del techo se enderezan (bordes curvos de la plantilla → trapecio recto, como la lona tensada)."""
import sys
from PIL import Image
import numpy as np
SRC, OUT = sys.argv[1], sys.argv[2]; px = 250 / 25.4
def crop(im, b): return im.crop(tuple(round(v * px) for v in b))
for i in range(1, 5):
    im = Image.open(f"{SRC}/t-{i}.png").convert("RGB")
    c = np.asarray(crop(im, (62.0, 262.8, 366.6, 310.8))); Image.fromarray(c).resize((round(307 * px), c.shape[0])).save(f"{OUT}/cen{i}.png")
    c = np.asarray(crop(im, (185.1, 59.6, 243.6, 99.6))).astype(int); a = np.where(c.min(2) > 246, 0, 255).astype(np.uint8)
    Image.fromarray(np.dstack([c.astype(np.uint8), a])).save(f"{OUT}/cusp{i}.png")
    c = np.asarray(crop(im, (60.8, 104.7, 367.8, 257.0))).astype(np.float32)
    msk = c.min(2) <= 246; Hh, Ww = msk.shape; out = np.zeros((Hh, Ww, 4), np.uint8)
    tl, tr = 126.5 * px, 180.6 * px
    for r in range(Hh):
        xs = np.where(msk[r])[0]
        if len(xs) < 2: continue
        xl, xr = xs.min(), xs.max(); v = r / (Hh - 1)
        L = tl * (1 - v); R = tr + (Ww - 1 - tr) * v
        tx = np.arange(int(np.ceil(L)), int(np.floor(R)) + 1)
        src = xl + (tx - L) / (R - L) * (xr - xl)
        for k in range(3): out[r, tx, k] = np.interp(src, np.arange(Ww), c[r, :, k]).astype(np.uint8)
        out[r, tx, 3] = 255
    Image.fromarray(out).save(f"{OUT}/cara{i}.png")
print("OK")
