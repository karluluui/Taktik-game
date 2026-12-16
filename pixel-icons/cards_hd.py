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


# =============================================================== 2 TURTLE
def card_turtle():
    cam_id(); light([-0.55, -0.6, 0.58]); RIMMIX[0] = '#a0e0b0'
    o = Obj()
    sky(o, ramp('#050c0c', '#d0f0c0', 11, '#1c4a40'), (56, 46), 2, .1, 60)
    trees(o, [(10, 74, 12), (88, 66, 14), (74, 80, 8), (22, 82, 7)], '#0c2420', 4)
    trees(o, [(4, 88, 10), (94, 86, 12)], '#071410', 5)
    # fog bands
    for y, k in ((84, .25), (92, .35), (98, .2)):
        band = (YY > y + 2 * np.sin(XX * .12 + y)) & (YY < y + 8)
        a = o.a[..., :3].astype(float); a[band] = a[band] * (1 - k) + C('#8ac0a8')[:3] * k; o.a[..., :3] = a.astype(np.uint8)
    water = YY >= 100
    o.tone(water, ramp('#061412', '#5a9a8a', 7), .25 + .35 * np.clip(1 - np.abs(XX - 56) / 50, 0, 1) - .1 * np.clip((YY - 100) / 40, 0, 1), tex=.2)
    rng = np.random.RandomState(3)
    for _ in range(22):
        x, y, l = rng.randint(PX0, PX1), rng.randint(102, 138), rng.randint(3, 9)
        o.fill(mrect(x, y, x + l, y), '#7ab8a8' if rng.rand() < .5 else '#3a6a62')
    # reeds + lily pads
    for x, h, c in ((10, 26, -3), (13, 34, 2), (16, 22, 4), (84, 30, -2), (88, 22, 3), (80, 18, -4)):
        o.stroke(bezier((x, 112), (x + c / 2, 112 - h / 2), (x + c, 112 - h), 14), 1.6, .6, '#2a5a30')
        o.fill(mell(x + c - 1, 112 - h - 3, x + c + 1, 112 - h + 3), '#5a3a20')
    for x, y in ((20, 130), (70, 134), (86, 120)):
        lp = mell(x - 5, y - 2, x + 5, y + 2) & ~mpoly([(x, y), (x + 6, y - 3), (x + 6, y)], smooth=False)
        o.tone(lp, 'green', t_pillow(lp, 2) * .8)
    o.fill(mcircle(71, 133, 1.4), '#f0c0d8'); o.px(71, 132, '#ffffff')
    # reflection
    o.fill(mell(14, 104, 92, 120), '#0a1e1c')

    t = Obj()
    # far legs
    for p in ([(70, 92), (80, 92), (82, 108), (70, 108)], [(56, 96), (64, 96), (64, 108), (56, 108)]):
        m = mpoly(p); t.tone(m, 'moss', t_pillow(m, 3) * .6)
    # shell
    cut = 97 - ((XX - 54) / 40) ** 2 * 14
    dome = mell(16, 36, 92, 124) & (YY <= cut)
    seeds = [(54, 46), (40, 52), (68, 52), (30, 66), (54, 62), (78, 66), (42, 78), (66, 78), (24, 84), (84, 84), (54, 86)]
    cell, d1, gap = voronoi(seeds)
    tt = t_sphere(50, 58, 38, 42)
    t.tone(dome, ramp('#0e140c', '#c8c890', 8, '#4a5a2c'), tt * .95 - .15 * (gap < 1.4) + .06 * ((d1 % 3.2) < .7))
    t.fill(dome & (gap < .9), '#141a0e')
    # moss + tiny sapling on top
    moss = dome & (NOISE[0] > .25) & (YY < 64)
    t.tone(moss, 'green', tt * .9)
    t.stroke(bezier((52, 42), (50, 34), (54, 28), 10), 1.6, .8, R['wood'][2])
    for lb, lt_ in (((53, 32), (46, 28)), ((53, 30), (60, 25)), ((54, 28), (52, 22))):
        lm = mpoly(leaf_poly(lb, lt_, 2.2)[0]); t.tone(lm, 'green', t_pillow(lm, 1.5) + .1)
    # marginal scutes rim
    rim = mell(13, 30, 95, 130) & (YY >= cut - 7) & (YY <= cut + 1)
    t.tone(rim, ramp('#1a1a0c', '#a8a070', 7), np.clip(.75 - (YY - cut + 7) / 12, .1, 1), tex=.12)
    for x in range(18, 92, 7):
        t.fill(mline([(x, 80), (x + (x - 54) * .1, 100)]) & rim, '#1a160a')
    t.fill(rim & ~np.roll(rim, 1, 0), '#d8d098')
    # front leg
    leg = mpoly([(34, 92), (48, 92), (50, 106), (46, 112), (32, 112), (30, 104)])
    ed, hl = scale_tex(3, 3)
    t.tone(leg, 'moss', t_cylv(40, 11) * .8 - .15 * ed + .04 * hl)
    for y in (97, 102, 107):
        t.fill(mline([(31, y), (49, y - 1)]) & leg, R['moss'][0])
    for x in (32, 37, 42, 47):
        t.fill(mpoly([(x, 111), (x + 3, 111), (x + 1.5, 115)], smooth=False), R['bone'][3])
    # neck + head (left front)
    neck = mpoly([(22, 80), (36, 80), (40, 92), (30, 98), (20, 94)])
    t.tone(neck, 'moss', t_pillow(neck, 4) - .15 * ed + .06 * hl)
    for y in (84, 88, 92):
        t.fill(mline([(22, y), (34, y + 1)]) & neck, R['moss'][1])
    head = mpoly([(6, 84), (10, 76), (18, 72), (28, 73), (33, 80), (30, 88), (20, 92), (10, 92)])
    t.tone(head, 'moss', t_pillow(head, 5) - .12 * ed + .06 * hl)
    beak = mpoly([(5, 84), (10, 83), (14, 88), (10, 93), (6, 90)])
    t.tone(beak, 'bone', t_pillow(beak, 2) * .85)
    t.fill(mline([(6, 88), (14, 89), (22, 88)]), '#141a0c')
    t.fill(mpoly([(15, 77), (21, 76), (22, 80), (16, 80)]), '#141a0c')
    t.fill(mrect(17, 78, 19, 79), '#e8c040'); t.px(17, 78, '#fff0a0')
    t.fill(mline([(14, 76), (22, 75)]), R['moss'][4])
    t.fill(mline([(24, 82), (28, 86)]) | mline([(12, 81), (14, 84)]), R['moss'][1])
    t.rim('#a0e0b0', .5, 'tr')
    t.outline()
    o.put(t)
    for cx, w in ((40, 12), (76, 8), (60, 7)):
        o.fill(mell(cx - w, 111, cx + w, 115) & ~mell(cx - w + 2, 112, cx + w - 2, 114) & ~t.mask(), '#8ac8b8')
    for y in (22, 34, 48):
        o.px(int(20 + y * .7) % 80 + 8, y, '#e0ff90')
    return finish(o, '#a0e0b0', 2, 10)


if __name__ == '__main__':
    todo = sys.argv[1:] or [n[5:] for n in dir() if n.startswith('card_')]
    for n in todo:
        save(globals()['card_' + n](), n)
        print('built', n)
