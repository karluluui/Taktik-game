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
    if STYLE['retro']:
        g = np.floor(g * 2) / 2 * k * .6
    else:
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
def card_scales_v1():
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
    LX, LY, RX, RY = 22, 40, 74, 32          # tilted: potion side heavier
    beam = cubic((LX, LY), (34, 26), (62, 22), (RX, RY), 50)
    s.stroke(beam, 4, 4, G[5])
    bm = s.mask() & (YY < 44)
    s.tone(bm, G, t_pillow(bm, 2))
    s.facets((48, 20), [(48, 6), (52, 18), (48, 30), (44, 18)], G)
    s.tone(mcircle(48, 26, 3.5), G, t_sphere(47, 25, 3.8))
    s.fill(mcircle(48, 26, 1.6), R['red'][3]); s.px(47, 25, '#ffffff')
    PL = {LX: LY + 32, RX: RY + 32}
    for x, y in ((LX, LY), (RX, RY)):
        s.tone(mcircle(x, y + 1, 2.6), G, t_sphere(x - .5, y + .5, 2.8))
        for dx in (-9, 0, 9):
            s.fill(mline([(x, y + 3), (x + dx, PL[x])]), G[3] if dx <= 0 else G[2])
        py = PL[x]
        pan = mpoly([(x - 11, py), (x + 11, py), (x + 8, py + 7), (x - 8, py + 7)])
        s.tone(pan, G, t_pillow(pan, 3))
        s.fill(mrect(x - 11, py, x + 11, py), G[7])
    # left pan: glowing potion
    p = Obj()
    py = PL[LX]; cx = LX
    bot = mpoly([(cx - 3, py - 16), (cx + 3, py - 16), (cx + 8, py - 8), (cx + 6, py), (cx - 6, py), (cx - 8, py - 8)])
    p.tone(bot, R['purple'] + ['#ffffff'], t_pillow(bot, 4) + .15)
    p.fill(bot & (YY < py - 10), '#9aa0c8'); p.fill(bot & (YY == py - 10), R['purple'][4])
    p.tone(mrect(cx - 2, py - 22, cx + 2, py - 16), 'white', t_cylv(cx, 3) * .9)
    p.tone(mrect(cx - 2, py - 25, cx + 2, py - 23), 'wood', t_cylv(cx, 3))
    p.px(cx - 5, py - 8, '#ffffff'); p.px(cx - 4, py - 6, '#ffffff'); p.px(cx + 3, py - 4, R['purple'][4])
    p.outline()
    glow_add(o, cx, py - 8, 16, '#b060e0', .35)
    # right pan: coins
    py = PL[RX]
    for k, (dx, dy) in enumerate(((-6, -2), (0, -2), (6, -2), (-3, -5), (3, -5), (0, -8))):
        coin3d(p, RX + dx, py + dy, 6)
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
def card_owl_old():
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
def card_orb_v1():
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



# =============================================================== 15 BLOOD CHALICE
def card_chalice():
    cam_id(); light([-0.45, -0.65, 0.6]); RIMMIX[0] = '#ff6a50'
    o = Obj()
    sky(o, ramp('#080206', '#ff7060', 11, '#4a0a14'), (48, 46), 15, .14, 60)
    moon(o, 48, 34, 24, ('#3a0810', '#7a141c', '#b8282a', '#f05a44'))
    for x, y, r_ in ((38, 26, 4), (56, 40, 3), (44, 46, 2.5), (60, 22, 2)):
        o.fill(mcircle(x, y, r_), '#8a1a1e'); o.fill(mcircle(x + .7, y + .7, r_ - 1), '#a8242a')
    stars(o, 22, 15, '#ffc0b0', 90)
    # gothic altar backdrop
    SR = ramp('#060306', '#8a5a62', 8, '#2a1418')
    for x0 in (6, 76):
        sp = mpoly([(x0, 120), (x0, 46), (x0 + 7, 26), (x0 + 14, 46), (x0 + 14, 120)], smooth=False)
        o.tone(sp, SR, t_cylv(x0 + 7, 8) * .7, tex=.2)
        o.fill(mpoly([(x0 + 4, 74), (x0 + 4, 58), (x0 + 7, 52), (x0 + 10, 58), (x0 + 10, 74)], smooth=False), '#1a0408')
        glow_add(o, x0 + 7, 64, 8, '#ff3a2a', .4, within=mpoly([(x0 + 4, 74), (x0 + 4, 58), (x0 + 7, 52), (x0 + 10, 58), (x0 + 10, 74)], smooth=False))
    alt = mpoly([(4, 112), (92, 112), (92, 144), (4, 144)], smooth=False)
    o.tone(alt, SR, t_cylh(112, 22) * .75, tex=.2)
    cloth = mpoly([(18, 112), (78, 112), (76, 142), (70, 136), (64, 142), (58, 136), (52, 142), (46, 136), (40, 142), (34, 136), (28, 142), (22, 136), (20, 142)], smooth=False)
    o.tone(cloth, 'blood', t_pillow(cloth, 4) * .8, tex=.1)
    o.fill(mrect(18, 113, 78, 114), R['gold'][3])
    for x in range(24, 76, 8):
        o.fill(mline([(x, 116), (x + 1, 136)]) & cloth, R['blood'][1])
    glow_add(o, 48, 60, 46, '#ff3a2a', .3)
    # candles
    for cx, h in ((14, 18), (24, 12), (72, 12), (82, 18)):
        c = Obj()
        wax = mrect(cx - 2, 112 - h, cx + 2, 112)
        c.tone(wax, ramp('#2a0606', '#e0a090', 6, '#8a2020'), t_cylv(cx, 3) + .1)
        c.fill(mrect(cx - 2, 112 - h + 2, cx - 2, 112 - h + 6), R['blood'][3])
        c.outline(); o.put(c)
        glow_add(o, cx, 112 - h - 4, 10, '#ffb050', .3)
        f = Obj(); flame(f, cx, 112 - h, 6, 1.8, ramp('#8a1a06', '#fff6c0', 7, '#ff8a20')); o.put(f)
    # chalice
    g = Obj()
    GD = R['gold']
    foot = mpoly([(32, 110), (64, 110), (58, 102), (52, 98), (44, 98), (38, 102)])
    g.tone(foot, 'gold', t_pillow(foot, 3) + .05)
    stem = mpoly([(45, 98), (51, 98), (50, 74), (46, 74)], smooth=False)
    g.tone(stem, 'gold', t_cylv(48, 3.5))
    g.facets((48, 86), [(48, 80), (55, 86), (48, 92), (41, 86)], 'gold')
    knob = mell(42, 72, 54, 77); g.tone(knob, 'gold', t_sphere(46, 73, 7, 3))
    bowl = mpoly([(22, 36), (74, 36), (72, 48), (66, 60), (56, 70), (48, 72), (40, 70), (30, 60), (24, 48)])
    g.tone(bowl, 'gold', t_cylv(46, 27) * .95)
    # engraving band and gems
    band = mpoly([(23, 44), (73, 44), (71, 50), (25, 50)], smooth=False) & bowl
    g.tone(band, 'gold', t_cylv(46, 27) * .7)
    for x in range(28, 70, 4):
        g.fill(mline([(x, 45), (x + 2, 49)]) & band, GD[1])
    # skull relief
    sk = mpoly([(44, 60), (52, 60), (53, 64), (51, 67), (45, 67), (43, 64)])
    g.tone(sk & bowl, 'gold', t_pillow(sk, 2) + .2)
    # rim
    rim = mell(21, 32, 75, 41)
    g.tone(rim & ~mell(24, 33.5, 72, 39.5), 'gold', t_cylh(36, 5) + .1)
    blood = mell(24, 33.5, 72, 39.5)
    g.tone(blood, ramp('#1a0204', '#ff8070', 7, '#a0101a'), .3 + t_radial(40, 35, 26) * .7, tex=0)
    g.fill(mell(34, 34, 46, 36), '#ff6a5a')
    # overflowing drips
    for x0, l in ((26, 14), (35, 22), (59, 18), (69, 10)):
        d = Obj()
        pts = [(x0, 38), (x0 + 1, 38 + l * .5), (x0, 38 + l)]
        d.stroke(pts, 2.2, 1.4, R['blood'][3])
        g.fill(d.mask() & bowl, R['blood'][3])
        g.fill(mcircle(x0, 38 + l, 1.6) & bowl, R['blood'][2]); g.px(x0 - 1, 38 + l - 1, '#ff8a70')
        g.fill(mline([(x0 - .6, 39), (x0 - .6, 36 + l)]) & bowl, R['blood'][4])
    g.rim('#ff8a70', .5, 'br')
    g.outline()
    o.put(g)
    o.fill(mell(30, 109, 66, 113), '#3a0408')
    glow_add(o, 48, 36, 18, '#ff6a50', .2)
    return finish(o, '#ff6a50', 15, 18)


# =============================================================== 16 SPROUT OF LIFE
def card_sprout():
    cam_id(); light([-0.3, -0.8, 0.55]); RIMMIX[0] = '#a0ffd0'
    o = Obj()
    sky(o, ramp('#030a08', '#b0ffd8', 11, '#0e3a2c'), (48, 70), 16, .12, 58)
    rays(o, 48, -10, '#a0ffd0', 7, 4, 4, 140)
    trees(o, [(6, 104, 14), (90, 100, 15)], '#03100a', 16)
    # big background roots
    WD = ramp('#040806', '#5a7a5a', 8, '#1a2a1e')
    for pts in (((0, 98), (24, 80), (34, 106)), ((96, 92), (72, 78), (64, 108))):
        o.stroke(bezier(*pts, 30), 7, 3, WD[2])
    glow_add(o, 48, 82, 48, '#40e0a0', .3)
    # mossy stump / soil mound
    m = Obj()
    soil = mpoly([(6, 144), (10, 118), (26, 106), (48, 102), (70, 106), (86, 118), (90, 144)])
    m.tone(soil, ramp('#060a06', '#6a7a40', 8, '#2a3a1a'), t_pillow(soil, 8) * .8, tex=.35)
    for x, y in ((20, 120), (34, 112), (62, 112), (76, 122), (50, 124), (30, 132), (68, 134)):
        st = mell(x - 3, y - 2, x + 3, y + 2)
        m.tone(st, ramp('#2a3028', '#c0c8b0', 6, '#6a7464'), t_sphere(x - 1, y - 1, 3.5, 2.4) * .8 + .2)
    tufts(m, 104, 140, '#1a4a24', '#5aa040', 16, 40)
    # glowing runes in stones
    for x, y in ((34, 112), (62, 112)):
        m.fill(mrect(x - 1, y - 1, x, y), '#a0ffd0')
    m.outline(); o.put(m)
    # the sprout: curling stem
    p = Obj()
    stem_pts = cubic((48, 106), (44, 86), (56, 70), (48, 50), 40)
    p.stroke(stem_pts, 4, 2.4, '#2a6a24')
    st = p.mask()
    p.tone(st, ramp('#0a2a0a', '#c0ff90', 7, '#3a9a30'), t_cylv(48, 4) + .05, tex=0)
    # leaves (big, veined)
    for base, tip, w_, bend in (((47, 88), (22, 76), 8, 3), ((50, 78), (76, 64), 8, -3), ((48, 60), (30, 46), 6.5, 2), ((49, 56), (66, 40), 6.5, -2)):
        pts, nrm = leaf_poly(base, tip, w_, bend)
        lm = mpoly(pts)
        p.tone(lm, ramp('#062a0a', '#d0ffa0', 8, '#3aa030'), .35 + .55 * t_sphere((base[0] * .3 + tip[0] * .7) - 2, (base[1] * .3 + tip[1] * .7) - 2, w_ * 2.2, w_ * 1.8), tex=.05)
        mid = bezier(base, ((base[0] + tip[0]) / 2 + nrm[0] * bend * .6, (base[1] + tip[1]) / 2 + nrm[1] * bend * .6), tip, 14)
        p.fill(mline(mid) & lm, '#a0f080')
        for i in range(3, 12, 3):
            x, y = mid[i]; dx, dy = tip[0] - base[0], tip[1] - base[1]
            for sg in (-1, 1):
                p.fill(mline([(x, y), (x + dx * .12 + sg * nrm[0] * w_ * .7, y + dy * .12 + sg * nrm[1] * w_ * .7)]) & lm, '#2a7a24')
    # top bud with light
    bud = mpoly([(48, 50), (44, 44), (45, 36), (48, 32), (51, 36), (52, 44)])
    p.tone(bud, ramp('#0a3a1a', '#ffffff', 6, '#80ffb0'), .3 + t_radial(48, 40, 9), tex=0)
    p.rim('#c0ffd8', .5, 'tl')
    p.outline()
    o.put(p)
    glow_add(o, 48, 40, 20, '#c0ffd8', .3)
    # fireflies / spores
    f = Obj()
    rng = np.random.RandomState(16)
    for _ in range(20):
        x, y = rng.uniform(12, 84), rng.uniform(16, 100)
        f.px(int(x), int(y), '#d0ffe0')
        if rng.rand() < .4:
            f.pts([(int(x) - 1, int(y)), (int(x) + 1, int(y)), (int(x), int(y) - 1), (int(x), int(y) + 1)], '#40c080')
    o.put(f)
    s = Obj(); sparkle(s, 48, 28, 3, '#ffffff', '#80ffb0'); sparkle(s, 30, 40, 1, '#ffffff', '#80ffb0'); sparkle(s, 70, 30, 1, '#ffffff', '#80ffb0'); o.put(s)
    return finish(o, '#a0ffd0', 16, 10)


