"""Retoque de la foto de la moto para impresión a 1–2 m.

Todo se hace sobre la luminancia (la moto es en blanco y negro) y al final se convierte a un gris
neutro con predominio de negro (K), para que en máquina no vire a marrón o verde:
  1. Limpieza de puntitos blancos sueltos sobre zonas oscuras (ruido de la ampliación con IA).
  2. Disco de freno: se borran los agujeros irregulares y se dibujan dos filas de agujeros regulares
     y alternados que siguen el anillo del propio disco.
  3. Pinza de freno: se sustituye la forma deformada por una pinza dibujada (cuerpo, tornillos, ranura).
  4. Sombras un poco más abiertas (el polipropileno empasta los grises casi negros).
  5. Conversión a CMYK neutro; las zonas crema junto a la «R» conservan su color original.
Coordenadas en mm sobre la página de 860,4 × 2.110,4 (igual que build_rollup.py).
"""
import io
import numpy as np
import cv2
from PIL import Image

BG = np.array([0.76, 0.71, 0.64, 0.90])          # negro enriquecido del fondo


def ss(x, a, b):
    return np.clip((x - a) / (b - a), 0, 1)


def cmyk_to_lum(c):
    """c: uint8 HxWx4 (CMYK real). Luminancia ingenua 0–1 (la misma que ven los visores PDF)."""
    f = c.astype(np.float32) / 255
    k = 1 - f[..., 3]
    r, g, b = (1 - f[..., 0]) * k, (1 - f[..., 1]) * k, (1 - f[..., 2]) * k
    return 0.299 * r + 0.587 * g + 0.114 * b


def remove_specks(L, px):
    """Puntos claros aislados de < ~1,5 mm sobre fondo oscuro."""
    u8 = (L * 255).astype(np.uint8)
    med = cv2.medianBlur(u8, int(px * 2.2) | 1).astype(np.float32) / 255
    cand = ((L - med) > 0.18) & (med < 0.16)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cand.astype(np.uint8), 8)
    small = np.zeros(n, bool)
    small[1:] = st[1:, 4] < (1.6 * px) ** 2
    m = small[lab]
    m = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    out = L.copy(); out[m] = med[m]
    return out, int(m.sum())


DISC = ((392.15, 1600.84), (255.70, 360.81), 172.23)   # elipse exterior del disco (mm), ajustada a su borde


def _ell_rho(gx, gy, E):
    (ex, ey), (A, B), ang = E
    t = np.deg2rad(ang); c, s_ = np.cos(t), np.sin(t)
    dx, dy = gx - ex, gy - ey
    u = dx * c + dy * s_; v = -dx * s_ + dy * c
    return np.sqrt((u / (A / 2)) ** 2 + (v / (B / 2)) ** 2), np.arctan2(v / (B / 2), u / (A / 2))


