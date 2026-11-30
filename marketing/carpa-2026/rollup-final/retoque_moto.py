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


# Piezas que están delante del disco (horquilla y pinza), en mm sobre la página
FORK = [(451, 1375), (720, 1375), (720, 1470), (488, 1470), (488, 1600), (410, 1600),
        (405, 1560), (405, 1490), (429, 1460)]
CALIPER = [(488, 1470), (720, 1470), (720, 1655), (488, 1655)]


def occluder_mask(h, w, px, x0, y0, polys=(FORK, CALIPER)):
    m = np.zeros((h, w), np.uint8)
    for poly in polys:
        cv2.fillPoly(m, [np.array([((x - x0) * px, (y - y0) * px) for x, y in poly], np.int32)], 1)
    return m.astype(bool)


def _fit_ell(pts):
    pts = np.asarray(pts, np.float32)
    e = cv2.fitEllipse(pts)
    for _ in range(3):                                    # recorte de valores atípicos
        r, _ph = _ell_rho(pts[:, 0], pts[:, 1], e)
        keep = np.abs(r - 1) < max(0.01, 2.5 * np.std(r - 1))
        e = cv2.fitEllipse(pts[keep])
    return e


def regularize_disc_edges(img, sub, px, x0, y0, rho, phi, ringC):
    """Sustituye los bordes ondulados del disco por elipses perfectas (exterior e interior).
    Decide píxel a píxel: no toca lo que está delante del disco (horquilla, pinza) ni las pestañas
    del soporte interior."""
    h, w = img.shape
    gy, gx = np.mgrid[0:h, 0:w].astype(np.float32)
    X, Y = gx / px + x0, gy / px + y0
    excl = occluder_mask(h, w, px, x0, y0)                              # horquilla y pinza (delante)
    exf = cv2.GaussianBlur(excl.astype(np.float32), (int(1.2 * px) | 1,) * 2, 0)
    # puntos de borde para ajustar las dos elipses (fuera de la zona excluida)
    deg = np.rad2deg(phi)
    outer_pts, inner_pts = [], []
    for d in range(360):
        sel = (deg >= d - 180) & (deg < d - 179) & (rho > 0.5) & (rho < 1.12) & ~excl
        if sel.sum() < 50: continue
        r = rho[sel]; v = ringC[sel]; xs, ys = X[sel], Y[sel]
        o = np.argsort(r); r, v, xs, ys = r[o], v[o], xs[o], ys[o]
        on = np.convolve(v.astype(float), np.ones(25) / 25, 'same') > 0.5
        j = np.searchsorted(r, 0.95)
        if j >= len(on) or not on[j]: continue
        a_ = j
        while a_ > 0 and on[a_ - 1]: a_ -= 1
        b_ = j
        while b_ < len(on) - 1 and on[b_ + 1]: b_ += 1
        if 0.96 < r[b_] < 1.04: outer_pts.append((xs[b_], ys[b_]))
        if 0.64 < r[a_] < 0.80: inner_pts.append((xs[a_], ys[a_]))
    Eo = _fit_ell(outer_pts); Ei = _fit_ell(inner_pts)
    ro, _ = _ell_rho(X, Y, Eo); ri, _ = _ell_rho(X, Y, Ei)
    SS = 3
    big = np.zeros((h * SS, w * SS), np.uint8)
    def ell(E, val):
        (ex, ey), (A, B), ang = E
        cv2.ellipse(big, (int((ex - x0) * px * SS), int((ey - y0) * px * SS)),
                    (int(A / 2 * px * SS), int(B / 2 * px * SS)), ang, 0, 360, val, -1, cv2.LINE_AA)
    ell(Eo, 255); ell(Ei, 0)
    ann = cv2.resize(big, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    # pestañas del soporte: zonas claras que entran en el hueco central más allá del borde interior
    bright = ((img > 0.33) & (ri < 1.0)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(bright, 8)
    deep = np.zeros(n, bool)
    for i in range(1, n):
        if st[i, 4] > (4 * px) ** 2 and (ri[lab == i] < 0.90).any(): deep[i] = True
    tabs = cv2.dilate(deep[lab].astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(5 * px) | 1,) * 2)) > 0
    near_o = np.abs(ro - 1) < 0.08
    near_i = (np.abs(ri - 1) < 0.09) & ~(tabs & (ri < 1.0))
    Z = (near_o | near_i).astype(np.float32)
    zf = cv2.GaussianBlur(Z, (int(1.5 * px) | 1,) * 2, 0) * (1 - exf)
    # tono del metal extrapolado y tono del fondo
    m = (ringC & (img > 0.38) & (Z < 0.5)).astype(np.float32)
    kb = int(15 * px) | 1
    tone = cv2.GaussianBlur(img * m, (kb, kb), 0) / (cv2.GaussianBlur(m, (kb, kb), 0) + 1e-4)
    notring = ~cv2.dilate(ringC.astype(np.uint8), np.ones((int(3 * px),) * 2, np.uint8)).astype(bool)
    mb = (notring & (img < 0.45)).astype(np.float32)
    kb3 = int(9 * px) | 1
    den = cv2.GaussianBlur(mb, (kb3, kb3), 0)
    bg = np.where(den < 0.02, 0.06, cv2.GaussianBlur(img * mb, (kb3, kb3), 0) / (den + 1e-4))
    rim = np.clip(1 - np.abs(ro - 1) / 0.012, 0, 1) * (ro < 1)
    metal = tone * (1 - 0.18 * rim)
    target = ann * metal + (1 - ann) * bg
    out = img * (1 - zf) + target * zf
    # superficie del disco sin manchas: degradado suave del metal en toda la corona visible
    face = (ann > 0.5) & ~excl & ~(tabs & (ri < 1.02))
    fm = cv2.erode(face.astype(np.uint8), np.ones((int(1.5 * px),) * 2, np.uint8)).astype(np.float32)
    kb4 = int(16 * px) | 1
    sm = cv2.GaussianBlur(out * fm, (kb4, kb4), 0) / (cv2.GaussianBlur(fm, (kb4, kb4), 0) + 1e-4)
    grain = cv2.GaussianBlur(np.random.default_rng(7).normal(0, 1, (h, w)).astype(np.float32), (0, 0), px * 0.4)
    ff = cv2.GaussianBlur(fm, (int(2 * px) | 1,) * 2, 0) * (1 - exf)
    out = out * (1 - ff) + (sm * (1 - 0.18 * rim) + 0.006 * grain) * ff
    return out, Eo, Ei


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
    occ = occluder_mask(h, w, px, x0, y0).astype(np.uint8)
    ell_ = lambda mm: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(mm * px) | 1,) * 2)
    occ_near = cv2.dilate(occ, ell_(3)).astype(bool)                  # horquilla y pinza por delante
    keep_occ = cv2.GaussianBlur(cv2.dilate(occ, ell_(1)).astype(np.float32), (int(1.5 * px) | 1,) * 2, 0)
    fork = occluder_mask(h, w, px, x0, y0, (FORK,)).astype(np.uint8)
    cal = occluder_mask(h, w, px, x0, y0, (CALIPER,)).astype(np.uint8)
    keep_reg = np.maximum(cv2.GaussianBlur(cv2.dilate(fork, ell_(55)).astype(np.float32), (int(16 * px) | 1,) * 2, 0),
                          cv2.GaussianBlur(cv2.dilate(cal, ell_(12)).astype(np.float32), (int(6 * px) | 1,) * 2, 0))
    vis &= ~occ_near
    # tono local de la pista para decidir qué es «agujero»
    m = (vis & (sub > 0.38)).astype(np.float32)
    kb = int(9 * px) | 1
    num = cv2.GaussianBlur(sub * m, (kb, kb), 0); den = cv2.GaussianBlur(m, (kb, kb), 0) + 1e-4
    tone = num / den
    old = vis & ((sub < np.minimum(tone * 0.82, 0.45)) | (sub > np.maximum(tone * 1.10, 0.72)))   # agujero y su borde brillante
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
    # bordes perfectos
    clean0 = clean.copy()
    clean, Eo, Ei = regularize_disc_edges(clean, sub, px, x0, y0, rho, phi, ringC)
    clean = clean * (1 - keep_reg) + clean0 * keep_reg               # cerca de la horquilla no se reajusta el borde
    vis = vis | ((rho > 0.745) & (rho < 0.985) & (clean > 0.38))
    vis &= ~occ_near.astype(bool)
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
    L[Y0:Y1, X0:X1] = out * (1 - keep_occ) + sub * keep_occ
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
