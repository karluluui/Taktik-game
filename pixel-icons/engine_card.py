"""Tiny pixel-art engine: masks, light-based tone ramps, outlines. No dithering, no anti-aliasing."""
import math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

S = 64
W, H = 96, 144
PY, PX = np.mgrid[0:H, 0:W]
YY = PY.astype(float); XX = PX.astype(float)
YI = PY.copy(); XI = PX.copy()
Z = [1.0]
NOISE = [np.zeros((H, W))]


CAM = [1.0, 32.0, 32.0, 0.0]


TGT = [32.0, 32.0]
RIMMIX = ['#ff5a3c']
STYLE = {'retro': False}     # classic 16-bit look: 4 hard tones per ramp, no noise, black outlines


def set_zoom(z, seed=0, cx=32.0, cy=32.0, rot=0.0, tx=None, ty=None):
    CAM[:] = [z, cx, cy, math.radians(rot)]
    TGT[:] = [cx if tx is None else tx, cy if ty is None else ty]
    Z[0] = z
    c, s_ = math.cos(-CAM[3]), math.sin(-CAM[3])
    dx, dy = (PX + .5 - TGT[0]) / z, (PY + .5 - TGT[1]) / z
    XX[...] = dx * c - dy * s_ + cx - .5
    YY[...] = dx * s_ + dy * c + cy - .5
    XI[...] = np.floor(XX + .5); YI[...] = np.floor(YY + .5)
    rng = np.random.RandomState(seed + 99)
    n = ndimage.gaussian_filter(rng.randn(H, W), 0.9)
    NOISE[0] = n / (np.abs(n).max() + 1e-6)


def T2(x, y):
    z, cx, cy, r = CAM
    dx, dy = x + .5 - cx, y + .5 - cy
    c, s_ = math.cos(r), math.sin(r)
    return (z * (dx * c - dy * s_) + TGT[0] - .5, z * (dx * s_ + dy * c) + TGT[1] - .5)


def T(v):
    return (v + .5 - 32) * Z[0] + 32 - .5


def chaikin(pts, it=2):
    for _ in range(it):
        out = []
        n = len(pts)
        for i in range(n):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
            out += [(.75 * x0 + .25 * x1, .75 * y0 + .25 * y1), (.25 * x0 + .75 * x1, .25 * y0 + .75 * y1)]
        pts = out
    return pts
LIGHT = np.array([-0.55, -0.68, 0.48]); LIGHT /= np.linalg.norm(LIGHT)
OUT = '#120b18'

R = dict(
    bone=['#1f1626', '#4a3a48', '#857668', '#c2b394', '#efe6c8'],
    gold=['#2e140c', '#6e3412', '#b8701c', '#e8b43a', '#fff0a0'],
    steel=['#14131f', '#2f3248', '#5a6280', '#9aa4bc', '#e4ecf4'],
    dsteel=['#0e0d16', '#1f2132', '#3c4258', '#6c7690', '#c4cede'],
    wood=['#1a0e10', '#3e2218', '#6e4126', '#9e6a3c', '#cf9c5e'],
    red=['#22081a', '#5a1024', '#9a1c2c', '#d8442e', '#ff9a6a'],
    green=['#0b1a1a', '#173826', '#2c6430', '#5c9c3c', '#b4dc68'],
    moss=['#121812', '#2a3420', '#4c5a2a', '#7e8a3c', '#bcc46a'],
    purple=['#150a24', '#36184e', '#6a2c8c', '#ac5ad0', '#efb0ff'],
    paper=['#2a1e1c', '#5e4636', '#9a7e5a', '#cfb686', '#f2e4bc'],
    leather=['#180c0e', '#3a1e18', '#663a24', '#955c34', '#c48a52'],
    blue=['#0a0e26', '#162a5c', '#2456a8', '#4c98e8', '#bce8ff'],
    white=['#24263e', '#525a7a', '#8c98b4', '#cad4e4', '#ffffff'],
    emerald=['#06181a', '#0e4440', '#18846a', '#3cd0a0', '#b8ffe8'],
    stone=['#12111a', '#2a2836', '#4a4858', '#787688', '#aeacbc'],
    flame=['#5a1408', '#b8360c', '#f07818', '#ffc83c', '#fff6c0'],
    blood=['#1a040c', '#420818', '#7c0e1c', '#b8222a', '#f05a4a'],
    owl=['#1c100e', '#42281a', '#6e4a2c', '#a07a4c', '#d2b07e'],
)