def disc_rework(L, px, box):
    """Borra los agujeros irregulares de la pista del disco y dibuja dos filas regulares y alternadas.
    La pista es una corona elíptica (perspectiva real del disco); los agujeros son círculos de esa
    corona proyectados, así que todos comparten la misma perspectiva."""
    x0, y0, x1, y1 = box
    X0, Y0, X1, Y1 = [int(v * px) for v in box]
    sub = L[Y0:Y1, X0:X1].copy()
    h, w = sub.shape
    gy, gx = np.mgrid[0:h, 0:w].astype(np.float32)
    rho, phi = _ell_rho(gx / px + x0, gy / px + y0, DISC)
    band = (rho > 0.745) & (rho < 0.985)
    ring = (sub > 0.38).astype(np.uint8)
    k = int(12 * px) | 1
    ringC = cv2.morphologyEx(ring, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))) > 0
    vis = band & ringC                                              # pista visible (sin oclusiones)
    Xmm, Ymm = gx / px + x0, gy / px + y0
    vis &= ~((Xmm > 452) & (Ymm < 1545))                            # la horquilla cruza el disco aquí
    # tono local de la pista para decidir qué es «agujero»
    m = (vis & (sub > 0.38)).astype(np.float32)
    kb = int(9 * px) | 1
    num = cv2.GaussianBlur(sub * m, (kb, kb), 0); den = cv2.GaussianBlur(m, (kb, kb), 0) + 1e-4
    tone = num / den
    old = vis & ((sub < tone * 0.82) | (sub > tone * 1.10))        # agujero y su borde brillante
    old = cv2.dilate(old.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2.5 * px) | 1,) * 2))
    u8 = (sub * 255).astype(np.uint8)
    clean = cv2.inpaint(u8, old, int(3 * px), cv2.INPAINT_TELEA).astype(np.float32) / 255
    # alisar la pista para que no queden «fantasmas» de los agujeros viejos (se conserva el degradado)
    vm = cv2.erode(vis.astype(np.uint8), np.ones((int(1.5 * px),) * 2, np.uint8)).astype(np.float32)
    ref = vm * (1 - old.astype(np.float32))                          # solo metal limpio como referencia
    kb2 = int(11 * px) | 1
    smooth = cv2.GaussianBlur(sub * ref, (kb2, kb2), 0) / (cv2.GaussianBlur(ref, (kb2, kb2), 0) + 1e-4)
    grain = cv2.GaussianBlur(np.random.default_rng(5).normal(0, 1, clean.shape).astype(np.float32), (0, 0), px * 0.35)
    wv = cv2.GaussianBlur(vm, (int(2 * px) | 1,) * 2, 0)
    clean = clean * (1 - wv) + (smooth + 0.008 * grain) * wv
    # agujeros nuevos
    (ex, ey), (A, B), ang = DISC
    t = np.deg2rad(ang); R2 = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    SS = 4
    hole_m = np.zeros((h * SS, w * SS), np.uint8); lip_m = np.zeros_like(hole_m)
    N, rh, drawn = 16, 0.027, 0                     # 2 filas × 16 = 32 agujeros, como un disco real
    visu8 = vis.astype(np.uint8)
    for rr, off in ((0.925, 0.0), (0.842, 0.5)):
        for q in range(N):
            ph = (q + off) / N * 2 * np.pi
            P = np.array([ex, ey]) + R2 @ np.array([rr * A / 2 * np.cos(ph), rr * B / 2 * np.sin(ph)])
            hx, hy = (P[0] - x0) * px, (P[1] - y0) * px
            ax = (rh * A / 2 * px, rh * B / 2 * px)
            fp = np.zeros((h, w), np.uint8)
            cv2.ellipse(fp, (int(hx), int(hy)), (int(ax[0] * 1.6) + 2, int(ax[1] * 1.6) + 2), ang, 0, 360, 1, -1)
            if fp.sum() == 0 or (visu8 * fp).sum() / fp.sum() < 0.995: continue
            cen = (int(hx * SS), int(hy * SS)); axs = (int(ax[0] * SS), int(ax[1] * SS))
            cv2.ellipse(hole_m, cen, axs, ang, 0, 360, 255, -1, cv2.LINE_AA)
            o = 0.28 * ax[0] * SS
            cv2.ellipse(lip_m, (int(cen[0] - o), int(cen[1] - o)), axs, ang, 0, 360, 255, -1, cv2.LINE_AA)
            drawn += 1
    hole_a = cv2.resize(hole_m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    lip_a = cv2.resize(lip_m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    wall = np.clip(hole_a - lip_a, 0, 1)
    inner = hole_a * lip_a
    out = clean * (1 - hole_a) + 0.05 * inner + (clean * 0.62) * wall
    L[Y0:Y1, X0:X1] = out
    return drawn


def caliper(L, px, box, rho_i=0.90, rho_o=1.30, y_top=1493, y_bot=1621):
    """Pinza dibujada en la perspectiva del disco: un segmento curvo que abraza el borde del disco
    (corona elíptica entre rho_i y rho_o), con dos pistones, tornillos en los extremos, junta de
    las dos mitades y bisel. Antes se borran los restos de la pinza deformada que queden fuera."""
    x0, y0, x1, y1 = box
    X0, Y0, X1, Y1 = [int(v * px) for v in box]
    sub = L[Y0:Y1, X0:X1].copy()
    h, w = sub.shape
    gy, gx = np.mgrid[0:h, 0:w].astype(np.float32)
    X, Y = gx / px + x0, gy / px + y0
    rho, phi = _ell_rho(X, Y, DISC)
    # rango angular: lado derecho del disco entre y_top e y_bot
    (ex, ey), (A, B), ang = DISC
    t = np.deg2rad(ang); R2 = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    phs = np.linspace(-np.pi, np.pi, 3601)
    pts = np.array([np.array([ex, ey]) + R2 @ np.array([1.1 * A / 2 * np.cos(q), 1.1 * B / 2 * np.sin(q)]) for q in phs])
    sel = (pts[:, 0] > ex) & (pts[:, 1] > y_top) & (pts[:, 1] < y_bot)
    pa, pb = phs[sel].min(), phs[sel].max()
    if pb - pa > np.pi:                       # el rango cruza ±π
        q = np.where(phs[sel] < 0, phs[sel] + 2 * np.pi, phs[sel]); pa, pb = q.min(), q.max()
    ph = np.where(phi < pa - 0.5, phi + 2 * np.pi, phi)
    us = (rho - rho_i) / (rho_o - rho_i)          # 0 = lado del disco, 1 = exterior
    vs = (ph - pa) / (pb - pa)                     # 0 → 1 a lo largo
    if np.median(Y[(vs > 0) & (vs < 0.1) & (us > 0) & (us < 1)]) > np.median(Y[(vs > 0.9) & (vs < 1) & (us > 0) & (us < 1)]):
        vs = 1 - vs                                # vs = 0 arriba
    rough = ((us > 0) & (us < 1) & (vs > 0) & (vs < 1)).astype(np.uint8) * 255
    r = int(7 * px) | 1
    sm = cv2.GaussianBlur(rough, (r, r), 0)
    a = cv2.GaussianBlur((sm > 127).astype(np.float32), (3, 3), 0)
    body = a > 0.5
    # restos de la pinza vieja fuera del cuerpo nuevo
    zone = (X > 506) & (X < 580) & (Y > 1486) & (Y < 1628)
    near = cv2.dilate(body.astype(np.uint8), np.ones((int(10 * px),) * 2, np.uint8)) > 0
    left = zone & near & ~body & (sub > 0.50) & (Y < 1614)
    left = cv2.dilate(left.astype(np.uint8), np.ones((5, 5), np.uint8))
    sub = cv2.inpaint((sub * 255).astype(np.uint8), left, int(4 * px), cv2.INPAINT_TELEA).astype(np.float32) / 255
    # sombreado: cuerpo de aluminio fundido, luz desde arriba-izquierda
    shade = 0.20 + 0.36 * np.exp(-((us - 0.30) / 0.24) ** 2) + 0.08 * (1 - vs) - 0.08 * us
    mm_w = (rho_o - rho_i) * 128.0                  # ancho aproximado en mm
    Lg = (y_bot - y_top) * 1.02                     # largo aproximado en mm
    def boss(uc, vc, Rmm, base, hi):
        du, dv = (us - uc) * mm_w, (vs - vc) * Lg
        rr = np.hypot(du, dv)
        hl = np.clip(1 - np.hypot(du + Rmm * .35, dv + Rmm * .35) / (Rmm * 1.1), 0, 1)
        return rr, base + hi * hl
    out = shade.copy()
    for vc in (0.33, 0.67):                         # tapas de los pistones
        rr, val = boss(0.58, vc, 10.5, 0.24, 0.40)
        out = np.where(rr < 10.5, val, out)
        out = np.where((rr >= 10.5) & (rr < 11.6), 0.08, out)
    for vc in (0.075, 0.925):                       # tornillos de anclaje
        rr, val = boss(0.50, vc, 4.4, 0.24, 0.50)
        out = np.where(rr < 4.4, val, out)
        out = np.where((rr >= 4.4) & (rr < 5.1), 0.07, out)
        out = np.where(rr < 1.8, 0.05, out)
    out = np.where((np.abs(us - 0.13) < 0.022) & (vs > 0.05) & (vs < 0.95), 0.07, out)   # junta de mitades
    e = int(2.0 * px) | 1
    inner = cv2.erode(body.astype(np.uint8), np.ones((e, e), np.uint8)) > 0
    rim = body & ~inner
    out = np.where(rim & (us < 0.5), 0.78, out)
    out = np.where(rim & (us >= 0.5), 0.07, out)
    noise = cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, (h, w)).astype(np.float32), (0, 0), px * 0.6)
    out = np.clip(out + 0.010 * noise, 0.04, 0.9)
    L[Y0:Y1, X0:X1] = sub * (1 - a) + out * a
    full = np.zeros(L.shape, np.float32); full[Y0:Y1, X0:X1] = a
    return full