# =============================================================== 17 WAR SPEAR
def card_spear():
    cam_id(); light([-0.5, -0.6, 0.62]); RIMMIX[0] = '#ffc070'
    o = Obj()
    sky(o, ramp('#100608', '#ffc070', 11, '#8a2a1a'), (30, 70), 17, .12, 70)
    # setting sun
    sun = mcircle(28, 74, 14)
    o.tone(sun, ramp('#ff8a30', '#fff6c0', 5), .4 + t_radial(28, 74, 14) * .7, tex=0)
    for y in (70, 76, 81):
        o.fill(mrect(10, y, 46, y) & sun, '#ffa040')
    ridge(o, 92, 22, '#2a1218', 17, 1.4)
    ridge(o, 106, 12, '#1a0a10', 18, 1.2)
    # battlefield: broken spears / banners silhouettes
    for x, ang_, h in ((10, 12, 26), (22, -8, 18), (70, 18, 22), (86, -6, 28), (60, -14, 14)):
        tx = x + h * np.sin(np.radians(ang_)); ty = 118 - h * np.cos(np.radians(ang_))
        o.fill(mline([(x, 118), (tx, ty)]), '#140808')
        o.fill(mpoly([(tx, ty), (tx + 1.5, ty + 3), (tx - 1.5, ty + 3)], smooth=False), '#241414')
        if x in (22, 86):
            o.fill(mpoly([(tx, ty + 3), (tx + 8, ty + 5), (tx + 6, ty + 8), (tx + 9, ty + 11), (tx, ty + 10)]), '#3a0a0e')
    ground(o, 116, ramp('#0e0806', '#3a2214', 6), 17)
    # smoke
    soft_clouds(o, [(70, 98, 8), (82, 94, 6), (14, 100, 7)], ramp('#1a0e0e', '#6a4a40', 6), None, .5)
    # crows
    for x, y in ((62, 40), (70, 34), (56, 30)):
        o.fill(mline([(x - 3, y - 1), (x, y + 1), (x + 3, y - 1)]), '#1a0a0a')
    # spear diagonal, big, close
    s = Obj()
    WD = ramp('#0e0604', '#d0a070', 8, '#5a3418')
    s.rod((14, 142), (56, 52), 3.6, WD)
    for t in np.linspace(.15, .4, 9):
        x, y = 14 + (56 - 14) * t, 142 + (52 - 142) * t
        s.fill(mline([(x - 3, y + 1), (x + 3, y - 2)]), R['leather'][1])
        s.fill(mline([(x - 3, y), (x + 3, y - 3)]), R['leather'][3])
    sock = mpoly([(53, 58), (60, 56), (64, 44), (58, 40), (51, 50)])
    s.tone(sock, 'dsteel', t_pillow(sock, 2) + .1)
    for t in (.3, .65):
        s.fill(mline([(52 + 7 * t, 54 - 12 * t), (59 + 3 * t, 55 - 12 * t)]), R['gold'][3])
    tip = (80, 4); base = (61, 44)
    pts, nrm = leaf_poly(base, tip, 10, 0)
    bl = mpoly(pts)
    dx, dy = tip[0] - base[0], tip[1] - base[1]
    side = ((XX - base[0]) * nrm[0] + (YY - base[1]) * nrm[1])
    s.tone(bl, 'steel', np.where(side > 0, .9, .45) + .15 * t_radial(70, 22, 18), tex=.05)
    s.fill(mline([base, (base[0] + dx * .88, base[1] + dy * .88)]) & bl, R['steel'][1])
    s.fill(mline([(base[0] + nrm[0], base[1] + nrm[1]), (base[0] + dx * .82 + nrm[0], base[1] + dy * .82 + nrm[1])]) & bl, R['steel'][4])
    edge = bl & ~ndimage.binary_erosion(bl) & (side > 0)
    s.fill(edge, '#ffffff')
    for k in range(4):
        t = .2 + k * .15
        cx_, cy_ = base[0] + dx * t - nrm[0] * 3.5, base[1] + dy * t - nrm[1] * 3.5
        s.fill(mcircle(cx_, cy_, .9), R['gold'][3])
    for sg in (-1, 1):
        w_ = mpoly([(61 - nrm[0] * 0, 46), (61 + sg * nrm[0] * 12 + 1, 46 + sg * nrm[1] * 12 + 2), (61 + sg * nrm[0] * 8 - 1, 46 + sg * nrm[1] * 8 + 6)], smooth=False)
        s.tone(w_, 'gold', t_pillow(w_, 1.5) + .15)
    s.facets((14, 142), [(10, 140), (16, 137), (17, 143), (10, 146)], 'dsteel')
    s.rim('#ffc070', .55, 'tl')
    s.outline()
    o.put(s)
    r = Obj()
    for k, (c1, c2, c3, w0) in enumerate((((44, 60), (30, 68), (14, 62), 6), ((46, 66), (34, 84), (18, 88), 5.5), ((50, 66), (46, 90), (32, 108), 5))):
        pts = cubic((55, 54), c1, c2, c3, 36)
        r.stroke(pts, w0, 2.2, '#000000')
    rm = r.mask(); r = Obj()
    r.tone(rm, 'blood', t_pillow(rm, 2) + .1 + .12 * np.sin(XX * .5 + YY * .3), tex=0)
    for k in range(3):
        r.fill(rm & (((XX + YY * 1.4) % 9) < 1), R['blood'][1])
    r.fill(rm & ~ndimage.binary_erosion(rm) & (YY < 70), R['gold'][3])
    r.rim('#ffb070', .5, 'tl')
    r.outline()
    o.put(r)
    s2 = Obj(); sparkle(s2, 78, 8, 2); o.put(s2)
    glow_add(o, 72, 22, 20, '#fff0c0', .15)
    return finish(o, '#ffc070', 17, 18)



def sword(o, hilt, tip, wb=4.5, guard=9, grip=11, pommel=2.4, steel='steel', glow=None):
    """straight longsword from hilt point (guard centre) to tip"""
    hx, hy = hilt; tx, ty = tip
    dx, dy = tx - hx, ty - hy; L = np.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    pts = [(hx + nx * wb / 2, hy + ny * wb / 2), (tx - ux * wb * 1.2 + nx * wb / 2, ty - uy * wb * 1.2 + ny * wb / 2), (tx, ty),
           (tx - ux * wb * 1.2 - nx * wb / 2, ty - uy * wb * 1.2 - ny * wb / 2), (hx - nx * wb / 2, hy - ny * wb / 2)]
    bl = mpoly(pts, smooth=False)
    side = (XX - hx) * nx + (YY - hy) * ny
    o.tone(bl, steel, np.where(side > 0, .9, .5) + .1, tex=.03)
    o.fill(mline([(hx + ux * 2, hy + uy * 2), (tx - ux * wb * 2, ty - uy * wb * 2)]) & bl, R[steel][1])
    if glow:
        for t in np.linspace(.15, .7, 5):
            o.fill(mcircle(hx + dx * t - nx * .8, hy + dy * t - ny * .8, .8), glow)
    gpts = [(hx + nx * guard - ux, hy + ny * guard - uy), (hx + nx * guard + ux * 2, hy + ny * guard + uy * 2),
            (hx - nx * guard + ux * 2, hy - ny * guard + uy * 2), (hx - nx * guard - ux, hy - ny * guard - uy)]
    gm = mpoly([(hx + nx * (guard + 1) - ux * 2.5, hy + ny * (guard + 1) - uy * 2.5), (hx + nx * guard + ux * 1.5, hy + ny * guard + uy * 1.5),
                (hx - nx * guard + ux * 1.5, hy - ny * guard + uy * 1.5), (hx - nx * (guard + 1) - ux * 2.5, hy - ny * (guard + 1) - uy * 2.5),
                (hx - ux * 1.5, hy - uy * 1.5)], smooth=False)
    o.tone(gm, 'gold', t_pillow(gm, 1.5) + .1)
    gx0, gy0 = hx - ux * 1.5, hy - uy * 1.5
    gx1, gy1 = hx - ux * (grip + 1.5), hy - uy * (grip + 1.5)
    o.rod((gx0, gy0), (gx1, gy1), 2.2, 'leather')
    for t in np.linspace(0, 1, int(grip / 2)):
        x, y = gx0 + (gx1 - gx0) * t, gy0 + (gy1 - gy0) * t
        o.fill(mline([(x + nx * 1.2, y + ny * 1.2), (x - nx * 1.2 + ux, y - ny * 1.2 + uy)]), R['leather'][0])
    pm = mcircle(gx1 - ux * pommel, gy1 - uy * pommel, pommel)
    o.tone(pm, 'gold', t_sphere(gx1 - ux * pommel - .6, gy1 - uy * pommel - .6, pommel + .3))
    return bl


