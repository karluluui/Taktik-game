"""Medieval Waves item icons, 64x64 transparent, dark-fantasy card style.

python3 items.py            -> render all into items/ + items_sheet.png
python3 items.py name ...   -> render only those
"""
import os
import sys
from engine import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'items')
ITEMS = []          # (file, label, fn)
OUTC = '#0a0610'


def item(fname, label):
    def deco(fn):
        ITEMS.append((fname, label, fn))
        return fn
    return deco


def rp(c0, c1, n=8, mid=None):
    """ramp from dark to light, optionally through mid"""
    if mid is None:
        return [mix(c0, c1, i / (n - 1)) for i in range(n)]
    h = n // 2
    return [mix(c0, mid, i / h) for i in range(h)] + [mix(mid, c1, i / (n - h)) for i in range(1, n - h + 1)]


# extra ramps
R['bread'] = rp('#2a1006', '#ffe0a0', 9, '#b8641c')
R['copper'] = rp('#1e0a06', '#ffd0a0', 9, '#a85a28')
R['bronze'] = rp('#1a0c04', '#fff0b0', 10, '#9a6a24')
R['skin'] = rp('#1e0c0a', '#ffe0c8', 9, '#b07058')
R['clay'] = rp('#1a0a06', '#f0c0a0', 9, '#8e4a2c')
R['rust'] = rp('#140806', '#e8a070', 9, '#7a3a1c')
R['cloth'] = rp('#120a08', '#e8d8b8', 9, '#7a6448')
R['honey'] = rp('#3a1404', '#fff4a0', 8, '#e89a10')
R['leaf'] = rp('#041404', '#c8f080', 9, '#2e7424')
R['dleaf'] = rp('#020a04', '#90c070', 8, '#1e4a1c')
R['apple'] = rp('#200206', '#ffb0a0', 9, '#c0141e')
R['heart'] = rp('#1a0208', '#ffc0c8', 10, '#c0182c')
R['ruby'] = rp('#1a0208', '#ffd0dc', 10, '#c0183a')
R['amber'] = rp('#2a0c02', '#fff0b0', 9, '#e08a14')
R['ice'] = rp('#06142a', '#ffffff', 9, '#5ab0e8')
R['violet'] = rp('#0e0618', '#f0c8ff', 9, '#7a34b0')
R['slime'] = rp('#041a06', '#e0ffb0', 9, '#4aba2a')
R['obsid'] = rp('#020104', '#a090c0', 9, '#2a2040')
R['silver'] = rp('#10121c', '#ffffff', 10, '#8a94ac')
R['fur'] = rp('#140a06', '#e8c8a0', 9, '#7a5030')
R['ash'] = rp('#0a0808', '#d8d0c8', 8, '#5a5250')
R['pink'] = rp('#1a040c', '#ffd8e0', 9, '#c05a78')
R['sky'] = rp('#04102a', '#e8f8ff', 9, '#3a7ad0')
R['soul'] = rp('#041a24', '#e8ffff', 8, '#40c0d8')
R['night'] = rp('#04040e', '#b0b8ff', 9, '#2a2a6a')


# ------------------------------------------------------------------ geometry
def axis(p0, p1):
    x0, y0 = p0; dx, dy = p1[0] - x0, p1[1] - y0; L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    al = (XX + .5 - x0) * ux + (YY + .5 - y0) * uy
    ac = (XX + .5 - x0) * nx + (YY + .5 - y0) * ny
    return al / L, ac, L, (ux, uy), (nx, ny)


def prof(p0, p1, ts, ws, bend=0.0):
    """capsule-like body from p0 to p1; half-widths ws at relative positions ts.
    returns mask, shading field (cylinder), t along, u across (-1..1)"""
    t, ac, L, (ux, uy), (nx, ny) = axis(p0, p1)
    ac = ac - bend * 4 * t * (1 - t) * L * .25
    hw = np.interp(t, ts, ws)
    m = (t >= 0) & (t <= 1) & (np.abs(ac) <= hw) & (hw > .3)
    u = np.clip(ac / np.maximum(hw, .5), -1, 1)
    sh = lit(u * nx, u * ny, np.sqrt(1 - u * u))
    return m, sh, t, u


def pt(p0, p1, t, off=0.0):
    x0, y0 = p0; dx, dy = p1[0] - x0, p1[1] - y0; L = math.hypot(dx, dy)
    return (x0 + dx * t - dy / L * off, y0 + dy * t + dx / L * off)


def heart_pts(cx, cy, s=1.0):
    return [(cx + s * x, cy + s * y) for x, y in ((0, -10), (-5, -15), (-12, -15.5), (-17.5, -9), (-17.5, 0), (-12, 9), (0, 21), (12, 9), (17.5, 0), (17.5, -9), (12, -15.5), (5, -15))]


def rot_pts(pts, cx, cy, a):
    c, s_ = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s_, cy + (x - cx) * s_ + (y - cy) * c) for x, y in pts]


def edge(m, it=1):
    return m & ~ndimage.binary_erosion(m, iterations=it)


def scratches(o, m, n, seed, c1, c2, ln=2.5):
    rng = np.random.RandomState(seed)
    ys, xs = np.nonzero(m)
    if not len(xs):
        return
    for _ in range(n):
        i = rng.randint(len(xs)); x, y = xs[i], ys[i]; a = rng.rand() * 6.28
        o.fill(mline([(x, y), (x + ln * np.cos(a), y + ln * np.sin(a))]) & m, c1 if rng.rand() < .5 else c2)


def specks(o, m, n, seed, cols):
    rng = np.random.RandomState(seed)
    ys, xs = np.nonzero(m)
    if not len(xs):
        return
    for _ in range(n):
        i = rng.randint(len(xs)); o.a[ys[i], xs[i]] = C(cols[rng.randint(len(cols))])


def glow_in(o, cx, cy, r, col, k=.5, within=None):
    d = np.hypot(XX + .5 - cx, YY + .5 - cy)
    g = np.floor(np.clip(1 - d / r, 0, 1) * 4) / 4 * k
    m = o.mask() if within is None else within & o.mask()
    a = o.a[..., :3].astype(float); c = C(col)[:3].astype(float)
    b = a * (1 - g[..., None]) + c * g[..., None]
    o.a[m, :3] = b[m].astype(np.uint8)


def twinkle(o, x, y, s=2, c1='#ffffff', c2='#ffe080'):
    o.fill(mline([(x - s, y), (x + s, y)]) | mline([(x, y - s), (x, y + s)]), c2)
    o.px(x, y, c1)


def finish(o, rim='#ff7040', k=.5, dirs='br', top=None):
    if top:
        o.rim(top, .45, 'tl')
    o.rim(rim, k, dirs)
    o.outline(OUTC)
    return o


# ------------------------------------------------------------------ building blocks
def gemc(o, cx, cy, r, ramp, cut=True):
    """round faceted gem"""
    m = mcircle(cx, cy, r)
    if cut and r >= 3:
        n = 8
        pts = [(cx + r * np.cos(a), cy + r * np.sin(a)) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]
        o.facets((cx - r * .25, cy - r * .25), pts, ramp, .05)
        o.tone(mcircle(cx - r * .15, cy - r * .15, r * .45), ramp, t_radial(cx - r * .3, cy - r * .3, r) * .7 + .4)
    else:
        o.tone(m, ramp, t_sphere(cx - r * .3, cy - r * .3, r * 1.1) + .05, tex=0)
    o.px(int(cx - r * .45), int(cy - r * .5), '#ffffff')
    return m


def chain(o, p0, p1, sag=4, n=None, ramp='gold', w=1.6):
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); n = n or max(3, int(L / 3))
    for i, t in enumerate(np.linspace(0, 1, n)):
        x = p0[0] + (p1[0] - p0[0]) * t; y = p0[1] + (p1[1] - p0[1]) * t + sag * np.sin(np.pi * t)
        if i % 2:
            lk = mell(x - w * .7, y - w * 1.4, x + w * .7, y + w * 1.4) & ~mell(x - .2, y - w * .6, x + .2, y + w * .6)
        else:
            lk = mell(x - w * 1.3, y - w * .9, x + w * 1.3, y + w * .9) & ~mell(x - w * .5, y - .2, x + w * .5, y + .2)
        o.tone(lk, ramp, t_sphere(x - 1, y - 1, w * 1.8) + .1)


def cord(o, pts, w, ramp, stripes=None):
    t = Obj(); t.stroke(pts, w, w, '#000000'); m = t.mask()
    o.tone(m, ramp, t_pillow(m, max(1.2, w / 2.2)) * .95, tex=.1)
    if stripes:
        for i in range(0, len(pts), stripes):
            x, y = pts[i]
            o.fill(mcircle(x, y, w * .35) & m, R[ramp][1] if isinstance(ramp, str) else ramp[1])
    return m


def pouch(o, cx, cy, w, h, ramp, tie='gold', neck=.35, seed=0, patch=None):
    """drawstring bag; returns body mask"""
    body = mpoly([(cx - w * .3, cy - h * .25), (cx - w * .5, cy + h * .05), (cx - w * .55, cy + h * .3), (cx - w * .38, cy + h * .48),
                  (cx, cy + h * .52), (cx + w * .38, cy + h * .48), (cx + w * .55, cy + h * .3), (cx + w * .5, cy + h * .05), (cx + w * .3, cy - h * .25)])
    o.tone(body, ramp, t_sphere(cx - w * .18, cy + h * .02, w * .62, h * .58) * .95, tex=.25)
    # folds
    for k in (-1, 0, 1):
        o.fill(mline([(cx + k * w * .14, cy - h * .2), (cx + k * w * .2, cy + h * .02)]) & body, R[ramp][1] if isinstance(ramp, str) else ramp[1])
    nk = mpoly([(cx - w * neck * .5, cy - h * .28), (cx + w * neck * .5, cy - h * .28), (cx + w * neck * .35, cy - h * .38), (cx - w * neck * .35, cy - h * .38)], smooth=False)
    o.tone(nk, ramp, t_cylv(cx - 1, w * .2) * .8)
    # frilled top
    fr = mpoly([(cx - w * .32, cy - h * .38), (cx - w * .4, cy - h * .52), (cx - w * .15, cy - h * .46), (cx, cy - h * .56), (cx + w * .15, cy - h * .46), (cx + w * .4, cy - h * .52), (cx + w * .32, cy - h * .38)])
    o.tone(fr, ramp, t_pillow(fr, 2) * .85 + .05, tex=.2)
    tieband = mrect(cx - w * .24, cy - h * .32, cx + w * .24, cy - h * .27)
    o.tone(tieband, tie, t_cylh(cy - h * .3, 2) + .05)
    return body


