"""Detailliert neu gezeichnete Karten (96x144) im Niveau der Drachenkarte."""
import os, sys
from cards import *            # engine_card, Hintergrund-Helfer, frame
from card_dragon import scale_tex

HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = os.path.join(HERE, 'cards')


def light(v):
    v = np.array(v, float); LIGHT[:] = v / np.linalg.norm(v)


def glow_add(o, cx, cy, r, col, k=.45, within=None):
    d = np.hypot(XX + .5 - cx, YY + .5 - cy)
    g = np.clip(1 - d / r, 0, 1)
    g = np.floor(g * 4) / 4 * k
    if within is not None:
        g = g * within
    a = o.a[..., :3].astype(float); c = C(col)[:3].astype(float)
    a = a * (1 - g[..., None]) + c * g[..., None]
    o.a[..., :3] = a.astype(np.uint8)


def flame(o, cx, base, h, w, rp, lean=0.0):
    pts = bezier((cx - w, base), (cx - w * 1.1 + lean * .3, base - h * .5), (cx + lean, base - h), 12) + \
        bezier((cx + lean, base - h), (cx + w * 1.1 + lean * .3, base - h * .5), (cx + w, base), 12)[1:]
    m = mpoly(pts + [(cx, base + w * .6)], smooth=False)
    o.tone(m, rp, .25 + t_radial(cx, base - h * .25, h * .9) * 1.1, tex=.05)
    return m


def finish(o, acc, seed, n_emb=16):
    embers(o, n_emb, seed, mix(acc, '#ffffff', .4), acc)
    vignette(o)
    return frame(o)


def save(o, name):
    Image.fromarray(o.a, 'RGBA').save(os.path.join(OUTD, name + '_card.png'))