# =============================================================== 18 KNIGHT (bust, facing you)
def card_knight_old():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#c0c8f0'
    o = Obj()
    sky(o, ramp('#06060c', '#c0c8f0', 11, '#2a2a4a'), (48, 40), 18, .1, 60)
    SR = ramp('#06060a', '#6a6a80', 8, '#22222e')
    for x0 in (6, 74):
        col = mrect(x0, 0, x0 + 16, 144); o.tone(col, SR, t_cylv(x0 + 8, 9) * .7, tex=.2)
        for x in range(x0 + 3, x0 + 15, 4):
            o.fill(mrect(x, 0, x, 144), SR[1])
    # banners
    for x in (24, 60):
        b = mpoly([(x, 4), (x + 12, 4), (x + 12, 62), (x + 6, 56), (x, 62)], smooth=False)
        o.tone(b, 'blood', t_cylv(x + 6, 7) * .7)
        o.fill(mpoly([(x + 6, 18), (x + 10, 28), (x + 6, 40), (x + 2, 28)], smooth=False), R['gold'][2])
        o.fill(mrect(x - 1, 4, x + 13, 5), R['gold'][1])
    glow_add(o, 48, 50, 40, '#8090d0', .3)
    K = Obj()
    DS = ramp('#06060c', '#e8ecff', 9, '#5a6080')
    # cape behind shoulders
    cape = mpoly([(6, 144), (12, 104), (24, 92), (72, 92), (84, 104), (90, 144)])
    K.tone(cape, 'blood', t_pillow(cape, 6) * .8, tex=.1)
    for x in (16, 28, 68, 80):
        K.fill(mline([(x, 100), (x + (x - 48) // 6, 144)]) & cape, R['blood'][1])
    # chest plate
    chest = mpoly([(24, 96), (72, 96), (76, 120), (68, 144), (28, 144), (20, 120)])
    K.tone(chest, DS, t_cylv(44, 28) * .85, tex=.04)
    K.fill(mline([(48, 98), (48, 144)]) & chest, DS[6]); K.fill(mline([(49, 98), (49, 144)]) & chest, DS[2])
    for y in (122, 132):
        K.fill(mline([(26, y), (70, y)]) & chest, DS[1]); K.fill(mline([(26, y + 1), (70, y + 1)]) & chest, DS[5])
    # lion emblem
    em = mpoly([(42, 104), (54, 104), (55, 114), (48, 120), (41, 114)])
    K.tone(em, 'gold', t_pillow(em, 2) + .05)
    K.fill(mpoly([(45, 107), (51, 107), (50, 113), (48, 115), (46, 113)]), R['blood'][2])
    # pauldrons (layered)
    for sg in (-1, 1):
        for k in range(3):
            pm = mpoly([(48 + sg * 18, 92 + k * 6), (48 + sg * 34, 90 + k * 6), (48 + sg * 44, 100 + k * 6), (48 + sg * 42, 108 + k * 6), (48 + sg * 22, 104 + k * 6)])
            K.tone(pm, DS, t_sphere(48 + sg * 28 - 4, 92 + k * 6, 20, 10) * .8 + .15 - .06 * k)
            K.fill(pm & ~ndimage.binary_erosion(pm) & (YY > 98 + k * 6), R['gold'][2])
        for k in range(3):
            K.fill(mcircle(48 + sg * (24 + k * 7), 96 + k, .9), R['gold'][3])
    # gorget
    gor = mpoly([(32, 84), (64, 84), (68, 98), (28, 98)], smooth=False)
    K.tone(gor, DS, t_cylv(48, 20) * .85)
    for y in (88, 93):
        K.fill(mline([(30, y), (66, y)]) & gor, DS[1])
    # great helm, facing viewer
    helm = mpoly([(30, 86), (28, 56), (32, 40), (40, 32), (48, 30), (56, 32), (64, 40), (68, 56), (66, 86), (48, 90)])
    K.tone(helm, DS, t_sphere(42, 46, 22, 34) * .9 - .05, tex=.03)
    K.fill(mline([(48, 31), (48, 88)]) & helm, DS[7])
    K.fill(mline([(49, 31), (49, 88)]) & helm, DS[3])
    # visor slit with glowing eyes
    slit = mpoly([(31, 55), (46, 58), (50, 58), (65, 55), (65, 60), (50, 62), (46, 62), (31, 60)], smooth=False)
    K.fill(slit, '#05050a')
    for ex in (40, 56):
        K.fill(mell(ex - 3, 58, ex + 3, 60), '#5aa0ff'); K.fill(mrect(ex - 1, 59, ex + 1, 59), '#e0f0ff')
    # breathing holes
    for y in (68, 72, 76):
        for x in (38, 42, 54, 58):
            K.px(x + (1 if x > 48 else 0), y, '#0a0a12')
    # brow ridge & gold trim
    trim = mpoly([(30, 52), (48, 54), (66, 52), (66, 54), (48, 56), (30, 54)], smooth=False)
    K.tone(trim, 'gold', t_cylh(53, 2) + .1)
    K.fill(helm & ~ndimage.binary_erosion(helm, iterations=1) & (YY > 64), R['gold'][2])
    # crest / plume
    pl = Obj()
    plume = mpoly(bezier((46, 34), (52, 12), (78, 6), 14) + bezier((78, 6), (60, 18), (54, 36), 12))
    pl.tone(plume, 'blood', t_pillow(plume, 3) + .15, tex=.1)
    for t in np.linspace(.1, .9, 9):
        x, y = bezier((47, 34), (53, 14), (76, 8), 20)[int(t * 19)]
        pl.fill(mline([(x, y), (x + 5, y + 4)]) & plume, R['blood'][1])
    K.put(pl)
    K.rim('#c0c8f0', .55, 'tl')
    K.outline()
    o.put(K)
    glow_add(o, 48, 59, 12, '#5aa0ff', .2)
    # sword hilt over shoulder
    return finish(o, '#c0c8f0', 18, 10)


# =============================================================== 19 SWORD IN STONE
def card_stone():
    cam_id(); light([-0.3, -0.85, 0.45]); RIMMIX[0] = '#fff0a0'
    o = Obj()
    sky(o, ramp('#060806', '#fff0a0', 11, '#2a3a1a'), (48, 26), 19, .1, 70)
    rays(o, 48, -6, '#fff0b0', 6, 1, 0, 150)
    trees(o, [(6, 100, 15), (92, 96, 16)], '#060a06', 19)
    ridge(o, 104, 8, '#0c140a', 19)
    glow_add(o, 48, 40, 52, '#fff0a0', .3)
    gm = YY >= 112
    o.tone(gm, ramp('#080c06', '#5a7a34', 7), .3 + .35 * np.clip((YY - 112) / 30, 0, 1), tex=.25)
    tufts(o, 110, 140, '#2c6430', '#6cac44', 19, 34)
    # boulder
    b = Obj()
    rock = mpoly([(8, 132), (12, 108), (22, 94), (36, 86), (58, 84), (74, 92), (86, 106), (90, 132), (70, 138), (30, 138)])
    RK = ramp('#0a0a0c', '#c8c4b0', 9, '#5a5850')
    b.tone(rock, RK, t_pillow(rock, 12) * .9, tex=.3)
    for pts in ([(22, 100), (30, 112), (28, 124)], [(70, 96), (64, 110), (72, 122)], [(40, 120), (50, 130)]):
        b.fill(mline(pts) & rock, RK[0])
        b.fill(mline([(x + 1, y) for x, y in pts]) & rock, RK[5])
    # moss on top
    moss = rock & (YY < 98 + 2 * np.sin(XX * .4)) | (rock & (XX < 20) & (YY < 116))
    b.tone(moss, 'moss', t_pillow(rock, 6) * .8 + .1, tex=.3)
    # runes glowing
    for x, y in ((26, 116), (36, 108), (62, 108), (72, 118)):
        b.fill(mrect(x, y, x, y + 3) | mrect(x - 1, y + 1, x + 1, y + 1), '#ffe060')
        glow_add(b, x, y + 1, 4, '#ffe060', .3, within=rock)
    b.outline(); o.put(b)
    # crack where sword enters
    c = Obj(); c.fill(mell(42, 86, 54, 90), '#0a0806'); o.put(c)
    glow_add(o, 48, 88, 10, '#fff0a0', .4)
    # sword
    s = Obj()
    sword(s, (48, 52), (48, 92), 6, 11, 14, 3, glow='#7ad0ff')
    s.rim('#fff0a0', .5, 'tl')
    s.outline()
    o.put(s)
    o.fill(mell(41, 87, 55, 90) & ~mrect(45, 0, 51, 89), '#0a0806')
    # ivy vine on blade
    v = Obj()
    pts = cubic((44, 92), (54, 80), (42, 72), (50, 62), 24)
    v.stroke(pts, 1.2, .8, '#2a6a24')
    for i in range(2, 24, 5):
        x, y = pts[i]; lp, _ = leaf_poly((x, y), (x + (3 if i % 2 else -3), y - 2), 1.5)
        v.tone(mpoly(lp), 'green', .6)
    v.outline(); o.put(v)
    s2 = Obj()
    for x, y, z in ((48, 28, 3), (30, 60, 1), (66, 50, 1), (58, 36, 1)):
        sparkle(s2, x, y, z, '#ffffff', '#ffe060')
    o.put(s2)
    # butterflies / light motes
    f = Obj(); rng = np.random.RandomState(19)
    for _ in range(14):
        f.px(int(rng.uniform(14, 82)), int(rng.uniform(20, 86)), '#fff6c0')
    o.put(f)
    return finish(o, '#fff0a0', 19, 8)


# =============================================================== 20 SPIN ATTACK
def card_spin():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#a0d8ff'
    o = Obj()
    sky(o, ramp('#04060e', '#a0d8ff', 11, '#163a6a'), (48, 72), 20, .25, 62)
    for pts in ([(14, 10), (18, 22), (13, 30), (18, 42)], [(82, 14), (78, 26), (84, 34), (80, 44)]):
        o.fill(mline(pts), '#e0f4ff'); o.fill(ndimage.binary_dilation(mline(pts)) & ~mline(pts), '#3a80c8')
    # ground: cracked stone arena with dust ring
    fl = YY >= 108
    o.tone(fl, ramp('#06080e', '#5a6a8a', 7), .25 + .35 * np.clip((YY - 108) / 34, 0, 1), tex=.25)
    for a_ in np.linspace(0, 2 * np.pi, 12, endpoint=False):
        o.fill(mline([(48 + 6 * np.cos(a_), 124 + 2 * np.sin(a_)), (48 + 46 * np.cos(a_), 124 + 14 * np.sin(a_))]) & fl, '#0a0c14')
    glow_add(o, 48, 72, 48, '#3a80c8', .45)
    # whirlwind rings (behind)
    w = Obj()
    for r_, k, col in ((40, .36, '#2a5a9a'), (34, .3, '#4a8ad0'), (27, .3, '#80c0f0')):
        ring = np.abs(np.hypot((XX - 48) / 1.0, (YY - 74) / k / 3.3) - r_) < 1.3
        front = YY > 74
        w.fill(ring & ~front, col)
    o.put(w)
    # slashing arcs
    from icons import slash
    a = Obj()
    slash(a, 48, 72, 34, np.radians(150), np.radians(330), 7, ('#2a6ab0', '#c0e8ff'), 60)
    slash(a, 48, 72, 28, np.radians(-20), np.radians(170), 6, ('#3a80c8', '#e0f4ff'), 60)
    slash(a, 48, 72, 20, np.radians(200), np.radians(320), 4, ('#3a80c8', '#a0d8ff'), 40)
    o.put(a)
    # sword spinning (diagonal through centre)
    s = Obj()
    sword(s, (40, 82), (78, 40), 6, 9, 12, 2.8, glow='#a0e0ff')
    s.rim('#c0e8ff', .6, 'tr')
    s.outline()
    o.put(s)
    # motion blur ghosts of the blade
    g = Obj()
    for k, ang_ in enumerate((25, 50)):
        r_ = np.radians(-45 - ang_)
        g.fill(mline([(48 + 6 * np.cos(r_), 72 + 6 * np.sin(r_)), (48 + 32 * np.cos(r_), 72 + 32 * np.sin(r_))], w=3) & ~o.a[..., 3].astype(bool) if False else mline([(48 + 8 * np.cos(r_), 72 + 8 * np.sin(r_)), (48 + 30 * np.cos(r_), 72 + 30 * np.sin(r_))]), '#a0d8ff' if k == 0 else '#4a8ad0')
    o.put(g)
    # front ring
    f = Obj()
    for r_, k, col in ((40, .36, '#4a8ad0'), (34, .3, '#a0d8ff')):
        ring = np.abs(np.hypot(XX - 48, (YY - 74) / k / 3.3) - r_) < 1.3
        f.fill(ring & (YY > 74), col)
    o.put(f)
    # debris / sparks flying
    d = Obj(); rng = np.random.RandomState(20)
    for _ in range(14):
        a_ = rng.uniform(0, 2 * np.pi); r_ = rng.uniform(36, 46)
        x, y = 48 + r_ * np.cos(a_), 72 + r_ * np.sin(a_) * .7
        d.fill(mline([(x, y), (x + 3 * np.cos(a_ + 1.6), y + 3 * np.sin(a_ + 1.6))]), '#e0f4ff')
    for x, y in ((18, 120), (78, 118), (30, 130), (66, 132)):
        rk = mpoly([(x, y), (x + 3, y - 2), (x + 5, y + 1), (x + 2, y + 3)], smooth=False)
        d.tone(rk, 'stone', .55)
    d.outline(); o.put(d)
    s2 = Obj(); sparkle(s2, 78, 40, 3, '#ffffff', '#a0d8ff'); o.put(s2)
    return finish(o, '#a0d8ff', 20, 12)



# =============================================================== 21 WINGED BOOT
def card_boot_v1():
    cam_id(); light([-0.4, -0.7, 0.6]); RIMMIX[0] = '#ffffff'
    o = Obj()
    sky(o, ramp('#0e1a3a', '#fff0d0', 11, '#5a8ac8'), (48, 56), 21, .1, 80)
    rays(o, 48, 40, '#fff6e0', 9, 5, 10, 90)
    soft_clouds(o, [(6, 118, 10), (22, 126, 10), (44, 130, 11), (66, 126, 10), (86, 118, 11), (92, 132, 9), (12, 34, 6), (84, 26, 7)], ramp('#5a6a98', '#ffffff', 7), '#ffffff')
    for y, x0, l in ((48, 6, 18), (58, 2, 12), (98, 6, 16), (40, 72, 18), (88, 76, 14)):
        o.fill(mrect(x0, y, x0 + l, y), '#ffffff'); o.fill(mrect(x0 + l + 2, y, x0 + l + 4, y), '#c8dcf0')
    glow_add(o, 48, 66, 40, '#ffffff', .25)
    # wings (back wing then boot then front wing)
    def wing(o2, root, sg, scale=1.0, shade=0):
        wo = Obj()
        rx, ry = root
        feathers = [((-26, -30), 4.2), ((-34, -20), 4.4), ((-38, -8), 4.4), ((-38, 4), 4), ((-32, 14), 3.6), ((-24, 20), 3)]
        for (dx, dy), wd in feathers:
            tip = (rx + sg * dx * scale, ry + dy * scale)
            pts, _ = leaf_poly((rx, ry), tip, wd * scale, -2.5 * sg)
            m = mpoly(pts) & ~wo.mask()
            wo.tone(m, 'white', t_pillow(m, 2) + .05 - shade)
            wo.fill(mline([(rx, ry), tip]) & m, R['white'][1])
        cov = mpoly([(rx, ry - 14 * scale), (rx + sg * 12 * scale, ry - 16 * scale), (rx + sg * 18 * scale, ry - 6 * scale), (rx + sg * 14 * scale, ry + 8 * scale), (rx, ry + 6 * scale)])
        wo.tone(cov, 'white', t_pillow(cov, 3) + .1 - shade)
        for k in range(3):
            y = ry - 8 * scale + k * 5 * scale
            wo.fill(mline([(rx + sg * 2, y), (rx + sg * 12 * scale, y - 3)]) & cov, R['white'][2])
        wo.rim('#ffffff', .5, 'tl')
        wo.outline()
        o2.put(wo)
    wing(o, (44, 46), 1, .8, .18)
    b = Obj()
    LT = ramp('#0e0604', '#e0a868', 9, '#7a4422')
    shaft = mpoly([(32, 30), (62, 30), (62, 82), (68, 92), (32, 94)])
    b.tone(shaft, LT, t_cylv(45, 18) * .9, tex=.18)
    foot = mpoly([(30, 84), (58, 84), (74, 92), (86, 98), (88, 106), (80, 110), (30, 110), (26, 100)])
    b.tone(foot, LT, t_pillow(foot, 6) * .9, tex=.18)
    cuff = mpoly([(28, 24), (66, 24), (68, 36), (30, 38)])
    b.tone(cuff, LT, t_cylh(30, 7) * .8 + .15, tex=.18)
    for x in range(30, 66, 4):
        b.fill(mline([(x, 25), (x + 1, 37)]) & cuff, LT[2])
    # sole and heel
    sole = mpoly([(26, 108), (88, 106), (88, 112), (26, 114)], smooth=False)
    b.tone(sole, 'dsteel', t_cylh(110, 3) + .1)
    heel = mpoly([(28, 112), (42, 112), (41, 120), (29, 120)], smooth=False)
    b.tone(heel, 'wood', t_pillow(heel, 2))
    # laces & buckles
    for y in range(44, 86, 8):
        b.fill(mline([(40, y), (54, y + 4)]), R['paper'][2]); b.fill(mline([(54, y), (40, y + 4)]), R['paper'][3])
        b.px(40, y, R['gold'][4]); b.px(54, y, R['gold'][4])
    for y in (92, 100):
        st = mrect(28, y, 60, y + 3) & foot
        b.tone(st, 'leather', t_cylh(y + 1.5, 2))
        bk = mrect(50, y - 1, 55, y + 4); b.tone(bk, 'gold', t_pillow(bk, 1.5) + .1)
        b.fill(mrect(52, y + 1, 53, y + 2), LT[1])
    # stitching
    for x in range(64, 88, 3):
        y = 92 + (x - 64) * .45
        b.px(x, int(y) + 2, LT[6])
    # toe cap and gems
    toe = mpoly([(74, 94), (86, 98), (88, 106), (78, 108), (72, 102)])
    b.tone(toe, 'gold', t_sphere(80, 98, 8, 6) * .9)
    gem(b, 33, 31, 2, ramp('#060a30', '#a0c8ff', 5, '#3060f0'))
    gem(b, 64, 31, 2, ramp('#060a30', '#a0c8ff', 5, '#3060f0'))
    b.rim('#fff6e0', .55, 'tl')
    b.outline()
    o.put(b)
    wing(o, (38, 60), 1, .95, 0)
    # wind swirls under the boot
    w = Obj()
    for pts in (cubic((20, 124), (36, 118), (60, 128), (80, 120), 30), cubic((30, 134), (46, 128), (64, 136), (76, 130), 30)):
        w.stroke(pts, 1.6, .6, '#ffffff')
    o.put(w)
    s = Obj()
    for x, y, z in ((80, 92, 2), (16, 28, 1), (74, 20, 2), (88, 70, 1)):
        sparkle(s, x, y, z, '#ffffff', '#a0d0ff')
    o.put(s)
    return finish(o, '#ffffff', 21, 10)


# =============================================================== 22 GRIMOIRE
def card_magicbook():
    cam_id(); light([.0, -0.75, 0.66]); RIMMIX[0] = '#80b0ff'
    o = Obj()
    sky(o, ramp('#04040e', '#c0d8ff', 11, '#1a2a6a'), (48, 50), 22, .2, 60)
    stars(o, 40, 22, '#a0c8ff', 140)
    # rune circle on the floor (ellipse) + vertical rings
    fl = YY >= 104
    o.tone(fl, ramp('#06061a', '#3a3a7a', 6), .25 + .3 * np.clip((YY - 104) / 40, 0, 1), tex=.15)
    for r_ in (30, 36):
        ring = np.abs(np.hypot(XX - 48, (YY - 120) * 2.6) - r_) < 1.1
        o.fill(ring & fl, '#5a8ae8')
    for k in range(12):
        a_ = k * np.pi / 6
        x, y = 48 + 33 * np.cos(a_), 120 + 33 * np.sin(a_) / 2.6
        o.fill(mrect(int(x), int(y) - 1, int(x), int(y)), '#c0e0ff')
    for cx, cy, r_ in ((48, 50, 30), (48, 50, 36)):
        ring = (np.abs(np.hypot(XX - cx, YY - cy) - r_) < .6) & ((np.arctan2(YY - cy, XX - cx) * 6 % 1) < .6)
        o.fill(ring, '#4a7ad8')
    glow_add(o, 48, 70, 50, '#4070d8', .45)
    # light beam from pages
    beam = mpoly([(26, 84), (70, 84), (88, 10), (8, 10)], smooth=False)
    glow_add(o, 48, 40, 70, '#a0c8ff', .25, within=beam)
    # book on lectern stand
    st = Obj()
    WD = ramp('#0a0604', '#a07050', 8, '#4a2a18')
    stand = mpoly([(40, 100), (56, 100), (54, 122), (62, 128), (34, 128), (42, 122)], smooth=False)
    st.tone(stand, WD, t_cylv(48, 10), tex=.2)
    st.outline(); o.put(st)
    b = Obj()
    PU = ramp('#0c0412', '#c090e0', 8, '#4a1a6a')
    cover = mpoly([(4, 92), (48, 102), (92, 92), (92, 100), (48, 110), (4, 100)])
    b.tone(cover, PU, t_pillow(cover, 2) * .75)
    for x in (6, 88):
        cn = mrect(x, 93, x + 4, 99); b.tone(cn, 'gold', t_pillow(cn, 1.5))
    # page block (thickness)
    for k in range(4):
        b.fill(mline([(6, 91 - k), (48, 100 - k), (90, 91 - k)]), R['paper'][1 + k % 2])
    # open pages, curved
    for sg in (-1, 1):
        pg = mpoly([(48, 96), (48 + sg * 6, 74), (48 + sg * 22, 70), (48 + sg * 42, 74), (48 + sg * 42, 90), (48 + sg * 22, 86), (48 + sg * 6, 92)])
        b.tone(pg, 'paper', t_cylv(48 + sg * 22, 26) * .55 + .38 + (.05 if sg < 0 else -.05))
        for k in range(5):
            y = 78 + k * 3
            b.fill(mline([(48 + sg * 10, y + 1), (48 + sg * 22, y - 1), (48 + sg * 38, y + 1)]) & pg, R['paper'][1] if k % 2 else '#4a5aa0')
    b.fill(mline([(48, 74), (48, 98)]), R['paper'][0])
    # glowing sigil on left page
    sig = np.abs(np.hypot(XX - 30, (YY - 80) * 1.3) - 4.5) < .8
    b.fill(sig, '#80b0ff')
    b.rim('#a0c8ff', .5, 'tl')
    b.outline()
    o.put(b)
    # floating runes & fragments rising
    rn = Obj()
    glyphs = [[(0, 0), (0, 4), (2, 2)], [(0, 0), (2, 0), (1, 2), (1, 4)], [(0, 4), (1, 0), (2, 4)], [(0, 0), (2, 2), (0, 4)], [(2, 0), (0, 2), (2, 4)]]
    pos = [(40, 58), (56, 54), (34, 44), (60, 38), (46, 30), (28, 22), (66, 22), (50, 14)]
    for i, (x, y) in enumerate(pos):
        g_ = glyphs[i % len(glyphs)]
        m = mline([(x + gx, y + gy) for gx, gy in g_])
        rn.fill(ndimage.binary_dilation(m) & ~m, '#2a4ab0')
        rn.fill(m, '#e0f0ff' if i % 2 else '#a0c8ff')
    # swirling energy ribbon
    pts = cubic((48, 74), (20, 58), (76, 40), (48, 18), 50)
    rn.stroke(pts, 2.4, .6, '#80b0ff')
    rn.fill(mline(pts[::2]), '#e0f0ff')
    o.put(rn)
    glow_add(o, 48, 74, 14, '#e0f0ff', .25)
    # torn pages floating
    pp = Obj()
    for x, y, a_ in ((16, 60, .4), (80, 50, -.3), (74, 74, .2)):
        m = mpoly([(x - 4, y - 3 + a_ * 4), (x + 4, y - 3 - a_ * 4), (x + 4, y + 3 - a_ * 4), (x - 4, y + 3 + a_ * 4)], smooth=False)
        pp.tone(m, 'paper', .6)
        pp.fill(mline([(x - 2, y + a_ * 2), (x + 2, y - a_ * 2)]) & m, '#4a5aa0')
    pp.outline(); o.put(pp)
    return finish(o, '#80b0ff', 22, 14)



# =============================================================== 9 OWL – close-up
def card_owl_v2():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#a0b8f0'
    o = Obj()
    sky(o, ramp('#04060e', '#a0b8f0', 11, '#18264a'), (48, 40), 9, .08, 60)
    moon(o, 30, 30, 22, ('#2a3050', '#5a6890', '#9aa8d0', '#d8e0f8'))
    stars(o, 30, 9, '#e8e8ff', 140)
    trees(o, [(2, 120, 12), (94, 116, 12)], '#050810', 10)
    OW = ramp('#120a08', '#f0d8a8', 9, '#7a5634')
    fe = feathers_tex(None, 4, 3)
    b = Obj()
    # shoulders / chest at the bottom
    body = mpoly([(-4, 144), (2, 112), (16, 96), (80, 96), (94, 112), (100, 144)])
    b.tone(body, OW, t_pillow(body, 14) * .8 - .14 * fe, tex=.1)
    for sg in (-1, 1):
        wm = mpoly([(48 + sg * 52, 144), (48 + sg * 48, 108), (48 + sg * 34, 98), (48 + sg * 26, 120), (48 + sg * 28, 144)])
        b.tone(wm, OW, t_pillow(wm, 4) * .65 - .1 * fe)
        for y in range(108, 144, 6):
            b.fill(mline([(48 + sg * 46, y), (48 + sg * 30, y + 4)]) & wm, OW[1])
    chest = mpoly([(26, 104), (70, 104), (74, 144), (22, 144)])
    b.tone(chest, OW, t_pillow(chest, 8) + .12)
    for y in range(108, 144, 4):
        for x in range(24 + (y % 8), 74, 7):
            if chest[y, x]:
                b.pts([(x, y), (x + 1, y + 1), (x + 2, y)], OW[3])
    # head (large, wide)
    head = mpoly([(48, 20), (66, 24), (82, 36), (90, 58), (86, 82), (72, 100), (48, 108), (24, 100), (10, 82), (6, 58), (14, 36), (30, 24)])
    b.tone(head, OW, t_sphere(40, 46, 48, 50) * .9 - .14 * fe, tex=.08)
    # ear tufts
    for pts in ([(16, 40), (4, 6), (10, 4), (22, 22), (30, 28)], [(80, 40), (92, 6), (86, 4), (74, 22), (66, 28)]):
        m = mpoly(pts); b.tone(m, OW, t_pillow(m, 4) * .85 - .12 * fe)
        for k in range(3):
            b.fill(mline([(pts[0][0] + (pts[1][0] - pts[0][0]) * (k + 1) / 5 + 2, pts[0][1] + (pts[1][1] - pts[0][1]) * (k + 1) / 5), (pts[0][0] + (pts[1][0] - pts[0][0]) * (k + 2) / 5, pts[0][1] + (pts[1][1] - pts[0][1]) * (k + 2) / 5 + 3)]) & m, OW[1])
    # facial disc (heart shaped), radial feathering
    disc = mpoly([(48, 42), (62, 32), (80, 38), (84, 58), (74, 80), (58, 92), (48, 96), (38, 92), (22, 80), (12, 58), (16, 38), (34, 32)])
    b.tone(disc, OW, t_pillow(disc, 8) * .75 + .3)
    ring = ndimage.binary_dilation(disc, iterations=3) & ~disc & head
    b.tone(ring, OW, t_pillow(ring, 1.5) * .4 + .02)
    for ex in (31, 65):
        ang = np.arctan2(YY - 60, XX - ex); d = np.hypot(XX - ex, YY - 60)
        b.fill(disc & ((ang * 11) % 1 < .14) & (d > 15) & (d < 30) & (np.sign(XX - 48) == np.sign(ex - 48)), OW[5])
    # brows (stern V)
    for sg in (-1, 1):
        br = mpoly([(48, 52), (48 + sg * 6, 42), (48 + sg * 24, 38), (48 + sg * 36, 44), (48 + sg * 30, 46), (48 + sg * 10, 48)])
        b.tone(br, OW, t_pillow(br, 3) * .7 + .1 - .1 * fe)
        b.fill(br & ~ndimage.binary_erosion(br) & (YY > 44), OW[1])
    # eyes huge and glowing
    ER = ramp('#5a1806', '#fff6c0', 8, '#f09a18')
    for ex in (31, 65):
        sg = 1 if ex < 48 else -1
        b.fill(mcircle(ex, 60, 14.5), OW[0])
        e = mcircle(ex, 60, 12.5)
        b.tone(e, ER, .25 + t_radial(ex + sg * 1.5, 62, 13) * .95, tex=0)
        # iris rings
        b.fill(np.abs(np.hypot(XX - ex - sg * 1.5, YY - 61) - 9) < .6, ER[3])
        for a_ in np.linspace(0, 2 * np.pi, 16, endpoint=False):
            b.fill(mline([(ex + sg * 1.5 + 6.5 * np.cos(a_), 61 + 6.5 * np.sin(a_)), (ex + sg * 1.5 + 10 * np.cos(a_), 61 + 10 * np.sin(a_))]) & e, ER[5])
        b.fill(mcircle(ex + sg * 1.5, 61, 5.8), '#06030a')
        b.fill(mcircle(ex - 3, 55, 2.4), '#ffffff'); b.fill(mcircle(ex + 3, 66, 1), '#ffe8b0')
        # upper lid shadow
        lid = mcircle(ex, 60, 12.5) & (YY < 53 + .45 * (XX - ex) * sg)
        b.fill(lid, OW[1])
        b.fill(mline([(ex - 13, 53 - 13 * .45 * sg), (ex + 13, 53 + 13 * .45 * sg)]) & mcircle(ex, 60, 13.5), OW[0])
    # beak
    beak = mpoly([(43, 64), (53, 64), (52, 76), (48, 86), (44, 76)])
    b.tone(beak, ramp('#2a1a0a', '#f8d888', 7, '#a07a30'), t_pillow(beak, 3) + .08)
    b.fill(mline([(48, 66), (48, 84)]), '#5a3a14')
    b.pts([(46, 67), (46, 68)], '#fff0c0')
    # bristle feathers around beak
    for x0, x1 in ((42, 34), (54, 62)):
        for k in range(3):
            b.fill(mline([(x0, 66 + k * 3), (x1, 70 + k * 4)]), OW[6])
    b.rim('#a0b8f0', .55, 'tl')
    b.outline()
    o.put(b)
    for ex in (31, 65):
        glow_add(o, ex, 60, 16, '#ffc060', .12)
    return finish(o, '#a0b8f0', 9, 8)


# =============================================================== 18 KNIGHT – close-up helm
def card_knight_v2():
    cam_id(); light([-0.5, -0.55, 0.67]); RIMMIX[0] = '#c0c8f0'
    o = Obj()
    sky(o, ramp('#06060c', '#c0c8f0', 11, '#2a2a4a'), (48, 40), 18, .1, 60)
    for x in (4, 78):
        bnr = mpoly([(x, 0), (x + 14, 0), (x + 14, 70), (x + 7, 62), (x, 70)], smooth=False)
        o.tone(bnr, 'blood', t_cylv(x + 7, 8) * .65)
        o.fill(mpoly([(x + 7, 20), (x + 11, 32), (x + 7, 46), (x + 3, 32)], smooth=False), R['gold'][2])
    glow_add(o, 48, 60, 46, '#8090d0', .3)
    K = Obj()
    DS = ramp('#05050a', '#eef0ff', 10, '#565c78')
    # pauldrons & gorget at bottom
    for sg in (-1, 1):
        for k in range(3):
            pm = mpoly([(48 + sg * 20, 112 + k * 8), (48 + sg * 40, 108 + k * 8), (48 + sg * 54, 120 + k * 8), (48 + sg * 52, 132 + k * 8), (48 + sg * 24, 128 + k * 8)])
            K.tone(pm, DS, t_sphere(48 + sg * 34 - 6, 110 + k * 8, 24, 12) * .8 + .12 - .06 * k)
            K.fill(pm & ~ndimage.binary_erosion(pm) & (YY > 118 + k * 8), R['gold'][2])
            K.fill(mcircle(48 + sg * 30, 114 + k * 8, 1), R['gold'][4])
    gor = mpoly([(26, 108), (70, 108), (76, 144), (20, 144)], smooth=False)
    K.tone(gor, DS, t_cylv(44, 28) * .8)
    for y in (116, 126, 136):
        K.fill(mline([(22, y), (74, y)]) & gor, DS[1]); K.fill(mline([(22, y + 1), (74, y + 1)]) & gor, DS[6])
    # plume behind helm
    pl = Obj()
    plume = mpoly(bezier((50, 20), (60, -6), (94, -2), 16) + bezier((94, -2), (70, 8), (60, 28), 14))
    pl.tone(plume, 'blood', t_pillow(plume, 4) + .12, tex=.1)
    for i in range(2, 30, 3):
        x, y = bezier((52, 20), (62, -2), (92, 0), 30)[i]
        pl.fill(mline([(x, y), (x + 4, y + 6)]) & plume, R['blood'][1])
    pl.outline(); K.put(pl)
    # great helm, huge
    helm = mpoly([(16, 108), (13, 60), (15, 40), (22, 28), (34, 21), (48, 19), (62, 21), (74, 28), (81, 40), (83, 60), (80, 108), (48, 115)], smooth=False)
    K.tone(helm, DS, np.clip(t_cylv(40, 40) * .7 + t_sphere(40, 40, 40, 70) * .3, 0, 1) * .92 - .02, tex=.03)
    # centre ridge
    K.fill(mline([(48, 17), (48, 114)]) & helm, DS[8]); K.fill(mline([(49, 17), (49, 114)]) & helm, DS[2])
    # brow band (gold) with rivets
    band = mpoly([(14, 54), (48, 58), (82, 54), (82, 60), (48, 64), (14, 60)], smooth=False) & helm
    K.tone(band, 'gold', t_cylh(59, 4) + .08)
    for x in range(20, 80, 8):
        K.fill(mcircle(x, 57 + (2 if abs(x - 48) < 20 else 0), .9), R['gold'][4])
    # visor slit with glowing eyes
    slit = mpoly([(16, 66), (44, 71), (52, 71), (80, 66), (80, 73), (52, 77), (44, 77), (16, 73)], smooth=False) & helm
    K.fill(slit, '#04040a')
    for ex in (32, 64):
        K.fill(mell(ex - 6, 71, ex + 6, 75), '#3a70d0'); K.fill(mell(ex - 3, 72, ex + 3, 74), '#a0d8ff'); K.fill(mrect(ex - 1, 73, ex + 1, 73), '#ffffff')
    K.fill(mline([(16, 74), (44, 78), (52, 78), (80, 74)]) & helm, DS[7])
    # breathing holes (cross pattern) on both sides
    for sg in (-1, 1):
        for r_, y in enumerate(range(86, 106, 5)):
            for c_ in range(3):
                x = 48 + sg * (8 + c_ * 5 + r_)
                K.fill(mrect(x, y, x + 1, y + 1), '#06060c'); K.px(x + 1, y + 2, DS[6])
    # dents & scratches
    for pts in ([(24, 40), (30, 46)], [(66, 32), (62, 40), (64, 44)], [(70, 92), (76, 98)], [(22, 86), (26, 96)]):
        K.fill(mline(pts) & helm, DS[2]); K.fill(mline([(x + 1, y) for x, y in pts]) & helm, DS[8])
    # bottom gold trim
    K.fill(helm & ~ndimage.binary_erosion(helm, iterations=2) & (YY > 96), R['gold'][2])
    K.fill(helm & ~ndimage.binary_erosion(helm, iterations=1) & (YY > 96), R['gold'][1])
    # lion crest on forehead
    em = mpoly([(42, 34), (54, 34), (55, 44), (48, 50), (41, 44)])
    K.tone(em, 'gold', t_pillow(em, 2) + .08)
    K.fill(mpoly([(45, 37), (51, 37), (50, 43), (48, 45), (46, 43)]), R['blood'][2])
    K.rim('#c0c8f0', .55, 'tl')
    K.outline()
    o.put(K)
    glow_add(o, 32, 73, 10, '#5aa0ff', .2); glow_add(o, 64, 73, 10, '#5aa0ff', .2)
    return finish(o, '#c0c8f0', 18, 8)



def storm_bg(bgr, smoke, rimc, bolt_core, bolt_halo):
    import card_dragon as cd
    ob, os_ = cd.BGR, cd.SMOKE
    cd.BGR, cd.SMOKE = bgr, smoke
    o = cd.background()
    cd.BGR, cd.SMOKE = ob, os_
    rep = {'#ffe890': bolt_core, '#c86a30': bolt_halo, '#f8c060': bolt_core, '#a04030': bgr[6]}
    for a_, b_ in rep.items():
        m = np.all(o.a[..., :3] == C(a_)[:3], axis=-1); o.a[m, :3] = C(b_)[:3]
    rimw = np.all(o.a[..., :3] == np.array([0, 0, 0]), axis=-1)
    return o


# =============================================================== 9 OWL – epic
def card_owl():
    cam_id(); light([-0.3, -0.75, 0.6]); RIMMIX[0] = '#8ab0ff'
    BL = ['#04050c', '#070a16', '#0b1020', '#10182e', '#16223e', '#1e2e52', '#283c66', '#34507e', '#466a98', '#6488b4', '#90b0d0', '#d0e0f0']
    SM = ['#06080e', '#0c1018', '#141a26', '#1e2636', '#2a3448', '#3a465c', '#4e5c74']
    o = storm_bg(BL, SM, '#8ab0ff', '#e8f4ff', '#4a7ad0')
    # extra lightning bolts (cold)
    li = Obj()
    for start, steps, seed in (((80, 6), 9, 7), ((12, 4), 8, 3)):
        r2 = np.random.RandomState(seed); x0, y0 = start; pts = [(x0, y0)]
        for _ in range(steps):
            x0 += r2.randint(-3, 4); y0 += r2.randint(2, 5); pts.append((x0, y0))
        core = mline(pts); li.fill(ndimage.binary_dilation(core) & ~core, '#3a6ad0'); li.fill(core, '#e8f4ff')
    o.put(li)
    moon(o, 48, 40, 30, ('#1a2440', '#3a4a70', '#7a8ab0', '#c8d4f0'))
    glow_add(o, 48, 40, 46, '#90b0e0', .25)
    OW = ramp('#0a0608', '#f4e0b4', 10, '#7a5636')
    fe = feathers_tex(None, 4, 3)
    # spread wings behind
    w = Obj()
    for sg in (-1, 1):
        root = (48 + sg * 24, 92)
        tips = [(48 + sg * 44, 40), (48 + sg * 46, 58), (48 + sg * 46, 76), (48 + sg * 46, 94), (48 + sg * 44, 112), (48 + sg * 42, 128), (48 + sg * 36, 142), (48 + sg * 28, 146)]
        for k, tip in enumerate(tips):
            pts, nrm = leaf_poly(root, tip, 6.5 - k * .3, sg * 3)
            m = mpoly(pts) & ~w.mask()
            w.tone(m, OW, t_pillow(m, 2.5) * .75 + .1 * (k % 2), tex=.15)
            w.fill(m & ~ndimage.binary_erosion(m), OW[0])
            w.fill(m & (np.hypot(XX - root[0], YY - root[1]) > np.hypot(tip[0] - root[0], tip[1] - root[1]) * .78), OW[7])
            w.fill(mline([root, tip]) & m, OW[1])
            # barring stripes on primaries
            d = np.hypot(XX - root[0], YY - root[1])
            w.fill(m & ((d % 7) < 1.2) & (d > 30), OW[2])
        cov = mpoly([(48 + sg * 16, 118), (48 + sg * 22, 80), (48 + sg * 36, 66), (48 + sg * 44, 84), (48 + sg * 40, 110), (48 + sg * 28, 124)])
        w.tone(cov, OW, t_pillow(cov, 5) * .7 - .1 * fe, tex=.15)
        for k in range(5):
            y = 80 + k * 8
            w.fill(mline([(48 + sg * 24, y + 8), (48 + sg * 40, y)]) & cov, OW[1])
    w.rim('#8ab0ff', .75, 'tl' if True else 'tr')
    w.rim('#4a7ad0', .5, 'tr')
    w.outline('#020206')
    o.put(w)
    b = Obj()
    body = mpoly([(22, 144), (22, 112), (30, 98), (66, 98), (74, 112), (74, 144)])
    b.tone(body, OW, t_pillow(body, 12) * .7 - .14 * fe, tex=.1)
    chest = mpoly([(28, 104), (68, 104), (72, 144), (24, 144)])
    b.tone(chest, OW, t_pillow(chest, 8) * .8 + .05)
    for y in range(108, 144, 4):
        for x in range(26 + (y % 8), 72, 7):
            if chest[y, x]:
                b.pts([(x, y), (x + 1, y + 1), (x + 2, y)], OW[1])
    head = mpoly([(48, 24), (64, 28), (78, 38), (84, 58), (80, 80), (70, 96), (48, 104), (26, 96), (16, 80), (12, 58), (18, 38), (32, 28)])
    b.tone(head, OW, t_sphere(42, 40, 50, 56) * .85 - .14 * fe, tex=.1)
    for pts in ([(18, 40), (2, 0), (9, 0), (24, 22), (32, 28)], [(78, 40), (94, 0), (87, 0), (72, 22), (64, 28)]):
        m = mpoly(pts); b.tone(m, OW, t_pillow(m, 4) * .7 - .12 * fe)
    disc = mpoly([(48, 44), (62, 34), (80, 40), (82, 58), (72, 80), (58, 90), (48, 94), (38, 90), (24, 80), (14, 58), (16, 40), (34, 34)])
    b.tone(disc, OW, t_pillow(disc, 8) * .6 + .3, tex=.1)
    ring = ndimage.binary_dilation(disc, iterations=3) & ~disc & head
    b.fill(ring, OW[0]); b.fill(ring & (YY < 60) & ((XX + YY) % 3 == 0), OW[2])
    for ex in (31, 65):
        ang = np.arctan2(YY - 60, XX - ex); d = np.hypot(XX - ex, YY - 60)
        b.fill(disc & ((ang * 11) % 1 < .14) & (d > 15) & (d < 30) & (np.sign(XX - 48) == np.sign(ex - 48)), OW[4])
    # heavy V brows overhanging the eyes
    for sg in (-1, 1):
        br = mpoly([(48, 64), (48 + sg * 4, 52), (48 + sg * 20, 40), (48 + sg * 36, 36), (48 + sg * 34, 44), (48 + sg * 14, 56)])
        b.tone(br, OW, t_pillow(br, 3) * .7 + .05 - .1 * fe)
        b.fill(br & ~ndimage.binary_erosion(br) & (YY > 46), OW[0])
    ER = ramp('#4a0a04', '#fffbe0', 8, '#ff9010')
    for ex in (31, 65):
        sg = 1 if ex < 48 else -1
        b.fill(mcircle(ex, 61, 13.5) & ~mpoly([(ex - 15, 40), (ex + 15, 40), (ex + 15, 53 + 15 * .75 * sg), (ex - 15, 53 - 15 * .75 * sg)], smooth=False), '#030206')
        e = mcircle(ex, 61, 11.5) & (YY > 55 + .75 * (XX - ex) * sg)
        b.tone(e, ER, .3 + t_radial(ex + sg * 1.5, 63, 12) * 1.0, tex=0)
        b.fill(np.abs(np.hypot(XX - ex - sg * 1.5, YY - 62) - 8.5) < .6 & e if False else (np.abs(np.hypot(XX - ex - sg * 1.5, YY - 62) - 8.5) < .6) & e, ER[3])
        for a_ in np.linspace(0, 2 * np.pi, 16, endpoint=False):
            b.fill(mline([(ex + sg * 1.5 + 5.5 * np.cos(a_), 62 + 5.5 * np.sin(a_)), (ex + sg * 1.5 + 9.5 * np.cos(a_), 62 + 9.5 * np.sin(a_))]) & e, ER[6])
        b.fill(mcircle(ex + sg * 1.5, 62, 4.6) & e, '#020104')
        b.fill(mcircle(ex - 2, 57, 1.5) & e, '#ffffff')
    beak = mpoly([(43, 66), (53, 66), (52, 78), (48, 90), (44, 78)])
    b.tone(beak, ramp('#100804', '#e0c070', 7, '#5a4018'), t_pillow(beak, 3) * .9)
    b.fill(mline([(48, 68), (48, 88)]), '#2a1a08')
    b.pts([(46, 69), (46, 70)], '#fff0c0')
    # talons clutching a skull at the bottom
    sk = mpoly([(36, 130), (40, 122), (48, 119), (56, 122), (60, 130), (58, 140), (38, 140)])
    b.tone(sk, 'bone', t_sphere(46, 124, 14, 12) * .85)
    for ex in (43, 53):
        b.fill(mell(ex - 3, 128, ex + 3, 134), '#0a0606')
    b.fill(mpoly([(48, 134), (46, 138), (50, 138)], smooth=False), '#0a0606')
    for x0, sg in ((34, -1), (62, 1)):
        for k in range(3):
            tl = bezier((x0 + sg * k * 2, 120 + k * 3), (x0 - sg * (4 - k), 128 + k * 3), (x0 - sg * (2 - k * 2), 136 + k * 2), 10)
            b.stroke(tl, 2.6, .6, '#c8c0a8')
    b.rim('#8ab0ff', .8, 'tl')
    b.rim('#4a7ad0', .5, 'tr')
    b.outline('#020206')
    o.put(b)
    for ex in (31, 65):
        glow_add(o, ex, 62, 20, '#ff9a30', .18)
    return finish(o, '#8ab0ff', 9, 18)


# =============================================================== 18 KNIGHT – epic
def card_knight():
    cam_id(); light([-0.35, 0.5, 0.79]); RIMMIX[0] = '#ff5a3c'   # fire underlight like the dragon
    import card_dragon as cd
    o = cd.background()
    # burning ruins silhouette & flames
    rn = mpoly([(0, 144), (0, 96), (6, 96), (6, 84), (12, 84), (12, 92), (18, 70), (24, 92), (30, 92), (30, 104), (66, 104), (66, 88), (72, 88), (72, 66), (78, 60), (84, 66), (84, 80), (90, 80), (90, 72), (96, 72), (96, 144)], smooth=False)
    o.fill(rn, '#120608')
    for x, h in ((6, 14), (20, 22), (74, 26), (90, 16), (40, 10), (56, 12)):
        f = Obj(); flame(f, x, 106 if 30 < x < 66 else 96, h, 3.5, ramp('#5a0a04', '#fff0a0', 7, '#ff6a10'), lean=2); o.put(f)
    glow_add(o, 48, 120, 60, '#ff6a20', .35)
    K = Obj()
    DS = ramp('#040306', '#dfe0f0', 10, '#4a4658')
    # pauldrons
    for sg in (-1, 1):
        for k in range(3):
            pm = mpoly([(48 + sg * 20, 112 + k * 8), (48 + sg * 40, 106 + k * 8), (48 + sg * 54, 118 + k * 8), (48 + sg * 52, 132 + k * 8), (48 + sg * 24, 128 + k * 8)])
            K.tone(pm, DS, t_sphere(48 + sg * 34, 120 + k * 8, 24, 12) * .75 + .05 - .05 * k)
            K.fill(pm & ~ndimage.binary_erosion(pm) & (YY > 118 + k * 8), R['gold'][2])
        sp = mpoly([(48 + sg * 38, 108), (48 + sg * 50, 90), (48 + sg * 44, 110)], smooth=False)
        K.tone(sp, DS, t_pillow(sp, 1.5) * .7 + .1)
    gor = mpoly([(26, 108), (70, 108), (76, 144), (20, 144)], smooth=False)
    K.tone(gor, DS, t_cylv(48, 28) * .75)
    for y in (116, 126, 136):
        K.fill(mline([(22, y), (74, y)]) & gor, DS[1]); K.fill(mline([(22, y + 1), (74, y + 1)]) & gor, DS[6])
    # horns
    HN = ramp('#0a0604', '#f0e0c0', 8, '#6a5440')
    for sg in (-1, 1):
        pts_o = cubic((48 + sg * 30, 44), (48 + sg * 54, 40), (48 + sg * 52, 10), (48 + sg * 40, 0), 30)
        hm = Obj()
        for i, (x, y) in enumerate(pts_o):
            r_ = 7.5 * (1 - i / 30) ** .8 + .6
            hm.fill(mcircle(x, y, r_), '#000000')
        hmask = hm.mask()
        d = np.zeros((H, W))
        K.tone(hmask, HN, t_pillow(hmask, 3) * .8 + .2, tex=.1)
        for i in range(2, 26, 3):
            x, y = pts_o[i]; r_ = 7.5 * (1 - i / 30) ** .8 + .6
            K.fill(mline([(x - r_, y + 1), (x + r_, y - 1)]) & hmask, HN[1])
    # torn burning plume
    pl = Obj()
    plume = mpoly(bezier((48, 20), (40, -4), (20, 0), 14) + [(24, 6), (18, 8), (26, 12), (22, 16)] + bezier((30, 16), (40, 14), (52, 26), 10))
    pl.tone(plume, ramp('#3a0404', '#ffd070', 7, '#d02a14'), t_pillow(plume, 3) + .2, tex=.1)
    pl.outline(); K.put(pl)
    # helm
    helm = mpoly([(16, 108), (13, 60), (15, 40), (22, 28), (34, 21), (48, 19), (62, 21), (74, 28), (81, 40), (83, 60), (80, 108), (48, 115)], smooth=False)
    K.tone(helm, DS, np.clip(t_cylv(42, 40) * .6 + t_sphere(42, 70, 40, 60) * .4, 0, 1) * .85 - .04, tex=.04)
    K.fill(mline([(48, 20), (48, 114)]) & helm, DS[8]); K.fill(mline([(49, 20), (49, 114)]) & helm, DS[1])
    band = mpoly([(14, 54), (48, 58), (82, 54), (82, 60), (48, 64), (14, 60)], smooth=False) & helm
    K.tone(band, 'gold', t_cylh(59, 4) * .85)
    for x in range(20, 80, 8):
        K.fill(mcircle(x, 57 + (2 if abs(x - 48) < 20 else 0), .9), R['gold'][4])
    # angry visor: slit angled down to the centre
    slit = mpoly([(16, 64), (44, 72), (52, 72), (80, 64), (80, 70), (52, 78), (44, 78), (16, 70)], smooth=False) & helm
    K.fill(slit, '#020104')
    for ex, sg in ((32, 1), (64, -1)):
        e = mpoly([(ex - 8, 69 - sg * 2.5), (ex + 8, 69 + sg * 2.5), (ex + 6, 73 + sg * 2), (ex - 6, 72 - sg * 2)], smooth=False)
        K.fill(e & slit, '#ff3a14'); K.fill(mell(ex - 3, 70, ex + 3, 73) & slit, '#ffd060'); K.fill(mrect(ex - 1, 71, ex + 1, 72) & slit, '#ffffff')
    K.fill(mline([(16, 71), (44, 79), (52, 79), (80, 71)]) & helm, DS[7])
    for sg in (-1, 1):
        for r_, y in enumerate(range(86, 106, 5)):
            for c_ in range(3):
                x = 48 + sg * (8 + c_ * 5 + r_)
                K.fill(mrect(x, y, x + 1, y + 1), '#030206'); K.px(x + 1, y + 2, '#ff7a3a')
    for pts in ([(24, 40), (30, 46)], [(66, 32), (62, 40), (64, 44)], [(70, 92), (76, 98)], [(22, 86), (26, 96)], [(56, 26), (54, 34)]):
        K.fill(mline(pts) & helm, DS[1]); K.fill(mline([(x + 1, y) for x, y in pts]) & helm, DS[8])
    # blood / soot splatter
    rng = np.random.RandomState(18)
    for _ in range(7):
        x, y = rng.uniform(20, 76), rng.uniform(26, 108)
        K.fill(mcircle(x, y, rng.uniform(.8, 2)) & helm, '#4a0a0c')
    K.fill(helm & ~ndimage.binary_erosion(helm, iterations=2) & (YY > 96), R['gold'][1])
    em = mpoly([(42, 32), (54, 32), (55, 44), (48, 50), (41, 44)])
    K.tone(em, 'gold', t_pillow(em, 2) * .9)
    K.fill(mpoly([(45, 35), (51, 35), (50, 43), (48, 45), (46, 43)]), R['blood'][2])
    glow_add(K, 48, 130, 70, '#ff6a30', .35, within=K.mask())
    K.rim('#ff5a3c', .7, 'b')
    K.rim('#c0c8f0', .45, 'tl')
    K.outline('#020104')
    o.put(K)
    for ex in (32, 64):
        glow_add(o, ex, 71, 14, '#ff5a20', .25)
    return finish(o, '#ff8a40', 18, 26)



def tendril(o, pts, w0, w1, rp, tex=.25):
    t = Obj(); t.stroke(pts, w0, w1, '#000000'); m = t.mask()
    o.tone(m, rp, t_pillow(m, max(1.5, w0 / 2.5)) * .9 + .05, tex=tex)
    return m


def bolt(o, start, steps, seed, core='#ffffff', halo='#5a8aff', dx=(-3, 4), dy=(2, 5)):
    r2 = np.random.RandomState(seed); x0, y0 = start; pts = [(x0, y0)]
    for _ in range(steps):
        x0 += r2.randint(*dx); y0 += r2.randint(*dy); pts.append((x0, y0))
    c = mline(pts); o.fill(ndimage.binary_dilation(c) & ~c, halo); o.fill(c, core)
    return pts


# =============================================================== 13 DARK MAGE STAFF
def card_orb():
    cam_id(); light([-0.4, -0.55, 0.73]); RIMMIX[0] = '#ff5a3c'
    import card_dragon as cd
    o = cd.background()
    glow_add(o, 48, 40, 50, '#ff3020', .35)
    WD = ramp('#0a0404', '#d8a880', 9, '#5a3424')
    # tendrils behind the crystal
    back = Obj()
    tendril(back, cubic((46, 74), (28, 62), (26, 30), (40, 12), 30), 6, 1.6, WD)
    tendril(back, cubic((50, 74), (70, 62), (72, 30), (56, 8), 30), 6, 1.6, WD)
    back.rim('#ff6a40', .45, 'tl'); back.outline('#030102'); o.put(back)
    # crystal
    c = Obj()
    CR = ramp('#1a0204', '#ffe0d0', 9, '#c01020')
    outer = [(48, 10), (58, 22), (59, 52), (48, 64), (37, 52), (38, 22)]
    c.facets((45, 34), outer, CR, .0)
    for a_, b_ in (((48, 10), (48, 64)), ((38, 22), (52, 34)), ((58, 22), (52, 34)), ((52, 34), (48, 64))):
        c.fill(mline([a_, b_]), CR[6])
    core = mpoly([(48, 26), (53, 34), (52, 46), (48, 52), (44, 46), (43, 34)])
    c.tone(core, ramp('#ff3010', '#ffffff', 5), .3 + t_radial(48, 38, 12), tex=0)
    c.pts([(41, 20), (41, 21), (42, 19), (40, 24), (40, 26)], '#ffe8e0')
    c.rim('#ffa080', .5, 'br'); c.outline('#200204'); o.put(c)
    glow_add(o, 48, 38, 24, '#ff5030', .22)
    # main staff
    st = Obj()
    shaft = cubic((50, 146), (44, 120), (54, 96), (48, 70), 40)
    tendril(st, shaft, 9, 7, WD, .3)
    # knots and bark lines
    for t_, (x, y) in enumerate(shaft[::5]):
        st.fill(mline([(x - 2, y), (x + 1, y + 3)]) & st.mask(), WD[1])
    for y_ in (100, 122):
        k = mell(46, y_, 53, y_ + 4) & st.mask(); st.fill(k, WD[0]); st.fill(mell(48, y_ + 1, 51, y_ + 3) & st.mask(), WD[2])
    # glowing runes carved in the shaft
    for y_ in (84, 92, 108, 116):
        x_ = [p for p in shaft if abs(p[1] - y_) < 1.5][0][0]
        st.fill(mrect(x_ - 1, y_, x_ - 1, y_ + 3) | mrect(x_ - 2, y_ + 1, x_, y_ + 1), '#ff6a30')
    # front tendrils gripping the crystal
    tendril(st, cubic((46, 74), (32, 66), (32, 48), (42, 38), 24), 5, 1.4, WD)
    tendril(st, cubic((51, 74), (64, 64), (64, 46), (54, 34), 24), 5, 1.4, WD)
    tendril(st, cubic((49, 70), (48, 64), (44, 58), (47, 52), 14), 2.6, .8, WD)
    # bone charm on a string
    st.fill(mline(bezier((44, 78), (36, 86), (35, 96), 10)), '#8a7a60')
    for y_, r_ in ((99, 3.2), (106, 2.4)):
        bm = mcircle(35, y_, r_); st.tone(bm, 'bone', t_sphere(34, y_ - 1, r_ + .5))
    for ex in (34, 37):
        st.px(ex - 1, 99, '#140606')
    st.fill(mrect(33, 101, 36, 101), '#140606')
    st.rim('#ff6a40', .55, 'tl'); st.outline('#030102'); o.put(st)
    # energy wisps around crystal
    e = Obj()
    for k in range(3):
        a0 = k * 2.1
        pts = [(48 + (16 + 2 * k) * np.cos(a0 + t), 38 + (22 + k) * np.sin(a0 + t) * .9) for t in np.linspace(0, 1.4, 18)]
        e.stroke(pts, 1.6, .4, '#ff8a50')
    e.fill(e.mask() & ((XX + YY) % 4 == 0), '#ffd0a0')
    o.put(e)
    s2 = Obj(); sparkle(s2, 48, 10, 3, '#ffffff', '#ff6a40'); sparkle(s2, 26, 30, 1, '#ffffff', '#ff6a40'); sparkle(s2, 70, 52, 1, '#ffffff', '#ff6a40'); o.put(s2)
    return finish(o, '#ff6a40', 13, 22)


# =============================================================== 21 WINGED BOOT – epic
def card_boot():
    cam_id(); light([-0.4, -0.6, 0.7]); RIMMIX[0] = '#8ab8ff'
    BL = ['#04040c', '#080a18', '#0c1024', '#121832', '#1a2244', '#222e58', '#2c3c6e', '#3a4e86', '#4c66a0', '#6888bc', '#98b4d8', '#d8e8f8']
    SM = ['#06060e', '#0c0e1a', '#141828', '#1e2438', '#2a324a', '#3a445e', '#4e5a76']
    o = storm_bg(BL, SM, '#8ab8ff', '#ffffff', '#5a8aff')
    li = Obj()
    bolt(li, (80, 4), 10, 7); bolt(li, (14, 6), 9, 2); bolt(li, (88, 70), 6, 5)
    o.put(li)
    glow_add(o, 46, 64, 56, '#6a9ae0', .35)
    WG = ramp('#101838', '#ffffff', 9, '#9aaed8')
    def wing(root, angs, lens, w_, shade):
        wo = Obj()
        for k, (ang, L) in enumerate(zip(angs, lens)):
            a_ = np.radians(ang); tip = (root[0] + L * np.cos(a_), root[1] + L * np.sin(a_))
            pts, nrm = leaf_poly(root, tip, w_, -3)
            m = mpoly(pts) & ~wo.mask()
            dd = np.hypot(XX - root[0], YY - root[1]) / L
            wo.tone(m, WG, t_pillow(m, 2.2) * .55 + .35 * dd + .1 - shade, tex=.05)
            wo.fill(mline([root, tip]) & m, WG[2])
            wo.fill(m & ~ndimage.binary_erosion(m), WG[1])
        # coverts
        for k, (ang, L) in enumerate(zip(angs[::2], lens[::2])):
            a_ = np.radians(ang + 4); tip = (root[0] + L * .42 * np.cos(a_), root[1] + L * .42 * np.sin(a_))
            pts, _ = leaf_poly(root, tip, w_ * .9, -2)
            m = mpoly(pts)
            wo.tone(m, WG, t_pillow(m, 2) * .5 + .2 - shade)
            wo.fill(m & ~ndimage.binary_erosion(m), WG[2])
        wo.rim('#cfe0ff', .7, 'tl'); wo.outline('#04060e')
        return wo
    # back wing (behind shaft, pointing up-right)
    o.put(wing((52, 74), [-80, -64, -48, -32, -16, 0], [40, 46, 46, 42, 36, 28], 6.5, .1))
    b = Obj()
    LT = ramp('#0a0404', '#c08a60', 8, '#4a2416')
    DS = ramp('#05050c', '#eef2ff', 10, '#4e5672')
    boot = mpoly([(34, 36), (58, 36), (57, 52), (54, 70), (55, 82), (62, 90), (74, 95), (86, 100), (94, 99), (93, 106), (86, 111), (30, 112), (28, 100), (32, 86), (34, 70), (32, 52)])
    b.tone(boot, LT, t_pillow(boot, 6) * .9, tex=.2)
    # calf seam & stitching
    for y in range(40, 86, 3):
        b.px(36 + int(2 * np.sin(y * .08)), y, LT[5])
    # greave strip down the shin
    gr = mpoly([(48, 38), (57, 38), (55, 60), (53, 78), (48, 84), (46, 64)])
    b.tone(gr, DS, t_cylv(51, 6) * .85 + .1, tex=.02)
    b.fill(mline([(52, 40), (50, 80)]) & gr, DS[8])
    b.fill(gr & ~ndimage.binary_erosion(gr), R['gold'][2])
    # cuff (folded leather + steel ring)
    cuff = mpoly([(30, 28), (62, 26), (60, 38), (32, 40)])
    b.tone(cuff, LT, t_cylh(33, 7) * .7 + .25, tex=.2)
    b.fill(mline([(31, 38), (60, 36)]), R['gold'][2]); b.fill(mline([(31, 29), (61, 27)]), R['gold'][3])
    for x in range(34, 60, 4):
        b.fill(mline([(x, 30), (x + 1, 36)]) & cuff, LT[2])
    gem(b, 46, 32, 2.4, ramp('#060a30', '#c0e0ff', 5, '#3a70f0'))
    # strap with buckle
    for y in (56, 70):
        st = mpoly([(33, y), (47, y + 1), (47, y + 4), (33, y + 3)], smooth=False) & boot
        b.tone(st, 'leather', t_cylh(y + 2, 2))
        bk = mrect(38, y, 42, y + 4); b.tone(bk, 'gold', t_pillow(bk, 1) + .1); b.fill(mrect(40, y + 1, 40, y + 3), LT[0])
    # instep plates following the slope
    for k in range(3):
        x0 = 60 + k * 8
        lm = boot & (XX > x0) & (XX < x0 + 9) & (YY < 104) & (YY > 84)
        b.tone(lm, DS, t_sphere(x0 + 3, 90 + k * 2, 8, 10) * .6 + .4)
        b.fill(lm & (np.abs(XX - x0 - 1) < .6), DS[1])
        b.fill(mcircle(x0 + 4, 97 + k, .8) & lm, R['gold'][3])
    toe = mpoly([(86, 98), (95, 97), (94, 106), (88, 110)])
    b.tone(toe, 'gold', t_pillow(toe, 2) + .1)
    ank = mcircle(40, 92, 5)
    b.tone(ank, DS, t_sphere(38, 90, 6) * .8 + .1)
    b.fill(np.abs(np.hypot(XX - 40, YY - 92) - 3.2) < .6, R['gold'][3])
    # sole and heel
    sole = mpoly([(28, 111), (88, 109), (86, 114), (28, 116)], smooth=False)
    b.tone(sole, DS, t_cylh(113, 3) * .6)
    heel = mpoly([(29, 114), (40, 114), (39, 122), (30, 122)], smooth=False)
    b.tone(heel, DS, t_pillow(heel, 2) * .7)
    b.rim('#cfe0ff', .6, 'tl'); b.rim('#5a8aff', .4, 'br')
    b.outline('#03030a')
    o.put(b)
    # front wing (big, from the heel, sweeping up-left)
    o.put(wing((34, 86), [-196, -180, -164, -148, -132, -116], [26, 34, 40, 44, 44, 40], 6.5, 0))
    # lightning crackle under the sole
    z = Obj()
    for st_, sd in (((34, 120), 3), ((58, 117), 4), ((80, 117), 6)):
        bolt(z, st_, 4, sd, '#ffffff', '#5a8aff', (-3, 4), (1, 4))
    o.put(z)
    glow_add(o, 58, 124, 20, '#8ab8ff', .25)
    s2 = Obj()
    for x, y, zz in ((88, 104, 2), (20, 24, 1), (72, 18, 2), (12, 84, 1)):
        sparkle(s2, x, y, zz, '#ffffff', '#8ab8ff')
    o.put(s2)
    return finish(o, '#8ab8ff', 21, 18)



# =============================================================== 8 LADY JUSTICE
def card_scales_v2():
    cam_id(); light([0.62, -0.5, 0.6]); RIMMIX[0] = '#ffd890'
    o = Obj()
    sky(o, ramp('#060406', '#ffe0a0', 11, '#3a2414'), (70, 20), 8, .1, 70)
    SR = ramp('#060406', '#8a7458', 8, '#2a2016')
    for x0 in (4, 62):
        col = mrect(x0, 0, x0 + 14, 144)
        o.tone(col, SR, t_cylv(x0 + 7, 8) * .55, tex=.2)
        for x in range(x0 + 3, x0 + 13, 4):
            o.fill(mrect(x, 0, x, 144), SR[0])
    rays(o, 84, -4, '#ffe8b0', 7, 3, 0, 150)
    glow_add(o, 60, 40, 60, '#ffc060', .3)
    set_zoom(1.3, 8, 45, 53, 0, 48, 72)          # close-up camera
    glow_add(o, 36, 58, 30, '#ffd070', .4)
    halo = np.abs(np.hypot(XX - 36, YY - 58) - 24) < 1.2
    o.fill(halo, '#e0a040'); o.fill(np.abs(np.hypot(XX - 36, YY - 58) - 24) < .5, '#fff0b0')
    for a_ in np.linspace(0, 2 * np.pi, 24, endpoint=False):
        o.fill(mline([(36 + 26 * np.cos(a_), 58 + 26 * np.sin(a_)), (36 + 30 * np.cos(a_), 58 + 30 * np.sin(a_))]), '#c08030')
    MB = ramp('#160c0c', '#fff6e0', 10, '#a89488')
    GD = 'gold'
    # sword (left, standing)
    b = Obj()
    # ---- hanging left arm (viewer's left) under a shawl
    la = mpoly([(9, 104), (19, 100), (22, 118), (20, 144), (6, 144), (6, 122)])
    b.tone(la, MB, t_pillow(la, 4) * .7 + .05, tex=.04)
    # ---- torso in chiton
    robe = mpoly([(14, 102), (22, 96), (31, 93), (42, 93), (52, 95), (60, 100), (62, 114), (60, 144), (16, 144), (18, 118)])
    b.tone(robe, MB, t_pillow(robe, 10) * .8 + .08, tex=.05)
    # bust shading
    for bx in (29, 46):
        bs = mell(bx - 9, 104, bx + 9, 122) & robe
        b.tone(bs, MB, t_sphere(bx + 2, 109, 10, 10) * .85 + .12, tex=.04)
    # neckline (V) showing skin
    v = mpoly([(31, 94), (42, 94), (37, 106)], smooth=False)
    b.tone(v, MB, t_pillow(v, 2) * .5 + .45)
    b.fill(mline([(31, 94), (37, 106), (42, 94)]), MB[2])
    # under-bust gold cord
    cord = mline(bezier((18, 124), (38, 128), (60, 122), 20))
    b.fill(ndimage.binary_dilation(cord) & robe, R['gold'][1]); b.fill(cord & robe, R['gold'][3])
    # folds: from shoulders to bust, and vertical below the cord
    for c in (((24, 97), (22, 106), (21, 116)), ((52, 98), (55, 108), (54, 118)), ((36, 108), (37, 114), (37, 122))):
        pts = bezier(*c, 14); b.fill(mline(pts) & robe, MB[2]); b.fill(mline([(x + 1, y) for x, y in pts]) & robe, MB[7])
    for x0 in (24, 31, 38, 45, 52):
        pts = bezier((x0, 128), (x0 + 1, 136), (x0 - 1, 144), 10)
        b.fill(mline(pts) & robe, MB[2]); b.fill(mline([(x + 1, y) for x, y in pts]) & robe, MB[7])
    # red himation from the right shoulder across the body to the left hip
    sash = mpoly([(48, 95), (58, 99), (40, 126), (26, 144), (14, 144), (16, 136)]) & (robe | la)
    b.tone(sash, 'blood', t_pillow(sash, 3) * .8 + .05)
    for c in (((52, 100), (40, 118), (24, 140)), ((56, 102), (44, 122), (30, 142))):
        b.fill(mline(bezier(*c, 16)) & sash, R['blood'][1])
    b.tone(mcircle(54, 98, 3), 'gold', t_sphere(53, 97, 3.4))
    # ---- raised right arm (viewer's right): upper arm, elbow, forearm
    arm = Obj()
    ua = mpoly([(56, 96), (62, 91), (68, 88), (74, 80), (78, 70), (77, 64), (71, 64), (67, 73), (62, 84), (58, 100)])
    arm.tone(ua, MB, t_pillow(ua, 3.5) * .95, tex=.03)
    fa = mpoly([(71, 66), (78, 66), (77, 58), (72, 48), (65, 38), (58, 39), (62, 50), (68, 58)])
    arm.tone(fa, MB, t_pillow(fa, 3) * .95 + .03, tex=.03)
    arm.fill(mline([(71, 65), (77, 64)]), MB[3])                      # elbow crease
    arm.fill(mline(bezier((75, 62), (74, 54), (69, 46), 8)) & fa, MB[7])  # forearm muscle light
    arm.fill(mline(bezier((70, 76), (72, 72), (74, 68), 6)) & ua, MB[3])  # biceps shadow
    # short sleeve over the shoulder (chiton) with buttons
    sl = mpoly([(50, 93), (58, 89), (66, 88), (71, 84), (70, 92), (64, 99), (56, 102)])
    arm.tone(sl, MB, t_pillow(sl, 3) * .75 + .12, tex=.05)
    for k, (x, y) in enumerate(((59, 90), (64, 89), (68, 87))):
        arm.fill(mcircle(x, y, .9), R['gold'][3])
    for c in (((60, 92), (60, 96), (58, 100)), ((66, 90), (66, 94), (63, 98))):
        arm.fill(mline(bezier(*c, 6)) & sl, MB[2])
    b.put(arm)
    # neck
    neck = mpoly([(33, 78), (40, 78), (41, 94), (32, 94)], smooth=False)
    b.tone(neck, MB, t_cylv(38, 6) * .85)
    # hair mass behind head
    hair = mpoly([(36, 41), (48, 44), (53, 56), (52, 70), (48, 80), (44, 74), (28, 74), (23, 82), (19, 70), (18, 56), (23, 44)])
    b.tone(hair, MB, t_pillow(hair, 6) * .7, tex=.08)
    for k in range(7):
        x0 = 20 + k * 5
        b.fill(mline(bezier((x0, 46 + abs(x0 - 36) * .3), (x0 + 3 * np.sign(x0 - 36), 62), (x0 + 5 * np.sign(x0 - 36), 80), 14)) & hair, MB[2])
    bun = mell(28, 34, 46, 46); b.tone(bun, MB, t_sphere(38, 38, 10, 7) * .85)
    for k in range(3):
        b.fill(mline(bezier((30 + k * 5, 36), (34 + k * 5, 41), (31 + k * 5, 45), 8)) & bun, MB[3])
    # face
    face = mpoly([(36, 48), (46, 51), (49, 60), (48, 70), (44, 78), (39, 82), (34, 82), (29, 79), (25, 71), (23, 60), (26, 51)])
    b.tone(face, MB, t_sphere(42, 58, 15, 22) * 1.0, tex=.04)
    # nose, lips, chin, cheeks (light from the right)
    nose = mpoly([(36, 63), (38.5, 63), (40, 71), (38, 73), (34.5, 72.5)])
    b.tone(nose, MB, t_pillow(nose, 1.5) * .6 + .35 + .15 * (XX > 37))
    b.fill(mline([(35, 64), (34.5, 71)]), MB[3])
    b.pts([(35, 72), (39, 72)], MB[1])
    up = mpoly([(32.5, 76), (35.5, 74.8), (37, 75.5), (38.5, 74.8), (41.5, 76), (37, 77)])
    b.tone(up, MB, .35)
    lo = mpoly([(33.5, 77), (40.5, 77), (38.5, 79), (35.5, 79)])
    b.tone(lo, MB, .7)
    b.fill(mline([(33, 76.6), (41, 76.6)]), MB[1])
    b.fill(mline([(35, 80.5), (39, 80.5)]), MB[3])
    b.fill(mline(bezier((26, 66), (27, 72), (31, 77), 8)) & face, MB[4])
    b.fill(mline(bezier((45, 66), (45, 72), (43, 76), 8)) & face, MB[8])
    # blindfold (red cloth), knot and flowing ends on the right
    bf = mpoly([(21, 58), (50, 58), (52, 64), (21, 65)], smooth=False) & ndimage.binary_dilation(face | hair, iterations=1)
    b.tone(bf, 'blood', t_cylh(61, 4) * .85 + .1)
    b.fill(mline([(22, 60), (50, 60)]) & bf, R['blood'][1])
    knot = mcircle(53, 62, 2.6); b.tone(knot, 'blood', t_sphere(52, 61, 3))
    for c1, c2, c3 in (((57, 66), (55, 72), (57, 77)), ((58, 63), (60, 68), (61, 73))):
        tendril(b, cubic((53, 63), c1, c2, c3, 16), 3.2, 1.6, R['blood'], .05)
    # laurel crown
    for side in (-1, 1):
        for k in range(5):
            t = k / 4
            x = 36 + side * (6 + 12 * t); y = 47 + 6 * t * t
            lp, _ = leaf_poly((x, y), (x + side * 3, y - 3), 1.6)
            b.tone(mpoly(lp), GD, .65)
    b.rim('#ffe0a0', .75, 'r')
    b.outline('#0a0606')
    o.put(b)
    # scales held up beside the head
    sc = Obj()
    G = ramp('#2e140c', '#fff4b0', 9, '#c88420')
    RX = 60
    sc.tone(mrect(RX - 1, 10, RX + 1, 40), G, t_cylv(RX, 1.6))
    hand = mpoly([(RX - 5, 30), (RX - 2, 27), (RX + 4, 27), (RX + 6, 30), (RX + 5, 38), (RX + 3, 41), (RX - 3, 41), (RX - 5, 37)])
    sc.tone(hand, MB, t_pillow(hand, 3) * .95)
    for y in (31, 34, 37):
        sc.fill(mline([(RX - 4, y), (RX + 4, y)]), MB[3]); sc.fill(mline([(RX - 4, y + 1), (RX + 4, y + 1)]) & hand, MB[7])
    thumb = mpoly([(RX + 2, 27), (RX + 6, 26), (RX + 7, 30), (RX + 4, 31)]); sc.tone(thumb, MB, t_pillow(thumb, 1.5) + .1)
    sc.facets((RX, 7), [(RX, 3), (RX + 2.5, 7.5), (RX, 12), (RX - 2.5, 7.5)], G)
    beam = mpoly([(47, 13), (73, 13), (73, 15.5), (47, 15.5)], smooth=False)
    sc.tone(beam, G, t_cylh(14, 1.6) + .1)
    for x in (47, 73):
        sc.tone(mcircle(x, 14.2, 1.7), G, t_sphere(x - .4, 13.8, 1.9))
    for x in (49, 71):
        for dx in (-3.5, 0, 3.5):
            sc.fill(mline([(x, 16), (x + dx, 31)]), G[3] if dx <= 0 else G[2])
        pan = mpoly([(x - 4.5, 31), (x + 4.5, 31), (x + 3, 34.5), (x - 3, 34.5)])
        sc.tone(pan, G, t_pillow(pan, 2))
        sc.fill(mpoly([(x - 4.5, 30.6), (x + 4.5, 30.6), (x + 4.5, 31.3), (x - 4.5, 31.3)], smooth=False), G[7])
    pts, _ = leaf_poly((47.5, 31), (51.5, 23), 1.7, .8)
    m = mpoly(pts); sc.tone(m, 'white', t_pillow(m, 1.5) + .2); sc.fill(mline([(47.5, 31), (51.5, 23)]) & m, R['white'][1])
    hm = mpoly([(71, 30.5), (68.5, 27.5), (68.5, 25.8), (69.8, 25.2), (71, 26), (72.2, 25.2), (73.5, 25.8), (73.5, 27.5)])
    sc.tone(hm, 'red', t_sphere(70.3, 26.6, 3) + .1)
    sc.rim('#fff0c0', .5, 'tr')
    sc.outline('#140806')
    o.put(sc)
    glow_add(o, RX, 16, 16, '#fff0c0', .2)
    s2 = Obj(); sparkle(s2, RX, 3, 2); sparkle(s2, 52, 22, 1, '#ffffff', '#ffffff'); o.put(s2)
    cam_id()
    return finish(o, '#ffd890', 8, 16)



# =============================================================== 8 JUSTICE – focus on the scales
def card_scales():
    cam_id(); light([0.5, -0.6, 0.62]); RIMMIX[0] = '#ffd890'
    o = Obj()
    sky(o, ramp('#060406', '#ffe0a0', 11, '#3a2414'), (48, 30), 8, .1, 70)
    SR = ramp('#060406', '#8a7458', 8, '#2a2016')
    for x0 in (4, 78):
        col = mrect(x0, 0, x0 + 14, 144)
        o.tone(col, SR, t_cylv(x0 + 7, 8) * .5, tex=.2)
        for x in range(x0 + 3, x0 + 13, 4):
            o.fill(mrect(x, 0, x, 144), SR[0])
    rays(o, 48, -6, '#ffe8b0', 8, 3, 0, 150)
    glow_add(o, 48, 40, 56, '#ffc060', .35)
    # halo ring behind the scales
    halo = np.abs(np.hypot(XX - 48, YY - 40) - 30) < 1.2
    o.fill(halo, '#c08030'); o.fill(np.abs(np.hypot(XX - 48, YY - 40) - 30) < .5, '#ffe0a0')
    for a_ in np.linspace(0, 2 * np.pi, 28, endpoint=False):
        o.fill(mline([(48 + 32 * np.cos(a_), 40 + 32 * np.sin(a_)), (48 + 36 * np.cos(a_), 40 + 36 * np.sin(a_))]), '#8a5a24')
    MB = ramp('#120a0a', '#d8ccbc', 10, '#7a6c66')     # marble, in shadow
    GD = 'gold'
    # ---- the statue (background, dim): raised arm in screen space
    arm = Obj()
    tendril(arm, cubic((78, 146), (86, 120), (86, 90), (80, 66), 24), 12, 10, MB, .04)
    tendril(arm, cubic((80, 68), (72, 50), (60, 36), (52, 24), 24), 10, 8, MB, .04)
    arm.fill(mline(bezier((76, 72), (80, 68), (84, 70), 6)), MB[2])
    o.put(arm)
    # ---- the statue's head & shoulders via camera
    set_zoom(1.25, 8, 36, 66, 0, 46, 104)
    b = Obj()
    # ---- torso in chiton
    robe = mpoly([(14, 102), (22, 96), (31, 93), (42, 93), (52, 95), (60, 100), (62, 114), (60, 144), (16, 144), (18, 118)])
    b.tone(robe, MB, t_pillow(robe, 10) * .8 + .08, tex=.05)
    # bust shading
    for bx in (29, 46):
        bs = mell(bx - 9, 104, bx + 9, 122) & robe
        b.tone(bs, MB, t_sphere(bx + 2, 109, 10, 10) * .85 + .12, tex=.04)
    # neckline (V) showing skin
    v = mpoly([(31, 94), (42, 94), (37, 106)], smooth=False)
    b.tone(v, MB, t_pillow(v, 2) * .5 + .45)
    b.fill(mline([(31, 94), (37, 106), (42, 94)]), MB[2])
    # under-bust gold cord
    cord = mline(bezier((18, 124), (38, 128), (60, 122), 20))
    b.fill(ndimage.binary_dilation(cord) & robe, R['gold'][1]); b.fill(cord & robe, R['gold'][3])
    # folds: from shoulders to bust, and vertical below the cord
    for c in (((24, 97), (22, 106), (21, 116)), ((52, 98), (55, 108), (54, 118)), ((36, 108), (37, 114), (37, 122))):
        pts = bezier(*c, 14); b.fill(mline(pts) & robe, MB[2]); b.fill(mline([(x + 1, y) for x, y in pts]) & robe, MB[7])
    for x0 in (24, 31, 38, 45, 52):
        pts = bezier((x0, 128), (x0 + 1, 136), (x0 - 1, 144), 10)
        b.fill(mline(pts) & robe, MB[2]); b.fill(mline([(x + 1, y) for x, y in pts]) & robe, MB[7])
    # red himation from the right shoulder across the body to the left hip
    sash = mpoly([(48, 95), (58, 99), (40, 126), (26, 144), (14, 144), (16, 136)]) & robe
    b.tone(sash, 'blood', t_pillow(sash, 3) * .8 + .05)
    for c in (((52, 100), (40, 118), (24, 140)), ((56, 102), (44, 122), (30, 142))):
        b.fill(mline(bezier(*c, 16)) & sash, R['blood'][1])
    b.tone(mcircle(54, 98, 3), 'gold', t_sphere(53, 97, 3.4))
    # neck
    neck = mpoly([(29, 74), (44, 74), (45, 86), (48, 95), (25, 95), (28, 86)])
    b.tone(neck, MB, t_cylv(38, 11) * .85)
    for c in (((31, 80), (32, 88), (35, 95)), ((43, 80), (42, 88), (39, 95))):
        b.fill(mline(bezier(*c, 8)) & neck, MB[3])
    b.fill(mline([(34, 93), (40, 93)]), MB[2])
    # hair mass behind head
    hair = mpoly([(36, 41), (48, 44), (53, 56), (52, 70), (48, 80), (44, 74), (28, 74), (23, 82), (19, 70), (18, 56), (23, 44)])
    b.tone(hair, MB, t_pillow(hair, 6) * .7, tex=.08)
    for k in range(7):
        x0 = 20 + k * 5
        b.fill(mline(bezier((x0, 46 + abs(x0 - 36) * .3), (x0 + 3 * np.sign(x0 - 36), 62), (x0 + 5 * np.sign(x0 - 36), 80), 14)) & hair, MB[2])
    bun = mell(28, 34, 46, 46); b.tone(bun, MB, t_sphere(38, 38, 10, 7) * .85)
    for k in range(3):
        b.fill(mline(bezier((30 + k * 5, 36), (34 + k * 5, 41), (31 + k * 5, 45), 8)) & bun, MB[3])
    # face
    face = mpoly([(36, 48), (46, 51), (49, 60), (48, 70), (44, 78), (39, 82), (34, 82), (29, 79), (25, 71), (23, 60), (26, 51)])
    b.tone(face, MB, t_sphere(42, 58, 15, 22) * 1.0, tex=.04)
    # nose, lips, chin, cheeks (light from the right)
    nose = mpoly([(36, 63), (38.5, 63), (40, 71), (38, 73), (34.5, 72.5)])
    b.tone(nose, MB, t_pillow(nose, 1.5) * .6 + .35 + .15 * (XX > 37))
    b.fill(mline([(35, 64), (34.5, 71)]), MB[3])
    b.pts([(35, 72), (39, 72)], MB[1])
    up = mpoly([(32.5, 76), (35.5, 74.8), (37, 75.5), (38.5, 74.8), (41.5, 76), (37, 77)])
    b.tone(up, MB, .35)
    lo = mpoly([(33.5, 77), (40.5, 77), (38.5, 79), (35.5, 79)])
    b.tone(lo, MB, .7)
    b.fill(mline([(33, 76.6), (41, 76.6)]), MB[1])
    b.fill(mline([(35, 80.5), (39, 80.5)]), MB[3])
    b.fill(mline(bezier((26, 66), (27, 72), (31, 77), 8)) & face, MB[4])
    b.fill(mline(bezier((45, 66), (45, 72), (43, 76), 8)) & face, MB[8])
    # blindfold: cloth band wrapping round the head, knot at the right, two flowing ends
    top = bezier((19, 59), (36, 55), (53, 59), 20); bot = bezier((53, 67), (36, 64), (19, 67), 20)
    bf = mpoly(top + bot, smooth=False)
    BR = ramp('#1a0204', '#ff8a70', 8, '#a01420')
    b.tone(bf, BR, np.clip(t_cylv(39, 17) * .75 + t_cylh(61, 4.5) * .35, 0, 1) * .9 + .05, tex=.04)
    for c in (((24, 60), (27, 63), (25, 66)), ((44, 58), (46, 62), (44, 66)), ((48, 59), (50, 62), (49, 66))):
        b.fill(mline(bezier(*c, 6)) & bf, BR[1])
        b.fill(mline([(x + 1, y) for x, y in bezier(*c, 6)]) & bf, BR[6])
    b.fill(mline(top) & bf, BR[7])
    b.fill(mline(bot) & bf, BR[1])
    knot = mpoly([(50, 58), (55, 58), (57, 62), (55, 67), (50, 66)])
    b.tone(knot, BR, t_sphere(53, 60, 4, 5) * .9 + .05)
    b.fill(mline([(51, 62), (56, 62)]), BR[1])
    for root, tip, w_ in (((55, 64), (62, 80), 3.4), ((54, 66), (56, 84), 3.0)):
        pts, nrm = leaf_poly(root, tip, w_, 1.5)
        em = mpoly(pts)
        b.tone(em, BR, t_pillow(em, 1.6) * .8 + .1)
        b.fill(mline([root, tip]) & em, BR[2])
        # V-cut tip
        b.clear(mpoly([(tip[0] - 1.2, tip[1] + .5), (tip[0] + 1.2, tip[1] + .5), (tip[0], tip[1] - 2)], smooth=False))
    # laurel crown
    for side in (-1, 1):
        for k in range(5):
            t = k / 4
            x = 36 + side * (6 + 12 * t); y = 47 + 6 * t * t
            lp, _ = leaf_poly((x, y), (x + side * 3, y - 3), 1.6)
            b.tone(mpoly(lp), GD, .65)
    b.rim('#ffe0a0', .55, 'tr')
    b.outline('#0a0606')
    o.put(b)
    cam_id()
    # dim the statue a bit more so the scales pop
    a = o.a[..., :3].astype(float); m = (b.mask() | arm.mask())
    o.a[..., :3][m] = (a[m] * .82).astype(np.uint8)
    # ---- the scales, big and bright
    sc = Obj()
    G = ramp('#2e140c', '#fff6c0', 10, '#d08c20')
    back = mpoly([(43, 14), (55, 13), (58, 20), (54, 24), (44, 24)])
    sc.tone(back, MB, t_pillow(back, 3) * .8 + .05)
    for k, fx in enumerate((44, 47.2, 50.4, 53.6)):
        fm = mell(fx - 1.6, 17 + k * .4, fx + 1.6, 29 - abs(k - 1.5) * .8)
        sc.tone(fm, MB, t_sphere(fx + .6, 20, 2.2, 6) * .9 + .1)
        sc.fill(mline([(fx - 1.3, 23), (fx + 1.3, 23)]) & fm, MB[3])
    thumb = mpoly([(53, 14), (58, 12), (59, 17), (56, 21), (53, 19)]); sc.tone(thumb, MB, t_pillow(thumb, 1.5) + .15)
    ring = np.abs(np.hypot(XX - 48.5, YY - 9) - 3.2) < 1
    sc.tone(ring, G, t_sphere(47.5, 8, 4) + .1)
    # pillar & pivot
    sc.tone(mrect(47, 30, 50, 46), G, t_cylv(48.5, 2.2) + .05)
    piv = mpoly([(48.5, 30), (54, 38), (48.5, 46), (43, 38)])
    sc.facets((47, 36), [(48.5, 30), (54, 38), (48.5, 46), (43, 38)], G)
    gem(sc, 48.5, 38, 2.4, ramp('#300408', '#ff9090', 5, '#e02030'), 'dia')
    # ornate curved beam with scroll ends
    beam_pts = cubic((12, 40), (28, 34), (68, 34), (85, 40), 60)
    tmp = Obj(); tmp.stroke(beam_pts, 5, 5, '#000000'); bm = tmp.mask()
    sc.tone(bm, G, t_pillow(bm, 1.8) + .05)
    sc.fill(mline([(x, y - 1.5) for x, y in beam_pts]) & bm, G[8])
    sc.fill(mline([(x, y + 1.5) for x, y in beam_pts]) & bm, G[2])
    for k in range(6, 56, 8):
        x, y = beam_pts[k]
        sc.fill(mcircle(x, y, .8), G[2])
    for x, sg in ((12, -1), (85, 1)):
        sc.tone(mcircle(x, 40, 3.4), G, t_sphere(x - .6, 39.4, 3.6))
        sc.fill(np.abs(np.hypot(XX - x, YY - 40) - 1.6) < .5, G[2])
    # chains and pans
    PX_ = {14: 'feather', 83: 'heart'}
    for x in (14, 83):
        cx = 22 if x == 14 else 75
        for dx in (-9, 0, 9):
            pts = [(x, 43), (cx + dx, 80)]
            ch = mline(pts)
            sc.fill(ch, G[4]); sc.fill(ch & ((XX + YY) % 3 == 0), G[1])
        pan = mpoly([(cx - 13, 80), (cx + 13, 80), (cx + 10, 86), (cx + 4, 89), (cx - 4, 89), (cx - 10, 86)])
        sc.tone(pan, G, t_pillow(pan, 3) + .05)
        rimp = mell(cx - 13, 78.5, cx + 13, 82)
        sc.tone(rimp & ~mell(cx - 11.5, 79.3, cx + 11.5, 81.3), G, .9)
        sc.fill(mell(cx - 11.5, 79.3, cx + 11.5, 81.3), G[2])
        for xx in range(cx - 8, cx + 9, 4):
            sc.fill(mline([(xx, 83), (xx + (xx - cx) * .2, 87)]) & pan, G[3])
    # feather (left pan) – light, glowing
    pts, nrm = leaf_poly((18, 80), (28, 54), 4.2, 2)
    fm = mpoly(pts)
    sc.tone(fm, ramp('#6a7090', '#ffffff', 6, '#d0d8f0'), t_pillow(fm, 2) + .15)
    spine = bezier((18, 80), (24, 68), (28, 54), 20)
    sc.fill(mline(spine) & fm, '#8a90b0')
    for i in range(4, 19, 3):
        x, y = spine[i]
        for sg in (-1, 1):
            sc.fill(mline([(x, y), (x + sg * 3.5 + 1, y - 2.5)]) & fm, '#b0b8d0')
    sc.fill(mline([(18, 80), (17, 84)]), '#8a90b0')
    # heart (right pan) – heavy, deep red
    hm = mpoly([(75, 80), (67, 72), (66, 66), (69, 62), (73, 62), (75, 65), (77, 62), (81, 62), (84, 66), (83, 72)])
    sc.tone(hm, ramp('#200206', '#ff9a9a', 7, '#b0101e'), t_sphere(71, 66, 10, 9) + .05)
    sc.fill(mline(bezier((72, 63), (70, 58), (72, 55), 6)), '#6a0a12')
    sc.pts([(69, 65), (70, 64)], '#ffd0d0')
    sc.rim('#fff0c0', .6, 'tr')
    sc.outline('#140806')
    o.put(sc)
    glow_add(o, 23, 68, 16, '#e0e8ff', .25)
    glow_add(o, 48.5, 38, 12, '#fff0c0', .2)
    s2 = Obj()
    for x, y, z in ((28, 52, 2), (48, 6, 2), (12, 36, 1), (85, 36, 1), (75, 56, 1)):
        sparkle(s2, x, y, z)
    o.put(s2)
    return finish(o, '#ffd890', 8, 16)


if __name__ == '__main__':
    todo = sys.argv[1:] or [n[5:] for n in dir() if n.startswith('card_')]
    for n in todo:
        save(globals()['card_' + n](), n)
        print('built', n)