def C(h):
    if not isinstance(h, str):
        return np.array(h, np.uint8)
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)] + [255], np.uint8)


def mix(a, b, t):
    a, b = C(a)[:3].astype(float), C(b)[:3].astype(float)
    c = a + (b - a) * t
    return '#%02x%02x%02x' % tuple(int(round(v)) for v in c)


# ---------- masks ----------
def _im():
    return Image.new('L', (W, H), 0)


def mpoly(pts, smooth=None):
    pts = [tuple(p) for p in pts]
    if smooth is None:
        smooth = len(pts) >= 5 and len(pts) < 24
    if smooth:
        pts = chaikin(pts, 2)
    im = _im(); ImageDraw.Draw(im).polygon([T2(x, y) for x, y in pts], fill=1); return np.array(im) > 0


def mell(x0, y0, x1, y1):
    cx, cy, rx, ry = (x0 + x1) / 2 + .5, (y0 + y1) / 2 + .5, (x1 - x0 + 1) / 2, (y1 - y0 + 1) / 2
    return (((XX + .5 - cx) / rx) ** 2 + ((YY + .5 - cy) / ry) ** 2) <= 1.0


def mrect(x0, y0, x1, y1):
    cx, cy = XX + .5, YY + .5
    return (cx > x0) & (cx < x1 + 1) & (cy > y0) & (cy < y1 + 1)


def mline(pts, w=1):
    im = _im(); ImageDraw.Draw(im).line([T2(x, y) for x, y in pts], fill=1, width=max(1, int(round(w * Z[0])) if w > 1 else 1)); return np.array(im) > 0


def mcircle(cx, cy, r):
    return (XX + .5 - cx) ** 2 + (YY + .5 - cy) ** 2 <= r * r


# ---------- shading fields (return t in 0..1 over the whole grid) ----------
def lit(nx, ny, nz, amb=None):
    d = nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]
    return 0.12 + 0.82 * np.clip(d * .5 + .5, 0, 1) ** 1.15


def t_sphere(cx, cy, rx, ry=None, amb=0.16):
    ry = ry or rx
    nx = (XX + .5 - cx) / rx; ny = (YY + .5 - cy) / ry
    nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1))
    n = np.sqrt(nx * nx + ny * ny + nz * nz) + 1e-6
    return lit(nx / n, ny / n, nz / n, amb)


def t_cylv(cx, rx, amb=0.16):
    nx = np.clip((XX + .5 - cx) / rx, -1, 1); nz = np.sqrt(1 - nx * nx)
    return lit(nx, 0 * nx, nz, amb)


def t_cylh(cy, ry, amb=0.16):
    ny = np.clip((YY + .5 - cy) / ry, -1, 1); nz = np.sqrt(1 - ny * ny)
    return lit(0 * ny, ny, nz, amb)


def t_pillow(m, r=4, amb=0.16, k=1.0):
    r = r * Z[0]
    d = ndimage.distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1]
    h = 1 - (1 - np.clip(d / r, 0, 1)) ** 2
    gy, gx = np.gradient(h * r * k)
    nx, ny, nz = -gx, -gy, np.ones_like(h) * 0.9
    n = np.sqrt(nx * nx + ny * ny + nz * nz)
    return lit(nx / n, ny / n, nz / n, amb)


def t_radial(cx, cy, r):
    return np.clip(1 - np.hypot(XX + .5 - cx, YY + .5 - cy) / r, 0, 1)


def seg(p0, p1):
    x0, y0 = p0; x1, y1 = p1; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
    px, py = XX + .5 - x0, YY + .5 - y0
    t = np.clip((px * dx + py * dy) / L ** 2, 0, 1)
    d = np.hypot(px - t * dx, py - t * dy)
    nx, ny = -dy / L, dx / L
    sd = px * nx + py * ny
    return d, sd, t, (nx, ny)