def scroll(o, x0, y0, x1, y1, ramp='paper', seal='blood', curl=True):
    """vertical parchment with top/bottom rolls; returns sheet mask"""
    sh = mrect(x0, y0 + 3, x1, y1 - 3)
    o.tone(sh, ramp, .55 + .25 * np.clip(1 - np.hypot(XX - (x0 + x1) / 2 + 4, YY - y0) / 50, 0, 1) - .08 * (XX > x1 - 3), tex=.3)
    specks(o, sh, 10, x0 + y0, [R[ramp][2] if isinstance(ramp, str) else ramp[2]])
    for y in (y0 + 2, y1 - 2):
        rl = mrect(x0 - 2, y - 2.5, x1 + 2, y + 2.5)
        o.tone(rl, ramp, t_cylh(y, 3) * .95, tex=.1)
        o.fill(mrect(x0 - 2, y + 2, x1 + 2, y + 2.5), R[ramp][1] if isinstance(ramp, str) else ramp[1])
        o.tone(mell(x0 - 4, y - 2.5, x0, y + 2.5), ramp, t_sphere(x0 - 3, y - 1, 3) * .8)
        o.tone(mell(x1, y - 2.5, x1 + 4, y + 2.5), ramp, t_sphere(x1 + 1, y - 1, 3) * .6)
    return sh


def text_lines(o, x0, x1, y0, y1, step, col, seed=0):
    rng = np.random.RandomState(seed)
    for y in np.arange(y0, y1, step):
        e = x1 - rng.randint(0, 6)
        o.fill(mrect(x0, y, e, y), col)
        for x in range(int(x0), int(e), 3 + rng.randint(0, 3)):
            o.px(x, y, mix(col, '#ffffff', .3))


def wax_seal(o, cx, cy, r, ramp='blood', mark=None):
    pts = [(cx + r * (1 + .12 * np.sin(a * 5)) * np.cos(a), cy + r * (1 + .12 * np.sin(a * 5)) * np.sin(a)) for a in np.linspace(0, 6.28, 14, endpoint=False)]
    m = mpoly(pts)
    o.tone(m, ramp, t_sphere(cx - 1, cy - 1, r + 1) * .95 + .05)
    o.fill(np.abs(np.hypot(XX + .5 - cx, YY + .5 - cy) - r * .62) < .5, R[ramp][1] if isinstance(ramp, str) else ramp[1])
    if mark == 'star':
        o.fill(mline([(cx - 2, cy), (cx + 2, cy)]) | mline([(cx, cy - 2), (cx, cy + 2)]), R[ramp][4] if isinstance(ramp, str) else ramp[-1])
    return m


def boot(o, ramp, cx=30, sole='leather', top=10, toe_len=1.0, cuff=None):
    """side-view boot pointing right; returns mask"""
    pts = [(cx - 9, top), (cx + 5, top), (cx + 6, 34), (cx + 9, 40), (cx + 16 + 6 * toe_len, 44), (cx + 21 + 6 * toe_len, 50), (cx + 20 + 6 * toe_len, 54),
           (cx - 12, 54), (cx - 12, 44), (cx - 9, 34)]
    m = mpoly(pts)
    o.tone(m, ramp, t_cylv(cx - 3, 11) * .55 + t_sphere(cx - 2, 30, 22, 30) * .4, tex=.15)
    sl = mrect(cx - 13, 52, cx + 21 + 6 * toe_len, 56) & (XX < cx + 20 + 6 * toe_len - (YY - 52) * .5)
    o.tone(sl, sole, t_cylh(54, 2.5) * .7)
    hl = mrect(cx - 13, 52, cx - 3, 58); o.tone(hl, sole, t_cylv(cx - 8, 6) * .7)
    if cuff:
        cf = mpoly([(cx - 11, top - 2), (cx + 7, top - 2), (cx + 7, top + 6), (cx - 11, top + 6)], smooth=False)
        o.tone(cf, cuff, t_cylv(cx - 2, 10) * .9, tex=.2)
    return m


def crown_shape(o, cx, cy, w, h, ramp='gold', spikes=5, jewel=None):
    base = mrect(cx - w / 2, cy, cx + w / 2, cy + h * .35)
    pts = [(cx - w / 2, cy + 1)]
    for i in range(spikes):
        x0 = cx - w / 2 + w * i / spikes; x1 = cx - w / 2 + w * (i + 1) / spikes
        pts += [(x0 + (x1 - x0) * .5, cy - h * .65 * (1 - .25 * (i % 2))), (x1, cy + 1)]
    sp = mpoly(pts, smooth=False)
    o.tone(sp | base, ramp, t_cylv(cx - w * .15, w * .55) * .9 + .05, tex=.08)
    o.tone(base, ramp, t_cylv(cx - w * .15, w * .55) * .85 + .1 * t_cylh(cy + h * .17, h * .2), tex=.08)
    o.fill(mrect(cx - w / 2, cy, cx + w / 2, cy), R[ramp][4] if isinstance(ramp, str) else ramp[-1])
    o.fill(mrect(cx - w / 2, cy + h * .35, cx + w / 2, cy + h * .35), R[ramp][1] if isinstance(ramp, str) else ramp[1])
    for i in range(spikes):
        x = cx - w / 2 + w * (i + .5) / spikes; y = cy - h * .65 * (1 - .25 * (i % 2))
        o.tone(mcircle(x, y, 1.4), ramp, t_sphere(x - .5, y - .5, 1.6) + .2)
    if jewel:
        for i, rpj in enumerate(jewel):
            x = cx - w / 2 + w * (i + .5) / len(jewel)
            gemc(o, x, cy + h * .17, max(1.4, h * .12), rpj, cut=False)
    return sp | base


def lantern(o, cx, top, w, h, light='#ffd060', frame='dsteel', core=None):
    """hanging lantern, returns glass mask"""
    o.fill(np.abs(np.hypot(XX + .5 - cx, YY + .5 - top - 1) - 3) < .7, R[frame][3])
    cap = mpoly([(cx - w * .35, top + 6), (cx, top + 2), (cx + w * .35, top + 6)], smooth=False) | mrect(cx - w * .5, top + 6, cx + w * .5, top + 9)
    o.tone(cap, frame, t_cylv(cx - 2, w * .5) * .95)
    gl = mrect(cx - w * .42, top + 9, cx + w * .42, top + h - 6)
    LG = rp(mix(light, '#000000', .7), '#ffffff', 7, light)
    o.tone(gl, LG, .35 + t_radial(cx, top + h * .55, w * .7) * .9, tex=0)
    if core:
        core(o)
    for x in (cx - w * .45, cx + w * .45 - 1, cx):
        o.tone(mrect(x - .5, top + 9, x + 1, top + h - 6), frame, t_cylv(x, 1.5) * .9)
    bs = mrect(cx - w * .52, top + h - 6, cx + w * .52, top + h - 2) | mpoly([(cx - w * .4, top + h - 2), (cx + w * .4, top + h - 2), (cx + w * .2, top + h + 1), (cx - w * .2, top + h + 1)], smooth=False)
    o.tone(bs, frame, t_cylv(cx - 2, w * .5) * .95)
    return gl


def horn(o, tip, mouth, bend, w0, w1, ramp='bone', bands=('gold',)):
    pts = cubic(tip, (tip[0] + bend[0], tip[1] + bend[1]), (mouth[0] + bend[2], mouth[1] + bend[3]), mouth, 40)
    h = Obj(); h.stroke(pts, w1, w0, '#000000'); m = h.mask()
    o.tone(m, ramp, t_pillow(m, 4) * .95, tex=.15)
    for i in range(6, 38, 5):
        x, y = pts[i]; r = (w1 + (w0 - w1) * i / 39) / 2
        o.fill(np.abs(np.hypot(XX + .5 - x, YY + .5 - y) - r) < .6 & False if False else (mcircle(x + .7, y + .7, r) & ~mcircle(x, y, r) & m), R[ramp][1] if isinstance(ramp, str) else ramp[1])
    for k, b in enumerate(bands):
        i = 30 - k * 12
        x, y = pts[i]; r = (w1 + (w0 - w1) * i / 39) / 2 + .6
        bm = mcircle(x, y, r) & ~mcircle(pts[i - 2][0], pts[i - 2][1], r) | (mcircle(x, y, r) & m & ~mcircle(pts[i + 2][0], pts[i + 2][1], r))
        o.tone(mcircle(x, y, r + .4) & (np.abs((XX + .5 - x) * (pts[i + 1][0] - pts[i - 1][0]) + (YY + .5 - y) * (pts[i + 1][1] - pts[i - 1][1])) < 3.5), b, t_sphere(x - 1, y - 1, r + 1) + .1)
    mx, my = mouth
    return m, pts


def bell_shape(o, cx, top, w, h, ramp='bronze'):
    def hw(y):
        return np.interp(y, [top, top + h * .2, top + h * .6, top + h * .9, top + h], [w * .22, w * .32, w * .36, w * .48, w * .5])
    hh = hw(YY)
    m = (YY >= top) & (YY <= top + h) & (np.abs(XX + .5 - cx) <= hh)
    m &= ~((YY < top + 2) & (np.abs(XX + .5 - cx) > hh - 1.5))
    u = np.clip((XX + .5 - cx) / np.maximum(hh, 1), -1, 1)
    o.tone(m, ramp, lit(u, 0 * u, np.sqrt(1 - u * u)) * 1.05 - .1, tex=.12)
    lip = mell(cx - w * .52, top + h - 2, cx + w * .52, top + h + 3)
    mouth = mell(cx - w * .44, top + h - .5, cx + w * .44, top + h + 2.5)
    o.tone(lip & ~mouth, ramp, t_cylh(top + h, 3) + .05)
    o.fill(mouth, '#120604')
    for y in (top + h * .25, top + h * .8):
        o.fill(m & (np.abs(YY - y) < .6), R[ramp][2] if isinstance(ramp, str) else ramp[2])
    return m | lip


