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
    ed, hl = scale_tex(5, 4)
    ed2, hl2 = scale_tex(3, 3)
    # far horn (behind skull)
    def horn(p, w0, k):
        pts = cubic(*p, 30)
        h = Obj(); h.stroke(pts, w0, .8, '#ffffff'); hm = h.mask()
        o.tone(hm, 'horn', t_pillow(hm, 3) * k)
        for i in range(4, 26, 4):
            x, y = pts[i]; rr = (w0 * (1 - i / 30)) / 2
            o.fill(mcircle(x + .8, y + .5, rr + .3) & hm & ~mcircle(x - .5, y - .8, rr), R['horn'][1])
    horn(((54, 26), (52, 15), (58, 8), (68, 4)), 6, .7)
    # neck with back frill
    back = [(78, 32), (84, 40), (88, 52), (90, 66), (91, 82), (92, 98)]
    for i in range(len(back) - 1):
        (x0, y0), (x1, y1) = back[i], back[i + 1]
        tip = (x1 + 9, y0 - 3)
        fin = mpoly([(x0 - 2, y0), tip, (x1 - 2, y1)], smooth=False)
        o.tone(fin, 'red', t_pillow(fin, 2) * .55)
        o.fill(mline([((x0 + x1) / 2 - 2, (y0 + y1) / 2), tip]) & fin, R['horn'][2])
    neck = mpoly([(64, 30), (78, 30), (86, 40), (90, 56), (92, 76), (94, 104), (74, 104), (70, 88), (64, 74), (58, 64)])
    o.tone(neck, 'red', t_pillow(neck, 9) * .66 - .22 * ed + .08 * hl)
    belly = mpoly([(57, 64), (64, 64), (70, 76), (76, 92), (80, 104), (68, 104), (64, 88), (60, 76)])
    o.tone(belly, 'paper', t_pillow(belly, 3) * .7)
    for y in range(66, 104, 4):
        pl = mline([(56, y), (82, y + 3)]) & belly
        o.fill(pl, R['paper'][0]); o.fill(np.roll(pl, 1, 0) & belly, R['paper'][3])
    # molten veins on neck
    for pts in ([(78, 46), (82, 54), (80, 62), (85, 70)], [(86, 60), (88, 72), (86, 84)], [(74, 80), (78, 90), (76, 98)]):
        core = mline(pts)
        halo = ndimage.binary_dilation(core) & ~core & o.mask()
        o.fill(halo, R['flame'][1]); o.fill(core, R['flame'][3]); o.px(*pts[1], R['flame'][4])
    o.rim('#ff8040', .5, 'tr'); o.outline()
    neck_layer = o
    o = Obj()
    # lower jaw (open, angled down)
    jaw = mpoly([(53, 61), (46, 67), (36, 73), (27, 77), (20, 79), (18, 83), (24, 86), (34, 84), (44, 79), (54, 73), (62, 67), (64, 62)])
    o.tone(jaw, 'red', t_pillow(jaw, 4) * .7 - .18 * ed2)
    o.fill(mline([(24, 84), (36, 81), (50, 75), (60, 68)]) & jaw, R['paper'][1])
    o.fill(mline([(24, 85), (36, 82), (50, 76)]) & jaw, R['paper'][2])
    # mouth interior + tongue + fire glow
    mouth = mpoly([(15, 57), (34, 61), (53, 62), (46, 67), (30, 75), (20, 78)], smooth=False)
    o.fill(mouth, '#24060c')
    o.fill(mouth & (np.hypot(XX - 46, YY - 64) < 8), '#6a1810')
    o.fill(mouth & (np.hypot(XX - 49, YY - 63) < 4), '#c8481c')
    o.stroke(cubic((47, 66), (40, 69), (33, 70), (27, 74), 14), 4, 2, R['red'][2])
    o.fill(mline([(44, 66), (36, 69), (29, 72)]) & mouth, R['red'][3])
    # lower teeth (point up/right)
    for t_, l in ((.08, 7), (.28, 4), (.45, 5), (.62, 4), (.8, 3)):
        bx, by = 21 + (52 - 21) * t_, 78 + (63 - 78) * t_
        tm = mpoly([(bx - 1.8, by + 1), (bx + 1.8, by - .6), (bx + .8, by - l)], smooth=False)
        o.tone(tm, 'bone', t_cylv(bx, 2) + .1, tex=.03)
    # upper head
    head = mpoly([(64, 22), (56, 24), (48, 29), (40, 35), (30, 39), (20, 42), (13, 45), (9, 49), (10, 54), (15, 57), (24, 59), (34, 61), (44, 62), (53, 61), (60, 63), (68, 60), (74, 50), (74, 38), (70, 28)])
    o.tone(head, 'red', t_pillow(head, 8) * .74 - .2 * ed2 + .07 * hl2)
    # planes: snout ridge, cheek crease, lip
    o.fill(mline([(12, 47), (22, 42), (32, 38), (42, 33), (50, 28)]) & head, R['red'][4])
    for pts in ([(30, 50), (40, 52), (52, 54), (62, 52)], [(56, 44), (62, 48), (66, 56)], [(18, 53), (26, 55)]):
        o.fill(mline(pts) & head, R['red'][0]); o.fill(mline([(x, y + 1) for x, y in pts]) & head, R['red'][3])
    # upper teeth (point down)
    for x, l in ((17, 4), (22, 8), (28, 4), (34, 5), (40, 7), (46, 4)):
        top = 57.5 + (x - 15) * (61.5 - 57.5) / 38
        tm = mpoly([(x - 1.8, top - .5), (x + 1.8, top), (x + .3, top + l)], smooth=False)
        o.tone(tm, 'bone', t_cylv(x, 2) + .12, tex=.03)
    # nostril + nose horn
    o.fill(mpoly([(11, 50), (15, 48), (16, 50), (13, 51)], smooth=False), '#1a0408')
    for p, w in ((((17, 45), (16, 40), (18, 36), (22, 33)), 4.2), (((27, 41), (27, 37), (29, 35), (31, 33)), 2.6), (((36, 37), (36, 33), (38, 31), (40, 29)), 2.4)):
        sp = Obj(); sp.stroke(cubic(*p, 16), w, .4, '#ffffff'); m = sp.mask()
        o.tone(m, 'horn', t_pillow(m, 1.5) + .05)
    # brow ridge (angry, overhanging)
    brow = mpoly([(38, 36), (46, 30), (56, 27), (66, 28), (68, 33), (58, 36), (48, 39), (41, 40)])
    o.tone(brow, 'red', t_pillow(brow, 3) * .55 - .1 * ed2)
    o.fill(mline([(41, 40), (49, 39), (58, 37)]), R['red'][0])
    for x, y in ((50, 34), (57, 32), (63, 31)):
        o.fill(mline([(x, y), (x + 3, y - 1)]), R['red'][1])
    # eye glow + eye
    gl = (np.hypot(XX + .5 - 52, YY + .5 - 43) < 8) & head & ~brow
    a = o.a[..., :3].astype(float); a[gl] = a[gl] * .62 + C('#ff9a3c')[:3] * .38; o.a[..., :3] = a.astype(np.uint8)
    cx, cy = 52, 43
    uu = (XX + .5 - cx) / 7
    eye = (np.abs(YY + .5 - cy + .35 * (XX + .5 - cx)) <= 2.9 * (1 - uu * uu)) & (np.abs(uu) < 1)
    o.tone(eye, 'flame', .3 + t_radial(cx + 1, cy, 6) * 1.1, tex=0)
    vv = (YY + .5 - cy) / 3
    o.fill(eye & (np.abs(XX + .5 - cx - 1) <= .7 * (1 - vv * vv) + .3), '#100306')
    o.fill(eye & ~np.roll(eye, 1, 0), R['red'][0])
    o.px(49, 43, '#ffffff')
    # near horn + cheek / chin spikes
    horn(((62, 24), (66, 12), (76, 6), (87, 5)), 8, .95)
    for p, w in ((((70, 54), (74, 54), (77, 55), (80, 57)), 4.5), (((66, 62), (69, 65), (71, 68), (73, 71)), 4), (((22, 85), (20, 88), (19, 90), (17, 92)), 3), (((70, 42), (74, 40), (77, 40), (80, 41)), 3.5)):
        sp = Obj(); sp.stroke(cubic(*p, 16), w, .6, '#ffffff'); m = sp.mask()
        o.tone(m, 'horn', t_pillow(m, 1.5) * .75)
    o.rim('#ff8040', .55, 'tr')
    o.outline()
    return neck_layer, o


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
    sm.stroke(cubic((11, 50), (6, 44), (12, 38), (8, 28), 20), 2.4, .5, SMOKE[4])
    sm.stroke(cubic((13, 49), (16, 44), (12, 40), (15, 34), 16), 1.6, .4, SMOKE[3])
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
    set_zoom(1.0, 3, 72, 46, 15)   # head cocked, peeking round the rock
    neck, head = dragon()
    sc.put(neck)
    sc.put(pillar())
    set_zoom(1.0, 3, 72, 46, 15)
    sc.put(head)
    set_zoom(1.0, 3)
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