class Obj:
    def __init__(self):
        self.a = np.zeros((H, W, 4), np.uint8)

    def mask(self):
        return self.a[..., 3] > 0

    def fill(self, m, c):
        self.a[m] = C(c); return self

    def tone(self, m, ramp, t, lo=0, hi=None, tex=0.1):
        ramp = R[ramp] if isinstance(ramp, str) else ramp
        if len(ramp) == 5:
            N = 8; ramp = [mix(ramp[int(min(3, np.floor(f)))], ramp[int(min(4, np.floor(f) + 1))], f - min(3, np.floor(f))) for f in np.linspace(0, 4, N)]
            lo = int(round(lo * 7 / 4)); hi = None if hi is None else int(round(hi * 7 / 4))
        hi = len(ramp) - 1 if hi is None else hi
        cols = np.array([C(c) for c in ramp])
        if STYLE['retro']:
            n = len(ramp)
            picks = np.array([int(round(v)) for v in np.linspace(max(0, lo), hi - (1 if n > 6 else 0), 4)])
            q = np.clip(np.floor(np.asarray(t, float) * 4 - .15).astype(int), 0, 3)
            idx = picks[q]
            if np.ndim(idx) == 0:
                self.a[m] = cols[int(idx)]
            else:
                self.a[m] = cols[idx[m]]
            return self
        tt = np.asarray(t, float) + NOISE[0] * tex
        idx = np.clip(np.floor(tt * len(ramp)).astype(int), lo, hi)
        if idx.ndim == 0:
            self.a[m] = cols[int(idx)]
        else:
            self.a[m] = cols[idx[m]]
        return self

    def px(self, x, y, c, raw=False):
        if not raw:
            x, y = T2(x, y); x, y = int(round(x)), int(round(y))
        if 0 <= x < W and 0 <= y < H:
            self.a[y, x] = C(c)
        return self

    def pts(self, pts, c):
        for x, y in pts:
            self.px(x, y, c)
        return self

    def clear(self, m):
        self.a[m] = 0; return self

    def rod(self, p0, p1, w, ramp, bevel=False, amb=0.16, lo=0, hi=None):
        d, sd, t, (nx, ny) = seg(p0, p1)
        r = w / 2.0; m = d <= r
        u = np.clip(sd / max(r, .5), -1, 1)
        if bevel:
            u = np.where(u < -0.15, -0.75, np.where(u > 0.15, 0.75, 0.0))
        nz = np.sqrt(1 - u * u)
        self.tone(m, ramp, lit(u * nx, u * ny, nz, amb), lo, hi)
        return m

    def outline(self, col=None, diag=False, within=None, k=0.72):
        m = self.mask()
        st = np.ones((3, 3)) if diag else [[0, 1, 0], [1, 1, 1], [0, 1, 0]]
        o = ndimage.binary_dilation(m, structure=st) & ~m
        if within is not None:
            o &= within
        if col is None and STYLE['retro']:
            col = '#120a16'
        if col is not None:
            self.a[o] = C(col); return self
        src = self.a.copy()
        dark = np.array([7, 4, 12], float)
        for dy, dx in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            sh = np.roll(np.roll(src, dy, 0), dx, 1)
            shm = np.roll(np.roll(m, dy, 0), dx, 1)
            sel = o & shm & (self.a[..., 3] == 0)
            kk = k * 0.62 if (dy == -1 or dx == -1) else k
            c = sh[..., :3].astype(float) * (1 - kk) + dark * kk
            self.a[sel, :3] = c[sel].astype(np.uint8); self.a[sel, 3] = 255
        return self

    def rim(self, col, k=0.6, dirs='br', within=None):
        m = self.mask(); e = np.zeros_like(m)
        if 'r' in dirs: e[:, :-1] |= m[:, :-1] & ~m[:, 1:]
        if 'b' in dirs: e[:-1, :] |= m[:-1, :] & ~m[1:, :]
        if 'l' in dirs: e[:, 1:] |= m[:, 1:] & ~m[:, :-1]
        if 't' in dirs: e[1:, :] |= m[1:, :] & ~m[:-1, :]
        if within is not None: e &= within
        c = (C(col)[:3].astype(float) + C(RIMMIX[0])[:3].astype(float)) / 2
        self.a[e, :3] = (self.a[e, :3].astype(float) * (1 - k) + c * k).astype(np.uint8)
        return self

    def stroke(self, pts, w0, w1, col):
        n = len(pts)
        for i, (x, y) in enumerate(pts):
            r = (w0 + (w1 - w0) * i / max(1, n - 1)) / 2
            if r < 0.35: continue
            self.fill(mcircle(x, y, max(r, .5)), col)
        return self

    def facets(self, center, pts, ramp, shift=0.0):
        cx, cy = center
        n = len(pts)
        for i in range(n):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
            mx, my = (x0 + x1) / 2 - cx, (y0 + y1) / 2 - cy
            L = math.hypot(mx, my) + 1e-6
            t = lit(np.array(mx / L * .8), np.array(my / L * .8), np.array(.6)) + shift
            self.tone(mpoly([center, pts[i], pts[(i + 1) % n]]), ramp, float(t))
        return self

    def inner_edge(self, ramp_col_dark, side='br'):
        """darken pixels on bottom/right edge inside mask (extra shadow rim)"""
        m = self.mask()
        sh = np.zeros_like(m)
        sh[:-1, :] |= m[:-1, :] & ~m[1:, :]
        sh[:, :-1] |= m[:, :-1] & ~m[:, 1:]
        self.a[sh] = C(ramp_col_dark); return self

    def put(self, other):
        m = other.mask(); self.a[m] = other.a[m]; return self


