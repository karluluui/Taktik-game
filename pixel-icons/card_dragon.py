"""Probekarte 96x144: Drachenauge + Schatz."""
import os
from engine_card import *

set_zoom(1.0, 3)
LIGHT[:] = np.array([-0.45, 0.35, 0.82]) / np.linalg.norm([-0.45, 0.35, 0.82])  # warm underlight from the hoard

R['horn'] = ['#1a1214', '#3a2a26', '#6a564a', '#a08c74', '#d8c8a8']
SMOKE = ['#140e18', '#221826', '#33243a', '#46344c', '#5e4660', '#7a5c74', '#9a7a8a']
BGR = ['#0b0610', '#140a16', '#1e0e1c', '#2c1422', '#3e1a28', '#54222c', '#6e2c2e', '#8e3a30', '#b45032', '#d87038', '#f0a048', '#fcd070']
PX0, PY0, PX1, PY1 = 7, 7, 88, 136   # picture window


def scale_tex(sx, sy):
    col = np.floor(XX / sx)
    yy = YY + (col % 2) * sy / 2
    lx = (XX % sx) / sx; ly = (yy % sy) / sy
    d = ly + 0.45 * (2 * lx - 1) ** 2
    return (d > 0.92).astype(float), ((ly < 0.3) & (np.abs(2 * lx - 1) < .45)).astype(float)


