"""Dritte Kartenserie (96x144) im Stil der HD-Karten."""
from cards_hd2 import *
from cards_hd2 import _j, _perp


def nugget(o, x, y, r, seed=0, rp='gold'):
    rng = np.random.RandomState(seed)
    n = 9
    pts = [(x + r * (0.75 + .35 * rng.rand()) * np.cos(a), y + r * .8 * (0.75 + .35 * rng.rand()) * np.sin(a)) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    m = mpoly(pts)
    o.tone(m, rp, t_sphere(x - r * .35, y - r * .4, r * 1.2, r) * .95 + .05, tex=.15)
    for _ in range(3):
        a = rng.rand() * 6.28; d = rng.rand() * r * .5
        o.fill(mcircle(x + d * np.cos(a), y + d * np.sin(a), max(.6, r * .15)) & m, R['gold'][1])
    o.px(int(x - r * .4), int(y - r * .4), '#ffffff')
    return m


# =============================================================== 1 TALLY SWORD
def card_tally():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#ff7050'
    o = Obj()
    ST = ramp('#060304', '#8a5a5a', 8, '#2a1416')
    o.tone(np.ones((H, W), bool), ST, np.full((H, W), .3), tex=.25)
    for r_, y in enumerate(range(0, 144, 9)):
        o.fill(mrect(0, y, W, y), '#080406')
        for x in range((r_ % 2) * 8 - 16, W, 16):
            blk = mrect(x + 1, y + 1, x + 15, y + 8)
            o.tone(blk, ST, t_pillow(blk, 3) * .5 + .04 * ((x + y) % 3), tex=.3)
            o.fill(mrect(x, y, x, y + 8), '#080406')
    glow_add(o, 48, 72, 52, '#c02020', .35)
    # tally marks scratched into the wall
    for g, x0 in enumerate((18, 40, 62)):
        for k in range(4):
            x = x0 + k * 3
            o.fill(mline([(x, 14), (x + 1, 26)]), '#d8b0a0'); o.fill(mline([(x + 1, 14), (x + 2, 26)]), '#3a1012')
        o.fill(mline([(x0 - 2, 24), (x0 + 12, 15)]), '#e8c0b0'); o.fill(mline([(x0 - 2, 25), (x0 + 12, 16)]), '#3a1012')
    # one unfinished group
    s = Obj()
    bl = sword(s, (48, 118), (48, 34), 7.5, 11, 12, 3.2)
    s.tone(bl, 'steel', np.where(XX > 48, .92, .55) + .05, tex=0)
    # notches / blood marks along the blade
    for y in range(44, 112, 7):
        hm = mpoly([(48, y + 2.5), (45.6, y), (45.8, y - 1.2), (47, y - 1.6), (48, y - .8), (49, y - 1.6), (50.2, y - 1.2), (50.4, y)])
        s.tone(hm, 'blood', t_sphere(47, y - 1, 2.4) + .1)
    s.rim('#ff9070', .5, 'tl')
    s.outline()
    o.put(s)
    # blood dripping from the hilt to the floor
    d = Obj()
    for x0, l in ((42, 10), (54, 14)):
        d.stroke([(x0, 120), (x0 + .3, 120 + l * .5), (x0, 120 + l)], 1.8, 1.2, R['blood'][3])
        d.fill(mcircle(x0, 121 + l, 1.3), R['blood'][2])
    d.fill(mell(30, 136, 66, 141), R['blood'][1]); d.fill(mell(36, 137, 58, 139), R['blood'][3])
    o.put(d)
    glow_add(o, 48, 70, 20, '#ff6040', .15)
    return finish(o, '#ff7050', 41, 14)


# =============================================================== 2 DICE
def die(o, cx, cy, sz, tilt, pips_top, pips_left, pips_right, rp):
    """isometric-ish die; returns mask"""
    a = sz
    top = mpoly([(cx, cy - a * .55 - tilt), (cx + a * .9, cy - a * .1), (cx, cy + a * .35 + tilt * .3), (cx - a * .9, cy - a * .1)], smooth=False)
    left = mpoly([(cx - a * .9, cy - a * .1), (cx, cy + a * .35 + tilt * .3), (cx, cy + a * 1.3), (cx - a * .9, cy + a * .85)], smooth=False)
    right = mpoly([(cx + a * .9, cy - a * .1), (cx, cy + a * .35 + tilt * .3), (cx, cy + a * 1.3), (cx + a * .9, cy + a * .85)], smooth=False)
    o.tone(top, rp, np.full((H, W), .92)); o.tone(left, rp, np.full((H, W), .62)); o.tone(right, rp, np.full((H, W), .4))
    def face_pip(face_pts, uv_list):
        p0, p1, p3 = face_pts
        for u, v in uv_list:
            x = p0[0] + (p1[0] - p0[0]) * u + (p3[0] - p0[0]) * v
            y = p0[1] + (p1[1] - p0[1]) * u + (p3[1] - p0[1]) * v
            o.fill(mcircle(x, y, max(.8, a * .1)), '#a01018')
            o.px(int(x - .3), int(y - .3), '#ff6a6a')
    P = {1: [(.5, .5)], 2: [(.25, .25), (.75, .75)], 3: [(.25, .25), (.5, .5), (.75, .75)], 4: [(.25, .25), (.75, .25), (.25, .75), (.75, .75)],
         5: [(.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)], 6: [(.25, .2), (.25, .5), (.25, .8), (.75, .2), (.75, .5), (.75, .8)]}
    face_pip(((cx - a * .9, cy - a * .1), (cx, cy - a * .55 - tilt), (cx, cy + a * .35 + tilt * .3)), P[pips_top])
    face_pip(((cx - a * .9, cy - a * .1), (cx, cy + a * .35 + tilt * .3), (cx - a * .9, cy + a * .85)), P[pips_left])
    face_pip(((cx, cy + a * .35 + tilt * .3), (cx + a * .9, cy - a * .1), (cx, cy + a * 1.3)), P[pips_right])
    return top | left | right


def card_dice():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#c0ffb0'
    o = Obj()
    FE = ramp('#020a04', '#6ac070', 8, '#14501e')
    o.tone(np.ones((H, W), bool), FE, .25 + .45 * np.clip(1 - np.hypot(XX - 48, YY - 80) / 70, 0, 1), tex=.3)
    # wooden table rim top and bottom
    for y0, y1 in ((0, 12), (132, 144)):
        rm = mrect(0, y0, W, y1); o.tone(rm, 'wood', t_cylh((y0 + y1) / 2, 6) * .7, tex=.25)
    o.fill(mrect(0, 12, W, 13), R['wood'][0]); o.fill(mrect(0, 131, W, 131), R['wood'][0])
    glow_add(o, 48, 70, 48, '#a0ff90', .15)
    # shadows
    o.fill(mell(18, 64, 54, 74), '#031006'); o.fill(mell(46, 108, 86, 118), '#031006')
    d = Obj()
    die(d, 34, 48, 16, 1, 1, 2, 3, ramp('#2a2018', '#fffaf0', 8, '#c8b8a0'))
    die(d, 64, 92, 17, -1, 6, 5, 4, ramp('#2a2018', '#fffaf0', 8, '#c8b8a0'))
    d.rim('#ffffff', .5, 'tl')
    d.outline('#0a0604')
    o.put(d)
    # motion streaks of the tumbling die
    for y, x0 in ((40, 6), (46, 2), (52, 8)):
        o.fill(mrect(x0, y, x0 + 10, y), '#a0e0a0')
    # coins & cup
    c = Obj()
    for x, y in ((18, 104), (24, 108), (14, 112), (80, 30), (74, 26)):
        coin3d(c, x, y, 6, .45)
    cup = mpoly([(10, 120), (26, 120), (24, 128), (12, 128)]); c.tone(cup, 'leather', t_cylv(18, 8))
    c.fill(mell(10, 118, 26, 122), R['leather'][0])
    c.outline(); o.put(c)
    s = Obj()
    for x, y, z in ((48, 30, 2), (82, 70, 1), (20, 84, 1), (52, 70, 1)):
        sparkle(s, x, y, z, '#ffffff', '#a0ff90')
    o.put(s)
    return finish(o, '#c0ffb0', 42, 6)


# =============================================================== 3 OVERGROWN SHIELD
def card_shield():
    cam_id(); light([-0.3, -0.8, 0.5]); RIMMIX[0] = '#d0ffa0'
    o = Obj()
    sky(o, ramp('#030806', '#d8ffb0', 11, '#1a3a1c'), (48, 20), 43, .1, 70)
    rays(o, 50, -8, '#e8ffc0', 6, 3, 0, 150)
    trees(o, [(6, 100, 14), (90, 96, 14)], '#040a06', 43)
    gm = YY >= 116
    o.tone(gm, ramp('#060a04', '#5a7a34', 7), .3 + .35 * np.clip((YY - 116) / 28, 0, 1), tex=.25)
    tufts(o, 112, 140, '#2c6430', '#6cac44', 43, 36)
    glow_add(o, 48, 60, 46, '#c0ff90', .2)
    s = Obj()
    SH = ramp('#08080a', '#d0d0c8', 9, '#5a5c60')
    sh = mpoly([(18, 26), (48, 18), (78, 26), (78, 70), (70, 96), (48, 124), (26, 96), (18, 70)])
    s.tone(sh, SH, t_sphere(40, 44, 44, 70) * .9, tex=.3)
    rimm = sh & ~ndimage.binary_erosion(sh, iterations=3)
    s.tone(rimm, 'dsteel', t_pillow(rimm, 1.5) + .1)
    for x, y in ((22, 30), (48, 22), (74, 30), (74, 68), (22, 68), (48, 118)):
        s.fill(mcircle(x, y, 1.1), R['dsteel'][4])
    # carved emblem (lion / cross)
    cr = mpoly([(44, 36), (52, 36), (52, 54), (64, 54), (64, 62), (52, 62), (52, 92), (44, 92), (44, 62), (32, 62), (32, 54), (44, 54)], smooth=False)
    s.tone(cr, SH, t_pillow(cr, 2) * .6 + .1)
    s.fill(cr & ~ndimage.binary_erosion(cr), SH[1])
    # cracks
    for pts in ([(30, 30), (36, 44), (32, 56), (38, 70)], [(70, 40), (62, 50), (66, 64)], [(56, 98), (50, 106)]):
        s.fill(mline(pts) & sh, SH[0]); s.fill(mline([(x + 1, y) for x, y in pts]) & sh, SH[6])
    # moss patches
    for x, y, r_ in ((24, 80, 6), (70, 34, 5), (60, 104, 4), (30, 40, 3)):
        mm = mcircle(x, y, r_) & sh & ((NOISE[0] > -.2) | (np.hypot(XX - x, YY - y) < r_ * .6))
        s.tone(mm, 'moss', .5 + .2 * NOISE[0], tex=.3)
    s.rim('#e0ffc0', .5, 'tl'); s.outline()
    o.put(s)
    # ivy vines wrapping the shield
    v = Obj()
    for pts in (cubic((14, 120), (20, 80), (60, 70), (76, 30), 50), cubic((80, 118), (70, 90), (30, 60), (24, 24), 50)):
        v.stroke(pts, 1.6, 1, '#1a4a1a')
        for i in range(3, 50, 4):
            x, y = pts[i]; sg = 1 if i % 8 < 4 else -1
            lp, _ = leaf_poly((x, y), (x + sg * 3.4, y - 2.2), 1.8, sg)
            lm = mpoly(lp)
            v.tone(lm, ramp('#061806', '#90d060', 6, '#2a6a20'), t_pillow(lm, 1.2) * .8 + .1)
            v.fill(mline([(x, y), (x + sg * 3, y - 2)]) & lm, '#1a4a14')
    v.rim('#e0ffc0', .4, 'tl'); v.outline('#041004'); o.put(v)
    f = Obj(); rng = np.random.RandomState(43)
    for _ in range(14):
        f.px(rng.randint(10, 86), rng.randint(10, 110), '#e0ffb0')
    o.put(f)
    return finish(o, '#d0ffa0', 43, 6)


# =============================================================== 4 TOWER
def card_tower():
    cam_id(); light([-0.5, -0.55, 0.67]); RIMMIX[0] = '#a0c0ff'
    o = Obj()
    sky(o, ramp('#04060e', '#b0c8f0', 11, '#1a2a52'), (60, 40), 44, .12, 60)
    moon(o, 74, 22, 9)
    stars(o, 26, 44, '#e8ecff', 80)
    ridge(o, 112, 12, '#0c1222', 44)
    hill = mpoly([(0, 144), (0, 122), (20, 112), (48, 108), (76, 112), (96, 122), (96, 144)])
    o.tone(hill, ramp('#040806', '#3a5a3a', 6), t_pillow(hill, 6) * .6, tex=.3)
    tufts(o, 112, 142, '#1a3a1c', '#4a7a3a', 44, 26)
    # path
    path = mpoly([(44, 112), (52, 112), (62, 144), (34, 144)], smooth=False)
    o.tone(path, ramp('#0e0c0a', '#6a5a48', 6), .3 + .3 * np.clip((YY - 112) / 32, 0, 1), tex=.25)
    t = Obj()
    TS = ramp('#060608', '#b8b0a8', 9, '#4a4650')
    body = mpoly([(32, 112), (32, 34), (64, 34), (64, 112)], smooth=False)
    t.tone(body, TS, t_cylv(46, 17) * .9, tex=.25)
    for k, y in enumerate(range(36, 112, 5)):
        t.fill(mline([(32, y), (64, y)]), TS[1])
        for x in range(32 + (k % 2) * 4, 64, 8):
            t.fill(mrect(x, y, x, y + 4), TS[1])
    # crown (wider) with battlements
    cw = mpoly([(28, 34), (68, 34), (66, 28), (30, 28)], smooth=False)
    t.tone(cw, TS, t_cylv(46, 20) * .9 + .05)
    for x in range(28, 68, 6):
        t.tone(mrect(x, 20, x + 3, 28), TS, t_cylv(x + 1.5, 2) * .7 + t_cylv(46, 20) * .3)
    t.fill(mrect(28, 34, 68, 35), TS[0])
    # corbels
    for x in range(30, 66, 4):
        t.fill(mpoly([(x, 35), (x + 2, 35), (x + 1, 38)], smooth=False), TS[2])
    # lit windows & door
    for wx, wy in ((46, 50), (40, 76), (54, 90)):
        w = mpoly([(wx - 2, wy + 5), (wx - 2, wy), (wx, wy - 2), (wx + 2, wy), (wx + 2, wy + 5)], smooth=False)
        t.fill(w, '#ffc050'); t.fill(mrect(wx - 2, wy + 5, wx + 2, wy + 5), TS[2])
    door = mpoly([(42, 112), (42, 102), (46, 98), (50, 102), (50, 112)], smooth=False)
    t.tone(door, 'wood', .35); t.fill(mrect(46, 99, 46, 112), R['wood'][0])
    # ivy
    t.stroke(cubic((34, 112), (36, 90), (30, 74), (36, 56), 24), 1.4, .8, '#1a4a1a')
    # flag
    t.fill(mline([(46, 20), (46, 4)]), R['wood'][1])
    flg = mpoly([(47, 4), (60, 6), (56, 9), (60, 12), (47, 12)])
    t.tone(flg, 'blood', t_pillow(flg, 2) + .15)
    t.rim('#a0c0ff', .5, 'tr')
    t.outline('#04040a')
    o.put(t)
    for wx, wy in ((46, 51), (40, 77), (54, 91)):
        glow_add(o, wx, wy, 8, '#ffb050', .3)
    # bats
    for x, y in ((20, 30), (26, 24), (78, 48)):
        o.fill(mline([(x - 3, y - 1), (x - 1, y), (x, y - 1), (x + 1, y), (x + 3, y - 1)]), '#06060c')
    return finish(o, '#a0c0ff', 44, 6)



def slime(o, x, y, r, col='#40c040'):
    rp = ramp(mix(col, '#000000', .8), mix(col, '#ffffff', .6), 7, col)
    m = mpoly([(x - r, y + r * .5), (x - r * .9, y - r * .2), (x - r * .4, y - r * .8), (x + r * .2, y - r * .9), (x + r * .8, y - r * .4), (x + r, y + r * .5)])
    o.tone(m, rp, t_sphere(x - r * .3, y - r * .5, r * 1.2, r) + .05, tex=0)
    for ex in (x - r * .35, x + r * .3):
        o.fill(mcircle(ex, y - r * .1, max(.7, r * .16)), '#06100a')
    o.px(int(x - r * .5), int(y - r * .55), '#ffffff')
    return m


# =============================================================== 5 GROUND SLAM
def card_slam():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#ffc070'
    o = Obj()
    sky(o, ramp('#060402', '#ffc070', 11, '#3a2410'), (48, 90), 45, .12, 70)
    ridge(o, 84, 12, '#140c08', 45)
    gm = YY >= 88
    o.tone(gm, ramp('#0a0604', '#7a5a3a', 7), .25 + .4 * np.clip((YY - 88) / 56, 0, 1), tex=.25)
    # shockwave rings (perspective ellipses)
    for r_, col in ((16, '#ffe0a0'), (28, '#ffb050'), (40, '#c07a30')):
        ring = np.abs(np.hypot(XX - 48, (YY - 110) * 2.4) - r_) < 1.4
        o.fill(ring & gm, col)
    glow_add(o, 48, 108, 30, '#ffb040', .4)
    # cracks radiating
    for a_ in np.linspace(0, 2 * np.pi, 9, endpoint=False):
        pts = [(48 + r * np.cos(a_ + .2 * np.sin(r)), 110 + r * np.sin(a_) / 2.4) for r in (4, 12, 22, 34)]
        o.fill(mline(pts) & gm, '#1a0e06'); o.fill(mline([(x + 1, y) for x, y in pts]) & gm, '#ffd080')
    # dust clouds
    soft_clouds(o, [(28, 104, 6), (68, 104, 6), (20, 112, 5), (76, 112, 5)], ramp('#2a1a10', '#c0a070', 6), '#ffc070', .5)
    # axe slammed into the ground
    a = Obj()
    a.rod((50, 92), (64, 24), 3.4, 'wood')
    for t in np.linspace(.6, .88, 6):
        x, y = 50 + 14 * t, 92 - 68 * t
        a.fill(mline([(x - 3, y), (x + 3, y - 1)]), R['leather'][1])
    a.tone(mcircle(64, 24, 2.6), 'dsteel', .6)
    # axe head in profile, blade flaring down into the ground
    head = mpoly(bezier((44, 90), (40, 100), (28, 110), 10) + [(70, 110)] + bezier((70, 110), (58, 100), (55, 89), 10)[1:] + [(50, 86)], smooth=False)
    a.tone(head, 'steel', np.clip(.95 - (XX - 30) / 50, .3, 1) * .8 + .15, tex=.03)
    a.fill(mline(bezier((44, 90), (40, 100), (28, 110), 10)), R['steel'][1])
    a.fill(mline(bezier((55, 89), (58, 100), (70, 110), 10)), R['steel'][0])
    a.fill(mline([(30, 108), (68, 108)]) & head, '#ffffff')
    eye = mell(44, 84, 56, 94)
    a.tone(eye, 'dsteel', t_sphere(48, 87, 7, 5) + .05)
    a.fill(mcircle(46, 89, 1), R['gold'][3]); a.fill(mcircle(54, 89, 1), R['gold'][3])
    a.clear(YY > 109)
    a.rim('#ffd890', .55, 'tl'); a.outline(); o.put(a)
    # slimes flying away
    sl = Obj()
    for x, y, r_ in ((16, 60, 5), (80, 54, 6), (74, 128, 5), (22, 130, 4), (86, 90, 4)):
        slime(sl, x, y, r_)
    sl.rim('#e0ffc0', .4, 'tl'); sl.outline('#041004'); o.put(sl)
    for x, y in ((20, 66), (76, 60)):
        o.fill(mrect(x - 6, y, x - 2, y), '#ffd890')
    # rocks flying
    r = Obj()
    for x, y in ((34, 84), (62, 80), (40, 74), (58, 70)):
        r.tone(mpoly([(x, y), (x + 3, y - 2), (x + 4, y + 1), (x + 1, y + 3)], smooth=False), 'stone', .5)
    r.outline(); o.put(r)
    return finish(o, '#ffc070', 45, 16)


# =============================================================== 6 GIANT MUSHROOM + tiny knight
def card_shroom():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#c0ffd0'
    o = Obj()
    sky(o, ramp('#020806', '#b0e8c0', 11, '#0c3020'), (48, 40), 46, .12, 70)
    trees(o, [(4, 110, 14), (90, 104, 15)], '#03100a', 46)
    gm = YY >= 124
    o.tone(gm, ramp('#040a04', '#3a6a2a', 7), .3 + .3 * np.clip((YY - 124) / 20, 0, 1), tex=.25)
    tufts(o, 122, 142, '#1c4a20', '#5a9a3a', 46, 30)
    glow_add(o, 48, 40, 50, '#a0ffc0', .2)
    m = Obj()
    # stem
    stem = mpoly([(40, 124), (42, 100), (44, 60), (52, 60), (54, 100), (58, 124)])
    m.tone(stem, 'paper', t_cylv(48, 9) * .85, tex=.15)
    for y in range(66, 120, 6):
        m.fill(mline([(43, y), (53, y + 1)]) & stem, R['paper'][2])
    skirt = mpoly([(38, 70), (58, 70), (62, 78), (56, 76), (48, 80), (40, 76), (34, 78)])
    m.tone(skirt, 'paper', t_pillow(skirt, 2) * .7 + .2)
    # cap: huge
    cap = mpoly([(4, 60), (10, 36), (26, 18), (48, 12), (70, 18), (86, 36), (92, 60), (70, 64), (48, 66), (26, 64)])
    m.tone(cap, 'red', t_sphere(36, 22, 52, 40) * .95, tex=.1)
    # gills under the cap
    gl = mpoly([(8, 60), (26, 64), (48, 66), (70, 64), (88, 60), (70, 70), (48, 72), (26, 70)])
    m.tone(gl, ramp('#2a1a14', '#e0c8a8', 6), .35)
    for x in range(10, 88, 3):
        m.fill(mline([(48, 70), (x, 61)]) & gl, '#5a4434')
    # spots
    for x, y, r_ in ((26, 30, 4.5), (48, 22, 5), (68, 30, 4), (16, 48, 3.5), (38, 42, 4), (62, 46, 3.5), (80, 50, 3)):
        sp = mell(x - r_, y - r_ * .8, x + r_, y + r_ * .8) & cap
        m.tone(sp, 'paper', t_sphere(x - 1, y - 1, r_ + .5) + .2)
    m.rim('#c0ffd0', .45, 'tl')
    m.outline()
    o.put(m)
    o.fill(mell(26, 120, 72, 128), '#020604')
    # tiny knight looking up at it
    knight_fig(o, _j(head=(66, 116), neck=(66, 120), hip=(66, 127), lsh=(63, 121), lel=(61, 125), lha=(60, 128),
                     rsh=(69, 121), rel=(71, 117), rha=(72, 113), lhip=(65, 127), lkn=(64, 131), lft=(63, 136),
                     rhip=(67, 127), rkn=(68, 131), rft=(69, 136), face=-1), .7, '#c0ffd0', (76, 104))
    # spores & fireflies
    f = Obj(); rng = np.random.RandomState(46)
    for _ in range(24):
        f.px(rng.randint(8, 88), rng.randint(70, 120), '#e0ffb0' if rng.rand() < .5 else '#80e090')
    o.put(f)
    return finish(o, '#c0ffd0', 46, 6)


# =============================================================== 7 GIANT KNIGHT
def card_bigknight():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#c0c8f0'
    o = Obj()
    sky(o, ramp('#06060c', '#c8d0f0', 11, '#22284a'), (48, 30), 47, .12, 60)
    stars(o, 24, 47, '#e8ecff', 70)
    ridge(o, 120, 6, '#0a0e18', 47)
    # tiny pine forest at his feet (scale)
    for x in range(6, 96, 7):
        h = 8 + (x * 7) % 6
        o.fill(mpoly([(x - 3, 134), (x, 134 - h), (x + 3, 134)], smooth=False), '#0a1a14')
        o.fill(mpoly([(x - 2, 128), (x, 126 - h), (x + 2, 128)], smooth=False), '#14302a')
    gm = YY >= 132
    o.tone(gm, ramp('#040806', '#2a4a2a', 6), .4, tex=.2)
    glow_add(o, 48, 60, 50, '#8090d0', .25)
    knight_fig(o, _j(head=(46, 26), neck=(46, 34), hip=(46, 74), lsh=(36, 38), lel=(30, 56), lha=(30, 72),
                     rsh=(56, 38), rel=(64, 54), rha=(66, 70), lhip=(41, 74), lkn=(36, 100), lft=(34, 128),
                     rhip=(51, 74), rkn=(56, 100), rft=(58, 128), face=1), 3.0, '#c0c8f0', (68, 6))
    # glowing eyes in the visor
    o.fill(mrect(47, 25, 52, 25), '#8ad0ff')
    glow_add(o, 50, 25, 8, '#8ad0ff', .3)
    # clouds around his knees
    soft_clouds(o, [(14, 104, 6), (82, 100, 7), (26, 110, 5)], ramp('#22283a', '#a0a8c8', 6), '#c0c8f0', .45)
    # birds
    for x, y in ((18, 40), (24, 46), (78, 60)):
        o.fill(mline([(x - 2, y - 1), (x, y), (x + 2, y - 1)]), '#0a0a14')
    return finish(o, '#c0c8f0', 47, 8)


# =============================================================== 8 GOLD NUGGETS MULTIPLY
def card_nuggets():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#ffe080'
    o = Obj()
    sky(o, ramp('#06040c', '#d0a0ff', 11, '#2a1a4a'), (48, 72), 48, .16, 60)
    # magic circle
    for r_ in (34, 40):
        ring = np.abs(np.hypot(XX - 48, YY - 72) - r_) < .7
        o.fill(ring, '#a080e0')
    for k in range(12):
        a_ = k * np.pi / 6
        x, y = 48 + 37 * np.cos(a_), 72 + 37 * np.sin(a_)
        o.fill(mrect(int(x), int(y) - 1, int(x), int(y) + 1), '#ffe0a0')
    glow_add(o, 48, 72, 42, '#ffc040', .3)
    n = Obj()
    k = 0
    for row, y in enumerate((44, 72, 100)):
        for col, x in enumerate((26, 48, 70)):
            r_ = 8 if (row, col) == (1, 1) else 6
            nugget(n, x, y, r_, k)
            k += 1
    n.rim('#fff0c0', .55, 'tl'); n.outline('#1a0c04'); o.put(n)
    # duplication sparkles between nuggets
    s = Obj()
    for x, y in ((37, 44), (59, 44), (37, 72), (59, 72), (37, 100), (59, 100), (26, 58), (48, 58), (70, 58), (26, 86), (48, 86), (70, 86)):
        s.pts([(x, y), (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], '#ffd060'); s.px(x, y, '#ffffff')
    for x, y, z in ((48, 64, 2), (20, 30, 1), (78, 114, 1)):
        sparkle(s, x, y, z)
    o.put(s)
    for x, y in ((26, 44), (48, 72), (70, 100)):
        glow_add(o, x, y, 12, '#fff0b0', .15)
    return finish(o, '#ffe080', 48, 20)



# =============================================================== 9 ALARM BELL
def card_bell():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#ffd890'
    o = Obj()
    sky(o, ramp('#04060e', '#a0c0f0', 11, '#1a2a50'), (48, 60), 49, .12, 60)
    stars(o, 24, 49, '#e8ecff', 60)
    # belfry arch and beams
    SR = ramp('#060508', '#8a7a6a', 8, '#2a2420')
    for x0 in (4, 78):
        col = mrect(x0, 0, x0 + 14, 144); o.tone(col, SR, t_cylv(x0 + 7, 8) * .6, tex=.25)
        for y in range(4, 144, 8):
            o.fill(mrect(x0, y, x0 + 14, y), SR[1])
    arch = (np.hypot(XX - 48, (YY - 34) * 1.1) < 34) & (np.hypot(XX - 48, (YY - 34) * 1.1) > 30) & (YY < 34)
    o.tone(arch, SR, t_pillow(arch, 2) * .7, tex=.2)
    beam = mrect(14, 18, 82, 24); o.tone(beam, 'wood', t_cylh(21, 3.5) * .8, tex=.25)
    floor = YY >= 124; o.tone(floor, SR, .3 + .2 * np.clip((YY - 124) / 20, 0, 1), tex=.25)
    # sound waves
    for r_ in (30, 37, 44):
        for sg in (-1, 1):
            arc = (np.abs(np.hypot(XX - 48, YY - 66) - r_) < .8) & (np.abs(np.arctan2(YY - 66, (XX - 48) * sg)) < .6)
            o.fill(arc, '#a0d0ff')
    glow_add(o, 48, 66, 40, '#ffc060', .3)
    b = Obj()
    # yoke
    b.tone(mrect(40, 24, 56, 30), 'wood', t_cylh(27, 3), tex=.2)
    b.tone(mrect(46, 30, 50, 34), 'dsteel', .5)
    # bell (slightly swung)
    bell = mpoly([(40, 34), (56, 34), (60, 44), (62, 70), (68, 86), (70, 92), (26, 92), (28, 86), (34, 70), (36, 44)])
    b.tone(bell, 'gold', t_cylv(46, 22) * .9 + .05, tex=.05)
    lip = mell(24, 88, 72, 96); b.tone(lip & ~mell(28, 89, 68, 94), 'gold', t_cylh(92, 4) + .1)
    b.fill(mell(28, 89, 68, 94), R['gold'][0])
    for y in (46, 50, 80):
        b.fill(mline([(36 - (y - 46) * .12, y), (60 + (y - 46) * .12, y)]) & bell, R['gold'][1])
    # emblem
    b.tone(mcircle(48, 64, 5), 'gold', t_sphere(47, 62, 5.5) + .1)
    b.fill(np.abs(np.hypot(XX - 48, YY - 64) - 4) < .5, R['gold'][1])
    # clapper visible below
    b.tone(mcircle(48, 97, 3.4), 'dsteel', t_sphere(47, 96, 3.6) + .1)
    # rope
    b.fill(mline(bezier((60, 30), (70, 60), (74, 120), 20)), R['wood'][3])
    b.rim('#fff0c0', .55, 'tl'); b.outline()
    o.put(b)
    # mallet/hammer lying on the floor
    m = Obj()
    m.rod((14, 136), (48, 126), 2, 'wood')
    hd = mpoly([(46, 120), (54, 118), (56, 128), (48, 130)]); m.tone(hd, 'dsteel', t_pillow(hd, 2) + .1)
    m.outline(); o.put(m)
    # birds fleeing
    for x, y in ((18, 40), (24, 34), (72, 28), (80, 36), (66, 44)):
        o.fill(mline([(x - 3, y - 1), (x - 1, y), (x, y - 1), (x + 1, y), (x + 3, y - 1)]), '#0a0a14')
    s = Obj(); sparkle(s, 40, 44, 2); o.put(s)
    return finish(o, '#ffd890', 49, 8)


# =============================================================== 10 LIGHTNING STORM
def card_storm():
    cam_id(); light([0, -0.8, 0.6]); RIMMIX[0] = '#c0d8ff'
    o = Obj()
    sky(o, ramp('#020308', '#a0b8e8', 11, '#1a2240'), (48, 70), 50, .2, 70)
    soft_clouds(o, [(10, 14, 10), (30, 10, 12), (54, 14, 11), (78, 10, 12), (92, 18, 9), (20, 30, 8), (66, 30, 9), (44, 28, 7)],
                ramp('#06080e', '#6a7aa0', 7), '#c0d8ff', .6)
    ridge(o, 112, 18, '#06080e', 50, 1.3)
    gm = YY >= 124
    o.tone(gm, ramp('#04060a', '#2a3a4a', 6), .4, tex=.2)
    glow_add(o, 50, 80, 56, '#8ab0ff', .45)
    # main bolt + branches
    z = Obj()
    main = [(44, 34), (52, 50), (44, 62), (54, 78), (46, 92), (54, 108), (50, 124)]
    core = mline(main)
    z.fill(ndimage.binary_dilation(core, iterations=3) & ~ndimage.binary_dilation(core, iterations=1), '#3a5ad0')
    z.fill(ndimage.binary_dilation(core) & ~core, '#a0c8ff'); z.fill(core, '#ffffff')
    for st, sd in (((44, 62), 3), ((54, 78), 5), ((52, 50), 8), ((46, 92), 9)):
        bolt(z, st, 5, sd, '#e8f0ff', '#4a6ad0', (-4, 5), (2, 4))
    o.put(z)
    # struck tree on the hill
    t = Obj()
    t.stroke(cubic((50, 126), (49, 116), (52, 110), (50, 104), 12), 3, 1.6, '#000000')
    for p in (((50, 110), (42, 104), (38, 100)), ((51, 106), (58, 100), (62, 98))):
        t.stroke(bezier(*p, 10), 1.4, .6, '#000000')
    tm = t.mask(); t = Obj(); t.fill(tm, '#0a0a10'); t.fill(tm & ~ndimage.binary_erosion(tm) & (XX < 50), '#ffb060')
    o.put(t)
    for x, h in ((48, 8), (53, 6)):
        f = Obj(); flame(f, x, 104, h, 2, ramp('#5a0a04', '#fff0a0', 6, '#ff7a10')); o.put(f)
    # rain
    r = Obj(); rng = np.random.RandomState(50)
    for _ in range(70):
        x, y = rng.randint(6, 96), rng.randint(30, 140)
        r.fill(mline([(x, y), (x - 1, y + 3)]), '#6a80b0')
    o.put(r)
    return finish(o, '#c0d8ff', 50, 4)


# =============================================================== 11 PIGGY BANK
def card_piggy():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#ffd080'
    o = Obj()
    ST = ramp('#060404', '#7a6058', 8, '#2a2020')
    o.tone(np.ones((H, W), bool), ST, np.full((H, W), .3), tex=.25)
    for r_, y in enumerate(range(0, 144, 9)):
        o.fill(mrect(0, y, W, y), '#080606')
        for x in range((r_ % 2) * 8 - 16, W, 16):
            blk = mrect(x + 1, y + 1, x + 15, y + 8)
            o.tone(blk, ST, t_pillow(blk, 3) * .5 + .04 * ((x + y) % 3), tex=.3)
            o.fill(mrect(x, y, x, y + 8), '#080606')
    glow_add(o, 48, 70, 50, '#ffb050', .35)
    shelf = mrect(0, 108, W, 116); o.tone(shelf, 'wood', t_cylh(112, 4) * .8, tex=.25)
    o.fill(mrect(0, 116, W, 118), '#0a0604')
    p = Obj()
    PK = ramp('#2a0a10', '#ffe0e8', 9, '#e08a9a')
    body = mell(16, 60, 76, 106)
    p.tone(body, PK, t_sphere(38, 70, 34, 26) * .95, tex=.03)
    snout = mell(70, 74, 84, 92); p.tone(snout, PK, t_sphere(76, 78, 8, 9) * .85 + .1)
    for y in (80, 86):
        p.fill(mell(76, y - 1.5, 79, y + 1.5), PK[1])
    for x, y in ((24, 98), (36, 102), (56, 102), (66, 98)):
        lg = mrect(x - 3, y, x + 3, 110); p.tone(lg, PK, t_cylv(x, 4) * .8)
        p.fill(mrect(x - 3, 108, x + 3, 110), PK[2])
    ear = mpoly([(56, 64), (62, 52), (66, 66)]); p.tone(ear, PK, t_pillow(ear, 2) + .1)
    p.fill(mpoly([(58, 64), (62, 56), (64, 65)]), PK[5])
    p.fill(mcircle(64, 76, 1.6), '#1a0608'); p.px(63, 75, '#ffffff')
    p.fill(mline(bezier((16, 80), (8, 76), (12, 70), 8)), PK[3])
    slot = mrect(34, 61, 48, 62); p.fill(slot, '#1a0608')
    # painted flowers
    for x, y in ((30, 80), (42, 90)):
        for a_ in np.linspace(0, 6.28, 5, endpoint=False):
            p.fill(mcircle(x + 1.8 * np.cos(a_), y + 1.8 * np.sin(a_), 1.1), '#ffffff')
        p.px(x, y, '#f0c020')
    p.rim('#ffe0a0', .5, 'tl'); p.outline('#1a0608')
    o.put(p)
    # coins falling into the slot
    c = Obj()
    for k, (x, y) in enumerate(((41, 50), (43, 36), (40, 22), (46, 12))):
        coin3d(c, x, y, 6, .9 - k * .15)
    for x, y in ((14, 112), (22, 110), (84, 110), (78, 112)):
        coin3d(c, x, y, 6, .45)
    for k in range(4):
        coin3d(c, 88, 112 - k * 2, 6, .45)
    c.outline(); o.put(c)
    s = Obj()
    for x, y, z in ((48, 18, 2), (30, 44, 1), (60, 30, 1)):
        sparkle(s, x, y, z)
    o.put(s)
    return finish(o, '#ffd080', 51, 10)


# =============================================================== 12 RAGE (burning helm)
def card_rage():
    cam_id(); light([-0.3, 0.55, 0.78]); RIMMIX[0] = '#ff6a20'
    import card_dragon as cd
    o = cd.background()
    glow_add(o, 48, 90, 60, '#ff5010', .45)
    k = Obj()
    DS = ramp('#06040a', '#f0e8f0', 9, '#5a5468')
    helm = mpoly([(24, 92), (22, 60), (28, 40), (48, 32), (68, 40), (74, 60), (72, 92), (48, 100)])
    k.tone(helm, DS, t_sphere(48, 74, 30, 40) * .85, tex=.03)
    k.fill(mline([(48, 33), (48, 99)]) & helm, DS[7])
    band = mpoly([(22, 58), (48, 62), (74, 58), (74, 63), (48, 67), (22, 63)], smooth=False) & helm
    k.tone(band, 'gold', t_cylh(62, 3) * .8)
    slit = mpoly([(26, 68), (44, 74), (52, 74), (70, 68), (70, 73), (52, 79), (44, 79), (26, 73)], smooth=False) & helm
    k.fill(slit, '#030104')
    for ex, sg in ((36, 1), (60, -1)):
        e = mpoly([(ex - 7, 70 - sg * 2), (ex + 7, 72 + sg * 2), (ex + 5, 75 + sg * 1.5), (ex - 5, 74 - sg * 1.5)], smooth=False)
        k.fill(e & slit, '#ff3a10'); k.fill(mell(ex - 3, 72, ex + 3, 75) & slit, '#ffe060')
    for sg in (-1, 1):
        for r_, y in enumerate(range(84, 96, 4)):
            for c_ in range(3):
                x = 48 + sg * (6 + c_ * 4 + r_)
                k.fill(mrect(x, y, x + 1, y + 1), '#030104'); k.px(x + 1, y + 2, '#ff8a40')
    # plume of fire on top
    pl = Obj()
    for x, h, w, ln in ((48, 34, 6, -4), (40, 22, 4, -6), (56, 26, 4, -2)):
        m = flame(pl, x, 40, h, w, ramp('#2a0402', '#ffe070', 8, '#d83a0c'), ln)
        pl.tone(m, ramp('#2a0402', '#ffe070', 8, '#d83a0c'), .2 + t_radial(x, 38, h * .7) * .8, tex=.05)
    k.put(pl)
    glow_add(k, 48, 110, 60, '#ff6020', .35, within=helm)
    k.rim('#ff7a30', .7, 'b'); k.outline('#020102')
    o.put(k)
    # flames around the bottom
    f = Obj()
    FL = ramp('#2a0402', '#ffe070', 8, '#d83a0c')
    for x, h, w in ((6, 40, 7), (18, 30, 6), (30, 46, 7), (42, 26, 5), (54, 28, 5), (66, 44, 7), (78, 32, 6), (90, 40, 7)):
        m = flame(f, x, 146, h, w, FL, (x - 48) * .2)
        f.tone(m, FL, .15 + t_radial(x, 146 - h * .2, h * .8) * .85 - .25 * (YY < 146 - h * .6), tex=.05)
    for x, h in ((12, 18), (36, 20), (60, 18), (84, 20)):
        flame(f, x, 146, h, 3, ramp('#c03a08', '#ffffff', 6, '#ffd040'), 0)
    o.put(f)
    for ex in (36, 60):
        glow_add(o, ex, 73, 12, '#ff5020', .3)
    return finish(o, '#ff6a20', 52, 30)


# =============================================================== 13 PHOENIX
def card_phoenix():
    cam_id(); light([0, -0.7, 0.7]); RIMMIX[0] = '#ffd070'
    o = Obj()
    sky(o, ramp('#080204', '#ffb060', 11, '#4a0e08'), (48, 60), 53, .2, 64)
    glow_add(o, 48, 60, 56, '#ff7020', .5)
    rays(o, 48, 56, '#ffd080', 12, 5, 10, 80)
    FR = ramp('#4a0604', '#fffbe0', 9, '#ff7a10')
    p = Obj()
    # wings: arm curves up-out, long flame feathers hanging from the edge
    for sg in (-1, 1):
        arm = cubic((48 + sg * 4, 56), (48 + sg * 16, 44), (48 + sg * 28, 22), (48 + sg * 44, 12), 30)
        for i in range(29, 0, -2):
            x, y = arm[i]
            L = 10 + 26 * (i / 29)
            ang = np.radians(90 + sg * (20 + 50 * (i / 29)))
            tip = (x + L * np.cos(ang) * -sg * -1 if False else x + sg * L * np.sin(np.radians(20 + 40 * i / 29)), y + L * np.cos(np.radians(20 + 40 * i / 29)))
            pts, _ = leaf_poly((x, y), tip, 3.2, sg * 1.5)
            m = mpoly(pts) & ~p.mask()
            d = np.hypot(XX - x, YY - y) / L
            p.tone(m, FR, .95 - .6 * d, tex=.04)
        p.stroke(arm, 3.4, 1.4, FR[7])
    body = mpoly([(48, 42), (55, 50), (56, 64), (48, 80), (40, 64), (41, 50)])
    p.tone(body, FR, t_sphere(47, 54, 9, 16) * .7 + .35)
    head = mcircle(48, 38, 5.4); p.tone(head, FR, t_sphere(47, 36, 6) * .7 + .35)
    beak = mpoly([(51, 38), (58, 40), (51, 42)], smooth=False); p.tone(beak, 'gold', .75)
    p.fill(mrect(49, 37, 50, 37), '#3a0604')
    for dx, h in ((-3, 8), (0, 11), (3, 7)):
        p.stroke(bezier((48 + dx, 34), (46 + dx * 2, 28), (44 + dx * 2.5, 33 - h), 8), 1.6, .4, '#ffe080')
    # tail flames streaming down
    for x0, c1, c3, w in ((48, (40, 96), (36, 132), 4), (48, (56, 98), (60, 134), 4), (48, (48, 100), (48, 138), 5)):
        p.stroke(cubic((x0, 76), c1, (c3[0], c3[1] - 16), c3, 24), w, .8, '#000000')
    tail = p.mask() & (YY > 76) & ~body
    p.tone(tail, FR, .3 + .7 * np.clip(1 - (YY - 74) / 64, 0, 1), tex=.08)
    p.rim('#fff0c0', .55, 'tl'); p.outline('#2a0402')
    o.put(p)
    glow_add(o, 48, 54, 18, '#fff0c0', .25)
    # ash pile & embers
    ash = mell(30, 132, 66, 140); o.tone(ash, 'stone', .3)
    f = Obj(); rng = np.random.RandomState(53)
    for _ in range(26):
        x, y = rng.randint(10, 86), rng.randint(20, 136)
        f.px(x, y, '#ffe080' if rng.rand() < .5 else '#ff6a20')
    o.put(f)
    return finish(o, '#ffd070', 53, 20)


# =============================================================== 14 HEART AMULET
def card_amulet():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#ff90a0'
    o = Obj()
    VL = ramp('#0a0206', '#c04a6a', 8, '#4a0a20')
    o.tone(np.ones((H, W), bool), VL, .35 + .25 * np.sin(XX * .25 + YY * .05) * .5 + .2 * np.clip(1 - np.hypot(XX - 48, YY - 80) / 70, 0, 1), tex=.12)
    for x in range(0, 96, 8):
        o.fill(mline([(x, 0), (x + 10, 144)]), VL[1])
    glow_add(o, 48, 82, 44, '#ff4060', .35)
    a = Obj()
    # chains from the top corners
    for p0, p1 in (((14, 6), (38, 60)), ((82, 6), (58, 60))):
        for t in np.linspace(0, 1, 18):
            x, y = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t + 6 * np.sin(np.pi * t)
            lk = np.abs(np.hypot((XX - x) / 1.2, YY - y) - 1.6) < .7
            a.fill(lk, R['gold'][3 if int(t * 17) % 2 else 2])
    # bail
    a.tone(mcircle(48, 62, 3), 'gold', t_sphere(47, 61, 3.2))
    a.fill(mcircle(48, 62, 1.4), VL[0])
    # gold heart frame
    hp = [(48, 72), (42, 64), (32, 62), (24, 70), (24, 82), (32, 96), (48, 112), (64, 96), (72, 82), (72, 70), (64, 62), (54, 64)]
    fr = mpoly(hp)
    a.tone(fr, 'gold', t_sphere(40, 70, 30, 30) + .05)
    for x in range(26, 72, 5):
        a.fill(mcircle(x, 70 + abs(x - 48) * .1, .7) & fr & ~ndimage.binary_erosion(fr, iterations=2), R['gold'][4])
    # ruby heart inset
    inner = [(48, 76), (43, 69), (35, 68), (29, 74), (30, 83), (37, 93), (48, 104), (59, 93), (66, 83), (67, 74), (61, 68), (53, 69)]
    HR = ramp('#1a0208', '#ffc8d8', 9, '#c0183a')
    a.facets((42, 80), inner, HR, .0)
    core = mpoly([(48, 80), (44, 76), (40, 78), (41, 84), (48, 92), (55, 84), (56, 78), (52, 76)])
    a.tone(core, ramp('#ff4070', '#ffffff', 5), .3 + t_radial(46, 82, 9), tex=0)
    a.pts([(34, 74), (35, 73), (36, 73), (33, 76)], '#ffe0e8')
    a.rim('#ffc0d0', .5, 'tl'); a.outline('#200208')
    o.put(a)
    glow_add(o, 48, 84, 14, '#ffd0e0', .2)
    s = Obj()
    for x, y, z in ((30, 70, 2), (66, 96, 1), (20, 100, 1), (78, 60, 1)):
        sparkle(s, x, y, z, '#ffffff', '#ff7aa0')
    o.put(s)
    return finish(o, '#ff90a0', 54, 12)


# =============================================================== 15 MIDAS HAND
def card_midas():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#fff0b0'
    o = Obj()
    sky(o, ramp('#060402', '#ffe8a0', 11, '#3a2a0a'), (48, 50), 55, .12, 70)
    rays(o, 48, 30, '#fff0b0', 10, 7, 6, 100)
    glow_add(o, 48, 56, 52, '#ffc040', .45)
    # coin pile at the bottom
    g = Obj()
    heap = mpoly([(0, 144), (0, 124), (20, 116), (48, 112), (76, 116), (96, 124), (96, 144)])
    g.tone(heap, 'gold', t_sphere(44, 114, 60, 30) * .9)
    rng = np.random.RandomState(55)
    for x, y in sorted([(rng.uniform(2, 94), rng.uniform(114, 142)) for _ in range(120)], key=lambda p: p[1]):
        if heap[int(min(143, y)), int(x)]:
            coin3d(g, x, y, rng.choice([4, 5, 6]), .45, rng.uniform(-.1, .15))
    o.put(g)
    # golden hand + forearm rising
    h = Obj()
    GD = ramp('#2e140c', '#fffbe0', 10, '#d89a28')
    arm = mpoly([(38, 144), (40, 116), (42, 86), (54, 86), (56, 116), (58, 144)])
    h.tone(arm, GD, t_cylv(46, 9) * .9, tex=.05)
    palm = mpoly([(36, 88), (36, 66), (40, 60), (56, 60), (60, 66), (60, 88), (54, 92), (42, 92)])
    h.tone(palm, GD, t_sphere(44, 70, 16, 18) * .95, tex=.04)
    for k, (fx, top) in enumerate(((39, 30), (45, 22), (51, 24), (57, 32))):
        fm = mpoly([(fx - 2.6, 62), (fx - 2.6, top + 3), (fx, top), (fx + 2.6, top + 3), (fx + 2.6, 62)])
        h.tone(fm, GD, t_cylv(fx - .6, 3) * .95 + .02)
        for y in (top + 10, top + 20):
            h.fill(mline([(fx - 2, y), (fx + 2, y)]) & fm, GD[2])
    thumb = mpoly([(36, 80), (28, 72), (24, 62), (27, 58), (32, 62), (38, 70)])
    h.tone(thumb, GD, t_pillow(thumb, 2.5) + .1)
    h.fill(mline(bezier((40, 82), (46, 76), (54, 80), 8)), GD[3])
    h.fill(mline([(44, 92), (44, 140)]) & arm, GD[7])
    h.rim('#fffbe0', .6, 'tl'); h.outline('#2a1404')
    o.put(h)
    # a rose turning to gold in the palm's light (half red, half gold)
    r = Obj()
    r.fill(mline(bezier((70, 110), (74, 96), (72, 84), 10)), '#2a6a24')
    rs = mcircle(72, 80, 5)
    r.tone(rs & (YY < 80), 'gold', t_sphere(71, 78, 5) + .1)
    r.tone(rs & (YY >= 80), 'red', t_sphere(71, 79, 5) + .05)
    r.fill(np.abs(np.hypot(XX - 72, YY - 80) - 2.5) < .5, R['gold'][2])
    r.outline(); o.put(r)
    # floating coins
    c = Obj()
    for x, y in ((20, 40), (76, 36), (16, 78), (82, 60), (26, 20), (70, 16)):
        coin3d(c, x, y, 6, .7)
    c.outline(); o.put(c)
    s = Obj()
    for x, y, z in ((45, 18, 3), (30, 54, 1), (64, 46, 1), (60, 100, 1)):
        sparkle(s, x, y, z)
    o.put(s)
    return finish(o, '#fff0b0', 55, 20)


# =============================================================== 16 REAPER SCYTHE
def card_reaper():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#80e0ff'
    o = Obj()
    sky(o, ramp('#02060a', '#a0e0f0', 11, '#0e2a3a'), (48, 30), 56, .1, 60)
    moon(o, 30, 24, 12, ('#1a3a4a', '#4a7a8a', '#9ac8d0', '#e0f8ff'))
    stars(o, 20, 56, '#e0f8ff', 60)
    ridge(o, 104, 10, '#04080c', 56)
    # graveyard
    gm = YY >= 110
    o.tone(gm, ramp('#02060a', '#2a4a50', 6), .35 + .2 * np.clip((YY - 110) / 34, 0, 1), tex=.25)
    tb = Obj()
    for x, y, w, h in ((14, 114, 9, 14), (70, 112, 10, 16), (84, 120, 7, 10), (28, 124, 6, 8)):
        m = mpoly([(x - w / 2, y + h), (x - w / 2, y + 3), (x, y), (x + w / 2, y + 3), (x + w / 2, y + h)])
        tb.tone(m, 'stone', t_pillow(m, 2) * .6 + .1, tex=.3)
        tb.fill(mrect(x - 1, y + 4, x + 1, y + 4) | mrect(x, y + 3, x, y + 8), '#0a1014')
    tb.rim('#80e0ff', .4, 'tl'); tb.outline(); o.put(tb)
    soft_clouds(o, [(10, 126, 6), (30, 130, 6), (60, 128, 7), (84, 132, 6)], ramp('#0a1a22', '#6a9aa8', 6), None, .4)
    # scythe
    s = Obj()
    s.rod((26, 140), (60, 20), 2.6, 'wood')
    for t in np.linspace(.35, .5, 4):
        x, y = 26 + 34 * t, 140 - 120 * t
        s.fill(mline([(x - 3, y), (x + 3, y - 1)]), R['leather'][1])
    bl = mpoly(bezier((60, 20), (78, 14), (92, 28), 14) + bezier((92, 28), (78, 20), (62, 26), 12)[1:], smooth=False)
    s.tone(bl, 'steel', t_pillow(bl, 2) + .1)
    s.fill(mline(bezier((61, 21), (78, 15), (91, 27), 14)), '#ffffff')
    s.tone(mcircle(60, 22, 2.4), 'dsteel', .6)
    s.rim('#a0f0ff', .5, 'tl'); s.outline(); o.put(s)
    # blue souls rising from the graves toward the blade
    w = Obj()
    for x0, y0, k in ((16, 112, 0), (70, 108, 1), (30, 104, 2), (52, 96, 3), (44, 80, 4), (62, 66, 5), (36, 60, 6)):
        tail = cubic((x0, y0), (x0 - 3, y0 + 4), (x0 + 2, y0 + 8), (x0 - 1, y0 + 12), 12)
        w.stroke(tail, 2.4, .4, '#3aa0d0')
        w.tone(mcircle(x0, y0, 2.6), ramp('#1a6a9a', '#ffffff', 5), .3 + t_radial(x0, y0, 3), tex=0)
        w.pts([(x0 - 1, y0 - .5), (x0 + 1, y0 - .5)], '#0a2a3a')
    o.put(w)
    for x0, y0 in ((16, 112), (70, 108), (30, 104), (52, 96), (44, 80), (62, 66), (36, 60)):
        glow_add(o, x0, y0, 7, '#80e0ff', .3)
    return finish(o, '#80e0ff', 56, 4)


# =============================================================== 17 SHADOW CLONES
def card_clones():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#c090ff'
    o = Obj()
    sky(o, ramp('#06040e', '#c0a0ff', 11, '#2a1a4a'), (48, 60), 57, .18, 64)
    stars(o, 26, 57, '#e0d8ff', 90)
    # magic floor circle
    fl = YY >= 112
    o.tone(fl, ramp('#06040c', '#4a3a6a', 6), .35, tex=.2)
    for r_ in (30, 38):
        o.fill(np.abs(np.hypot(XX - 48, (YY - 124) * 2.8) - r_) < 1, '#a070ff')
    glow_add(o, 48, 90, 50, '#8a50ff', .3)
    J = dict(head=(0, -40), neck=(0, -34), hip=(0, -16), lsh=(-4, -32), lel=(-8, -24), lha=(-9, -16),
             rsh=(4, -32), rel=(8, -26), rha=(10, -32), lhip=(-2, -16), lkn=(-4, -8), lft=(-5, 0),
             rhip=(2, -16), rkn=(4, -8), rft=(5, 0))
    def at(x0, y0, sc=1.0):
        d = {k: (x0 + v[0] * sc, y0 + v[1] * sc) for k, v in J.items()}
        d['face'] = 1
        return d
    # clones (purple, translucent look) from back to front
    for k, (x0, y0, col) in enumerate(((22, 118, '#3a2a6a'), (36, 122, '#5a3aa0'), (50, 126, '#7a50d0'))):
        c = Obj()
        knight_fig(c, at(x0, y0, 1.6), 1.6, '#c0a0ff', (x0 + 22, y0 - 76))
        m = c.mask()
        lum = c.a[..., :3].astype(float).mean(-1) / 255
        tint = np.array(C(col)[:3], float)
        c.a[m, :3] = np.clip(tint * (.5 + lum[m, None] * 1.0), 0, 255).astype(np.uint8)
        c.fill(m & ~ndimage.binary_erosion(m), mix(col, '#ffffff', .4))
        o.put(c)
    # the real knight in front
    knight_fig(o, at(66, 130, 1.7), 1.7, '#e0d0ff', (90, 50))
    s = Obj()
    for x, y, z in ((30, 60, 1), (44, 56, 2), (58, 52, 1)):
        sparkle(s, x, y, z, '#ffffff', '#c080ff')
    o.put(s)
    return finish(o, '#c090ff', 57, 12)


if __name__ == '__main__':
    todo = sys.argv[1:] or [n[5:] for n in list(globals()) if n.startswith('card_') and globals()[n].__module__ == '__main__']
    for n in todo:
        save(globals()['card_' + n](), n)
        print('built', n)