def sparkle(o, x, y, size=2, c1='#fff6c0', c2='#f4c63c'):
    o.px(x, y, c1)
    for k in range(1, size + 1):
        c = c1 if k == 1 else c2
        for dx, dy in ((k, 0), (-k, 0), (0, k), (0, -k)):
            o.px(x + dx, y + dy, c)


def text(o, x, y, s, col, font):
    x, y = T2(x, y); x, y = int(round(x)), int(round(y))
    for ch in s:
        g = font[ch]
        for j, row in enumerate(g):
            for i, v in enumerate(row):
                if v == 'X':
                    o.px(x + i, y + j, col, raw=True)
        x += len(g[0]) + 1
    return x


def cubic(p0, p1, p2, p3, n=40):
    return [((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t * t * p2[0] + t ** 3 * p3[0],
             (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t * t * p2[1] + t ** 3 * p3[1]) for t in np.linspace(0, 1, n)]


def mirror(pts):
    return [(64 - x, y) for x, y in pts]


def bezier(p0, p1, p2, n=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]


def leaf_poly(base, tip, w, bend=0.0, n=16):
    bx, by = base; tx, ty = tip; dx, dy = tx - bx, ty - by; L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    left, right = [], []
    for t in np.linspace(0, 1, n):
        cx = bx + dx * t + nx * bend * math.sin(math.pi * t)
        cy = by + dy * t + ny * bend * math.sin(math.pi * t)
        hw = w * math.sin(math.pi * t ** 0.85)
        left.append((cx + nx * hw, cy + ny * hw)); right.append((cx - nx * hw, cy - ny * hw))
    return left + right[::-1], (nx, ny)


# ---------- card ----------
BG = ['#0e0308', '#180510', '#260914', '#380d1a', '#4e1320', '#681a26', '#86262a', '#a8362e', '#c84e30', '#e2723a', '#f4a050']


LAST_BG = [None]


def card(accent, center=(32, 32), seed=0):
    o = Obj()
    y, x = PY + .5, PX + .5
    cx, cy = 32 + 4 * math.sin(seed * 1.7), 30 + 3 * math.cos(seed * 2.3)
    ph = seed * 0.9
    u = x * 0.06 + 2.2 * np.sin(y * 0.06 + ph) + 1.1 * np.sin(x * 0.045 - y * 0.05 + ph * 2)
    wave = np.sin(u * 2.0 + 0.8 * np.sin(y * 0.12 + ph))
    r = np.hypot(x - cx, y - cy)
    glow = np.clip(1 - r / 34, 0, 1) ** 1.3
    rng = np.random.RandomState(seed + 5)
    n = ndimage.gaussian_filter(rng.randn(H, W), 1.0); n /= np.abs(n).max()
    ang = np.arctan2(y - cy, x - cx)
    rays = ((np.sin(ang * 7 + ph) + 0.6 * np.sin(ang * 13 - ph)) > 0.75) & (r > 6)
    t = 0.06 + 0.62 * glow ** 1.2 + 0.16 * wave + 0.05 * n + 0.12 * rays * np.clip(1 - r / 40, 0, 1)
    idx = np.clip((t * len(BG)).astype(int), 0, len(BG) - 1)
    cols = np.array([C(c) for c in BG])
    o.a[...] = cols[idx]
    streak = (wave > 0.93) & (glow > 0.25) & (glow < 0.6)
    o.a[streak] = C('#c8503a')
    
    for _ in range(14):
        px, py = rng.randint(5, 59), rng.randint(5, 59)
        o.a[py, px] = C('#ffb070' if rng.rand() < .4 else '#d0503a')
    LAST_BG[0] = o.a.copy()
    return o


def epic(o, seed=0):
    rng = np.random.RandomState(seed + 31)
    if LAST_BG[0] is not None:
        mot = np.any(o.a != LAST_BG[0], axis=2)
        mot = ndimage.binary_opening(mot, np.ones((2, 2))) | (mot & ndimage.binary_dilation(ndimage.binary_opening(mot, np.ones((2, 2)))))
        h1 = ndimage.binary_dilation(mot) & ~mot
        h2 = ndimage.binary_dilation(mot, iterations=2) & ~mot & ~h1
        glow = C('#f08040')[:3].astype(float)
        a = o.a[..., :3].astype(float)
        a[h1] = a[h1] * .55 + glow * .45
        a[h2] = a[h2] * .8 + glow * .2
        o.a[..., :3] = a.astype(np.uint8)
    r = np.hypot(PX - 31.5, PY - 31.5)
    a = o.a[..., :3].astype(float)
    a[r > 31] *= 0.78
    a[r > 37] *= 0.72
    o.a[..., :3] = a.astype(np.uint8)
    for _ in range(4):
        ang = rng.rand() * 2 * math.pi; d = 24 + rng.rand() * 5
        x, y = int(32 + d * math.cos(ang)), int(32 + d * math.sin(ang))
        big = rng.rand() < .5
        for dx, dy in (((0, 0), (1, 0), (0, 1), (1, 1)) if big else ((0, 0),)):
            if 4 <= x + dx < 60 and 4 <= y + dy < 60:
                o.a[y + dy, x + dx] = C('#ffc070' if (dx + dy) == 0 else '#f07838')
    return o


def frame(o):
    f = np.zeros((H, W, 4), np.uint8)
    def F(m, c):
        f[m] = C(c)
    R0 = lambda x0, y0, x1, y1: (PX >= x0) & (PX <= x1) & (PY >= y0) & (PY <= y1)
    F(~R0(3, 3, 60, 60), '#221a22')
    F(R0(1, 1, 62, 1) | R0(1, 1, 1, 62), '#40323e')
    F(R0(1, 62, 62, 62) | R0(62, 1, 62, 62), '#140e14')
    F(R0(2, 2, 61, 2) | R0(2, 2, 2, 61), '#2e2430')
    F(~R0(1, 1, 62, 62), '#07050a')
    F(R0(3, 3, 60, 60) & ~R0(4, 4, 59, 59), '#07050a')
    for x, y in ((0, 0), (63, 0), (0, 63), (63, 63)):
        f[y, x] = 0
    br = [((1, 1), '#8a7048'), ((2, 1), '#6a5434'), ((3, 1), '#6a5434'), ((4, 1), '#4a3a26'), ((5, 1), '#4a3a26'),
          ((1, 2), '#6a5434'), ((1, 3), '#6a5434'), ((1, 4), '#4a3a26'), ((1, 5), '#4a3a26'),
          ((2, 2), '#b0925c'), ((3, 3), '#6a5434'), ((4, 4), '#4a3a26'), ((6, 1), '#2e2418'), ((1, 6), '#2e2418'),
          ((2, 3), '#4a3a26'), ((3, 2), '#4a3a26'), ((5, 5), '#2e2418')]
    orn = np.zeros((H, W, 4), np.uint8)
    for (x, y), c in br:
        orn[y, x] = C(c)
    for fx in (False, True):
        for fy in (False, True):
            a = orn
            if fx: a = a[:, ::-1]
            if fy: a = a[::-1, :]
            m = a[..., 3] > 0
            f[m] = a[m]
    m = f[..., 3] > 0
    o.a[m] = f[m]
    o.a[f[..., 3] == 0] = o.a[f[..., 3] == 0]
    for x, y in ((0, 0), (63, 0), (0, 63), (63, 63)):
        o.a[y, x] = 0
    return o


def shadow(o, x0, y0, x1, y1, col='#110f1c'):
    o.fill(mell(x0, y0, x1, y1), col)