def background():
    o = Obj()
    y, x = YY + .5, XX + .5
    rng = np.random.RandomState(11)
    n = ndimage.gaussian_filter(rng.randn(H, W), 1.2); n /= np.abs(n).max()
    u = x * 0.05 + 2.4 * np.sin(y * 0.045 + .7) + 1.2 * np.sin(x * 0.04 - y * 0.05)
    wave = np.sin(u * 1.8 + 0.8 * np.sin(y * 0.09))
    g1 = np.clip(1 - np.hypot(x - 74, y - 34) / 46, 0, 1) ** 1.4
    g2 = np.clip(1 - np.hypot(x - 46, y - 118) / 70, 0, 1) ** 1.2
    t = 0.05 + 0.5 * g1 + 0.42 * g2 + 0.12 * wave + 0.05 * n
    o.a[...] = np.array([C(c) for c in BGR])[np.clip((t * len(BGR)).astype(int), 0, len(BGR) - 1)]
    o.fill((wave > .94) & (g1 + g2 > .25) & (g1 + g2 < .7), '#a04030')
    # smoke billows (left, behind snout and above hoard)
    sm = Obj()
    for cx, cy, r in ((10, 74, 9), (20, 80, 8), (6, 86, 7), (30, 84, 7), (14, 66, 6), (40, 82, 6), (86, 84, 8), (92, 76, 6), (78, 88, 6)):
        m = mcircle(cx, cy, r)
        sm.tone(m & ~sm.mask(), SMOKE, t_sphere(cx - 1, cy - 2, r + 1) * .95)
    sm.rim('#f08040', .35, 'tr')
    o.put(sm)
    # lightning
    li = Obj()
    for start, steps, seed in (((14, 8), 11, 1), ((30, 7), 7, 4), ((82, 104), 0, 0)):
        if steps == 0:
            continue
        r2 = np.random.RandomState(seed)
        x0, y0 = start; pts = [(x0, y0)]
        for _ in range(steps):
            x0 += r2.randint(-3, 4); y0 += r2.randint(2, 5); pts.append((x0, y0))
        core = mline(pts)
        halo = ndimage.binary_dilation(core, iterations=1) & ~core
        li.fill(halo, '#c86a30'); li.fill(core, '#ffe890')
        bx, by = pts[len(pts) // 2]
        li.fill(mline([(bx, by), (bx + 5, by + 3), (bx + 7, by + 8)]), '#f8c060')
    o.put(li)
    return o


def hoard():
    o = Obj()
    mound = mpoly([(6, 140), (6, 104), (14, 96), (28, 91), (44, 89), (60, 91), (74, 95), (90, 101), (90, 140)])
    o.tone(mound, 'gold', t_pillow(mound, 8) * .5)
    rng = np.random.RandomState(5)
    coins = []
    for _ in range(420):
        x = rng.uniform(2, 94); y = rng.uniform(86, 140)
        coins.append((y, x))
    for y, x in sorted(coins):
        w = 3.5 + (y - 86) / 54 * 5 + rng.uniform(-.8, .8)
        yy, xx = int(y), int(x)
        if not mound[min(H - 1, yy + 1), min(W - 1, int(x + w / 2))]:
            continue
        hgt = max(2, int(w * .45))
        m = mell(xx, yy, xx + int(w), yy + hgt)
        tp = 0.35 + 0.5 * np.clip(1 - np.hypot(x - 46, y - 92) / 60, 0, 1) + rng.uniform(-.08, .08)
        t = np.full((H, W), tp)
        t = t + .18 * (YI == yy + 1) - .22 * (YI >= yy + hgt) - .1 * ((XI == xx) | (XI == xx + int(w)))
        o.tone(m, 'gold', t, tex=0.04)
        if rng.rand() < .08:
            o.px(xx + 1, yy + 1, '#ffffff')
    for cx, cy, r in ((34, 112, 3.5), (58, 122, 4), (16, 126, 4.5), (78, 128, 4.5), (46, 100, 3)):
        o.fill(mcircle(cx, cy, r + .5), R['gold'][2])
        o.fill(mcircle(cx - .5, cy - .5, r - .5), R['gold'][3])
        o.fill(mcircle(cx, cy, r - 1.3) & ~mcircle(cx, cy, r - 2.3), R['gold'][1])
        o.px(int(cx - r / 2), int(cy - r / 2), R['gold'][4])
    # goblet
    g = Obj()
    bowl = mpoly([(11, 92), (27, 92), (25, 99), (21, 103), (17, 103), (13, 99)])
    g.tone(bowl, 'gold', t_cylv(18, 9) * .95)
    g.tone(mell(11, 90, 27, 94), 'gold', t_cylv(18, 9) + .1)
    g.fill(mell(13, 91, 25, 93), R['blood'][2]); g.px(15, 91, R['blood'][4])
    g.tone(mrect(18, 103, 20, 108), 'gold', t_cylv(19, 2))
    g.tone(mpoly([(15, 110), (23, 110), (21, 107), (17, 107)]), 'gold', .7)
    g.fill(mpoly([(19, 95), (21, 97), (19, 99), (17, 97)]), R['red'][3]); g.px(18, 96, R['red'][4])
    g.outline()
    o.put(g)
    # crown
    c = Obj()
    band = mrect(64, 102, 84, 107)
    c.tone(band, 'gold', t_cylh(104.5, 3.5))
    for x in (64, 70, 76, 82):
        c.tone(mpoly([(x, 102), (x + 2, 95), (x + 4, 102)]), 'gold', t_pillow(mpoly([(x, 102), (x + 2, 95), (x + 4, 102)]), 1.5))
        c.fill(mcircle(x + 2.5, 95, 1.1), R['gold'][4])
    for x, rp in ((67, 'red'), (73, 'blue'), (79, 'emerald')):
        c.fill(mrect(x, 104, x + 2, 105), R[rp][2]); c.px(x, 104, R[rp][4])
    c.outline()
    o.put(c)
    gm = Obj()
    for x, y, rp in ((40, 106, 'red'), (62, 112, 'emerald'), (26, 118, 'blue'), (86, 116, 'red'), (50, 130, 'purple')):
        m = mpoly([(x, y - 3), (x + 3, y), (x, y + 3), (x - 3, y)])
        gm.fill(m, R[rp][2]); gm.fill(m & (XX < x) & (YY < y + 1), R[rp][3]); gm.fill(m & (XX >= x) & (YY > y), R[rp][1]); gm.px(x - 1, y - 1, R[rp][4])
    gm.outline()
    o.put(gm)
    o.outline()
    return o


def tube(path, w0, w1):
    """nearest-point field for a thick curved tube: returns mask, t, signed distance (normalised), normals"""
    P = np.array(path); n = len(P)
    tang = np.gradient(P, axis=0); tang /= np.linalg.norm(tang, axis=1)[:, None]
    nor = np.stack([-tang[:, 1], tang[:, 0]], 1)
    px, py = XX + .5, YY + .5
    d2 = (px[None] - P[:, 0, None, None]) ** 2 + (py[None] - P[:, 1, None, None]) ** 2
    idx = np.argmin(d2, 0); d = np.sqrt(np.min(d2, 0))
    t = idx / (n - 1)
    w = (w0 + (w1 - w0) * t) / 2
    sd = (px - P[idx, 0]) * nor[idx, 0] + (py - P[idx, 1]) * nor[idx, 1]
    return d <= w, t, np.clip(sd / w, -1, 1), nor[idx]


def dragon():
    o = Obj()
    ed, hl = scale_tex(5, 4)
    ed2, hl2 = scale_tex(3, 3)

    def horn(p, w0, k):
        pts = cubic(*p, 30)
        h = Obj(); h.stroke(pts, w0, .8, '#ffffff'); hm = h.mask()
        o.tone(hm, 'horn', t_pillow(hm, 3) * k)
        for i in range(4, 26, 4):
            x, y = pts[i]; rr = (w0 * (1 - i / 30)) / 2
            o.fill(mcircle(x + .8, y + .5, rr + .3) & hm & ~mcircle(x - .5, y - .8, rr), R['horn'][1])

    def spike(p, w, ramp='horn', k=.9):
        sp = Obj(); sp.stroke(cubic(*p, 16), w, .5, '#ffffff'); m = sp.mask()
        o.tone(m, ramp, t_pillow(m, 1.5) * k)

    # ---- neck: enters from the right, arcs over and turns into the head
    path = cubic((100, 116), (99, 64), (86, 28), (52, 34), 90)
    nm, nt, u, nor = tube(path, 24, 19)
    # back frill on the outer side of the arc
    for i in range(10, 80, 9):
        (x, y) = path[i]; nx, ny = -(path[i + 1][1] - path[i - 1][1]), path[i + 1][0] - path[i - 1][0]
        L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
        w = (24 + (19 - 24) * i / 89) / 2
        bx, by = x + nx * w, y + ny * w
        tip = (bx + nx * 9 + (path[i + 1][0] - x) * 2, by + ny * 9 + (path[i + 1][1] - y) * 2)
        fin = mpoly([(bx + (path[i - 4][0] - x), by + (path[i - 4][1] - y)), tip, (bx + (path[i + 4][0] - x), by + (path[i + 4][1] - y))], smooth=False)
        o.tone(fin, 'red', t_pillow(fin, 2) * .55)
        o.fill(mline([(bx, by), tip]) & fin, R['horn'][2])
    nz = np.sqrt(1 - u * u)
    o.tone(nm, 'red', lit(u * nor[..., 0], u * nor[..., 1], nz) * .78 - .22 * ed + .08 * hl)
    belly = nm & (u < -.3)
    o.tone(belly, 'paper', lit(u * nor[..., 0], u * nor[..., 1], nz) * .85)
    plates = belly & ((nt * 90) % 5 < 1)
    o.fill(plates, R['paper'][0])
    o.fill(np.roll(plates, -1, 0) & belly & ~plates, R['paper'][3])
    for pts in ([(98, 92), (96, 80), (98, 70)], [(92, 52), (88, 44), (90, 36)], [(80, 30), (74, 31), (70, 35)]):
        core = mline(pts); halo = ndimage.binary_dilation(core) & ~core & nm & ~belly
        o.fill(halo, R['flame'][1]); o.fill(core & nm, R['flame'][3]); o.px(*pts[1], R['flame'][4])

    D = -4
    def P(pts):
        return [(x, y + D) for x, y in pts]

    # ---- horns (behind head)
    horn(tuple(P([(27, 27), (20, 14), (14, 9), (8, 8)])), 7, .88)
    horn(tuple(P([(60, 27), (68, 14), (77, 9), (86, 8)])), 8, .95)

    # ---- long lower jaw dropped open, facing the viewer
    jaw = mpoly(P([(25, 66), (31, 64), (53, 64), (59, 66), (60, 78), (56, 88), (48, 94), (36, 94), (28, 88), (24, 78)]))
    o.tone(jaw, 'red', t_pillow(jaw, 5) * .72 - .18 * ed2)
    o.tone(jaw & (YY > 86 + D), 'paper', t_pillow(jaw, 5) * .75)
    mouth = mpoly(P([(32, 65), (52, 65), (56, 73), (54, 83), (48, 89), (36, 89), (30, 83), (28, 73)]))
    o.fill(mouth, '#24060c')
    o.fill(mouth & (np.hypot(XX - 42, YY - (74 + D)) < 7), '#6a1810')
    o.fill(mouth & (np.hypot(XX - 42, YY - (73 + D)) < 3.5), '#d0581e')
    o.fill(mouth & (np.hypot(XX - 42, YY - (73 + D)) < 1.6), '#ffc860')
    tongue = mpoly(P([(34, 84), (42, 80), (50, 84), (47, 88), (37, 88)]))
    o.tone(tongue, 'red', t_pillow(tongue, 2) * .9)
    o.fill(mline(P([(42, 82), (42, 87)])) & tongue, R['red'][1])
    for (bx, by), l, ang in (((29, 78), 8, .1), ((31, 84), 5, .2), ((35, 88), 4, .1), ((40, 89), 4, 0), ((45, 89), 4, 0), ((50, 88), 4, -.1), ((53, 84), 5, -.2), ((55, 78), 8, -.1)):
        by += D
        tm = mpoly([(bx - 1.8, by + 1), (bx + 1.8, by + 1), (bx + ang * l * 3, by - l)], smooth=False)
        o.tone(tm, 'bone', t_cylv(bx, 2) + .1, tex=.03)

    # ---- face: wide skull, long snout tapering down toward the viewer
    head = mpoly(P([(30, 22), (44, 19), (58, 22), (66, 30), (68, 40), (64, 48), (57, 55), (54, 62), (51, 66), (42, 68), (33, 66), (30, 62), (27, 55), (20, 48), (17, 40), (21, 30)]))
    o.tone(head, 'red', t_pillow(head, 8) * .76 - .2 * ed2 + .07 * hl2)
    o.fill(mline(P([(44, 24), (43, 36), (42, 48), (42, 60)])) & head, R['red'][4])
    o.fill(mline(P([(45, 26), (44, 38), (43, 50)])) & head, R['red'][3])
    for pts in (P([(30, 50), (34, 58), (33, 64)]), P([(55, 50), (51, 58), (51, 64)]), P([(36, 46), (40, 52)]), P([(50, 46), (46, 52)])):
        o.fill(mline(pts) & head, R['red'][1])
    for y in (54, 58):
        o.fill(mline(P([(38, y), (40, y - 1)])) | mline(P([(45, y - 1), (47, y)])), R['red'][1])
    o.fill(mpoly(P([(35, 62), (38, 60), (40, 62), (37, 63)]), smooth=False), '#1a0408')
    o.fill(mpoly(P([(44, 62), (47, 60), (49, 62), (46, 63)]), smooth=False), '#1a0408')
    for x, l in ((33, 8), (36, 4), (39, 5), (42, 4), (45, 5), (48, 4), (51, 8)):
        top = 65 + D
        tm = mpoly([(x - 1.6, top), (x + 1.6, top), (x + (x - 42) * .08, top + l)], smooth=False)
        o.tone(tm, 'bone', t_cylv(x, 2) + .12, tex=.03)
    spike(tuple(P([(42, 50), (41, 46), (42, 43), (43, 40)])), 3.4)
    for p in (P([(36, 22), (35, 17), (37, 13), (39, 10)]), P([(48, 21), (50, 16), (52, 13), (54, 10)])):
        spike(tuple(p), 3)
    # angry brows + eyes looking straight at the viewer
    lb = mpoly(P([(20, 34), (27, 31), (36, 34), (39, 39), (33, 39), (24, 38)]))
    rb = mpoly(P([(66, 34), (59, 31), (50, 34), (47, 39), (53, 39), (62, 38)]))
    for m in (lb, rb):
        o.tone(m, 'red', t_pillow(m, 2.5) * .55 - .1 * ed2)
    for ex, ey, r in ((30, 42, 7), (56, 42, 7)):
        gl = (np.hypot(XX + .5 - ex, YY + .5 - ey - D) < r) & head & ~lb & ~rb
        a = o.a[..., :3].astype(float); a[gl] = a[gl] * .62 + C('#ff9a3c')[:3] * .38; o.a[..., :3] = a.astype(np.uint8)
    for ex, ey, hw, hh, sk in ((30, 42, 5.5, 2.4, -.35), (56, 42, 6, 2.6, .35)):
        ey += D
        uu = (XX + .5 - ex) / hw
        eye = (np.abs(YY + .5 - ey + sk * (XX + .5 - ex)) <= hh * (1 - uu * uu)) & (np.abs(uu) < 1)
        o.tone(eye, 'flame', .3 + t_radial(ex, ey, hw) * 1.1, tex=0)
        vv = (YY + .5 - ey) / hh
        o.fill(eye & (np.abs(XX + .5 - ex) <= .55 * (1 - np.clip(vv * vv, 0, 1)) + .3), '#100306')
        o.fill(eye & ~np.roll(eye, 1, 0), R['red'][0])
    o.px(28, 41 + D, '#ffffff'); o.px(54, 41 + D, '#ffffff')
    # cheek frills
    for p, w in ((P([(20, 44), (15, 45), (11, 47), (8, 50)]), 4), (P([(24, 54), (19, 57), (16, 60), (13, 64)]), 3.6),
                 (P([(66, 44), (71, 45), (75, 47), (78, 50)]), 4), (P([(60, 54), (65, 57), (68, 60), (71, 64)]), 3.6),
                 (P([(26, 76), (21, 78), (18, 80), (15, 83)]), 3), (P([(58, 76), (63, 78), (66, 80), (69, 83)]), 3)):
        spike(tuple(p), w, k=.8)
    o.rim('#ff8040', .55, 'tr')
    o.outline()
    return o


def pillar():
    set_zoom(1.0, 3)
    o = Obj()
    m = mpoly([(74, 0), (97, 0), (97, 144), (76, 144), (72, 118), (75, 92), (71, 66), (74, 40), (71, 18)])
    rk = ['#0c0a12', '#16131e', '#221d2c', '#30283a', '#41364a', '#56475a', '#6e5a6a']
    o.tone(m, rk, t_pillow(m, 6) * .9)
    for y in (30, 58, 84, 112, 132):
        o.fill(mline([(70, y), (97, y + 2)]) & m, rk[0]); o.fill(mline([(70, y + 1), (97, y + 3)]) & m, rk[5])
    for pts in ([(82, 22), (86, 30), (84, 38)], [(80, 70), (85, 76), (88, 88)], [(83, 104), (86, 112)], [(81, 50), (84, 54)]):
        o.fill(mline(pts) & m, rk[0])
        o.fill(mline([(x - 1, y) for x, y in pts]) & m, rk[4])
    for x, y in ((80, 44), (81, 45), (79, 64), (80, 65), (81, 96)):
        o.px(x, y, R['moss'][2]); o.px(x + 1, y, R['moss'][3])
    o.rim('#ff7038', .55, 'l')
    o.outline()
    return o


def fx():
    o = Obj()
    sm = Obj()
    o.put(sm)
    rng = np.random.RandomState(8)
    for _ in range(26):
        x, y = rng.randint(PX0 + 1, PX1), rng.randint(PY0 + 1, PY1)
        o.px(x, y, '#ffd080' if rng.rand() < .4 else '#f07838')
        if rng.rand() < .25:
            o.px(x + 1, y, '#f07838'); o.px(x, y + 1, '#c04a28')
    for x, y, k in ((32, 96, 2), (70, 92, 1), (22, 116, 1), (60, 108, 2), (82, 122, 1), (12, 102, 1)):
        o.px(x, y, '#ffffff')
        for d in range(1, k + 1):
            for dx, dy in ((d, 0), (-d, 0), (0, d), (0, -d)):
                o.px(x + dx, y + dy, '#fff0a0' if d == 1 else '#e8b43a')
    return o


def frame(o):
    f = np.zeros((H, W, 4), np.uint8)
    Rr = lambda x0, y0, x1, y1: (PX >= x0) & (PX <= x1) & (PY >= y0) & (PY <= y1)
    win = Rr(PX0, PY0, PX1, PY1)
    f[~win] = C('#3a2a1c')
    band = ~win & Rr(1, 1, W - 2, H - 2)
    shade = np.where((PX + PY) % 6 == 0, 1, 0)
    f[band & ((PX <= 2) | (PY <= 2))] = C('#a07c48')
    f[band & ((PX >= W - 3) | (PY >= H - 3))] = C('#2a1c12')
    knot = band & (PX >= 3) & (PX <= W - 4) & (PY >= 3) & (PY <= H - 4) & (((PX + PY) % 8) < 2)
    f[knot] = C('#6a5032')
    f[knot & (((PX + PY) % 8) == 0)] = C('#b8925a')
    f[~Rr(1, 1, W - 2, H - 2)] = C('#07050a')
    f[Rr(PX0 - 1, PY0 - 1, PX1 + 1, PY1 + 1) & ~win] = C('#d0a858')
    f[Rr(PX0 - 2, PY0 - 2, PX1 + 2, PY1 + 2) & ~Rr(PX0 - 1, PY0 - 1, PX1 + 1, PY1 + 1)] = C('#07050a')
    for x, y in ((0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)):
        f[y, x] = 0
    m = f[..., 3] > 0
    o.a[m] = f[m]
    # corner medallions + top gem
    for cx, cy in ((6.5, 6.5), (W - 6.5, 6.5), (6.5, H - 6.5), (W - 6.5, H - 6.5)):
        d = np.hypot(PX + .5 - cx, PY + .5 - cy)
        o.a[d <= 6] = C('#07050a')
        o.a[d <= 5] = C('#8a6a3e'); o.a[(d <= 5) & (PX + PY < cx + cy - 2)] = C('#c09a5c')
        o.a[d <= 3.6] = C('#2a1a12')
        o.a[d <= 2.6] = C('#9a1c2c'); o.a[(d <= 2.6) & (PX + .5 < cx) & (PY + .5 < cy)] = C('#e8503c')
        o.a[int(cy - 2), int(cx - 1)] = C('#ffd0b0')
    for cx, cy in ((W / 2, 3.5), (W / 2, H - 3.5), (3.5, H / 2), (W - 3.5, H / 2)):
        d = np.abs(PX + .5 - cx) + np.abs(PY + .5 - cy)
        o.a[d <= 4.5] = C('#07050a'); o.a[d <= 3.5] = C('#c09a5c'); o.a[d <= 2] = C('#e8b43a'); o.a[d <= .8] = C('#fff0a0')
    for x, y in ((0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)):
        o.a[y, x] = 0
    return o


def build():
    sc = background()
    sc.put(dragon())
    sc.put(hoard())
    sc.put(fx())
    # vignette inside picture
    r = np.hypot((PX - 47.5) / 48, (PY - 71.5) / 72)
    a = sc.a[..., :3].astype(float); a[r > .86] *= .8; a[r > .98] *= .75; sc.a[..., :3] = a.astype(np.uint8)
    return frame(sc)


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    im = Image.fromarray(build().a, 'RGBA')
    im.save(os.path.join(here, 'cards', 'dragon_card.png'))
    im.resize((W * 4, H * 4), Image.NEAREST).save(os.path.join(here, 'cards', 'dragon_card_x4.png'))
    print(im.size)
