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



def feathers_tex(m, sx=4, sy=3):
    """scalloped feather pattern: returns edge field"""
    col = np.floor(XX / sx)
    yy = YY + (col % 2) * sy / 2
    lx = (XX % sx) / sx; ly = (yy % sy) / sy
    return (ly + .5 * (2 * lx - 1) ** 2 > .85)


# =============================================================== 9 OWL (close-up, staring)
def card_owl():
    cam_id(); light([-0.45, -0.65, 0.6]); RIMMIX[0] = '#a0b8f0'
    o = Obj()
    sky(o, ramp('#04060e', '#a0b8f0', 11, '#18264a'), (48, 40), 9, .08, 60)
    moon(o, 48, 40, 30, ('#2a3050', '#5a6890', '#9aa8d0', '#d8e0f8'))
    stars(o, 30, 9, '#e8e8ff', 140)
    trees(o, [(4, 120, 12), (92, 116, 12)], '#050810', 10)
    OW = ramp('#120a08', '#f0d8a8', 9, '#7a5634')
    w = Obj()
    branch = mpoly([(0, 124), (30, 120), (60, 122), (96, 116), (96, 126), (60, 130), (30, 130), (0, 134)])
    w.tone(branch, 'wood', t_pillow(branch, 3) * .9, tex=.2)
    for p in (((70, 120), (78, 112), (80, 104)), ((14, 124), (8, 116), (10, 110))):
        w.stroke(bezier(*p, 12), 3, .8, R['wood'][2])
    w.outline(); o.put(w)
    b = Obj()
    fe = feathers_tex(None, 4, 3)
    body = mpoly([(48, 30), (66, 36), (76, 54), (78, 78), (74, 100), (64, 118), (48, 124), (32, 118), (22, 100), (18, 78), (20, 54), (30, 36)])
    b.tone(body, OW, t_pillow(body, 14) * .85 - .12 * fe)
    # ear tufts
    for pts in ([(30, 38), (18, 12), (22, 10), (40, 32)], [(66, 38), (78, 12), (74, 10), (56, 32)]):
        m = mpoly(pts); b.tone(m, OW, t_pillow(m, 3) * .85 - .1 * fe)
    # wings folded at sides
    for pts, sg in (([(20, 56), (30, 62), (34, 90), (30, 118), (22, 108), (16, 82)], -1), ([(76, 56), (66, 62), (62, 90), (66, 118), (74, 108), (80, 82)], 1)):
        wm = mpoly(pts)
        b.tone(wm, OW, t_pillow(wm, 4) * .7)
        for y in range(66, 118, 6):
            b.fill(mline([(48 + sg * 30, y), (48 + sg * 16, y + 4)]) & wm, OW[1])
            b.fill(mline([(48 + sg * 30, y - 1), (48 + sg * 16, y + 3)]) & wm, OW[5])
    # chest with chevrons
    chest = mpoly([(48, 70), (60, 76), (64, 96), (58, 114), (48, 118), (38, 114), (32, 96), (36, 76)])
    b.tone(chest, OW, t_pillow(chest, 6) + .12)
    for y in range(78, 116, 5):
        for x in range(36 + (y % 10) // 2, 61, 5):
            if chest[y, x]:
                b.pts([(x, y), (x + 1, y + 1), (x + 2, y)], OW[2])
    # facial discs (heart-shaped)
    disc = mpoly([(48, 50), (58, 42), (70, 46), (72, 60), (62, 70), (48, 74), (34, 70), (24, 60), (26, 46), (38, 42)])
    b.tone(disc, OW, t_pillow(disc, 5) + .18)
    ring = ndimage.binary_dilation(disc, iterations=2) & ~disc & body
    b.fill(ring, OW[1])
    ang = np.arctan2(YY - 58, XX - 48)
    b.fill(disc & ((ang * 10) % 1 < .15) & (np.hypot(XX - 48, YY - 58) > 9), OW[5])
    # eyes: huge, glowing amber, stern brows
    for ex in (37, 59):
        e = mcircle(ex, 57, 7.2)
        b.fill(mcircle(ex, 57, 8.4), OW[0])
        b.tone(e, ramp('#5a2006', '#fff4b0', 7, '#f0a020'), .3 + t_radial(ex + (1 if ex < 48 else -1), 58, 7) * .9, tex=0)
        b.fill(mcircle(ex + (1 if ex < 48 else -1), 58, 3.4), '#06040a')
        b.fill(mcircle(ex - 1.5, 55, 1.3), '#ffffff'); b.px(ex + 2, 60, '#ffe0a0')
    for sg in (-1, 1):
        br = mpoly([(48, 54), (48 + sg * 6, 47), (48 + sg * 20, 46), (48 + sg * 22, 49), (48 + sg * 8, 52)])
        b.tone(br, OW, t_pillow(br, 2) * .6)
    beak = mpoly([(45, 60), (51, 60), (50, 68), (48, 72), (46, 68)])
    b.tone(beak, ramp('#2a1a0a', '#f0c870', 6), t_pillow(beak, 2) + .1)
    b.fill(mline([(48, 61), (48, 70)]), '#3a2a12')
    # talons on branch
    for x in (38, 42, 46, 52, 56, 60):
        tl = mpoly([(x - 1.4, 118), (x + 1.4, 118), (x + .5, 125)], smooth=False)
        b.tone(tl, 'bone', t_cylv(x, 1.8) * .8)
    b.rim('#a0b8f0', .55, 'tl')
    b.outline()
    o.put(b)
    glow_add(o, 37, 57, 7, '#ffc060', .15, within=None)
    return finish(o, '#a0b8f0', 9, 6)


# =============================================================== 10 BOOKS + CANDLE
def card_books():
    cam_id(); light([.6, -0.55, 0.58]); RIMMIX[0] = '#ffc070'   # light comes from the candle (right)
    o = Obj()
    shelves(o, 10)
    g = np.clip(1 - np.hypot(XX - 72, YY - 40) / 80, 0, 1)
    a = o.a[..., :3].astype(float); a = a * (.25 + .8 * g)[..., None] + np.array([30, 14, 0]) * g[..., None]
    o.a[..., :3] = np.clip(a, 0, 255).astype(np.uint8)
    o.tone(YY >= 112, 'wood', .3 + .35 * np.clip((YY - 112) / 30, 0, 1) * g, tex=.2)
    o.fill(mline([(0, 112), (W, 112)]), R['wood'][0])
    k = Obj()
    def tome(x0, y0, x1, y1, col, tilt=0):
        rp = ramp(mix(col, '#000000', .75), mix(col, '#ffd0a0', .45), 8, col)
        cover = mpoly([(x0, y0 + tilt), (x1, y0), (x1, y1), (x0, y1 + tilt)], smooth=False)
        k.tone(cover, rp, t_cylh((y0 + y1) / 2, (y1 - y0) / 2 + 1) * .95, tex=.08)
        pages = mpoly([(x1 - 3, y0 + 2), (x1 + 1, y0 + 2), (x1 + 1, y1 - 2), (x1 - 3, y1 - 2)], smooth=False)
        k.tone(pages, 'paper', .7)
        for yy in range(y0 + 3, y1 - 2, 2):
            k.fill(mrect(x1 - 2, yy, x1, yy), R['paper'][2])
        for bx in (x0 + 4, x0 + 8, x1 - 10):
            k.tone(mpoly([(bx, y0 + tilt * (1 - (bx - x0) / (x1 - x0))), (bx + 1, y0), (bx + 1, y1), (bx, y1)], smooth=False), 'gold', t_cylh((y0 + y1) / 2, (y1 - y0) / 2 + 1))
        lx = (x0 + x1) // 2
        k.fill(mrect(lx - 6, y0 + 3, lx + 6, y1 - 3), R['gold'][1])
        k.fill(mrect(lx - 5, y0 + 4, lx + 5, y1 - 4), R['paper'][2])
        k.fill(mrect(lx - 3, (y0 + y1) // 2, lx + 3, (y0 + y1) // 2), R['paper'][0])
    tome(6, 98, 60, 112, '#7a1c22')
    tome(10, 84, 56, 98, '#1c3462')
    tome(8, 70, 52, 84, '#245a2c')
    tome(14, 58, 48, 70, '#5a3a6a')
    # skull on top
    sk = Obj()
    cr = mpoly([(22, 46), (28, 40), (36, 40), (42, 46), (42, 54), (38, 58), (26, 58), (22, 54)])
    jw = mpoly([(26, 56), (38, 56), (37, 61), (27, 61)])
    sk.tone(cr | jw, 'bone', t_pillow(cr | jw, 5))
    for ex in (27, 35):
        sk.fill(mpoly([(ex - 2, 49), (ex + 2, 49), (ex + 2, 53), (ex - 2, 53)]), '#140a0a')
    sk.fill(mpoly([(32, 54), (31, 57), (33, 57)], smooth=False), '#140a0a')
    for x in range(27, 38, 2):
        sk.fill(mrect(x, 58, x, 61), R['bone'][1])
    k.put(sk)
    k.rim('#ffc070', .5, 'r')
    k.outline()
    o.fill(mell(4, 108, 64, 116), '#0a0604')
    o.put(k)
    # candle in brass holder
    c = Obj()
    holder = mpoly([(62, 112), (88, 112), (84, 106), (78, 104), (72, 104), (66, 106)])
    c.tone(holder, 'gold', t_pillow(holder, 3))
    c.stroke(bezier((86, 108), (94, 104), (90, 98), 10), 2, 2, R['gold'][2])
    wax = mpoly([(69, 50), (81, 50), (81, 104), (69, 104)], smooth=False)
    c.tone(wax, 'paper', t_cylv(75, 7) * .9 + .12)
    for x, l in ((70, 22), (73, 10), (79, 16), (76, 6)):
        c.fill(mrect(x, 50, x + 1, 50 + l), R['paper'][4]); c.fill(mcircle(x + .5, 51 + l, 1.2), R['paper'][4])
    c.fill(mell(69, 48, 81, 52), R['paper'][2]); c.fill(mell(71, 49, 79, 51), '#f8e8b0')
    c.fill(mrect(75, 43, 75, 49), '#140a08')
    c.rim('#ffc070', .4, 'l')
    c.outline()
    o.put(c)
    glow_add(o, 75, 36, 34, '#ffb050', .3)
    f = Obj()
    fl = mpoly(bezier((71, 46), (70, 34), (76, 22), 12) + bezier((76, 22), (75, 32), (79, 38), 8)[1:] + bezier((79, 38), (80, 44), (76, 47), 6)[1:])
    f.tone(fl, ramp('#8a1a06', '#ffffff', 7, '#ff9a20'), .3 + t_radial(75.5, 43, 12) * 1.1, tex=0)
    f.fill(mell(74, 43, 77, 47), '#5aa0f0')
    o.put(f)
    sm = Obj(); sm.stroke(cubic((76, 22), (72, 14), (82, 10), (76, 2), 20), 1.4, .4, '#5a4a50'); o.put(sm)
    return finish(o, '#ffc070', 10, 8)


# =============================================================== 11 SIGNPOST + CROW
def card_sign():
    cam_id(); light([-0.5, -0.6, 0.62]); RIMMIX[0] = '#a0d0c8'
    o = Obj()
    sky(o, ramp('#060a0c', '#c0e0d8', 11, '#1a3a3c'), (70, 28), 11, .08, 50)
    moon(o, 72, 26, 11)
    stars(o, 22, 11)
    ridge(o, 96, 18, '#0e1618', 12)
    trees(o, [(8, 98, 10), (88, 92, 12)], '#070b0c', 13)
    for y, k_ in ((92, .25), (100, .3)):
        band = (YY > y + 2 * np.sin(XX * .12 + y)) & (YY < y + 8)
        a = o.a[..., :3].astype(float); a[band] = a[band] * (1 - k_) + C('#6a9a98')[:3] * k_; o.a[..., :3] = a.astype(np.uint8)
    gm = YY >= 108
    o.tone(gm, ramp('#080c08', '#4a5a34', 7), .3 + .3 * np.clip((YY - 108) / 30, 0, 1), tex=.2)
    road = mpoly([(40, 108), (56, 108), (88, 144), (8, 144)], smooth=False)
    o.tone(road, ramp('#140f0a', '#7a6848', 7), .25 + .45 * np.clip((YY - 108) / 36, 0, 1), tex=.2)
    for x, y in ((30, 126), (60, 132), (46, 118), (68, 122)):
        o.tone(mell(x - 2, y - 1, x + 2, y + 1), 'stone', .6)
    tufts(o, 106, 140, '#2a4a24', '#5a7a34', 11, 30)
    p = Obj()
    WD = ramp('#120a08', '#e0b070', 9, '#7a4a28')
    post = mpoly([(42, 136), (52, 136), (53, 70), (52, 30), (44, 28), (43, 70)])
    p.tone(post, WD, t_cylv(47.5, 6) * .85, tex=.2)
    for y in (44, 64, 90, 110):
        p.fill(mline([(43, y), (52, y + 1)]), WD[1])
    for pts, k_ in (([(18, 34), (74, 30), (88, 38), (74, 46), (18, 48), (22, 41)], 0), ([(76, 54), (22, 58), (8, 66), (22, 74), (76, 70), (72, 62)], 1), ([(30, 82), (70, 80), (80, 86), (70, 92), (30, 94)], 2)):
        bm = mpoly(pts, smooth=False)
        p.tone(bm, WD, t_pillow(bm, 3) * (.95 - .08 * k_), tex=.22)
        ys = [y for _, y in pts]; y0 = min(ys); y1 = max(ys)
        for yy in range(y0 + 4, y1 - 2, 4):
            p.fill(mline([(14, yy + 1), (86, yy - 1)]) & bm, WD[2])
        for nx in (26, 66):
            ny_ = (y0 + y1) // 2
            if bm[ny_, nx]:
                p.px(nx, ny_, '#a0a0b0'); p.px(nx, ny_ + 1, '#3a3a48')
    p.rim('#a0d0c8', .45, 'tr')
    p.outline()
    o.put(p)
    # crow on top, looking at you
    cr = Obj()
    CR = ['#06050a', '#121018', '#201c2a', '#34304a', '#5a5478']
    body = mpoly([(40, 28), (38, 20), (42, 12), (50, 10), (56, 14), (58, 22), (54, 28)])
    cr.tone(body, CR, t_pillow(body, 4) + .05)
    cr.fill(mpoly([(40, 22), (32, 30), (36, 30), (42, 26)]), CR[1])
    head = mcircle(48, 8, 5.5)
    cr.tone(head, CR, t_sphere(47, 7, 6) + .05)
    beak = mpoly([(46, 10), (50, 10), (48, 16)], smooth=False)
    cr.tone(beak, ['#1a1a20', '#4a4a58', '#8a8a9a'], t_pillow(beak, 1.5) + .2)
    for ex in (45, 51):
        cr.fill(mrect(ex, 7, ex + 1, 8), '#ff3a2a'); cr.px(ex, 7, '#ffc0a0')
    for x in (45, 50):
        cr.fill(mrect(x, 28, x, 30), '#3a3a40')
    cr.rim('#a0d0c8', .6, 'tr')
    cr.outline('#020204')
    o.put(cr)
    return finish(o, '#a0d0c8', 11, 6)



def gem(o, cx, cy, r, rp, shape='oval'):
    m = mell(cx - r, cy - r * .8, cx + r, cy + r * .8) if shape == 'oval' else mpoly([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], smooth=False)
    o.tone(m, rp, .25 + t_radial(cx - r * .3, cy - r * .3, r * 1.3) * .9, tex=0)
    o.px(int(cx - r * .4), int(cy - r * .4), '#ffffff')
    return m


# =============================================================== 12 TREASURE CHEST
def card_chest():
    cam_id(); light([-0.35, -0.75, 0.55]); RIMMIX[0] = '#ffd070'
    o = Obj()
    # vault: stone block wall
    ST = ramp('#060508', '#6a5a5a', 8, '#2a2226')
    o.tone(np.ones((H, W), bool), ST, .35 + .1 * NOISE[:H, :W] if False else np.full((H, W), .35), tex=.25)
    for r_, y in enumerate(range(0, 112, 11)):
        o.fill(mrect(0, y, W, y), '#08060a')
        off = (r_ % 2) * 11
        for x in range(off - 22, W, 22):
            blk = mrect(x + 1, y + 1, x + 21, y + 10)
            o.tone(blk, ST, t_pillow(blk, 3) * .55 + .05 * ((x * 7 + y) % 3), tex=.3)
            o.fill(mrect(x, y, x, y + 10), '#08060a')
    # floor
    fl = YY >= 112
    o.tone(fl, ST, .2 + .35 * np.clip((YY - 112) / 32, 0, 1), tex=.3)
    for x in range(-40, 140, 14):
        o.fill(mline([(48 + (x - 48) * .45, 112), (x, 144)]) & fl, '#08060a')
    o.fill(mline([(0, 124), (W, 124)]), '#0a080a')
    # torches on wall
    for tx in (14, 82):
        t = Obj()
        t.rod((tx, 58), (tx, 44), 2, 'wood')
        t.tone(mrect(tx - 3, 54, tx + 3, 57), 'dsteel', t_cylh(55.5, 2))
        t.outline(); o.put(t)
        glow_add(o, tx, 36, 30, '#ff9a30', .3)
        f = Obj(); flame(f, tx, 44, 12, 3.4, ramp('#8a1a06', '#fff6c0', 7, '#ff8a20'), lean=1); o.put(f)
    # back glow from chest
    glow_add(o, 48, 74, 52, '#ffc040', .45)
    rays(o, 48, 72, '#ffe090', 9, 4, 12, 62)
    WD = ramp('#100604', '#d08850', 9, '#6a3418')
    c = Obj()
    # lid (open, tilted back) – inner face visible
    lid = mpoly([(14, 70), (16, 40), (26, 30), (70, 30), (80, 40), (82, 70)], smooth=False)
    c.tone(lid, WD, .32 + .4 * np.clip((YY - 30) / 40, 0, 1), tex=.3)
    glow_add(c, 48, 72, 40, '#ffc040', .35, within=lid)
    for x in range(22, 80, 9):
        c.fill(mline([(x, 33), (x + (x - 48) * .05, 70)]) & lid, WD[0])
    lidr = ndimage.binary_dilation(lid, iterations=3) & ~lid & (YY < 72)
    c.tone(lidr, 'dsteel', t_pillow(lidr, 2) + .1)
    for x, y in ((18, 44), (78, 44), (48, 31)):
        c.px(x, y, R['gold'][4])
    o.put(c); c = Obj()
    # gold heap
    heap = mpoly([(14, 76), (20, 62), (32, 54), (48, 50), (64, 54), (76, 62), (82, 76)])
    c.tone(heap, 'gold', t_sphere(40, 56, 40, 22) * .95 + .05)
    rng = np.random.RandomState(12)
    pts = sorted([(rng.uniform(16, 80), rng.uniform(52, 76)) for _ in range(140)], key=lambda p: p[1])
    for x, y in pts:
        if heap[int(y), int(x)]:
            coin3d(c, x, y, rng.choice([3, 4, 5]), .45, rng.uniform(-.1, .15))
    # goblet, crown, gems in the pile
    cup = mpoly([(26, 44), (36, 44), (35, 50), (32, 53), (30, 53), (27, 50)])
    c.tone(cup, 'gold', t_cylv(31, 6) + .05); c.fill(mell(26, 43, 36, 46), R['gold'][1])
    c.fill(mrect(30, 53, 32, 58), R['gold'][3]); c.fill(mell(27, 57, 35, 60), R['gold'][3])
    crown = mpoly([(56, 52), (57, 44), (60, 48), (63, 42), (66, 48), (69, 44), (70, 52)], smooth=False)
    c.tone(crown, 'gold', t_cylv(63, 8) + .1)
    gem(c, 63, 49, 1.6, ramp('#300408', '#ff9090', 5, '#e02030'))
    for x, y, rp in ((44, 56, ramp('#03200c', '#a0ffc0', 5, '#20c060')), (22, 68, ramp('#060a30', '#a0c8ff', 5, '#3060f0')), (72, 66, ramp('#200420', '#ffa0ff', 5, '#c030c0')), (54, 62, ramp('#300408', '#ff9090', 5, '#e02030'))):
        gem(c, x, y, 2.4, rp)
    o.put(c); c = Obj()
    # chest body (front, slightly from above)
    body = mpoly([(10, 74), (86, 74), (84, 116), (12, 116)], smooth=False)
    c.tone(body, WD, t_pillow(body, 5) * .85, tex=.3)
    for y in (84, 95, 106):
        c.fill(mline([(11, y), (85, y)]) & body, WD[0]); c.fill(mline([(11, y + 1), (85, y + 1)]) & body, WD[4])
    rimb = mpoly([(8, 72), (88, 72), (88, 77), (8, 77)], smooth=False)
    c.tone(rimb, 'gold', t_cylh(74, 3) + .05)
    for x0 in (14, 74):
        band = mpoly([(x0, 77), (x0 + 8, 77), (x0 + 8, 116), (x0, 116)], smooth=False)
        c.tone(band, 'gold', t_cylv(x0 + 4, 5) * .9)
        for y in (82, 96, 110):
            c.fill(mcircle(x0 + 4, y, 1.2), R['gold'][4]); c.px(x0 + 4, y + 1, R['gold'][1])
    # lock plate with skull
    lp = mpoly([(40, 74), (56, 74), (57, 92), (48, 98), (39, 92)])
    c.tone(lp, 'gold', t_pillow(lp, 3) + .05)
    sk = mpoly([(44, 78), (52, 78), (53, 84), (51, 88), (45, 88), (43, 84)])
    c.tone(sk, 'bone', t_pillow(sk, 2) + .05)
    for ex in (45, 50):
        c.fill(mrect(ex, 82, ex + 1, 83), '#100606')
    c.fill(mrect(47, 90, 48, 94), '#100606')
    # corner feet
    for x0 in (10, 80):
        ft = mpoly([(x0, 112), (x0 + 6, 112), (x0 + 7, 118), (x0 - 1, 118)], smooth=False)
        c.tone(ft, 'gold', t_pillow(ft, 2))
    c.rim('#ffe090', .55, 'tl')
    c.outline()
    o.fill(mell(4, 112, 92, 124), '#0a0606')
    o.put(c)
    # spilled coins on floor
    f = Obj()
    for x, y in ((8, 128), (18, 124), (24, 132), (70, 126), (80, 132), (88, 122), (58, 136), (36, 138)):
        coin3d(f, x, y, 5, .45)
    for x0, y0 in ((76, 116), (66, 122)):
        for k in range(4):
            coin3d(f, x0, y0 - k * 1.6, 6, .45)
    f.outline(); o.put(f)
    glow_add(o, 48, 56, 22, '#fff0b0', .2)
    s = Obj()
    for x, y, z in ((30, 48, 2), (66, 40, 2), (50, 46, 1), (20, 60, 1), (76, 58, 1)):
        sparkle(s, x, y, z)
    o.put(s)
    return finish(o, '#ffd070', 12, 20)


# =============================================================== 13 BLOOD ORB STAFF
def card_orb():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#ff6a50'
    o = Obj()
    sky(o, ramp('#0a0208', '#ff8a6a', 11, '#5a0a1e'), (48, 52), 13, .2, 64)
    stars(o, 26, 13, '#ffd0d0', 140)
    ang = np.arctan2(YY - 52, XX - 48); d = np.hypot(XX - 48, YY - 52)
    sw = (np.sin(ang * 3 + d * .22) > .55) & (d > 30) & (d < 70)
    a = o.a[..., :3].astype(float); a[sw] = a[sw] * .7 + C('#c02a3a')[:3] * .3; o.a[..., :3] = a.astype(np.uint8)
    ridge(o, 118, 10, '#120408', 13)
    glow_add(o, 48, 52, 46, '#ff4a3a', .4)
    # staff shaft
    s = Obj()
    WD = ramp('#0a0404', '#a07060', 8, '#3a1a18')
    sh = s.rod((44, 144), (47, 76), 3.2, WD)
    for y in (100, 112, 124):
        s.fill(mrect(42, y, 50, y + 2) & ndimage.binary_dilation(s.mask(), iterations=1), R['dsteel'][3])
    wrap = mrect(41, 84, 51, 96) & ndimage.binary_dilation(s.mask(), iterations=1)
    s.tone(wrap, 'leather', t_cylv(46, 5))
    for y in range(85, 96, 2):
        s.fill(mline([(41, y), (51, y + 1)]) & wrap, R['leather'][0])
    s.outline(); o.put(s)
    # claw prongs (back)
    p = Obj()
    DS = ramp('#06060a', '#c0c0d0', 8, '#4a4a5a')
    for pts in ([(42, 80), (30, 70), (24, 54), (26, 40), (30, 38), (31, 52), (38, 68)], [(52, 80), (64, 70), (70, 54), (68, 40), (64, 38), (63, 52), (56, 68)]):
        m = mpoly(pts); p.tone(m, DS, t_pillow(m, 2.5) + .05)
    cup = mpoly([(36, 76), (60, 76), (56, 84), (40, 84)])
    p.tone(cup, DS, t_pillow(cup, 3))
    p.outline(); o.put(p)
    # orb
    b = Obj()
    orb = mcircle(48, 52, 18.5)
    b.tone(orb, ramp('#1a0206', '#ffb090', 9, '#b0101e'), t_sphere(43, 46, 21) * .85 + .05, tex=0)
    d = np.hypot(XX - 48, YY - 52); ang = np.arctan2(YY - 52, XX - 48)
    for k in range(3):
        swirl = (np.abs(((ang + d * .16 + k * 2.1) % (2 * np.pi)) - np.pi) < .22) & (d < 15) & (d > 3)
        b.fill(swirl & orb, mix('#ff6a50', '#ffd0a0', .3 * k))
    inner = mcircle(48, 53, 6)
    b.tone(inner, ramp('#ff4020', '#ffffff', 5), t_radial(48, 53, 6) + .2, tex=0)
    b.fill(mcircle(48, 53, 1.8), '#ffffff')
    # an eye inside the orb
    eye = mell(42, 50, 54, 56)
    b.tone(eye, ramp('#ff6040', '#fff8d0', 5), .4 + t_radial(48, 53, 6) * .8, tex=0)
    b.fill(mell(47, 50, 49, 56), '#14020a')
    b.fill(mpoly([(32, 44), (38, 37), (42, 36), (36, 44)]), '#ffd0c0'); b.px(37, 39, '#ffffff'); b.px(35, 42, '#ffffff')
    b.fill(mell(52, 63, 60, 66) & orb, '#ff8a70')
    b.rim('#ff8a70', .5, 'br')
    b.outline('#200206')
    o.put(b)
    # claw tips (front) gripping the orb
    q = Obj()
    for pts in ([(26, 46), (32, 42), (36, 46), (31, 48)], [(70, 46), (64, 42), (60, 46), (65, 48)], [(40, 72), (44, 64), (48, 70)], [(56, 72), (52, 64), (48, 70)]):
        m = mpoly(pts, smooth=False); q.tone(m, DS, t_pillow(m, 1.5) + .15)
    q.outline(); o.put(q)
    glow_add(o, 48, 52, 24, '#ff7050', .18)
    # floating runes/particles orbiting
    r = Obj()
    for k in range(9):
        a_ = k * 2 * np.pi / 9 + .3
        x, y = 48 + 30 * np.cos(a_), 52 + 11 * np.sin(a_)
        if y > 52 and abs(x - 48) < 18:
            continue
        r.pts([(int(x), int(y)), (int(x) + 1, int(y)), (int(x), int(y) - 1)], '#ffb0a0' if k % 2 else '#ff5a4a')
    o.put(r)
    return finish(o, '#ff6a50', 13, 18)


# =============================================================== 14 CRYSTAL HEART
def card_heart():
    cam_id(); light([-0.4, -0.7, 0.6]); RIMMIX[0] = '#ffb0c8'
    o = Obj()
    sky(o, ramp('#0a040a', '#ffc0d0', 11, '#5a1a3a'), (48, 50), 14, .12, 60)
    # shrine arch
    SR = ramp('#0a060c', '#b098a8', 8, '#3a2a38')
    for x0 in (8, 72):
        col = mrect(x0, 20, x0 + 16, 112)
        o.tone(col, SR, t_cylv(x0 + 8, 9) * .75, tex=.2)
        for x in range(x0 + 3, x0 + 15, 4):
            o.fill(mrect(x, 26, x, 108), SR[1])
        o.tone(mrect(x0 - 2, 106, x0 + 18, 112), SR, t_cylh(109, 4) * .8)
        o.tone(mrect(x0 - 2, 18, x0 + 18, 24), SR, t_cylh(21, 4) * .8)
    arch = (np.hypot(XX - 48, (YY - 24) * 1.1) < 40) & (np.hypot(XX - 48, (YY - 24) * 1.1) > 32) & (YY < 24)
    o.tone(arch, SR, t_pillow(arch, 3) * .8, tex=.2)
    for a_ in np.linspace(np.pi * 1.06, np.pi * 1.94, 9):
        o.fill(mline([(48 + 32 * np.cos(a_), 24 + 29 * np.sin(a_)), (48 + 40 * np.cos(a_), 24 + 36 * np.sin(a_))]) & arch, SR[1])
    # floor
    fl = YY >= 112
    o.tone(fl, SR, .2 + .3 * np.clip((YY - 112) / 32, 0, 1), tex=.15)
    for y in (118, 128):
        o.fill(mrect(0, y, W, y), SR[0])
    # rose petals & vines on pillars
    v = Obj()
    for x0, sg in ((12, 1), (84, -1)):
        pts = cubic((x0, 112), (x0 + sg * 10, 90), (x0 - sg * 4, 60), (x0 + sg * 6, 24), 40)
        v.stroke(pts, 1.6, 1, '#1a3a1a')
        for i in range(4, 40, 7):
            x, y = pts[i]
            lm = leaf_poly((x, y), (x + sg * 4, y - 3), 1.8)[0]
            v.tone(mpoly(lm), 'green', .5)
            if i % 2:
                rs = mcircle(x - sg * 2, y + 1, 2.2); v.tone(rs, ramp('#2a0410', '#ff90a0', 5, '#c01838'), t_sphere(x - sg * 2 - .6, y, 2.4))
    v.outline(); o.put(v)
    glow_add(o, 48, 56, 44, '#ff3a7a', .35)
    rays(o, 48, 56, '#ff90b0', 10, 3, 18, 64)
    # pedestal
    p = Obj()
    top = mpoly([(26, 88), (70, 88), (66, 94), (30, 94)], smooth=False)
    p.tone(top, SR, t_pillow(top, 2) + .15)
    col = mrect(34, 94, 62, 112)
    p.tone(col, SR, t_cylv(48, 15))
    for x in (39, 44, 52, 57):
        p.fill(mrect(x, 96, x, 110), SR[1])
    base = mpoly([(28, 112), (68, 112), (74, 120), (22, 120)], smooth=False)
    p.tone(base, SR, t_pillow(base, 2) + .1)
    p.fill(mrect(27, 89, 69, 89), mix(SR[5], '#ff6a9a', .5))
    p.rim('#ffb0c8', .4, 'tl'); p.outline(); o.put(p)
    # heart crystal (big, faceted)
    h = Obj()
    hp = [(48, 36), (42, 26), (31, 22), (21, 28), (18, 40), (24, 54), (36, 66), (48, 80), (60, 66), (72, 54), (78, 40), (75, 28), (65, 22), (54, 26)]
    HR = ramp('#1a0208', '#ffc8d8', 9, '#b81a40')
    h.facets((40, 42), hp, HR, -.12)
    inner = [(48, 44), (42, 36), (34, 35), (29, 40), (30, 49), (48, 68), (66, 49), (67, 40), (62, 35), (54, 36)]
    h.facets((44, 46), inner, HR, .02)
    for q in inner:
        h.fill(mline([(46, 48), q]), HR[4])
    for a_, b_ in zip(hp, inner):
        h.fill(mline([a_, b_]), HR[2])
    core = mpoly([(48, 50), (44, 46), (41, 48), (42, 53), (48, 60), (54, 53), (55, 48), (52, 46)])
    h.tone(core, ramp('#ff5080', '#ffffff', 5), .3 + t_radial(48, 52, 9), tex=0)
    h.pts([(26, 30), (27, 29), (28, 29), (24, 33), (24, 34), (23, 36)], '#ffe8f0')
    h.fill(mline([(32, 27), (38, 30)]), '#ffd0e0')
    h.rim('#ffb0c8', .5, 'br')
    h.outline('#24020c')
    o.put(h)
    glow_add(o, 48, 52, 12, '#ffffff', .15)
    # floating shards
    sh = Obj()
    for x, y, r_ in ((14, 70, 3), (82, 64, 3.5), (20, 46, 2), (78, 84, 2.2)):
        sh.facets((x - .5, y - .5), [(x, y - r_ * 1.5), (x + r_, y), (x, y + r_ * 1.5), (x - r_, y)], HR, .15)
    sh.outline(); o.put(sh)
    s = Obj()
    for x, y, z in ((26, 20, 2), (74, 22, 1), (70, 76, 1), (16, 58, 1)):
        sparkle(s, x, y, z, '#ffe0e8', '#ff7aa0')
    o.put(s)
    return finish(o, '#ffb0c8', 14, 16)


if __name__ == '__main__':
    todo = sys.argv[1:] or [n[5:] for n in dir() if n.startswith('card_')]
    for n in todo:
        save(globals()['card_' + n](), n)
        print('built', n)