def feather(o, quill, tip, w, ramp, bend=.3, barbs=True, vane_dark=None):
    vane, sh, t, u = prof(quill, tip, [0, .18, .3, .6, .9, 1], [0, 0, w * .8, w, w * .6, 0], bend)
    o.tone(vane, ramp, sh * .7 + .25 * (u < 0) + .1 * t, tex=.1)
    if barbs:
        t2, ac, L, (ux, uy), (nx, ny) = axis(quill, tip)
        lines = vane & (((t2 * L * 1.0 + np.abs(ac) * .9) % 3.2) < 1)
        o.fill(lines, vane_dark or (R[ramp][2] if isinstance(ramp, str) else ramp[2]))
        # notches
        for tt, sd in ((.5, 1), (.72, -1), (.38, -1)):
            x, y = pt(quill, tip, tt, sd * w)
            o.clear(mcircle(x, y, 1.3) & vane)
    shaft, _, _, _ = prof(quill, tip, [0, 1], [1.1, .3], bend)
    o.fill(shaft, mix(R[ramp][-1] if isinstance(ramp, str) else ramp[-1], '#ffffff', .4))
    o.fill(prof(quill, tip, [0, .25], [1.1, 1.0], bend)[0] & (axis(quill, tip)[0] < .2), '#d8c8a0')
    return vane


def blade(o, hilt, tip, w, ramp='silver', edge_c='#ffffff', fuller=True):
    t, ac, L, (ux, uy), (nx, ny) = axis(hilt, tip)
    hw = np.where(t < .8, w * (1 - .2 * t), w * .84 * np.clip((1 - t) / .2, 0, 1))
    m = (t >= 0) & (t <= 1) & (np.abs(ac) <= hw)
    o.tone(m, ramp, np.where(ac < 0, .82, .42) + .12 * (1 - np.abs(ac) / np.maximum(hw, .1)), tex=.04)
    if fuller:
        o.fill(m & (np.abs(ac) < .7) & (t > .05) & (t < .7), R[ramp][2] if isinstance(ramp, str) else ramp[2])
    o.fill(m & (np.abs(ac + hw - .5) < .6), edge_c)
    return m


def stone_blob(o, cx, cy, rx, ry, ramp, seed=0, rough=.12, tex=.3):
    rng = np.random.RandomState(seed)
    pts = [(cx + rx * (1 + rough * rng.uniform(-1, 1)) * np.cos(a), cy + ry * (1 + rough * rng.uniform(-1, 1)) * np.sin(a)) for a in np.linspace(0, 6.28, 11, endpoint=False)]
    m = mpoly(pts)
    o.tone(m, ramp, t_sphere(cx - rx * .3, cy - ry * .35, rx * 1.15, ry * 1.15) * .95 + .03, tex=tex)
    return m


def coin(o, cx, cy, r, ramp='gold', tilt=1.0, emblem=None):
    m = mell(cx - r, cy - r * tilt, cx + r, cy + r * tilt)
    o.tone(m, ramp, t_sphere(cx - r * .3, cy - r * .3, r * 1.3, r * tilt * 1.3) * .9 + .05)
    inner = mell(cx - r + 2, cy - r * tilt + 2 * tilt, cx + r - 2, cy + r * tilt - 2 * tilt)
    o.fill(m & ~inner & ~ndimage.binary_erosion(m) , R[ramp][1] if isinstance(ramp, str) else ramp[1])
    o.fill(edge(inner) & (YY > cy), R[ramp][-1] if isinstance(ramp, str) else ramp[-1])
    o.fill(edge(inner) & (YY <= cy), R[ramp][2] if isinstance(ramp, str) else ramp[2])
    if emblem:
        emblem(o, inner)
    return m


def flame_m(o, cx, base, h, w, ramp, lean=0.0):
    pts = bezier((cx - w, base), (cx - w * 1.1 + lean * .3, base - h * .5), (cx + lean, base - h), 12) + \
        bezier((cx + lean, base - h), (cx + w * 1.1 + lean * .3, base - h * .5), (cx + w, base), 12)[1:]
    m = mpoly(pts + [(cx, base + w * .6)], smooth=False)
    o.tone(m, ramp, .2 + t_radial(cx, base - h * .2, h * .9) * 1.1, tex=.05)
    return m


def leaf(o, base, tip, w, ramp='leaf', bend=0.0, vein=True):
    pts, _ = leaf_poly(base, tip, w, bend)
    m = mpoly(pts)
    o.tone(m, ramp, t_pillow(m, max(1.2, w * .4)) * .9 + .05, tex=.1)
    if vein:
        o.fill(mline([base, tip]) & m, R[ramp][1] if isinstance(ramp, str) else ramp[1])
    return m


def runes(o, m, cx, cy, r, col, n=5, seed=0):
    rng = np.random.RandomState(seed)
    for k in range(n):
        a = k * 2 * np.pi / n + rng.rand() * .3
        x, y = cx + r * np.cos(a), cy + r * np.sin(a)
        o.fill(mline([(x - 1, y - 1.5), (x + 1, y), (x - 1, y + 1.5)]) & m, col)


# ================================================================== ITEMS
@item('brotkruste', 'Brot vom Fest')
def _():
    o = Obj()
    m, sh, t, u = prof((8, 44), (56, 22), [0, .08, .5, .92, 1], [4, 11, 14, 11, 4])
    o.tone(m, 'bread', sh * .85 + .1 * t_radial(30, 26, 30), tex=.3)
    for tt in (.25, .45, .65, .82):
        a = pt((8, 44), (56, 22), tt, -9); b = pt((8, 44), (56, 22), tt + .1, 7)
        c = mline([a, b]) & m
        o.fill(ndimage.binary_dilation(c) & m & ~c & (YY > YY.min()), R['bread'][2])
        o.fill(c, R['bread'][7]); o.fill(np.roll(c, 1, 0) & m & ~c, R['bread'][1])
    specks(o, m & (sh > .6), 26, 1, ['#fff8e8', '#f0e0c0'])
    # bite
    o.clear(mcircle(55, 22, 4.5) | mcircle(52, 18, 3))
    bite = edge(m) & (np.hypot(XX - 54, YY - 21) < 7)
    o.fill(bite, '#f8e8c0')
    return finish(o, '#ffa040', .45)


@item('eisenstiefel', 'Eisenstiefel')
def _():
    o = Obj()
    b = boot(o, 'steel', 28, 'dsteel', 6)
    for y in range(12, 36, 5):
        o.fill(mline([(16, y), (34, y)]) & b, R['steel'][1]); o.fill(mline([(16, y + 1), (34, y + 1)]) & b, R['steel'][4])
    # toe lames
    for k, x in enumerate((36, 41, 46)):
        o.fill(mline([(x, 36 + k * 2), (x - 3, 52)]) & b, R['steel'][1])
    for x, y in ((18, 10), (32, 10), (18, 44), (30, 48), (40, 46)):
        o.tone(mcircle(x, y, 1.2), 'gold', .7)
    scratches(o, b, 14, 2, R['steel'][4], R['steel'][1])
    # spur
    o.rod((14, 50), (6, 50), 1.6, 'gold')
    o.tone(mcircle(5, 50, 2.6) & ~mcircle(5, 50, 1), 'gold', t_sphere(4, 49, 3))
    return finish(o, '#80a8ff', .5, top='#ffffff')


@item('schnuersenkel', 'Frische Stiefelschnur')
def _():
    o = Obj()
    pts = cubic((10, 50), (2, 20), (40, 4), (34, 30), 50) + cubic((34, 30), (30, 52), (62, 48), (54, 18), 50)[1:]
    m = cord(o, pts, 3.4, 'leather')
    for i in range(3, len(pts), 5):
        x, y = pts[i]; o.fill(mcircle(x, y, .8) & m, R['leather'][1])
    for (x, y), (x2, y2) in ((pts[0], pts[4]), (pts[-1], pts[-5])):
        dx, dy = x - x2, y - y2; L = math.hypot(dx, dy)
        o.rod((x, y), (x + dx / L * 6, y + dy / L * 6), 3, 'silver')
    return finish(o, '#ffb060', .45, top='#ffe0b0')


@item('glueckskiesel', 'Glückskiesel')
def _():
    o = Obj()
    m = stone_blob(o, 32, 34, 24, 18, rp('#06100c', '#c8e8d0', 9, '#3a5a4a'), 3, .08, .2)
    specks(o, m, 30, 4, ['#a0c0b0', '#1a2a22'])
    # carved clover glowing
    for a in (0, 1.57, 3.14, 4.71):
        x, y = 32 + 4.2 * np.cos(a + .78), 33 + 4.2 * np.sin(a + .78)
        o.fill(mcircle(x, y, 2.8), '#2a8a3a'); o.fill(mcircle(x - .5, y - .5, 1.6), '#90ff90')
    o.fill(mline([(32, 33), (35, 41)]), '#2a8a3a')
    glow_in(o, 32, 33, 14, '#80ff90', .35, m)
    o.tone(mell(18, 22, 30, 28), rp('#06100c', '#ffffff', 6), .7)
    finish(o, '#80ffa0', .5)
    twinkle(o, 52, 14); twinkle(o, 12, 50, 1)
    return o


@item('glueckspfennig', 'Glückspfennig')
def _():
    o = Obj()
    def emb(o, inner):
        for a in (0, 1.57, 3.14, 4.71):
            x, y = 32 + 4 * np.cos(a + .78), 32 + 4 * np.sin(a + .78)
            o.tone(mcircle(x, y, 2.8), 'copper', t_sphere(x - 1, y - 1, 3) + .1)
        o.fill(mline([(32, 32), (35, 40)]), R['copper'][7])
        for k in range(16):
            a = k * np.pi / 8; o.px(32 + 17 * np.cos(a), 32 + 17 * np.sin(a), R['copper'][7])
    m = coin(o, 32, 32, 24, 'copper', 1.0, emb)
    # verdigris
    o.tone(m & (NOISE[0] > .45), rp('#0a2a22', '#a0f0d0', 6), .45)
    o.clear(mcircle(32, 12, 2.2))
    finish(o, '#ffb070', .5, top='#fff0d0')
    twinkle(o, 52, 12)
    return o


