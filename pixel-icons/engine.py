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
    bone=['#2e2238', '#5e4c5c', '#9a8a84', '#d2c6ae', '#f4eedc'],
    gold=['#4a2410', '#8c4a14', '#cf8a1e', '#f4c63c', '#fff2a8'],
    steel=['#1e1f33', '#3e4566', '#6f7c9e', '#aab6cc', '#e9f0f7'],
    wood=['#2a1612', '#552e1e', '#87502e', '#b67a44', '#dcab6c'],
    red=['#360c1e', '#741628', '#b5262f', '#e5543c', '#ffa07a'],
    green=['#102620', '#1f4a2c', '#357f34', '#6cb846', '#c4ea76'],
    moss=['#1e2614', '#3c4a1e', '#64782c', '#98a844', '#d0d878'],
    purple=['#200f36', '#46206e', '#7c3caa', '#b86ad8', '#eeb6ff'],
    paper=['#433026', '#7f6046', '#bb9c70', '#e3cd9e', '#faf0d2'],
    leather=['#261410', '#4e2a1a', '#7e4a2a', '#ab7240', '#d4a066'],
    blue=['#0e1636', '#1b3674', '#2b64bc', '#56a4ee', '#bce8ff'],
    white=['#363a58', '#687292', '#a2aec8', '#d8e2ee', '#ffffff'],
    emerald=['#0a2620', '#125a4c', '#1e9a7c', '#48dcae', '#bcffee'],
    stone=['#1f1d2a', '#3d3a4c', '#646274', '#9290a0', '#c4c2cc'],
    flame=['#5a1408', '#b8360c', '#f07818', '#ffc83c', '#fff6c0'],
    blood=['#22060e', '#4c0a18', '#86121e', '#c22a2a', '#ff6a5a'],
    owl=['#2a1810', '#5a3820', '#8c6034', '#bc9058', '#e4c08a'],
    navy=['#151426', '#1c1a2e', '#24223a', '#2e2b48', '#3a3658'],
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
def lit(nx, ny, nz, amb=0.16):
    v = np.clip(nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2], 0, 1)
    return amb + (1 - amb) * v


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

    def outline(self, col=OUT, diag=False, within=None):
        m = self.mask()
        st = np.ones((3, 3)) if diag else [[0, 1, 0], [1, 1, 1], [0, 1, 0]]
        o = ndimage.binary_dilation(m, structure=st) & ~m
        if within is not None:
            o &= within
        self.a[o] = C(col); return self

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
def card(accent, center=(32, 32)):
    o = Obj()
    base = '#1c1a2e'
    o.fill(mrect(0, 0, 63, 63), base)
    cx, cy = center
    for r, k in ((30, .07), (24, .13), (18, .19), (12, .25)):
        o.fill(mcircle(cx, cy, r) & mrect(3, 3, 60, 60), mix(base, accent, k))
    # frame
    fr = ~mrect(3, 3, 60, 60)
    o.fill(fr, '#2a2742')
    o.fill(mrect(1, 1, 62, 1) | mrect(1, 1, 1, 62), '#4c4672')
    o.fill(mrect(1, 62, 62, 62) | mrect(62, 1, 62, 62), '#1a1830')
    o.fill(mrect(2, 2, 61, 2) | mrect(2, 2, 2, 61), '#3a365a')
    edge = ~mrect(1, 1, 62, 62)
    o.fill(edge, '#0b0a12')
    inner = mrect(3, 3, 60, 60) & ~mrect(4, 4, 59, 59)
    o.fill(inner, '#100f1c')
    for x, y in ((0, 0), (63, 0), (0, 63), (63, 63)):
        o.a[y, x] = 0
    for x, y in ((1, 1), (62, 1), (1, 62), (62, 62)):
        o.a[y, x] = C('#0b0a12')
    # corner studs
    for x, y in ((4, 4), (58, 4), (4, 58), (58, 58)):
        o.px(x, y, '#5a5480'); o.px(x + 1, y, '#3a365a'); o.px(x, y + 1, '#3a365a'); o.px(x + 1, y + 1, '#24223a')
    return o


def shadow(o, x0, y0, x1, y1, col='#110f1c'):
    o.fill(mell(x0, y0, x1, y1), col)