def caliper_touchup(L, px, box=(500, 1488, 572, 1625)):
    """Retoque menor de la pinza original, sin cambiar su forma: suaviza el ruido de la ampliación
    (filtro bilateral, respeta los bordes), rebaja los brillos quemados y atenúa las manchas blancas
    sueltas que parecen agujeros."""
    X0, Y0, X1, Y1 = [int(v * px) for v in box]
    sub = L[Y0:Y1, X0:X1]
    u8 = (sub * 255).astype(np.uint8)
    sm = cv2.bilateralFilter(u8, int(1.6 * px) | 1, 40, px * 1.2).astype(np.float32) / 255
    med = cv2.medianBlur(u8, int(5 * px) | 1).astype(np.float32) / 255
    spots = ((sm - med) > 0.20).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(spots, 8)
    small = np.zeros(n, bool); small[1:] = st[1:, 4] < (4.5 * px) ** 2
    sp = cv2.GaussianBlur((small[lab]).astype(np.float32), (0, 0), px * 0.6)
    out = sm * (1 - 0.75 * sp) + med * 0.75 * sp
    out = np.where(out > 0.80, 0.80 + (out - 0.80) * 0.4, out)          # brillos quemados
    feather = np.ones_like(out)
    f = int(3 * px)
    feather[:f, :] *= np.linspace(0, 1, f)[:, None]; feather[-f:, :] *= np.linspace(1, 0, f)[:, None]
    feather[:, :f] *= np.linspace(0, 1, f)[None, :]; feather[:, -f:] *= np.linspace(1, 0, f)[None, :]
    L[Y0:Y1, X0:X1] = sub * (1 - feather) + out * feather