@item('griffband', 'Griffband')
def _():
    o = Obj()
    a, b = (10, 58), (32, 32)
    blade(o, (34, 30), (60, 4), 4)
    core, sh, t, u = prof(a, b, [0, 1], [4, 4])
    o.tone(core, 'wood', sh * .9)
    t2, ac, L, _, _ = axis(a, b)
    wrap = core & (((t2 * L + ac * .9) % 4) < 2.8) & (t2 > .1)
    o.tone(wrap, 'cloth', sh * .95 + .05, tex=.15)
    o.fill(core & (((t2 * L + ac * .9) % 4) >= 2.8) & (((t2 * L + ac * .9) % 4) < 3.4) & (t2 > .1), R['cloth'][1])
    o.rod(pt(a, b, 1.02, -11), pt(a, b, 1.02, 11), 4, 'gold')
    for sg in (-1, 1):
        x, y = pt(a, b, 1.02, sg * 11); o.tone(mcircle(x, y, 2.4), 'gold', t_sphere(x - 1, y - 1, 3))
    x, y = pt(a, b, 0); o.tone(mcircle(x, y, 4.2), 'gold', t_sphere(x - 1, y - 1, 4.5)); gemc(o, x, y, 1.8, 'ruby', False)
    cord(o, cubic(pt(a, b, .3, 3), (26, 52), (34, 54), (38, 62), 20), 2.6, 'cloth')
    return finish(o, '#ffb060', .45, top='#ffe0b0')


@item('feder', 'Gänsefeder')
def _():
    o = Obj()
    feather(o, (12, 56), (54, 6), 9, rp('#2a2a3a', '#ffffff', 9, '#b8bccc'), .4)
    o.fill(prof((12, 56), (54, 6), [0, .1], [1, 1])[0] & (axis((12, 56), (54, 6))[0] < .08), '#141020')
    # ink drop
    o.tone(mell(8, 56, 12, 61), rp('#04040a', '#4a5a9a', 4), .4)
    return finish(o, '#a0b0ff', .4, top='#ffffff')


@item('hasenherz', 'Hasenherz')
def _():
    o = Obj()
    for base, tip, sg in (((24, 26), (16, 0), -1), ((38, 24), (50, 2), 1)):
        e = leaf(o, base, tip, 5.5, 'fur', sg * .6, False)
        leaf(o, (base[0], base[1] - 3), (tip[0] - sg * .8, tip[1] + 5), 2.6, 'pink', sg * .6, False)
    hm = mpoly(heart_pts(32, 38, 1.08))
    o.tone(hm, 'heart', t_sphere(26, 30, 22, 26) * .95, tex=.08)
    o.fill(mpoly([(18, 24), (22, 20), (26, 21), (20, 27)]), R['heart'][8]); o.px(21, 22, '#ffffff')
    # stitched patch
    st = mrect(36, 38, 46, 46); o.tone(st, 'cloth', .55, tex=.3)
    for x in range(36, 47, 2):
        o.px(x, 37, '#2a1408'); o.px(x, 47, '#2a1408')
    # fluffy tail tuft
    o.tone(mcircle(14, 46, 4), rp('#6a6060', '#ffffff', 6), t_sphere(13, 45, 5))
    return finish(o, '#ff8080', .5)


@item('honigtopf', 'Honigtopf')
def _():
    o = Obj()
    pot = mpoly([(16, 22), (48, 22), (54, 34), (52, 50), (44, 58), (20, 58), (12, 50), (10, 34)])
    o.tone(pot, 'clay', t_sphere(26, 32, 26, 26) * .95, tex=.15)
    for y in (40, 46):
        o.fill(mline([(11, y), (53, y)]) & pot, R['clay'][2])
    # cloth cover tied
    cv = mpoly([(10, 22), (20, 12), (32, 10), (44, 12), (54, 22), (50, 28), (44, 24), (32, 26), (20, 24), (14, 28)])
    o.tone(cv, 'cloth', t_pillow(cv, 3) * .85 + .05, tex=.2)
    o.rod((14, 25), (50, 25), 2.4, 'leather')
    # honey dripping
    for x, l in ((22, 14), (36, 10), (44, 18)):
        d = mrect(x - 1.5, 24, x + 1.5, 24 + l) | mcircle(x, 24 + l, 2.4)
        o.tone(d, 'honey', t_cylv(x - .5, 2) * .9 + .1, tex=0)
    o.px(21, 30, '#ffffff')
    # wooden dipper
    o.rod((40, 18), (58, 2), 2.6, 'wood')
    o.tone(mell(36, 15, 44, 22), 'honey', t_sphere(39, 17, 5) + .1)
    return finish(o, '#ffc040', .5)


@item('kraeuterbuendel', 'Kräuterbündel')
def _():
    o = Obj()
    for base, tip, w, r_ in (((32, 40), (12, 8), 4, 'dleaf'), ((32, 40), (52, 8), 4, 'dleaf'), ((32, 40), (22, 4), 4.5, 'leaf'),
                             ((32, 40), (42, 4), 4.5, 'leaf'), ((32, 40), (32, 2), 5, 'leaf'), ((32, 40), (6, 22), 3.5, 'leaf'), ((32, 40), (58, 22), 3.5, 'leaf')):
        o.rod(base, tip, 1.4, 'dleaf')
        for tt in (.45, .7, .92):
            x, y = base[0] + (tip[0] - base[0]) * tt, base[1] + (tip[1] - base[1]) * tt
            for sg in (-1, 1):
                leaf(o, (x, y), (x + sg * 5, y - 4), w * .55, r_, sg * .3, False)
    for x, y in ((14, 8), (50, 6), (30, 4), (6, 20)):
        for a in np.linspace(0, 6.28, 5, endpoint=False):
            o.fill(mcircle(x + 1.4 * np.cos(a), y + 1.4 * np.sin(a), 1), '#b070e0')
        o.px(x, y, '#ffe080')
    # stems below + twine
    for dx in (-4, -1, 2, 5):
        o.rod((32 + dx * .3, 40), (32 + dx, 60), 1.8, 'dleaf')
    tw = mrect(26, 40, 38, 46); o.tone(tw, 'cloth', t_cylh(43, 3) * .9, tex=.2)
    for y in (41, 43, 45):
        o.fill(mline([(26, y), (38, y + 1)]), R['cloth'][2])
    cord(o, cubic((38, 44), (44, 48), (40, 54), (46, 58), 14), 1.6, 'cloth')
    return finish(o, '#c0ff80', .45)


@item('lederflicken', 'Lederflicken')
def _():
    o = Obj()
    pts = [(12, 14), (30, 10), (52, 14), (54, 34), (50, 52), (30, 54), (10, 50), (12, 32)]
    m = mpoly(pts)
    o.tone(m, 'leather', t_pillow(m, 5) * .85 + .1 * NOISE[0], tex=.4)
    inner = ndimage.binary_erosion(m, iterations=4)
    e = edge(inner)
    ys, xs = np.nonzero(e)
    for i in range(0, len(xs), 3):
        o.px(xs[i], ys[i], '#e8d0a0')
        o.px(xs[i], ys[i] + 1, R['leather'][0])
    # crease and burn mark
    o.fill(mline([(16, 40), (30, 30), (46, 26)]) & m, R['leather'][1])
    o.fill(mline([(17, 41), (31, 31), (47, 27)]) & m, R['leather'][4])
    o.tone(mcircle(40, 42, 4) & m, rp('#0a0404', '#5a2a14', 4), t_radial(40, 42, 5))
    return finish(o, '#ffb060', .45, top='#ffe0b0')


@item('loechriger_beutel', 'Löchriger Beutel')
def _():
    o = Obj()
    b = pouch(o, 30, 30, 40, 44, rp('#120a06', '#d8c0a0', 9, '#6a5038'), 'leather')
    for x, y, r_ in ((22, 40, 2.6), (40, 46, 2), (34, 34, 1.6)):
        o.fill(mcircle(x, y, r_), '#0a0404'); o.fill(edge(mcircle(x, y, r_ + 1)) & b, R['cloth'][6])
    # patch
    pm = mrect(38, 30, 46, 38); o.tone(pm, 'leather', .45, tex=.3)
    for x in range(38, 47, 2):
        o.px(x, 29, '#e8d0a0')
    # coins falling out of a hole
    for x, y, k in ((40, 52, 0), (44, 58, 1)):
        coin(o, x, y, 3.2, 'gold', .55)
    return finish(o, '#ffc060', .45)


@item('parasit', 'Moorzecke')
def _():
    o = Obj()
    # legs
    for sg in (-1, 1):
        for k, (a, b) in enumerate(((-10, 8), (-4, 14), (2, 16), (8, 14))):
            p0 = (32 + sg * 8, 30 + k * 4)
            p1 = (32 + sg * (16 + abs(a) * .4), 26 + k * 6 + a * .3)
            p2 = (32 + sg * (24 - k), 30 + k * 8)
            o.rod(p0, p1, 2, rp('#0a0404', '#8a5a4a', 6)); o.rod(p1, p2, 1.6, rp('#0a0404', '#8a5a4a', 6))
    body = mell(14, 22, 50, 58)
    o.tone(body, rp('#1a0408', '#ff9a8a', 9, '#8a1c22'), t_sphere(26, 32, 22, 22) * .95, tex=.15)
    for y in (34, 42):
        o.fill(mline(bezier((16, y), (32, y + 4), (48, y), 14)) & body, '#4a0a10')
    o.fill(mell(22, 26, 30, 30), '#ffb0a0'); o.px(24, 27, '#ffffff')
    head = mell(26, 12, 38, 24); o.tone(head, rp('#0a0404', '#a07060', 6), t_sphere(30, 15, 7))
    for sg in (-1, 1):
        o.rod((32 + sg * 2, 14), (32 + sg * 4, 7), 1.6, rp('#0a0404', '#a07060', 6))
    # moss dripping
    o.fill(mcircle(44, 52, 2.2), '#4a7a2a'); o.fill(mcircle(18, 50, 1.8), '#4a7a2a')
    return finish(o, '#ff6060', .45)


