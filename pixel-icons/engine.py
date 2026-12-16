"""Tiny pixel-art engine: masks, light-based tone ramps, outlines. No dithering, no anti-aliasing."""
import math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

S = 64
YY, XX = np.mgrid[0:S, 0:S]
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
    return Image.new('L', (S, S), 0)


def mpoly(pts):
    im = _im(); ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=1); return np.array(im) > 0


def mell(x0, y0, x1, y1):
    im = _im(); ImageDraw.Draw(im).ellipse([x0, y0, x1, y1], fill=1); return np.array(im) > 0


def mrect(x0, y0, x1, y1):
    m = np.zeros((S, S), bool); m[max(0, y0):y1 + 1, max(0, x0):x1 + 1] = True; return m


def mline(pts, w=1):
    im = _im(); ImageDraw.Draw(im).line([tuple(p) for p in pts], fill=1, width=w); return np.array(im) > 0


def mcircle(cx, cy, r):
    return (XX + .5 - cx) ** 2 + (YY + .5 - cy) ** 2 <= r * r


# ---------- shading fields (return t in 0..1 over the whole grid) ----------
def lit(nx, ny, nz, amb=None):
    d = nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]
    idx = np.select([d < -0.12, d < 0.3, d < 0.8], [1, 2, 3], 4)
    return (idx + 0.5) / 5.0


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
        self.a = np.zeros((S, S, 4), np.uint8)

    def mask(self):
        return self.a[..., 3] > 0

    def fill(self, m, c):
        self.a[m] = C(c); return self

    def tone(self, m, ramp, t, lo=0, hi=None):
        ramp = R[ramp] if isinstance(ramp, str) else ramp
        hi = len(ramp) - 1 if hi is None else hi
        cols = np.array([C(c) for c in ramp])
        idx = np.clip(np.floor(np.asarray(t, float) * len(ramp)).astype(int), lo, hi)
        if idx.ndim == 0:
            self.a[m] = cols[int(idx)]
        else:
            self.a[m] = cols[idx[m]]
        return self

    def px(self, x, y, c):
        if 0 <= x < S and 0 <= y < S:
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
        if col is not None:
            self.a[o] = C(col); return self
        src = self.a.copy()
        dark = np.array([7, 4, 12], float)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sh = np.roll(np.roll(src, dy, 0), dx, 1)
            shm = np.roll(np.roll(m, dy, 0), dx, 1)
            sel = o & shm & (self.a[..., 3] == 0)
            c = sh[..., :3].astype(float) * (1 - k) + dark * k
            self.a[sel, :3] = c[sel].astype(np.uint8); self.a[sel, 3] = 255
        return self

    def rim(self, col, k=0.6, dirs='br', within=None):
        m = self.mask(); e = np.zeros_like(m)
        if 'r' in dirs: e[:, :-1] |= m[:, :-1] & ~m[:, 1:]
        if 'b' in dirs: e[:-1, :] |= m[:-1, :] & ~m[1:, :]
        if 'l' in dirs: e[:, 1:] |= m[:, 1:] & ~m[:, :-1]
        if 't' in dirs: e[1:, :] |= m[1:, :] & ~m[:-1, :]
        if within is not None: e &= within
        c = C(col)[:3].astype(float)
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
    for ch in s:
        g = font[ch]
        for j, row in enumerate(g):
            for i, v in enumerate(row):
                if v == 'X':
                    o.px(x + i, y + j, col)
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
def card(accent, center=(32, 32), seed=0):
    o = Obj()
    base = '#0f0d17'
    o.fill(mrect(0, 0, 63, 63), base)
    cx, cy = center
    ang = np.arctan2(YY + .5 - cy, XX + .5 - cx); dist = np.hypot(XX + .5 - cx, YY + .5 - cy)
    wob = 1 + 0.12 * np.sin(5 * ang + 1.3 + seed) + 0.07 * np.sin(11 * ang + 0.4 + seed * 2)
    vd = np.hypot(XX - 31.5, YY - 31.5)
    o.fill(vd > 34, '#0a0910')
    for r, k in ((28, .07), (22, .13), (16, .21), (10, .3)):
        o.fill(dist <= r * wob, mix(base, accent, k))
    rng = np.random.RandomState(seed + 7)
    for _ in range(7):
        x, y = rng.randint(6, 58), rng.randint(6, 58)
        if abs(x - cx) + abs(y - cy) > 22:
            o.px(x, y, mix(accent, '#ffffff', .25) if rng.rand() < .4 else mix(base, accent, .55))
    # iron frame
    o.fill(~mrect(3, 3, 60, 60), '#221e2c')
    o.fill(mrect(1, 1, 62, 1) | mrect(1, 1, 1, 62), '#3e3850')
    o.fill(mrect(1, 62, 62, 62) | mrect(62, 1, 62, 62), '#141119')
    o.fill(mrect(2, 2, 61, 2) | mrect(2, 2, 2, 61), '#2e2a3c')
    o.fill(~mrect(1, 1, 62, 62), '#07060b')
    o.fill(mrect(3, 3, 60, 60) & ~mrect(4, 4, 59, 59), '#07060b')
    for x, y in ((0, 0), (63, 0), (0, 63), (63, 63)):
        o.a[y, x] = 0
    # bronze corner brackets
    orn = np.zeros((S, S, 4), np.uint8)
    br = [((1, 1), '#8a7048'), ((2, 1), '#6a5434'), ((3, 1), '#6a5434'), ((4, 1), '#4a3a26'), ((5, 1), '#4a3a26'),
          ((1, 2), '#6a5434'), ((1, 3), '#6a5434'), ((1, 4), '#4a3a26'), ((1, 5), '#4a3a26'),
          ((2, 2), '#b0925c'), ((3, 3), '#6a5434'), ((4, 4), '#4a3a26'), ((6, 1), '#2e2418'), ((1, 6), '#2e2418'),
          ((2, 3), '#4a3a26'), ((3, 2), '#4a3a26'), ((5, 5), '#2e2418')]
    for (x, y), c in br:
        orn[y, x] = C(c)
    for fx in (False, True):
        for fy in (False, True):
            a = orn
            if fx: a = a[:, ::-1]
            if fy: a = a[::-1, :]
            m = a[..., 3] > 0
            o.a[m] = a[m]
    return o


def shadow(o, x0, y0, x1, y1, col='#110f1c'):
    o.fill(mell(x0, y0, x1, y1), col)
