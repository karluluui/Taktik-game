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


def dragon():
    o = Obj()
    # neck (behind)
    neck = mpoly([(74, 30), (90, 24), (98, 40), (98, 104), (82, 100), (74, 86), (76, 70), (84, 58)])
    ed, hl = scale_tex(5, 4)
    o.tone(neck, 'red', t_pillow(neck, 10) * .62 - .2 * ed + .08 * hl)
    # horns (behind head)
    for p, w0 in ((((66, 28), (72, 14), (80, 9), (88, 10)), 9), (((78, 32), (86, 24), (90, 18), (86, 12)), 6)):
        pts = cubic(*p, 30)
        h = Obj(); h.stroke(pts, w0, .8, R['bone'][3]); hm = h.mask()
        o.tone(hm, 'horn', t_pillow(hm, 3) * .95)
        for i in range(3, 27, 4):
            x, y = pts[i]; o.fill(mcircle(x, y, (w0 * (1 - i / 30)) / 2 + .2) & hm & ~mcircle(x - 1, y - 1, (w0 * (1 - i / 30)) / 2), R['horn'][1])
    # jaw (lower) + mouth
    mouth = mpoly([(15, 60), (70, 62), (82, 72), (19, 74)], smooth=False)
    o.fill(mouth, '#2a0810')
    o.fill(mouth & (XX > 40), '#5a1414'); o.fill(mouth & (XX > 60), '#b03a1c')
    jaw = mpoly([(20, 72), (32, 72), (46, 72), (60, 73), (72, 73), (84, 70), (88, 78), (74, 87), (58, 85), (44, 82), (32, 80), (22, 77)])
    o.tone(jaw, 'red', t_pillow(jaw, 4) * .7 - .2 * ed)
    o.fill(mline([(24, 79), (40, 81), (60, 83)]) & jaw, R['red'][1])
    for x, l in ((25, 6), (36, 5), (48, 6), (60, 4)):
        o.tone(mpoly([(x, 73), (x + 4, 73), (x + 2, 73 - l)], smooth=False), 'bone', .8)
    # head
    head = mpoly([(86, 28), (74, 23), (64, 24), (54, 29), (42, 36), (30, 43), (20, 48), (13, 52), (10, 57), (13, 61), (22, 62), (34, 61), (46, 60), (58, 61), (68, 64), (78, 66), (88, 60), (93, 46)])
    ed2, hl2 = scale_tex(4, 3)
    o.tone(head, 'red', t_pillow(head, 9) * .72 - .2 * ed2 + .07 * hl2)
    for x, l in ((19, 6), (29, 9), (41, 6), (53, 7), (63, 4)):
        tm = mpoly([(x, 60), (x + 4.5, 60), (x + 2, 60 + l)], smooth=False)
        o.tone(tm, 'bone', t_cylv(x + 2, 3) + .12)
    # cheek plates + nose ridge
    for pts in ([(66, 50), (72, 56), (74, 63)], [(44, 50), (54, 54), (64, 58)], [(28, 52), (38, 55), (48, 57)]):
        o.fill(mline(pts) & head, R['red'][0])
        o.fill(mline([(x, y - 1) for x, y in pts]) & head, R['red'][3])
    o.fill(mline([(14, 53), (26, 46), (40, 38), (52, 32)]) & head, R['red'][4])
    for i, (x, y) in enumerate([(22, 47), (29, 43), (36, 39), (43, 35)]):
        o.tone(mpoly([(x - 2, y + 1), (x + 2, y), (x - 1, y - 3 - i % 2)], smooth=False), 'horn', .7)
    o.fill(mline([(13, 61), (68, 63)]) & ~o.mask(), R['red'][0])
    # brow ridge + spikes
    brow = mpoly([(46, 36), (54, 30), (66, 27), (78, 29), (75, 37), (63, 39), (52, 41)])
    o.tone(brow, 'red', t_pillow(brow, 3) * .5 - .1 * ed2)
    for p in (((56, 31), (57, 24), (61, 19), (63, 15)), ((49, 35), (47, 29), (48, 25), (46, 21)), ((15, 52), (13, 47), (15, 43), (14, 39))):
        sp = Obj(); sp.stroke(cubic(*p, 16), 3.5, .5, R['bone'][3]); m = sp.mask()
        o.tone(m, 'horn', t_pillow(m, 1.5) * .95)
    for p in (((84, 62), (90, 64), (94, 68), (97, 72)), ((80, 74), (86, 80), (89, 86), (91, 91))):
        sp = Obj(); sp.stroke(cubic(*p, 16), 4.5, .8, R['red'][2]); m = sp.mask()
        o.tone(m, 'red', t_pillow(m, 2) * .55)
    # nostril
    o.fill(mpoly([(15, 55), (20, 53), (21, 55), (17, 56)], smooth=False), '#1a0408')
    # molten veins
    for pts in ([(78, 44), (82, 50), (80, 56), (85, 62)], [(86, 40), (90, 48), (88, 58)], [(40, 76), (50, 78), (56, 77), (66, 80)], [(30, 50), (36, 48), (42, 49)], [(84, 74), (88, 84), (86, 92)]):
        core = mline(pts)
        halo = ndimage.binary_dilation(core) & ~core & o.mask()
        o.fill(halo, R['flame'][1]); o.fill(core, R['flame'][3])
        o.px(*pts[1], R['flame'][4])
    # eye glow on surrounding scales
    gl = (np.hypot(XX + .5 - 60, YY + .5 - 45) < 9) & head
    a = o.a[..., :3].astype(float); a[gl] = a[gl] * .6 + C('#ff9a3c')[:3] * .4; o.a[..., :3] = a.astype(np.uint8)
    # eye
    cx, cy = 60, 45
    uu = (XX + .5 - cx) / 9
    eye = (np.abs(YY + .5 - cy - .3 * (XX + .5 - cx)) <= 3.8 * (1 - uu * uu)) & (np.abs(uu) < 1)
    o.tone(eye, 'flame', .3 + t_radial(cx, cy, 8) * 1.1, tex=0)
    vv = (YY + .5 - cy) / 4
    o.fill(eye & (np.abs(XX + .5 - cx - .3 * (YY + .5 - cy)) <= .9 * (1 - vv * vv) + .2), '#100306')
    o.fill(eye & ~np.roll(eye, 1, 0), R['flame'][0])
    o.px(56, 43, '#ffffff'); o.px(57, 43, R['flame'][4])
    o.rim('#ff8040', .55, 'tr')
    o.outline()
    return o


def fx():
    o = Obj()
    sm = Obj()
    sm.stroke(cubic((16, 54), (10, 48), (16, 42), (8, 34), 20), 2.4, .5, SMOKE[4])
    sm.stroke(cubic((18, 55), (22, 50), (18, 46), (22, 40), 16), 1.6, .4, SMOKE[3])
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