@item('kochtopf', 'Rostiger Kochtopf')
def _():
    o = Obj()
    pot = mpoly([(8, 26), (56, 26), (54, 44), (48, 54), (16, 54), (10, 44)])
    o.tone(pot, 'dsteel', t_sphere(24, 32, 30, 26) * .95, tex=.2)
    rust = pot & ((NOISE[0] > .25) | (YY > 50 + 2 * NOISE[0]))
    o.tone(rust, 'rust', .35 + .3 * NOISE[0], tex=.3)
    rim_ = mell(6, 22, 58, 30); inner = mell(10, 23.5, 54, 28.5)
    o.tone(rim_ & ~inner, 'dsteel', t_cylh(26, 4) + .1)
    o.tone(inner, rp('#1a0a04', '#c09050', 6), .3 + .4 * (YY > 26))
    for x in (6, 58):
        o.fill(np.abs(np.hypot(XX + .5 - x, YY + .5 - 32) - 4) < .9, R['dsteel'][2])
    # legs
    for x in (18, 46):
        o.rod((x, 52), (x - (x - 32) * .1, 60), 3, 'dsteel')
    # steam
    for x, s_ in ((24, 1), (36, -1)):
        o.fill(mline(cubic((x, 20), (x + 4 * s_, 14), (x - 4 * s_, 10), (x + s_, 3), 16)), '#c8c8d0')
    return finish(o, '#ff9050', .45)


@item('apfel', 'Roter Apfel')
def _():
    o = Obj()
    m = mpoly([(32, 18), (22, 14), (12, 20), (8, 34), (12, 48), (22, 58), (32, 56), (42, 58), (52, 48), (56, 34), (52, 20), (42, 14)])
    o.tone(m, 'apple', t_sphere(24, 28, 28, 30) * .95, tex=.08)
    stripes = m & ((np.sin(XX * .9 + YY * .2) > .7) & (NOISE[0] > -.2))
    o.tone(stripes, 'apple', t_sphere(24, 28, 28, 30) * .8 - .05)
    specks(o, m, 20, 5, ['#ffd0a0'])
    o.fill(mpoly([(18, 22), (24, 20), (26, 23), (19, 28)]), '#ffd8d0'); o.px(20, 23, '#ffffff')
    o.fill(mell(28, 16, 36, 21), '#3a0408')
    o.rod((32, 18), (35, 6), 2.2, 'wood')
    leaf(o, (35, 10), (50, 4), 5, 'leaf', -.5)
    return finish(o, '#ff8060', .45)


@item('zahnstocher', 'Schwarzdorn')
def _():
    o = Obj()
    br = cubic((6, 58), (20, 40), (36, 30), (58, 6), 40)
    cord(o, br, 3.6, rp('#040204', '#7a6070', 7))
    for i, sg in ((8, 1), (14, -1), (20, 1), (26, -1), (32, 1), (36, -1)):
        x, y = br[i]; dx, dy = br[i + 1][0] - x, br[i + 1][1] - y; L = math.hypot(dx, dy)
        tip = (x + (-dy / L * sg * 8) + dx / L * 3, y + (dx / L * sg * 8) + dy / L * 3)
        th = mpoly([(x - dx / L * 1.5, y - dy / L * 1.5), tip, (x + dx / L * 1.5, y + dy / L * 1.5)], smooth=False)
        o.tone(th, rp('#020102', '#a08890', 6), .5 + .3 * (sg > 0))
    for x, y in ((26, 34), (30, 40), (44, 22), (16, 46)):
        o.tone(mcircle(x, y, 3.4), rp('#04041a', '#a0b8ff', 7, '#2a3a8a'), t_sphere(x - 1, y - 1, 3.8) + .05)
        o.px(x - 1, y - 2, '#e0e8ff')
    leaf(o, (40, 24), (50, 32), 3, 'dleaf', .3)
    return finish(o, '#8090ff', .45)


@item('pilz', 'Verdächtiger Pilz')
def _():
    o = Obj()
    st = mpoly([(26, 60), (28, 40), (36, 40), (40, 60)])
    o.tone(st, 'paper', t_cylv(32, 7) * .9, tex=.2)
    ring = mpoly([(24, 44), (40, 44), (42, 48), (32, 46), (22, 48)]); o.tone(ring, 'paper', .6)
    cap = mpoly([(6, 38), (10, 24), (20, 12), (32, 8), (44, 12), (54, 24), (58, 38), (46, 42), (32, 43), (18, 42)])
    o.tone(cap, 'violet', t_sphere(24, 16, 34, 30) * .95, tex=.12)
    o.fill(mpoly([(6, 38), (18, 42), (32, 43), (46, 42), (58, 38), (46, 46), (32, 47), (18, 46)]), '#2a0a30')
    for x, y, r_ in ((20, 22, 3.5), (34, 16, 4), (46, 26, 3), (26, 32, 2.6), (12, 32, 2.2), (52, 34, 2)):
        o.tone(mcircle(x, y, r_) & cap, rp('#4a6a10', '#f0ffa0', 6, '#a0e030'), t_sphere(x - 1, y - 1, r_ + .5) + .1)
    o.fill(mpoly([(16, 16), (24, 12), (26, 14), (18, 20)]), '#e0b0ff')
    # toxic drips
    for x, y in ((20, 48), (44, 50)):
        o.tone(mcircle(x, y, 2) | mrect(x - .8, 44, x + .8, y), 'slime', .7)
    finish(o, '#c0ff60', .5)
    twinkle(o, 56, 8, 1, '#ffffff', '#c0ff60')
    return o


@item('kleeblatt', 'Vierblättriges Kleeblatt')
def _():
    o = Obj()
    o.rod((32, 34), (40, 60), 2.6, 'leaf')
    for a in (-2.36, -.79, .79, 2.36):
        cx, cy = 32 + 11 * np.cos(a), 30 + 11 * np.sin(a)
        hp = rot_pts(heart_pts(cx, cy - 2, .72), cx, cy, a - np.pi / 2 + np.pi)
        l = mpoly(hp)
        o.tone(l, 'leaf', t_sphere(cx - 3, cy - 3, 12) * .9 + .05, tex=.1)
        o.fill(mline([(32, 30), (cx + 9 * np.cos(a), cy + 9 * np.sin(a))]) & l, R['leaf'][2])
        o.fill(edge(l) & (np.hypot(XX - 32, YY - 30) > 14), R['leaf'][7])
    o.tone(mcircle(32, 30, 3), 'leaf', .3)
    finish(o, '#e0ff80', .5, top='#ffffff')
    twinkle(o, 54, 52, 2, '#ffffff', '#c0ff80'); twinkle(o, 8, 54, 1, '#ffffff', '#c0ff80')
    return o


@item('wanderstab', 'Wanderstab')
def _():
    o = Obj()
    o.rod((14, 62), (40, 14), 4.4, 'wood')
    hook = cubic((40, 14), (44, 2), (58, 4), (54, 16), 24)
    cord(o, hook, 4.4, 'wood')
    o.tone(mcircle(54, 17, 2.6), 'wood', .7)
    for tt in np.linspace(.48, .62, 6):
        x, y = 14 + 26 * tt, 62 - 48 * tt
        o.fill(mline([(x - 3, y), (x + 3, y - 1)]), R['leather'][1])
    wr = prof((14, 62), (40, 14), [0, 1], [2.8, 2.8])[0] & (axis((14, 62), (40, 14))[0] > .44) & (axis((14, 62), (40, 14))[0] < .66)
    o.tone(wr, 'leather', prof((14, 62), (40, 14), [0, 1], [2.8, 2.8])[1], tex=.2)
    # hanging charm
    o.fill(mline([(48, 12), (49, 26)]), R['cloth'][4])
    o.tone(mcircle(49, 29, 3.4), 'bronze', t_sphere(48, 28, 4) + .05)
    gemc(o, 49, 29, 1.6, 'emerald', False)
    leaf(o, (42, 12), (32, 6), 3.5, 'leaf', .4)
    o.tone(mrect(12, 58, 16, 62), 'dsteel', .55)
    return finish(o, '#ffb060', .45)


@item('wetzstein', 'Wetzstein')
def _():
    o = Obj()
    m = mpoly([(8, 46), (44, 12), (56, 22), (20, 56)], smooth=False)
    top = mpoly([(8, 46), (44, 12), (48, 14), (12, 49)], smooth=False)
    side = m & ~top
    o.tone(m, 'stone', .55 + .12 * NOISE[0], tex=.35)
    o.tone(top, 'stone', .82, tex=.3)
    o.fill(mpoly([(20, 56), (56, 22), (57, 26), (22, 59)], smooth=False), R['stone'][1])
    specks(o, m, 40, 6, ['#9a98a8', '#2a2836', '#c8c6d4'])
    # wet sheen and grinding groove
    o.fill(mline([(16, 46), (40, 24)]), '#d8e0f0'); o.fill(mline([(17, 48), (41, 26)]), '#6a6a80')
    # sparks
    for a in np.linspace(-.4, .9, 5):
        o.fill(mline([(48 + 3 * np.cos(a), 12 - 3 * np.sin(a)), (48 + 9 * np.cos(a), 12 - 9 * np.sin(a))]), '#ffd060')
    return finish(o, '#ffd080', .45, top='#ffffff')


@item('zunftsiegel', 'Zunftsiegel')
def _():
    o = Obj()
    for sg in (-1, 1):
        rb = mpoly([(32 + sg * 4, 36), (32 + sg * 14, 60), (32 + sg * 9, 56), (32 + sg * 6, 62), (32 + sg * -2, 40)])
        o.tone(rb, rp('#1a0408', '#ff9090', 8, '#a01828'), t_pillow(rb, 2) * .8 + .05, tex=.1)
    m = wax_seal(o, 32, 28, 22, rp('#1a0206', '#ffa090', 10, '#b01c24'))
    inner = mcircle(32, 28, 13)
    o.tone(inner, rp('#1a0206', '#ffa090', 10, '#b01c24'), .45 - .2 * t_sphere(36, 32, 14) + .2)
    # embossed anvil + hammer
    anv = mpoly([(22, 30), (42, 30), (38, 33), (37, 36), (40, 38), (24, 38), (27, 36), (26, 33)], smooth=False)
    o.tone(anv, rp('#1a0206', '#ffc0b0', 8, '#c02a30'), t_pillow(anv, 1.5) + .1)
    o.rod((26, 16), (36, 27), 2, rp('#1a0206', '#ffc0b0', 8, '#c02a30'))
    o.tone(mpoly([(32, 16), (38, 22), (35, 25), (29, 19)], smooth=False), rp('#1a0206', '#ffc0b0', 8, '#c02a30'), .75)
    for k in range(20):
        a = k * np.pi / 10; o.px(32 + 17 * np.cos(a), 28 + 17 * np.sin(a), '#ff8a7a')
    return finish(o, '#ff8060', .5, top='#ffd0c0')