# =============================================================== 1 SKULL
def card_skull():
    cam_id(); light([-0.5, -0.6, 0.62]); RIMMIX[0] = '#c070e0'
    P = R['purple']
    o = Obj()
    # crypt: dark wall + gothic window with cold moonlight
    o.fill(mrect(0, 0, W, H), '#0c0812')
    wall = ramp('#08060c', '#3a3048', 6)
    for y0 in range(0, 130, 8):
        off = (y0 // 8) % 2 * 7
        for x0 in range(-7 + off, W, 14):
            m = mrect(x0 + 1, y0 + 1, x0 + 12, y0 + 6)
            o.tone(m, wall, t_pillow(m, 2) * .55, tex=.25)
    win = mpoly([(36, 60), (36, 26), (40, 16), (48, 10), (56, 16), (60, 26), (60, 60)])
    o.tone(win, ramp('#1a1438', '#b8b0f0', 8), .25 + .7 * np.clip(1 - (YY - 10) / 60, 0, 1), tex=.1)
    o.fill(mrect(47, 10, 49, 60) & win, '#0a0812'); o.fill(mrect(36, 34, 60, 35) & win, '#0a0812')
    o.fill(ndimage.binary_dilation(win, iterations=2) & ~win, '#1a1424')
    rays(o, 48, 30, '#9088d0', 5, 2, 4, 90)
    floor = YY >= 112
    o.tone(floor, ramp('#08060c', '#4a3e5a', 6), .25 + .4 * np.clip((YY - 112) / 30, 0, 1), tex=.2)
    for y in (118, 126, 136):
        o.fill(mline([(0, y), (W, y + 1)]) & floor, '#06040a')
    # cobwebs
    for sx, sy, dx, dy in ((PX0, PY0, 1, 1), (PX1, PY0, -1, 1)):
        for k in range(5):
            o.fill(mline([(sx, sy), (sx + dx * 18 * math.cos(k * .35), sy + dy * 18 * math.sin(k * .35 + .05))]), '#4a4258')
        for r in (6, 11, 16):
            pts = [(sx + dx * r * math.cos(a), sy + dy * r * math.sin(a)) for a in np.linspace(0.05, 1.45, 8)]
            o.fill(mline(pts), '#3a3448')
    # candles
    for cx, h in ((14, 14), (78, 10), (85, 18)):
        wax = mrect(cx - 2, 116 - h, cx + 2, 116)
        o.tone(wax, 'paper', t_cylv(cx, 3) * .8 + .05)
        o.fill(mrect(cx - 2, 116 - h, cx - 2, 120 - h), R['paper'][4])
        o.fill(mrect(cx, 112 - h, cx, 115 - h), '#100810')
        glow_add(o, cx, 110 - h, 16, '#9a50d8', .35)
        flame(o, cx, 115 - h, 8, 2.2, ramp('#6a20a0', '#ffffff', 6), .6)
    # bones on the floor
    b = Obj()
    for p0, p1 in (((10, 128), (30, 122)), ((64, 130), (86, 124)), ((70, 120), (80, 132))):
        b.rod(p0, p1, 2.4, 'bone')
        for p in (p0, p1):
            b.tone(mcircle(p[0], p[1], 2.2), 'bone', t_sphere(p[0], p[1], 2.4) * .9)
    b.outline()
    o.put(b)
    # ghost wisps behind the skull
    w = Obj()
    for p, wd in ((((24, 110), (8, 86), (26, 62), (12, 36)), 3.4), (((72, 110), (90, 86), (70, 62), (84, 36)), 3.4),
                  (((30, 112), (22, 100), (20, 84), (14, 74)), 2.2), (((66, 112), (74, 100), (78, 84), (84, 72)), 2.2)):
        w.stroke(cubic(*p, 50), wd, .4, P[2])
        w.stroke(cubic(*p, 50)[:30], max(1, wd - 1.6), .4, P[3])
    o.put(w)
    glow_add(o, 48, 64, 40, '#7a30b0', .35)

    # ---------------- skull (3/4 front, slightly turned left)
    s = Obj()
    pit = (NOISE[0] > .55)
    cran = mpoly([(26, 52), (27, 38), (34, 26), (45, 19), (57, 19), (67, 25), (73, 36), (74, 50), (71, 62), (64, 70), (34, 70), (28, 64)])
    cheek = mpoly([(28, 60), (36, 66), (60, 66), (70, 60), (68, 74), (62, 80), (36, 80), (30, 74)])
    maxil = mpoly([(36, 74), (62, 74), (61, 84), (37, 84)], smooth=False)
    s.tone(maxil, 'bone', t_pillow(maxil, 3) * .9)
    s.tone(cheek, 'bone', .5 * t_sphere(46, 66, 22, 14) + .5 * t_pillow(cheek, 5) * .95)
    for pts in ([(29, 68), (33, 74), (37, 78)], [(70, 66), (66, 73), (62, 78)]):
        s.fill(mline(pts, 2) & cheek, R['bone'][1])
    s.tone(cran, 'bone', .55 * t_sphere(44, 40, 27, 30) + .45 * t_pillow(cran, 8) - .08 * pit)
    # temporal hollow (right side, turned away)
    tf = mpoly([(66, 44), (72, 46), (72, 58), (67, 62), (64, 54)])
    s.tone(tf, 'bone', t_pillow(tf, 3) * .55)
    # brow ridge highlight + forehead stains
    s.fill(mline([(33, 46), (40, 43), (46, 45)]) | mline([(52, 45), (58, 42), (65, 44)]), R['bone'][4])
    for x, y in ((40, 30), (58, 34), (50, 27), (62, 52)):
        s.fill(mcircle(x, y, 2.2) & cran & (NOISE[0] > 0), R['bone'][2])
    # cracks
    for pts in ([(54, 19), (53, 24), (56, 28), (54, 33), (57, 37)], [(56, 28), (61, 30)], [(30, 40), (34, 44), (33, 48)]):
        s.fill(mline(pts), R['bone'][1]); s.fill(mline([(x - 1, y) for x, y in pts]) & cran, R['bone'][4])
    # eye sockets (deep) with purple ghost fire
    for pts, cx, cy in (([(31, 50), (38, 45), (46, 47), (48, 56), (45, 63), (37, 64), (31, 59)], 40, 55),
                        ([(52, 47), (59, 44), (67, 46), (69, 55), (65, 62), (57, 63), (52, 56)], 60, 54)):
        sk = mpoly(pts)
        ring = ndimage.binary_dilation(sk, iterations=2) & ~sk & s.mask()
        s.fill(ring, R['bone'][1])
        s.fill(ring & (YY < cy - 3), R['bone'][2])
        s.fill(sk, '#0c0610')
        s.fill(mcircle(cx, cy + 1, 3.6) & sk, P[1])
        s.tone(mcircle(cx, cy + 1, 2.6) & sk, P, .5 + t_radial(cx, cy + 1, 3) * .6, tex=0)
        s.fill(mcircle(cx - .5, cy + .5, 1), '#ffffff')
    # nasal cavity
    s.fill(mpoly([(48, 64), (45, 72), (47, 74), (49, 71), (51, 74), (53, 72), (50, 64)]), '#0c0610')
    s.fill(mline([(49, 66), (49, 72)]), R['bone'][1])
    # upper teeth
    s.fill(mrect(36, 78, 62, 79), R['bone'][1])
    for i, x in enumerate(range(37, 62, 3)):
        tm = mpoly([(x, 80), (x + 2, 80), (x + 2, 84), (x + 1, 85), (x, 84)], smooth=False)
        s.tone(tm, 'bone', t_cylv(x + 1, 1.8) + .1)
        s.fill(mrect(x + 2.6, 80, x + 2.9, 84), '#2a1a22')
    # mandible (slightly open)
    mand = mpoly([(32, 76), (36, 88), (42, 96), (56, 96), (62, 88), (66, 76), (63, 76), (59, 86), (52, 90), (46, 90), (39, 86), (35, 76)])
    s.tone(mand, 'bone', t_pillow(mand, 3) * .85)
    s.fill(mrect(37, 86, 61, 88) & ~mand, '#0c0610')
    for x in range(39, 60, 3):
        tm = mrect(x, 87, x + 2, 90)
        s.tone(tm, 'bone', t_cylv(x + 1, 2))
    # purple light from the eyes onto the face
    s_m = s.mask()
    for cx, cy in ((40, 55), (60, 54)):
        glow_add(s, cx, cy, 12, '#c070e0', .4, within=s_m)
    s.rim('#c070e0', .55, 'br')
    s.outline()
    o.put(s)
    # ghost fire rising from the sockets
    f = Obj()
    for cx, cy, lean in ((40, 52, -5), (60, 51, 5)):
        flame(f, cx, cy, 16, 3.6, [P[1], P[2], P[3], P[4], '#ffffff'], lean)
    o.put(f)
    return finish(o, '#c070e0', 1, 20)



def voronoi(seeds):
    px, py = XX + .5, YY + .5
    d = np.stack([np.hypot(px - x, (py - y) * 1.25) for x, y in seeds])
    ds = np.sort(d, 0)
    return np.argmin(d, 0), ds[0], ds[1] - ds[0]


# =============================================================== 2 TURTLE (close-up, looking at you)
def card_turtle():
    cam_id(); light([-0.5, -0.6, 0.62]); RIMMIX[0] = '#a0e0b0'
    o = Obj()
    sky(o, ramp('#050c0c', '#d0f0c0', 11, '#1c4a40'), (48, 30), 2, .1, 60)
    trees(o, [(6, 40, 10), (90, 36, 11)], '#0c2420', 4)
    water = YY >= 126
    o.tone(water, ramp('#061412', '#5a9a8a', 7), .3 + .3 * np.clip(1 - np.abs(XX - 48) / 50, 0, 1), tex=.2)
    rng = np.random.RandomState(3)
    for _ in range(14):
        x, y, l = rng.randint(PX0, PX1), rng.randint(128, 138), rng.randint(3, 8)
        o.fill(mrect(x, y, x + l, y), '#7ab8a8' if rng.rand() < .5 else '#3a6a62')
    SK = ramp('#10160c', '#d8d8a0', 9, '#5a6a34')        # skin
    SH = ramp('#0c120a', '#c8c890', 9, '#3e4e26')        # shell
    t = Obj()
    # ---- shell dome behind (front edge forms an arch over the head)
    dome = mell(-14, 10, 110, 150) & (YY <= 92 - 0 * XX)
    arch_in = mpoly(bezier((14, 100), (18, 52), (48, 50), 16) + bezier((48, 50), (78, 52), (82, 100), 16)[1:], smooth=False)
    shell = dome & ~arch_in
    seeds = [(48, 22), (26, 30), (70, 30), (10, 48), (86, 48), (36, 40), (60, 40), (4, 70), (92, 70)]
    cell, d1, gap = voronoi(seeds)
    tt = t_sphere(44, 60, 60, 52)
    t.tone(shell, SH, tt * .95 - .15 * (gap < 1.6) + .07 * ((d1 % 3.4) < .8))
    t.fill(shell & (gap < 1.0), '#0a0e08')
    moss = shell & (NOISE[0] > .2) & (YY < 46)
    t.tone(moss, 'green', tt * .9)
    # rim of the arch (marginal scutes)
    rim = ndimage.binary_dilation(arch_in, iterations=5) & ~arch_in & shell
    t.tone(rim, ramp('#1a1a0c', '#d8cc90', 8), .45 + .35 * (YY < 70), tex=.12)
    ang = np.arctan2(YY - 100, XX - 48)
    t.fill(rim & ((ang * 9) % 1 < .12), '#1a160a')
    # hanging moss strands
    for x, l in ((20, 10), (24, 6), (72, 9), (77, 12), (30, 5)):
        y0 = 60 if x < 48 else 60
        y0 = int(np.argmax(arch_in[:, x]) if arch_in[:, x].any() else 60)
        t.stroke([(x + math.sin(k * .7) * .6, y0 + k) for k in range(l)], 1.4, .6, R['green'][3])
    # sapling + mushrooms on the shell
    t.stroke(bezier((48, 14), (46, 6), (50, 2), 10), 1.6, .8, R['wood'][2])
    for lb, lt_ in (((49, 6), (42, 2)), ((49, 5), (56, 1)), ((48, 10), (54, 8))):
        lm = mpoly(leaf_poly(lb, lt_, 2)[0]); t.tone(lm, 'green', t_pillow(lm, 1.5) + .1)
    # ---- front legs
    ed, hl = scale_tex(4, 3)
    for pts, cx in (([(4, 96), (24, 92), (30, 108), (28, 130), (2, 132)], 15), ([(92, 96), (72, 92), (66, 108), (68, 130), (94, 132)], 81)):
        lg = mpoly(pts)
        t.tone(lg, SK, t_cylv(cx, 15) * .85 - .18 * ed + .06 * hl)
        for y in (104, 112, 120):
            t.fill(mline([(cx - 12, y), (cx + 12, y + 1)]) & lg, SK[1])
        for x in range(cx - 11, cx + 12, 6):
            cl = mpoly([(x - 2, 129), (x + 2, 129), (x + 1, 135)], smooth=False)
            t.tone(cl, 'bone', t_cylv(x, 2) * .8)
    # ---- neck with folds
    neck = mpoly([(30, 66), (66, 66), (70, 90), (64, 104), (32, 104), (26, 90)])
    t.tone(neck, SK, t_cylv(48, 20) * .8 - .12 * ed)
    for y in (74, 80, 86, 92, 98):
        fold = bezier((28, y), (48, y + 5), (68, y), 20)
        t.fill(mline(fold) & neck, SK[1]); t.fill(mline([(x, y_ - 1) for x, y_ in fold]) & neck, SK[5])
    # ---- head (front view)
    head = mpoly([(34, 70), (40, 63), (48, 61), (56, 63), (62, 70), (64, 82), (60, 94), (54, 104), (48, 108), (42, 104), (36, 94), (32, 82)])
    t.tone(head, SK, t_pillow(head, 10) * .95 - .1 * ed + .05 * hl)
    # head plates (scutes) on top
    hs = [(48, 66), (41, 70), (55, 70), (48, 74), (38, 76), (58, 76)]
    hc, hd1, hgap = voronoi(hs)
    top = head & (YY < 80) & (np.abs(XX - 48) < 15)
    t.fill(top & (hgap < .9), SK[2]); t.fill(top & (hgap >= .9) & (hgap < 1.6), SK[6])
    # beak
    beak = mpoly([(38, 92), (48, 94), (58, 92), (56, 100), (50, 108), (48, 110), (46, 108), (40, 100)])
    t.tone(beak, ramp('#1a140c', '#e8dcb0', 8, '#7a6a48'), t_pillow(beak, 4) * .95)
    t.fill(mline(bezier((38, 99), (48, 104), (58, 99), 20)), '#14100a')
    t.fill(mline([(47, 94), (47, 108)]) & beak, ramp('#1a140c', '#e8dcb0', 8)[6])
    t.fill(mrect(44, 90, 45, 90) | mrect(51, 90, 52, 90), '#10140a')
    # eyes on both sides, heavy wise brows
    for ex, sgn in ((38, -1), (58, 1)):
        lid = mell(ex - 6, 76, ex + 6, 86)
        t.tone(lid, SK, t_sphere(ex - 1, 79, 6.5, 5.5) * .9)
        eye = mell(ex - 4, 79, ex + 4, 84)
        t.tone(eye, ramp('#3a2008', '#fff0a0', 6), .35 + t_radial(ex, 81, 4) * .8, tex=0)
        t.fill(mell(ex - 1.5, 79.5, ex + 1.5, 83.5), '#0a0806')
        heavy = eye & (YY < 81 + .25 * sgn * (XX - ex))
        t.tone(heavy, SK, .55)
        t.fill(eye & ~heavy & np.roll(heavy, 1, 0), SK[1])
        t.px(ex - 2 * sgn, 82, '#ffffff')
        t.fill(mline([(ex - 6, 79), (ex - 2 * sgn - 1, 77), (ex + 6, 79)]) , SK[1])
        t.fill(mline([(ex - 5, 85), (ex + 5, 85)]) & lid, SK[2])
        t.fill(mline([(ex - 6, 78), (ex + 6, 78)]) & lid, SK[6])
    t.rim('#a0e0b0', .5, 'tr')
    t.outline()
    o.put(t)
    for cx in (15, 81):
        o.fill(mell(cx - 16, 130, cx + 16, 136) & ~mell(cx - 13, 131, cx + 13, 135) & ~t.mask(), '#8ac8b8')
    for x, y in ((12, 60), (86, 58), (30, 20), (66, 16), (8, 92)):
        o.px(x, y, '#e0ff90')
    return finish(o, '#a0e0b0', 2, 8)


# =============================================================== 3 MUSHROOM
def card_mushroom():
    cam_id(); light([-0.5, -0.65, 0.57]); RIMMIX[0] = '#ffb070'
    o = Obj()
    sky(o, ramp('#06040c', '#b0a0e0', 11, '#2a1a4a'), (48, 40), 3, .1, 55)
    for x, w, c in ((8, 7, '#0e0a16'), (22, 5, '#140e1e'), (78, 8, '#0e0a16'), (90, 6, '#140e1e'), (66, 4, '#1a1426')):
        o.fill(mrect(x - w / 2, 0, x + w / 2, 120), c)
        o.fill(mrect(x - w / 2, 0, x - w / 2 + 1, 120), mix(c, '#5a4a8a', .4))
    ground_m = YY >= 116 - 4 * np.sin(XX * .08)
    o.tone(ground_m, ramp('#06080a', '#3a5a2c', 7), .2 + .5 * np.clip(1 - np.abs(XX - 48) / 50, 0, 1), tex=.2)
    tufts(o, 114, 140, '#2c6430', '#5c9c3c', 3, 45)
    m = Obj()
    # stem with bulb + roots
    stem = mpoly([(41, 66), (57, 66), (58, 96), (61, 110), (63, 118), (35, 118), (37, 110), (40, 96)])
    m.tone(stem, 'bone', t_cylv(47, 13) * .95 + .04 * (NOISE[0] > .3))
    for x in (42, 46, 51, 55):
        m.fill(mline([(x, 72), (x + 1, 114)]) & stem, R['bone'][2])
    skirt = mpoly([(39, 74), (59, 74), (63, 80), (61, 85), (57, 83), (54, 87), (50, 84), (46, 87), (42, 84), (38, 86), (35, 81)])
    m.tone(skirt, 'bone', t_cylv(49, 15) + .05)
    for x in (40, 44, 48, 52, 56, 60):
        m.fill(mline([(x - 1, 76), (x, 85)]) & skirt, R['bone'][2])
    # gills (seen from below)
    gills = mell(10, 50, 88, 74) & (YY >= 58)
    ang = np.arctan2(YY - 72, XX - 49)
    m.tone(gills, ramp('#3a2418', '#f0d8a8', 7), .35 + .45 * np.clip((YY - 58) / 14, 0, 1), tex=.05)
    m.fill(gills & ((ang * 22) % 1 < .3), '#6a4a30')
    glow_add(m, 49, 64, 26, '#ffb060', .4, within=gills)
    # cap
    cap = mpoly(bezier((6, 60), (6, 22), (46, 14), 16) + bezier((46, 14), (86, 14), (92, 58), 16)[1:] + [(84, 63), (70, 60), (56, 64), (42, 62), (28, 64), (14, 62)])
    tcap = t_sphere(40, 40, 42, 30)
    m.tone(cap, ramp('#2a0612', '#ff9a70', 9, '#b8202a'), tcap * .95)
    m.fill(cap & ~np.roll(cap, -1, 0), '#3a0a14')
    rng = np.random.RandomState(4)
    warts = [(22, 34, 3.6), (36, 24, 3.4), (54, 22, 3.6), (70, 30, 3.4), (80, 44, 2.6), (14, 48, 2.4), (30, 46, 2.8), (46, 38, 2.6),
             (62, 44, 2.8), (76, 54, 2), (40, 54, 2), (24, 56, 1.8), (58, 56, 1.8), (66, 18, 2), (28, 18, 2)]
    for x, y, r in warts:
        wm = mcircle(x, y, r) & cap
        m.tone(wm, ramp('#8a7a6a', '#ffffff', 6), t_sphere(x - .6, y - .6, r + .6) + .05, tex=.05)
        m.fill(mcircle(x + r * .5, y + r * .6, r * .5) & wm & ~mcircle(x, y, r * .7), '#a08a78')
    m.rim('#ffb070', .45, 'br')
    m.outline()
    o.put(m)
    # little mushrooms + glowing clover
    for x, y, s_ in ((24, 124, 5), (30, 128, 3.5), (70, 122, 4.5), (76, 128, 3)):
        sm_ = Obj()
        sm_.tone(mrect(x - s_ * .3, y - s_ * .2, x + s_ * .3, y + s_), 'bone', t_cylv(x, s_ * .4))
        c2 = mell(x - s_, y - s_, x + s_, y + s_ * .6) & (YY <= y)
        sm_.tone(c2, ramp('#2a0612', '#ff9a70', 9, '#b8202a'), t_sphere(x - 1, y - 1, s_) * .95)
        sm_.px(x - 1, y - s_ * .6, '#ffffff')
        sm_.outline()
        o.put(sm_)
    cl = Obj()
    cl.stroke(bezier((14, 136), (14, 130), (16, 126), 8), 1.4, 1, R['green'][2])
    for dx, dy in ((-2.5, -2.5), (2.5, -2.5), (-2.5, 2.5), (2.5, 2.5)):
        cm = mpoly(leaf_poly((16, 123), (16 + dx * 1.9, 123 + dy * 1.9), 2.2)[0]); cl.tone(cm, 'green', t_pillow(cm, 1.5) + .15)
    cl.outline()
    glow_add(o, 16, 123, 9, '#8ae070', .3)
    o.put(cl)
    # spores
    for _ in range(26):
        x, y = rng.randint(14, 84), rng.randint(64, 116)
        if not m.mask()[y, x]:
            o.px(x, y, '#ffd8a0' if rng.rand() < .5 else '#f0a050')
    return finish(o, '#ffb070', 3, 8)



F57 = dict(
    W=["X...X", "X...X", "X...X", "X.X.X", "X.X.X", "XX.XX", "X...X"],
    A=[".XXX.", "X...X", "X...X", "XXXXX", "X...X", "X...X", "X...X"],
    N=["X...X", "XX..X", "X.X.X", "X..XX", "X...X", "X...X", "X...X"],
    T=["XXXXX", "..X..", "..X..", "..X..", "..X..", "..X..", "..X.."],
    E=["XXXXX", "X....", "X....", "XXXX.", "X....", "X....", "XXXXX"],
    D=["XXXX.", "X...X", "X...X", "X...X", "X...X", "X...X", "XXXX."],
    R=["XXXX.", "X...X", "X...X", "XXXX.", "X.X..", "X..X.", "X...X"],
)


# =============================================================== 5 WANTED
def card_wanted():
    cam_id(); light([-0.5, -0.6, 0.62]); RIMMIX[0] = '#ffc070'
    o = Obj()
    planks(o, ramp('#120a06', '#9a6a3c', 7), 5)
    g = np.clip(1 - np.hypot(XX - 20, YY - 20) / 90, 0, 1)
    a = o.a[..., :3].astype(float); a = a * (.35 + .8 * g)[..., None]; o.a[..., :3] = np.clip(a, 0, 255).astype(np.uint8)
    # older torn poster behind
    old = mpoly([(62, 96), (90, 92), (92, 132), (66, 136)])
    o.tone(old, ramp('#3a2a1c', '#a08a64', 6), t_pillow(old, 2) * .7)
    for y in (104, 110, 116):
        o.fill(mline([(68, y), (86, y - 1)]), '#4a3a28')
    glow_add(o, 14, 18, 40, '#ffb050', .35)
    # poster (rotated a bit)
    set_zoom(1.0, 5, 48, 70, -4, 50, 72)
    p = Obj()
    paper = mpoly([(16, 16), (30, 14), (34, 17), (44, 14), (80, 15), (82, 40), (79, 44), (82, 50), (81, 98), (83, 118), (70, 120), (66, 117), (60, 121), (20, 120), (17, 96), (19, 92), (15, 86), (17, 50), (14, 44)])
    p.tone(paper, ramp('#3a2a1c', '#f6e8c4', 8), t_pillow(paper, 4) * .85 + .12 - .12 * (NOISE[0] > .5))
    for x, y, r in ((24, 100, 4), (74, 30, 3), (70, 108, 5)):
        p.fill(mcircle(x, y, r) & paper & (NOISE[0] > -.2), '#b89a6a')
    p.fill(mpoly([(68, 118), (80, 104), (82, 118)], smooth=False) & paper, '#6a4a2e')
    p.fill(mpoly([(68, 118), (80, 104), (74, 120)], smooth=False), '#e8d4a4')
    x = text(p, 22, 23, 'WANTED', '#5a1410', F57)
    p.fill(mrect(22, 32, 74, 32), '#7a5a3a')
    # portrait: hooded bandit
    p.fill(mrect(26, 36, 70, 76), '#7a5a3a'); p.fill(mrect(27, 37, 69, 75), '#cdb68a')
    pt = Obj()
    hood = mpoly([(48, 40), (58, 44), (64, 56), (66, 75), (30, 75), (32, 56), (38, 44)])
    pt.tone(hood, ramp('#1a1210', '#6a5040', 6), t_pillow(hood, 4) * .8)
    face = mpoly([(48, 48), (55, 51), (58, 60), (55, 68), (48, 71), (41, 68), (38, 60), (41, 51)])
    pt.fill(face, '#140c0c')
    pt.fill(mrect(42, 58, 45, 59) | mrect(51, 58, 54, 59), '#e03a2a'); pt.px(43, 58, '#ffb0a0'); pt.px(52, 58, '#ffb0a0')
    mask_ = mpoly([(40, 63), (56, 63), (55, 70), (48, 72), (41, 70)])
    pt.tone(mask_, ramp('#3a0a10', '#c04a3a', 5), t_pillow(mask_, 2))
    pt.fill(mline([(40, 66), (56, 66)]) & mask_, '#2a0608')
    pt.outline('#3a2a1c')
    p.put(pt)
    x = text(p, 30, 80, 'REWARD', '#5a1410', F57)
    for y, x1 in ((92, 74), (96, 66), (100, 72)):
        p.fill(mrect(22, y, x1, y), '#7a5a3a'); p.fill(mrect(22, y, x1, y) & (XI % 6 == 0), '#cdb68a')
    for cx, cy in ((34, 108), (42, 108), (50, 108)):
        p.fill(mcircle(cx, cy, 3.4), R['gold'][1]); p.fill(mcircle(cx - .4, cy - .4, 2.6), R['gold'][3]); p.px(cx - 1, cy - 1, R['gold'][4])
    p.rim('#ffc070', .35, 'r')
    p.outline()
    o.put(p)
    # dagger pinning the poster
    d = Obj()
    blade = mpoly([(47, 15), (51, 15), (50, 19), (49, 21), (48, 19)], smooth=False)
    d.tone(blade, 'steel', t_cylv(49, 2.5) + .05)
    d.tone(mrect(42, 12, 56, 14), 'gold', t_cylh(13, 1.6))
    d.tone(mrect(47, 2, 51, 11), 'leather', t_cylv(49, 2.5))
    for y in (3, 5, 7, 9):
        d.px(47, y, R['leather'][1]); d.px(51, y + 1, R['leather'][1])
    d.tone(mcircle(49, 1.5, 2), 'gold', t_sphere(48.5, 1, 2.2))
    d.outline()
    o.put(d)
    cam_id()
    for x, y in ((53, 20), (54, 21), (54, 23)):
        o.px(x, y, '#6a0a10')
    # coin stack on a ledge
    c = Obj()
    c.tone(mrect(PX0, 126, PX1, 130), 'wood', t_cylh(128, 2.5))
    for k, y in enumerate((122, 119, 116, 113)):
        cm = mell(70 - k % 2, y, 80 - k % 2, y + 4)
        c.tone(cm, 'gold', .72 + .15 * (YY < y + 2))
        c.fill(cm & (YY >= y + 3), R['gold'][1])
    for x in (60, 84):
        cm = mell(x - 4, 122, x + 4, 126); c.tone(cm, 'gold', .7)
    c.outline()
    o.put(c)
    return finish(o, '#ffc070', 5, 6)



def soft_clouds(o, items, rp, rim=None, flat=.55):
    c = Obj()
    for cx, cy, r in items:
        m = mell(cx - r * 1.6, cy - r, cx + r * 1.6, cy + r * flat) & ~c.mask()
        c.tone(m, rp, t_sphere(cx - r * .4, cy - r * .5, r * 1.8, r * 1.2) + .05, tex=.12)
    if rim:
        c.rim(rim, .35, 'tl')
    o.put(c)
    return c.mask()


def coin3d(o, x, y, w, tilt=.45, k=0):
    h = max(2, w * tilt)
    m = mell(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    o.tone(m, 'gold', .62 + .2 * (YY < y) - .25 * (YY > y + h / 2 - 1.2) + k)
    o.fill(m & ~mell(x - w / 2 + 1.2, y - h / 2 + .6, x + w / 2 - 1.2, y + h / 2 - .6) & (YY < y), R['gold'][4])
    return m


# =============================================================== 6 FEATHER
def card_feather():
    cam_id(); light([-0.4, -0.7, 0.6]); RIMMIX[0] = '#ffffff'
    o = Obj()
    sky(o, ramp('#0a1840', '#fff4d8', 11, '#4a80c8'), (66, 30), 6, .06, 70)
    o.tone(mcircle(66, 30, 9), ['#ffe8a0', '#fff4c8', '#ffffff'], t_radial(66, 30, 9) + .3, tex=0)
    rays(o, 66, 30, '#fff4d0', 9, 3, 10, 100)
    soft_clouds(o, [(12, 60, 7), (24, 56, 6), (84, 70, 6)], ramp('#6a7aa8', '#ffffff', 7), '#fff4d0')
    soft_clouds(o, [(8, 118, 11), (26, 124, 12), (48, 128, 13), (70, 122, 12), (90, 116, 11), (36, 136, 12), (78, 136, 11)], ramp('#4a5a8a', '#ffffff', 8), '#fff4d0')
    for y, x0, l in ((52, 30, 18), (84, 6, 14), (92, 64, 20), (100, 20, 12)):
        o.fill(mrect(x0, y, x0 + l, y), '#ffffff'); o.fill(mrect(x0 + l + 2, y, x0 + l + 5, y), '#c8d8f0')
    f = Obj()
    path = cubic((26, 126), (50, 100), (24, 60), (70, 12), 120)
    left, right = [], []
    for i in range(len(path) - 1):
        t = i / (len(path) - 1)
        (x, y), (x2, y2) = path[i], path[i + 1]
        dx, dy = x2 - x, y2 - y; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
        u = max(0, (t - .14) / .86)
        hw = 0 if t < .14 else 11.5 * math.sin(math.pi * min(1, u ** .72)) ** .85
        left.append((x + nx * hw, y + ny * hw)); right.append((x - nx * hw * .78, y - ny * hw * .78))
    lv = mpoly([path[0]] + left + [path[-1]] + path[::-1], smooth=False)
    rv = mpoly([path[0]] + right + [path[-1]] + path[::-1], smooth=False)
    W8 = ramp('#3a4a78', '#ffffff', 8, '#a8b8dc')
    # barb field: shade bands along barbs
    P_ = np.array(path)
    px_, py_ = XX + .5, YY + .5
    d2 = (px_[None] - P_[:, 0, None, None]) ** 2 + (py_[None] - P_[:, 1, None, None]) ** 2
    idx = np.argmin(d2, 0); dist = np.sqrt(np.min(d2, 0))
    barb = ((idx * .9 - dist * 1.3) % 4.2)
    f.tone(rv, W8, .78 - .12 * (barb < 1.1) + .08 * (dist / 16), tex=.06)
    barb2 = ((idx * .9 - dist * 1.3) % 4.2)
    f.tone(lv, W8, .55 - .14 * (barb2 < 1.1) - .05 * (dist / 16), tex=.06)
    # splits in the vane
    for i, side in ((34, right), (56, right), (78, right), (46, left), (70, left), (92, left)):
        x, y = side[i]; px0, py0 = path[i]
        f.clear(mline([(x, y), (x + (px0 - x) * .45, y + (py0 - y) * .45)], 2))
    # fluffy after-feather near the base
    rng = np.random.RandomState(6)
    for k in range(14):
        i = rng.randint(14, 26); x, y = path[i]
        a = rng.uniform(0, 2 * math.pi); l = rng.uniform(3, 7)
        f.stroke(bezier((x, y), (x + math.cos(a) * l * .6, y + math.sin(a) * l * .6 - 1), (x + math.cos(a) * l, y + math.sin(a) * l), 8), 1.2, .4, W8[5])
    sh = Obj(); sh.stroke(path, 2.2, .8, '#ffffff'); shm = sh.mask()
    f.fill(shm, '#ffffff'); f.fill(shm & (np.roll(shm, -1, 1) == 0), W8[4])
    f.fill(shm & (YY > 100), R['paper'][3])
    f.rim('#fff4d0', .5, 'tl')
    f.outline()
    glow_halo(o, f.mask(), '#fff4d0')
    o.put(f)
    # small falling feathers
    for (x, y, a, s_) in ((14, 30, .5, 6), (84, 96, -.7, 5), (80, 48, .9, 4)):
        tip = (x + math.cos(a) * s_, y - math.sin(a) * s_)
        m = mpoly(leaf_poly((x, y), tip, s_ * .3)[0]); s2 = Obj(); s2.tone(m, W8, t_pillow(m, 1.5) + .1); s2.outline(); o.put(s2)
    return finish(o, '#ffffff', 6, 6)


# =============================================================== 7 BAG
def card_bag():
    cam_id(); light([-0.6, -0.5, 0.62]); RIMMIX[0] = '#ffc070'
    o = Obj()
    # warm tavern backdrop: stone wall, shelf with bottles, fireplace glow
    o.fill(mrect(0, 0, W, H), '#140a08')
    wall = ramp('#0c0606', '#6a4232', 6)
    rng = np.random.RandomState(7)
    for y0 in range(0, 100, 9):
        off = rng.randint(0, 10)
        for x0 in range(-10 + off, W, 16):
            m = mrect(x0 + 1, y0 + 1, x0 + 14, y0 + 7)
            o.tone(m, wall, t_pillow(m, 2) * .6, tex=.25)
    o.tone(mrect(0, 34, W, 37), 'wood', t_cylh(35.5, 2) * .7)
    for x, h, c in ((14, 12, '#2a5a3a'), (22, 9, '#6a2a2a'), (30, 14, '#3a3a6a'), (70, 10, '#5a4a1a'), (80, 13, '#2a5a3a')):
        b = mpoly([(x - 2, 34), (x - 2, 34 - h + 4), (x - 1, 34 - h + 2), (x - 1, 34 - h), (x + 1, 34 - h), (x + 1, 34 - h + 2), (x + 2, 34 - h + 4), (x + 2, 34)], smooth=False)
        o.tone(b, [mix(c, '#000000', .5), c, mix(c, '#ffffff', .3)], t_cylv(x, 2.5) * .9, tex=0)
        o.px(x - 1, 34 - h + 5, '#ffffff')
    glow_add(o, 86, 70, 50, '#ff9040', .4)
    a = o.a[..., :3].astype(float); g = np.clip(1 - np.hypot(XX - 70, YY - 70) / 90, 0, 1); a *= (.45 + .7 * g)[..., None]
    o.a[..., :3] = np.clip(a, 0, 255).astype(np.uint8)
    # table
    tab = YY >= 100
    o.tone(tab, 'wood', .35 + .35 * np.clip((YY - 100) / 40, 0, 1), tex=.2)
    for y in (100, 112, 126):
        o.fill(mline([(0, y), (W, y)]), R['wood'][0])
    for x, y in ((20, 106), (64, 118), (80, 104)):
        o.fill(mline([(x, y), (x + 8, y)]), R['wood'][1])
    # dice
    dm = mpoly([(76, 108), (84, 106), (88, 112), (80, 115)], smooth=False)
    o.tone(dm, 'bone', t_pillow(dm, 2) + .05); o.px(80, 110, '#1a0a0a'); o.px(83, 109, '#1a0a0a'); o.px(81, 112, '#1a0a0a')
    # bag
    b = Obj()
    body = mpoly([(36, 52), (60, 52), (70, 60), (78, 76), (78, 92), (72, 104), (56, 110), (36, 110), (22, 104), (16, 90), (18, 74), (26, 60)])
    ed, hl = scale_tex(2, 2)
    b.tone(body, ramp('#1a0c08', '#e0a868', 9, '#7a4628'), t_pillow(body, 12) * .95 - .06 * ed + .04 * (NOISE[0] > .4))
    for p in (((38, 56), (28, 72), (28, 96)), ((58, 56), (70, 72), (70, 92)), ((44, 58), (40, 80), (36, 104)), ((52, 58), (58, 84), (62, 104))):
        b.stroke(bezier(*p, 20), 1.8, .6, '#3a1e12')
        b.stroke([(x + 1, y) for x, y in bezier(*p, 20)], 1, .3, '#c08a58')
    for y in range(64, 106, 5):
        b.px(48, y, '#2a160c'); b.px(48, y + 2, '#2a160c')
    neck = mpoly([(38, 42), (58, 42), (56, 52), (40, 52)])
    b.tone(neck, ramp('#1a0c08', '#e0a868', 9, '#7a4628'), t_cylv(48, 10))
    flap = mpoly([(30, 30), (36, 38), (40, 28), (46, 36), (50, 26), (54, 35), (60, 27), (64, 37), (68, 31), (62, 44), (34, 44)])
    b.tone(flap, ramp('#1a0c08', '#e0a868', 9, '#7a4628'), t_pillow(flap, 4))
    rope = mrect(36, 43, 60, 47)
    b.tone(rope, 'gold', t_cylh(45, 3) * .95)
    for x in range(36, 61, 3):
        b.fill(mline([(x, 47), (x + 2, 43)]), R['gold'][1])
    b.stroke(cubic((58, 47), (64, 52), (62, 58), (66, 64), 14), 2.4, 1.4, R['gold'][2])
    b.tone(mcircle(66, 65, 2), 'gold', t_sphere(65.5, 64.5, 2.2))
    # embroidered emblem
    em = mpoly([(48, 70), (58, 80), (48, 92), (38, 80)], smooth=False)
    b.facets((48, 80.5), [(48, 70), (58, 80), (48, 92), (38, 80)], 'gold')
    b.fill(mpoly([(48, 75), (53, 80.5), (48, 87), (43, 80.5)], smooth=False), R['red'][2])
    b.fill(mpoly([(48, 76), (51, 80), (48, 83), (46, 80)], smooth=False), R['red'][4])
    b.rim('#ffc070', .45, 'r')
    b.outline()
    o.fill(mell(16, 104, 84, 116), '#140806')
    o.put(b)
    # spilled coins
    c = Obj()
    for x, y, w_ in ((14, 114, 8), (24, 120, 9), (36, 126, 10), (52, 122, 9), (66, 128, 10), (82, 120, 8), (30, 112, 7), (60, 114, 7), (10, 126, 9), (46, 134, 10), (78, 134, 9)):
        coin3d(c, x, y, w_)
    for x, y in ((20, 104), (74, 110)):
        cm = mcircle(x, y, 4.5); c.tone(cm, 'gold', t_sphere(x - 1, y - 1, 5)); c.fill(mcircle(x, y, 2.8) & ~mcircle(x, y, 1.8), R['gold'][1])
    c.outline()
    o.put(c)
    for x, y in ((16, 112), (38, 124), (68, 126), (22, 102)):
        sparkle(o, x, y, 1, '#ffffff', '#ffe080')
    return finish(o, '#ffc070', 7, 6)


# =============================================================== 8 SCALES
def card_scales():
    cam_id(); light([-0.5, -0.6, 0.62]); RIMMIX[0] = '#ffe0a0'
    o = Obj()
    sky(o, ramp('#0a0806', '#fff0b8', 11, '#4a3418'), (48, 44), 8, .08, 60)
    pillars(o, [PX0, PX1 - 14], ramp('#14100c', '#b8a07a', 7), 0, 144, 14)
    arch = mpoly(bezier((22, 60), (22, 14), (48, 8), 14) + bezier((48, 8), (74, 14), (74, 60), 14)[1:], smooth=False)
    o.fill(arch & ~mpoly(bezier((26, 62), (26, 18), (48, 12), 14) + bezier((48, 12), (70, 18), (70, 62), 14)[1:], smooth=False), '#3a2e20')
    rays(o, 48, 6, '#fff0c0', 6, 1, 4, 130)
    floor = YY >= 116
    o.tone(floor, ramp('#0a0806', '#8a7458', 7), .25 + .4 * np.clip((YY - 116) / 28, 0, 1), tex=.12)
    for x in range(-40, 140, 14):
        o.fill(mline([(48 + (x - 48) * .3, 116), (x, 144)]) & floor, '#1a140c')
    for y in (122, 130, 140):
        o.fill(mline([(0, y), (W, y)]) & floor, '#1a140c')
    s = Obj()
    G = ramp('#2e140c', '#fff4b0', 9, '#c88420')
    base = mpoly([(32, 118), (64, 118), (60, 112), (54, 110), (52, 104), (44, 104), (42, 110), (36, 112)])
    s.tone(base, G, t_pillow(base, 4))
    s.tone(mrect(45, 30, 51, 104), G, t_cylv(48, 4))
    for y in (56, 80):
        s.tone(mell(42, y - 3, 54, y + 3), G, t_sphere(47, y - 1, 6, 3.5))
    beam = cubic((10, 36), (28, 24), (68, 24), (86, 36), 50)
    s.stroke(beam, 4, 4, G[5])
    bm = s.mask() & (YY < 40)
    s.tone(bm, G, t_pillow(bm, 2))
    s.facets((48, 20), [(48, 6), (52, 18), (48, 30), (44, 18)], G)
    s.tone(mcircle(48, 26, 3.5), G, t_sphere(47, 25, 3.8))
    s.fill(mcircle(48, 26, 1.6), R['red'][3]); s.px(47, 25, '#ffffff')
    for x in (10, 86):
        s.tone(mcircle(x, 37, 2.6), G, t_sphere(x - .5, 36.5, 2.8))
        for dx in (-9, 0, 9):
            s.fill(mline([(x, 39), (x + dx, 66)]), G[3] if dx <= 0 else G[2])
    for x0 in (0, 76):
        pan = mpoly([(x0, 66), (x0 + 20, 66), (x0 + 17, 73), (x0 + 3, 73)])
        s.tone(pan, G, t_pillow(pan, 3))
        s.fill(mrect(x0, 66, x0 + 20, 66), G[7])
    # left pan: glowing potion
    p = Obj()
    bot = mpoly([(7, 50), (13, 50), (18, 58), (16, 66), (4, 66), (2, 58)])
    p.tone(bot, R['purple'] + ['#ffffff'], t_pillow(bot, 4) + .15)
    p.fill(bot & (YY < 56), '#9aa0c8'); p.fill(bot & (YY == 56), R['purple'][4])
    p.tone(mrect(8, 44, 12, 50), 'white', t_cylv(10, 3) * .9)
    p.tone(mrect(8, 41, 12, 43), 'wood', t_cylv(10, 3))
    p.px(5, 58, '#ffffff'); p.px(6, 60, '#ffffff'); p.px(13, 62, R['purple'][4])
    p.outline()
    glow_add(o, 10, 58, 16, '#b060e0', .35)
    # right pan: coins
    for k, (x, y) in enumerate(((80, 64), (86, 64), (92, 64), (83, 61), (89, 61), (86, 58))):
        coin3d(p, x, y, 6)
    p.outline()
    s.rim('#ffe0a0', .4, 'r')
    s.outline()
    o.put(s); o.put(p)
    return finish(o, '#ffe0a0', 8, 10)


if __name__ == '__main__':
    todo = sys.argv[1:] or [n[5:] for n in dir() if n.startswith('card_')]
    for n in todo:
        save(globals()['card_' + n](), n)
        print('built', n)