def lift_shadows(L, Lbg, gamma=0.86):
    t = np.clip((L - Lbg) / (1 - Lbg), 0, 1)
    return np.where(L > Lbg, Lbg + (1 - Lbg) * t ** gamma, L)


def to_neutral_cmyk(L, Lbg):
    s = ss(L, Lbg + 0.10, Lbg)[..., None]
    k = np.clip(1 - L, 0, 1)
    gray = np.zeros(L.shape + (4,), np.float32); gray[..., 3] = k
    return gray * (1 - s) + BG * s


def process(photo_cmyk_u8, px, keep_original):
    """photo_cmyk_u8: HxWx4 uint8. keep_original: HxW float (1 = conservar CMYK original, p. ej. crema).
    Devuelve (nuevo CMYK uint8, alpha_pinza HxW float, informe)."""
    L = cmyk_to_lum(photo_cmyk_u8)
    Lbg = float(np.median(L[int(300 * px):int(320 * px), int(400 * px):int(800 * px)]))
    rep = {}
    L, rep['puntos_limpiados_px'] = remove_specks(L, px)
    rep['agujeros_disco'] = disc_rework(L, px, (232, 1385, 600, 1815))
    caliper_touchup(L, px)
    cal_a = np.zeros(L.shape, np.float32)          # la pinza original se conserva
    L = lift_shadows(L, Lbg)
    neu = to_neutral_cmyk(L, Lbg)
    orig = photo_cmyk_u8.astype(np.float32) / 255
    w = keep_original[..., None]
    out = orig * w + neu * (1 - w)
    rep['negro_fondo_L'] = round(Lbg, 4)
    return (np.clip(out * 255 + 0.5, 0, 255)).astype(np.uint8), cal_a, rep