@item('altes_lehrbuch', 'Altes Lehrbuch')
def _():
    o = Obj()
    cov = mpoly([(4, 26), (30, 22), (34, 24), (38, 22), (60, 26), (60, 52), (34, 56), (30, 56), (4, 52)], smooth=False)
    o.tone(cov, 'leather', .35, tex=.3)
    for sg, x0, x1 in ((-1, 7, 31), (1, 33, 57)):
        pg = mpoly([(x0, 26 + (x0 < 32) * 0), (x1, 25), (x1, 51), (x0, 51)], smooth=False)
        pg = mpoly([(x0, 24 + 2 * (sg > 0)), (31.5 if sg < 0 else x0, 22), (x1, 24 + 2 * (sg < 0)), (x1, 50 + 2 * (sg < 0)), (31.5 if sg < 0 else x0, 52), (x0, 50 + 2 * (sg > 0))]) if False else mpoly([(x0, 24), (x1, 24), (x1, 50), (x0, 50)], smooth=False)
        o.tone(pg, 'paper', .78 - .2 * np.abs(XX - 32) / 26 * (sg > 0) - .1 * (np.abs(XX - 32) < 3), tex=.25)
        text_lines(o, x0 + 3, x1 - 3, 28, 48, 3, R['paper'][1], x0)
    # page stack edges
    for y in (51, 52, 53):
        o.fill(mrect(6, y, 58, y), R['paper'][2 + (y % 2)])
    o.fill(mrect(31, 22, 33, 52), R['paper'][1])
    # illustration: little rune circle on right page
    o.fill(np.abs(np.hypot(XX - 46, YY - 36) - 5) < .6, '#7a2a1a'); o.fill(mline([(42, 36), (50, 36)]) | mline([(46, 32), (46, 40)]), '#7a2a1a')
    o.fill(mrect(34, 28, 44, 28) & False, '#000000')
    # bookmark ribbon
    o.tone(mpoly([(38, 20), (41, 20), (42, 60), (40, 57), (38, 60)], smooth=False), 'blood', .6)
    # dust motes
    specks(o, cov, 0, 1, ['#ffffff'])
    finish(o, '#ffb060', .45)
    twinkle(o, 14, 14, 1, '#ffffff', '#ffe0a0'); twinkle(o, 52, 12, 2, '#ffffff', '#ffe0a0')
    return o


@item('hungriger_beutel', 'Beutel des Moorweibs')
def _():
    o = Obj()
    b = pouch(o, 32, 30, 46, 50, rp('#0a0c06', '#b0b880', 9, '#4a5030'), 'bone')
    mouth = mpoly([(16, 34), (24, 30), (32, 32), (40, 30), (48, 34), (42, 44), (32, 46), (22, 44)])
    o.fill(mouth, '#120404'); o.fill(mouth & (YY > 40), '#4a0a10')
    for x in range(18, 48, 4):
        o.fill(mpoly([(x, 32 + abs(x - 32) * .1), (x + 3, 32 + abs(x - 32) * .1), (x + 1.5, 37)], smooth=False) & mouth, R['bone'][4])
        o.fill(mpoly([(x + 2, 45 - abs(x - 32) * .1), (x + 5, 45 - abs(x - 32) * .1), (x + 3.5, 40)], smooth=False) & mouth, R['bone'][3])
    # stitched eye
    o.fill(mcircle(40, 22, 3), '#e0ff60'); o.fill(mrect(40, 20, 40, 24), '#120404')
    for x in range(22, 30, 2):
        o.fill(mline([(x, 20), (x + 1, 24)]), '#1a1008')
    # moss + drool
    o.tone(b & (YY > 50 + 3 * NOISE[0]), 'moss', .5, tex=.4)
    o.tone(mrect(30, 44, 31.5, 52) | mcircle(30.7, 53, 1.6), 'slime', .6)
    return finish(o, '#a0e060', .45)


@item('blutegel', 'Blutegel')
def _():
    o = Obj()
    pts = cubic((10, 44), (6, 14), (44, 4), (50, 26), 40) + cubic((50, 26), (56, 44), (36, 56), (28, 42), 30)[1:]
    t = Obj(); t.stroke(pts, 13, 6, '#000000'); m = t.mask()
    LG = rp('#0a0204', '#e07a70', 9, '#5a1018')
    o.tone(m, LG, t_pillow(m, 4) * .95, tex=.1)
    for i in range(2, len(pts), 3):
        x, y = pts[i]; dx, dy = pts[min(i + 1, len(pts) - 1)][0] - x, pts[min(i + 1, len(pts) - 1)][1] - y; L = math.hypot(dx, dy) + 1e-6
        o.fill(mline([(x - dy / L * 6, y + dx / L * 6), (x + dy / L * 6, y - dx / L * 6)]) & m, LG[1])
    # stripes along the back
    o.fill(mline(pts[4:60]) & m, '#c0a040')
    # sucker mouth
    o.tone(mcircle(28, 42, 4), LG, t_sphere(27, 41, 4) * .6)
    o.fill(mcircle(28, 42, 1.8), '#200408')
    # blood drops
    for x, y in ((22, 52), (30, 58)):
        o.tone(mcircle(x, y, 2.2) | mpoly([(x - 1.5, y - 1), (x, y - 5), (x + 1.5, y - 1)], smooth=False), 'blood', t_sphere(x - 1, y - 1, 2.5) + .2)
    o.px(32, 7, '#ffffff'); o.px(33, 7, '#ffd0c8')
    return finish(o, '#ff6060', .45)


@item('baerenfalle', 'Bärenfalle')
def _():
    o = Obj()
    cx, cy = 30, 32
    # springs to the sides
    for sg in (-1, 1):
        sp = mell(cx + sg * 22 - 7, cy - 4, cx + sg * 22 + 7, cy + 4)
        o.tone(sp, 'dsteel', t_cylh(cy, 4) * .9)
        for x in range(-6, 7, 2):
            o.fill(mline([(cx + sg * 22 + x, cy - 4), (cx + sg * 22 + x + 1, cy + 4)]) & sp, R['dsteel'][1])
    d = np.hypot(XX + .5 - cx, (YY + .5 - cy) * 1.25)
    ring = (d < 21) & (d > 15.5)
    ang = np.arctan2((YY + .5 - cy) * 1.25, XX + .5 - cx)
    u = (d - 18.2) / 2.8
    o.tone(ring, 'steel', lit(u * np.cos(ang), u * np.sin(ang), np.sqrt(np.clip(1 - u * u, 0, 1))) * .95, tex=.15)
    o.fill(ring & (np.abs(XX - cx) < 1.2), R['steel'][1])
    # teeth pointing inward
    for k in range(14):
        a_ = k * 2 * np.pi / 14 + .2
        x0, y0 = cx + 15.5 * np.cos(a_), cy + 15.5 * np.sin(a_) / 1.25
        x1, y1 = cx + 9 * np.cos(a_), cy + 9 * np.sin(a_) / 1.25
        px_, py_ = -np.sin(a_) * 2, np.cos(a_) * 2 / 1.25
        tm = mpoly([(x0 + px_, y0 + py_), (x1, y1), (x0 - px_, y0 - py_)], smooth=False)
        o.tone(tm, 'steel', .5 + .35 * (np.sin(a_) < 0))
    # trigger plate
    o.tone(mell(cx - 6, cy - 5, cx + 6, cy + 5), 'rust', t_sphere(cx - 2, cy - 2, 7) * .9, tex=.3)
    o.tone(mcircle(cx, cy, 1.4), 'dsteel', .8)
    scratches(o, ring, 14, 3, R['rust'][5], R['rust'][2])
    o.tone(ring & (NOISE[0] > .5), 'rust', .45)
    chain(o, (cx + 2, cy + 16), (52, 58), 1, 6, 'dsteel', 1.6)
    o.tone(mrect(50, 54, 54, 63), 'wood', t_cylv(52, 2.5))
    return finish(o, '#ff9050', .45, top='#ffffff')


@item('eiskristall', 'Eiskristall')
def _():
    o = Obj()
    for (b, tip, w) in (((32, 58), (32, 4), 8), ((30, 56), (12, 18), 5), ((34, 56), (54, 16), 5.5), ((28, 58), (8, 40), 4), ((36, 58), (58, 42), 4)):
        t, ac, L, (ux, uy), (nx, ny) = axis(b, tip)
        hw = np.where(t < .75, w, w * np.clip((1 - t) / .25, 0, 1))
        m = (t >= 0) & (t <= 1) & (np.abs(ac) <= hw) & ~o.mask()
        o.tone(m, 'ice', np.where(ac < 0, .82, .45) + .2 * t + .1 * (np.abs(ac) < 1), tex=.04)
        o.fill(m & (np.abs(ac) < .6) & (t > .1), '#e8ffff')
    o.tone(mell(18, 52, 46, 62) & ~o.mask(), rp('#0a1a2a', '#c0e8ff', 6), .4)
    glow_in(o, 32, 30, 22, '#c0f0ff', .25)
    finish(o, '#a0e8ff', .55, top='#ffffff')
    twinkle(o, 44, 8, 2, '#ffffff', '#a0e8ff'); twinkle(o, 14, 10, 1, '#ffffff', '#a0e8ff'); twinkle(o, 52, 30, 1, '#ffffff', '#a0e8ff')
    return o


@item('eulenfeder', 'Eulenfeder')
def _():
    o = Obj()
    v = feather(o, (14, 58), (50, 4), 11, 'owl', .5, True, R['owl'][1])
    t2, ac, L, _, _ = axis((14, 58), (50, 4))
    o.tone(v & ((t2 * L) % 8 < 3), 'owl', .35 + .2 * (ac < 0))
    o.tone(v & (t2 > .85), rp('#2a1a10', '#fff0d0', 6), .7)
    return finish(o, '#ffc080', .45, top='#ffe0b0')


@item('fechthandschuhe', 'Fecht-Handschuh')
def _():
    set_zoom(1.0, 31, 32, 30, -22)
    o = Obj()
    cuff = mpoly([(10, 62), (18, 44), (46, 44), (54, 62)], smooth=False)
    o.tone(cuff, 'leather', t_cylv(28, 24) * .95 + .05, tex=.2)
    o.fill(edge(cuff) & (YY > 60), R['gold'][3])
    for y in (48, 54):
        o.fill(mline([(15, y), (49, y)]) & cuff, R['leather'][1])
    o.tone(mrect(17, 42, 47, 44), 'gold', t_cylh(43, 1.5) + .05)
    palm = mpoly([(18, 42), (16, 26), (20, 20), (44, 20), (48, 28), (46, 42)])
    o.tone(palm, 'leather', t_sphere(28, 28, 20, 18) * .95, tex=.15)
    for k, (fx, top) in enumerate(((21, 8), (28, 3), (35, 4), (42, 9))):
        fm = mpoly([(fx - 3.2, 24), (fx - 3.2, top + 3), (fx, top), (fx + 3.2, top + 3), (fx + 3.2, 24)])
        o.tone(fm, 'leather', t_cylv(fx - .8, 4) * .95, tex=.1)
        for y in (top + 7, top + 13):
            o.fill(mline([(fx - 3, y), (fx + 3, y)]) & fm, R['leather'][1])
    th = mpoly([(46, 34), (54, 26), (58, 20), (55, 18), (50, 22), (44, 28)])
    o.tone(th, 'leather', t_pillow(th, 2) + .05)
    # steel knuckle plates
    for fx in (21, 28, 35, 42):
        o.tone(mell(fx - 2.5, 20, fx + 2.5, 23), 'dsteel', t_sphere(fx - 1, 21, 3) + .1)
    o.tone(mcircle(32, 32, 3.2), 'gold', t_sphere(31, 31, 3.5)); gemc(o, 32, 32, 1.6, 'ruby', False)
    return finish(o, '#ffb060', .45, top='#ffe0b0')


@item('feilschbrief', 'Feilschbrief')
def _():
    o = Obj()
    sh = scroll(o, 12, 4, 46, 58)
    text_lines(o, 16, 42, 12, 46, 3, R['paper'][1], 3)
    # scales sketch
    o.fill(mline([(24, 22), (34, 22)]) | mline([(29, 20), (29, 30)]), '#6a2a1a')
    wax_seal(o, 38, 46, 6)
    # coins
    for x, y in ((50, 52), (54, 46), (48, 58)):
        coin(o, x, y, 4.2, 'gold', .6)
    return finish(o, '#ffc060', .45)


@item('geldkatze', 'Geldkatze')
def _():
    o = Obj()
    CT = rp('#1a0a04', '#ffd8a0', 9, '#b0682a')
    for sg in (-1, 1):
        ear = mpoly([(32 + sg * 6, 20), (32 + sg * 20, 4), (32 + sg * 20, 22)], smooth=False)
        o.tone(ear, CT, t_pillow(ear, 2) + .05)
        o.fill(mpoly([(32 + sg * 10, 19), (32 + sg * 18, 9), (32 + sg * 18, 20)], smooth=False), '#e08a7a')
    b = mpoly([(10, 30), (16, 18), (32, 14), (48, 18), (54, 30), (54, 46), (46, 58), (18, 58), (10, 46)])
    o.tone(b, CT, t_sphere(26, 26, 28, 30) * .95, tex=.2)
    # tabby stripes
    for x0 in (20, 32, 44):
        o.fill(mline([(x0 - 2, 16), (x0, 22)]) & b, CT[2])
    for sg in (-1, 1):
        o.fill(mell(32 + sg * 9 - 4, 26, 32 + sg * 9 + 4, 32), '#f0d040'); o.fill(mrect(32 + sg * 9, 26, 32 + sg * 9, 32), '#120604')
        o.px(32 + sg * 9 - 2, 27, '#ffffff')
        for k in (-1, 1):
            o.fill(mline([(32 + sg * 12, 38 + k), (32 + sg * 22, 37 + k * 3)]), '#f0e0c0')
    o.tone(mpoly([(30, 35), (34, 35), (32, 37)], smooth=False), 'pink', .5)
    # clasp mouth
    o.rod((18, 44), (46, 44), 3, 'gold')
    for x in (30, 34):
        o.tone(mcircle(x, 41, 2.2), 'gold', t_sphere(x - .6, 40.4, 2.5))
    # coin peeking
    coin(o, 50, 54, 5, 'gold', .7)
    return finish(o, '#ffb060', .45)


@item('glueckshufeisen', 'Glückshufeisen')
def _():
    o = Obj()
    ring = (np.hypot(XX + .5 - 32, (YY + .5 - 30) * 1.05) < 24) & (np.hypot(XX + .5 - 32, (YY + .5 - 30) * 1.05) > 13)
    ring &= ~((YY > 42) & (np.abs(XX - 32) < 10))
    u = (np.hypot(XX + .5 - 32, YY + .5 - 30) - 18.5) / 5.5
    ang = np.arctan2(YY + .5 - 30, XX + .5 - 32)
    o.tone(ring, 'silver', lit(u * np.cos(ang), u * np.sin(ang), np.sqrt(np.clip(1 - u * u, 0, 1))) * .95, tex=.1)
    groove = ring & (np.abs(np.hypot(XX + .5 - 32, YY + .5 - 30) - 18.5) < .7)
    o.fill(groove, R['silver'][2])
    for a in np.linspace(-2.8, -.34, 4).tolist() + np.linspace(.5, 1.0, 2).tolist() + np.linspace(2.1, 2.65, 2).tolist():
        x, y = 32 + 18.5 * np.cos(a), 30 + 18.5 * np.sin(a)
        o.fill(mrect(x - .6, y - .6, x + .6, y + .6), '#14121c'); o.px(x - 1, y - 1, R['silver'][8])
    for x in (18, 46):
        o.tone(mrect(x - 3, 52, x + 3, 56) & ~ring, 'silver', .6)
    finish(o, '#ffe080', .55, top='#ffffff')
    for x, y, s_ in ((8, 10, 2), (56, 10, 1), (32, 2, 1), (56, 56, 2)):
        twinkle(o, x, y, s_)
    return o


@item('hasenpfote', 'Hasenpfote')
def _():
    o = Obj()
    o.fill(np.abs(np.hypot(XX + .5 - 32, YY + .5 - 6) - 4) < .8, R['gold'][3])
    cap = mpoly([(24, 18), (40, 18), (38, 10), (26, 10)], smooth=False)
    o.tone(cap, 'gold', t_cylv(30, 9) + .05)
    for y in (12, 15):
        o.fill(mrect(25, y, 39, y), R['gold'][1])
    foot = mpoly([(24, 18), (40, 18), (44, 32), (44, 46), (40, 56), (32, 60), (24, 56), (20, 46), (20, 32)])
    FW = rp('#3a2e2a', '#ffffff', 9, '#c8b8a8')
    o.tone(foot, FW, t_sphere(28, 30, 16, 26) * .95, tex=.3)
    t2, ac, L, _, _ = axis((32, 18), (32, 60))
    o.fill(foot & ((YY + 2 * NOISE[0]) % 4 < 1) & (np.abs(XX - 32) > 3), FW[4])
    for x in (25, 32, 39):
        o.tone(mell(x - 3, 52, x + 3, 60) & ~foot | mell(x - 3, 52, x + 3, 61), FW, t_sphere(x - 1, 54, 4) * .9)
        o.tone(mell(x - 1, 59, x + 1, 62), 'pink', .5)
    return finish(o, '#ffd0a0', .45, top='#ffffff')


@item('knallschote', 'Knallschote')
def _():
    o = Obj()
    m, sh, t, u = prof((18, 16), (48, 58), [0, .1, .45, .85, 1], [3, 7, 9, 5, 0], .25)
    o.tone(m, rp('#200204', '#ffc0a0', 10, '#d01c10'), sh * .95 + .05, tex=.05)
    o.fill(m & (np.abs(u + .3) < .12), '#ffd0c0')
    # cracks showing glowing seeds inside
    for tt in (.4, .6):
        x, y = pt((18, 16), (48, 58), tt, 2)
        c = mline([(x - 3, y - 1), (x, y + 1), (x + 3, y - 1)]) & m
        o.fill(c, '#ffe060')
    o.tone(mpoly([(12, 12), (24, 12), (22, 18), (14, 18)]), 'leaf', .55)
    # fuse stem burning
    cord(o, cubic((18, 12), (12, 4), (8, 8), (6, 2), 14), 1.6, 'cloth')
    for a in np.linspace(0, 6.28, 7, endpoint=False):
        o.fill(mline([(6 + 1.5 * np.cos(a), 2 + 1.5 * np.sin(a)), (6 + 4 * np.cos(a), 2 + 4 * np.sin(a))]), '#ffb030')
    o.px(6, 2, '#ffffff')
    return finish(o, '#ffa040', .5)


@item('schicksalswuerfel', 'Knochenwürfel vom Fest')
def _():
    o = Obj()
    a = 22; cx, cy = 32, 22
    T = [(cx, cy - a * .62), (cx + a, cy - a * .12), (cx, cy + a * .4), (cx - a, cy - a * .12)]
    Lf = [(cx - a, cy - a * .12), (cx, cy + a * .4), (cx, cy + a * 1.45), (cx - a, cy + a * .92)]
    Rf = [(cx, cy + a * .4), (cx + a, cy - a * .12), (cx + a, cy + a * .92), (cx, cy + a * 1.45)]
    BN = rp('#1a1210', '#fff8e8', 9, '#b8a888')
    full = mpoly([T[0], T[1], Rf[2], Rf[3], Lf[3], T[3]], smooth=False)
    for pts, base in ((T, .9), (Lf, .62), (Rf, .36)):
        m = mpoly(pts, smooth=False) & full
        o.tone(m, BN, base + .2 * (t_pillow(m, 2.2) - .6), tex=.15)
    o.clear(mcircle(T[1][0] - 1, T[1][1], 2))
    o.fill(mline([(20, 36), (24, 42), (21, 48)]) & full, BN[1])
    def pips(p0, p1, p3, uv, lit_):
        for u_, v in uv:
            x = p0[0] + (p1[0] - p0[0]) * u_ + (p3[0] - p0[0]) * v
            y = p0[1] + (p1[1] - p0[1]) * u_ + (p3[1] - p0[1]) * v
            o.fill(mcircle(x, y, 2.6), '#3a0408'); o.fill(mcircle(x + .4, y + .5, 1.5), '#ff2a10' if lit_ else '#b01808')
    pips(T[3], T[0], T[2], [(.5, .5)], 1)
    pips(Lf[0], Lf[1], Lf[3], [(.25, .25), (.5, .5), (.75, .75)], 0)
    pips(Lf[1], Rf[1], Rf[3], [(.25, .25), (.75, .25), (.25, .75), (.75, .75)], 0)
    return finish(o, '#ffa080', .5)


@item('koboldfalle', 'Koboldfalle')
def _():
    o = Obj()
    o.fill(mell(8, 52, 58, 60), '#1a1018')
    coin(o, 36, 54, 5, 'gold', .6)
    o.fill(mline([(24, 40), (34, 52)]), R['cloth'][5])
    o.rod((22, 58), (24, 38), 2.6, 'wood')
    WD = 'wood'
    front = mpoly([(6, 30), (44, 20), (48, 46), (10, 56)], smooth=False)
    side = mpoly([(44, 20), (58, 26), (60, 50), (48, 46)], smooth=False)
    top = mpoly([(6, 30), (44, 20), (58, 26), (22, 34)], smooth=False) & False
    o.tone(front, WD, .55 + .1 * NOISE[0], tex=.3)
    o.tone(side, WD, .32 + .08 * NOISE[0], tex=.3)
    # slats with gaps showing darkness
    for k in range(1, 6):
        t_ = k / 6
        a_ = (6 + 38 * t_, 30 - 10 * t_); b_ = (10 + 38 * t_, 56 - 10 * t_)
        o.fill(mline([a_, b_]) & front, '#120806')
    for y0 in (0, 1):
        pass
    for f_, c_ in ((0.02, 4), (0.98, 4)):
        pass
    o.tone(mline([(6, 30), (44, 20)]) | mline([(10, 56), (48, 46)]) | mline([(7, 31), (45, 21)]) | mline([(10, 55), (48, 45)]), WD, .85)
    for x, y in ((8, 31), (44, 22), (11, 54), (47, 45), (57, 27), (59, 48)):
        o.tone(mcircle(x, y, 1.1), 'dsteel', .75)
    return finish(o, '#ffb060', .45)


@item('kompass', 'Krummer Wünschelzweig')
def _():
    o = Obj()
    for p in (cubic((32, 60), (30, 44), (32, 36), (30, 30), 20), cubic((30, 30), (22, 20), (14, 14), (8, 4), 20), cubic((30, 30), (40, 22), (46, 14), (56, 6), 20)):
        cord(o, p, 4, 'wood')
    for x, y in ((31, 44), (20, 18), (44, 18)):
        o.tone(mell(x - 2, y - 1, x + 2, y + 1), 'wood', .3)
    leaf(o, (22, 16), (14, 22), 3, 'leaf', .3); leaf(o, (46, 16), (54, 22), 3, 'leaf', -.3)
    o.tone(mrect(28, 50, 34, 56), 'leather', t_cylv(31, 3))
    finish(o, '#80e0ff', .5)
    # dowsing glow at the tips
    for x, y in ((8, 4), (56, 6)):
        o.fill(mcircle(x, y, 2), '#a0f0ff'); o.px(x, y, '#ffffff')
    twinkle(o, 32, 8, 2, '#ffffff', '#80e0ff')
    return o


@item('kraeuterbeutel', 'Kräuterbeutel')
def _():
    o = Obj()
    for base, tip in (((28, 14), (16, 2)), ((32, 14), (32, 0)), ((36, 14), (48, 2)), ((30, 14), (22, 4))):
        o.rod(base, tip, 1.4, 'dleaf')
        leaf(o, tip, (tip[0] + (tip[0] - base[0]) * .3, tip[1] - 2), 3.4, 'leaf', 0, False)
        leaf(o, ((base[0] + tip[0]) / 2, (base[1] + tip[1]) / 2), ((base[0] + tip[0]) / 2 + 6, (base[1] + tip[1]) / 2 - 3), 2.6, 'leaf', .3, False)
    pouch(o, 32, 36, 42, 44, rp('#081406', '#b8e090', 9, '#3a6a24'), 'leather')
    # embroidered leaf
    o.fill(mline(bezier((26, 48), (32, 38), (38, 48), 10)), '#d0f080'); o.fill(mline([(32, 40), (32, 50)]), '#d0f080')
    return finish(o, '#c0ff80', .45)


@item('gummiarme', 'Lange Ärmel des Gauklers')
def _():
    o = Obj()
    pts = cubic((10, 8), (60, 4), (2, 40), (48, 56), 60)
    t = Obj(); t.stroke(pts, 12, 9, '#000000'); m = t.mask()
    o.tone(m, rp('#1a0410', '#ffb0a0', 9, '#b01c30'), t_pillow(m, 4) * .9, tex=.1)
    # diamond harlequin pattern
    pat = m & ((((XX + YY) // 6) + ((XX - YY) // 6)) % 2 == 0)
    o.tone(pat, 'gold', t_pillow(m, 4) * .9, tex=.1)
    # cuff with bells
    o.tone(mell(42, 50, 56, 62), 'violet', .55)
    for x, y in ((44, 62), (52, 62)):
        o.tone(mcircle(x, y, 2.4), 'gold', t_sphere(x - 1, y - 1, 2.6) + .1)
    o.tone(mell(4, 4, 16, 12), 'violet', .5)
    return finish(o, '#ffc080', .45)


@item('lehrlingsmedaille', 'Lehrlings-Medaille')
def _():
    o = Obj()
    for sg in (-1, 1):
        rb = mpoly([(32 + sg * 2, 2), (32 + sg * 12, 2), (32 + sg * 6, 32), (32 + sg * -2, 32)], smooth=False)
        o.tone(rb, 'blue', t_cylv(32 + sg * 6, 6) * .8)
        o.fill(mline([(32 + sg * 7, 2), (32 + sg * 2, 30)]), R['white'][3])
    def emb(o, inner):
        st = mpoly([(32 + (8 if k % 2 == 0 else 3.5) * np.cos(-np.pi / 2 + k * np.pi / 5), 44 + (8 if k % 2 == 0 else 3.5) * np.sin(-np.pi / 2 + k * np.pi / 5)) for k in range(10)], smooth=False)
        o.tone(st, 'bronze', t_pillow(st, 1.5) + .15)
    coin(o, 32, 44, 15, 'bronze', 1.0, emb)
    o.tone(mrect(28, 26, 36, 30), 'bronze', t_cylh(28, 2) + .05)
    return finish(o, '#80b0ff', .45, top='#fff0c0')


@item('eulenbrille', 'Lesestein des Magiers')
def _():
    o = Obj()
    o.rod((40, 40), (58, 60), 5, 'wood')
    o.tone(mrect(36, 34, 46, 44) & (np.abs((XX - 41) - (YY - 39)) < 5), 'gold', .7)
    ring = mcircle(26, 26, 22) & ~mcircle(26, 26, 17)
    o.tone(ring, 'gold', t_sphere(20, 20, 26) * .95 + .05, tex=.08)
    for k in range(12):
        a = k * np.pi / 6; o.tone(mcircle(26 + 19.5 * np.cos(a), 26 + 19.5 * np.sin(a), 1.1), 'gold', .9)
    lens = mcircle(26, 26, 17)
    o.tone(lens, rp('#0a1a2a', '#ffffff', 8, '#5aa0c8'), .35 + .35 * t_radial(20, 20, 22), tex=0)
    # magnified rune under the lens
    o.fill(mline([(20, 30), (26, 20), (32, 30), (20, 30)]) & lens, '#2a1060'); o.fill(mcircle(26, 27, 1.5) & lens, '#2a1060')
    o.fill(mpoly([(14, 18), (20, 12), (24, 12), (16, 22)]) & lens, '#e8f8ff')
    o.px(16, 16, '#ffffff')
    finish(o, '#ffd080', .5)
    twinkle(o, 50, 10, 2, '#ffffff', '#a0d0ff')
    return o


# ================================================================== render
def render(names=None):
    os.makedirs(OUT, exist_ok=True)
    done = []
    for i, (fname, label, fn) in enumerate(ITEMS):
        if names and fname not in names:
            continue
        set_zoom(1.0, i + 7)
        o = fn()
        Image.fromarray(o.a, 'RGBA').save(os.path.join(OUT, fname + '.png'))
        done.append((fname, label))
    return done


def sheet(path, entries, scale=2, cols=10):
    from PIL import ImageFont, ImageDraw
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 11)
    cw, ch = 64 * scale + 16, 64 * scale + 30
    rows = (len(entries) + cols - 1) // cols
    sh = Image.new('RGBA', (cols * cw + 16, rows * ch + 16), (22, 18, 30, 255))
    d = ImageDraw.Draw(sh)
    for i, (fname, label) in enumerate(entries):
        x, y = 8 + (i % cols) * cw, 8 + (i // cols) * ch
        d.rectangle([x + 4, y, x + 4 + 64 * scale + 7, y + 64 * scale + 7], fill=(30, 26, 40, 255), outline=(60, 52, 76, 255))
        im = Image.open(os.path.join(OUT, fname + '.png')).resize((64 * scale, 64 * scale), Image.NEAREST)
        sh.alpha_composite(im, (x + 8, y + 4))
        tw = d.textlength(label, font=f)
        d.text((x + 8 + 32 * scale - tw / 2, y + 64 * scale + 11), label, font=f, fill=(230, 220, 200, 255))
    sh.save(path)


if __name__ == '__main__':
    names = sys.argv[1:]
    done = render(names or None)
    sheet(os.path.join(HERE, 'items_sheet.png') if not names else '/tmp/claude-0/s/382736010874/scratchpad/items.png', done)
    print(len(done))
