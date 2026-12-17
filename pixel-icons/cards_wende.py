"""Wende cards (96x144) at dragon detail level."""
import sys
from cards_hd4 import *


def edge(m, it=1):
    return m & ~ndimage.binary_erosion(m, iterations=it)


def link(o, x, y, w, h, ang, ramp='dsteel'):
    """single chain link (ellipse ring) rotated by ang"""
    c, s_ = math.cos(ang), math.sin(ang)
    u = ((XX + .5 - x) * c + (YY + .5 - y) * s_) / w
    v = (-(XX + .5 - x) * s_ + (YY + .5 - y) * c) / h
    r = np.hypot(u, v)
    m = (r < 1) & (r > .5)
    o.tone(m, ramp, t_sphere(x - w * .3, y - h * .3, w * 1.2, h * 1.2) * .6 + .4 * (1 - np.abs(r - .75) * 4), tex=.1)
    return m


def chain_line(o, p0, p1, n, w, h, ramp='dsteel', skip=()):
    for i in range(n):
        t = i / (n - 1)
        x, y = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t
        if i in skip:
            continue
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        if i % 2:
            link(o, x, y, w * .5, h, ang, ramp)
        else:
            link(o, x, y, w, h * .55, ang, ramp)


def parchment(o, x0, y0, x1, y1, seed=0):
    sh = mrect(x0, y0, x1, y1)
    P = ramp('#2a1a10', '#fff4d8', 10, '#c8a878')
    o.tone(sh, P, .6 + .2 * np.clip(1 - np.hypot(XX - x0 - 8, YY - y0 - 8) / 90, 0, 1) - .15 * (XX > x1 - 4) - .1 * (YY > y1 - 4), tex=.35)
    rng = np.random.RandomState(seed)
    for _ in range(30):
        x, y = rng.randint(x0, x1), rng.randint(y0, y1); o.px(x, y, P[4])
    # torn edges
    for y in range(y0, y1, 3):
        if rng.rand() < .4:
            o.clear(mrect(x1 - rng.randint(0, 2), y, x1, y + 1))
    return sh, P


def lines_text(o, x0, x1, y0, y1, step, col, seed=0):
    rng = np.random.RandomState(seed)
    for y in np.arange(y0, y1, step):
        e = x1 - rng.randint(0, 10)
        x = x0
        while x < e:
            wl = rng.randint(2, 7)
            o.fill(mrect(x, y, min(e, x + wl), y), col)
            x += wl + 2


def seal(o, cx, cy, r, mark=True):
    pts = [(cx + r * (1 + .12 * np.sin(a * 5)) * np.cos(a), cy + r * (1 + .12 * np.sin(a * 5)) * np.sin(a)) for a in np.linspace(0, 6.28, 16, endpoint=False)]
    m = mpoly(pts)
    o.tone(m, 'blood', t_sphere(cx - 1.5, cy - 1.5, r + 1) * .95 + .05)
    o.fill(np.abs(np.hypot(XX + .5 - cx, YY + .5 - cy) - r * .62) < .6, R['blood'][1])
    if mark:
        o.fill(mline([(cx - r * .35, cy), (cx + r * .35, cy)]) | mline([(cx, cy - r * .35), (cx, cy + r * .35)]), R['blood'][4])
    return m


# =============================================================== RESONANZ
def card_wende_resonanz():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#c080ff'
    o = bg('#05030a', '#3a1a6a', '#f0d8ff', '#08060e', '#5a4a7a', '#c090ff', '#fff0ff', '#9a5aff')
    glow_add(o, 48, 80, 60, '#a060ff', .35)
    # resonance waves above the gate
    for r_, c in ((34, '#f0d0ff'), (42, '#c090ff'), (50, '#8a5ad0'), (58, '#5a3a9a')):
        arc = (np.abs(np.hypot(XX - 48, YY - 62) - r_) < 1) & (YY < 50)
        o.fill(arc, c)
    # ground
    g = Obj()
    gm = mpoly([(0, 144), (0, 124), (24, 120), (48, 118), (72, 120), (96, 124), (96, 144)])
    g.tone(gm, ramp('#04020a', '#6a5a7a', 7), .3 + .3 * np.clip(1 - np.abs(XX - 48) / 50, 0, 1), tex=.35)
    o.put(g)
    # portal shimmer inside the gate
    p = Obj()
    pm = mrect(32, 50, 64, 124)
    PR = ramp('#12062a', '#fff0ff', 9, '#7a3ad0')
    rr = np.hypot((XX - 48) * 1.5, YY - 88); th = np.arctan2(YY - 88, (XX - 48) * 1.5)
    sw = np.sin(th * 3 + rr * .18)
    p.tone(pm, PR, .15 + .75 * np.clip(1 - rr / 46, 0, 1) + .12 * sw, tex=.1)
    p.fill(pm & ~p.mask(), '#1a0a30')
    o.put(p)
    glow_add(o, 48, 88, 26, '#e0b0ff', .35)
    # trilithon
    s = Obj()
    ST = ramp('#06040a', '#c8c0d8', 10, '#4a4458')
    for x0, x1 in ((12, 32), (64, 84)):
        pl = mpoly([(x0 + 2, 124), (x0, 60), (x0 + 3, 48), (x1 - 2, 48), (x1, 60), (x1 - 1, 124)], smooth=False)
        s.tone(pl, ST, t_cylv((x0 + x1) / 2 - 3, 12) * .9, tex=.35)
        for pts in ([(x0 + 5, 60), (x0 + 8, 72), (x0 + 5, 84)], [(x1 - 4, 96), (x1 - 7, 108)]):
            s.fill(mline(pts) & pl, ST[0])
        # glowing runes
        for k, y in enumerate((64, 78, 92, 106)):
            cx = (x0 + x1) / 2
            r = [mline([(cx - 3, y), (cx + 3, y + 5)]), mline([(cx, y - 1), (cx, y + 6)]) | mline([(cx - 3, y + 2), (cx + 3, y + 2)]),
                 mline([(cx - 3, y + 5), (cx, y), (cx + 3, y + 5)]), mline([(cx - 3, y), (cx + 3, y)]) | mline([(cx, y), (cx, y + 6)])][k] & pl
            s.fill(ndimage.binary_dilation(r) & pl & ~r, '#5a2a9a'); s.fill(r, '#f0c0ff')
        s.tone(pl & (YY > 112 + 4 * NOISE[0]), 'moss', .45, tex=.4)
    lin = mpoly([(8, 50), (10, 36), (86, 34), (88, 48)], smooth=False)
    s.tone(lin, ST, t_cylh(42, 8) * .9, tex=.35)
    s.fill(mline([(10, 49), (88, 47)]), ST[0])
    for x in range(22, 80, 10):
        cx = x; s.fill(mline([(cx - 2, 39), (cx, 44), (cx + 2, 39)]), '#e0b0ff')
    s.rim('#e0b0ff', .55, 'tr'); s.rim('#a060ff', .45, 'l'); s.outline('#04020a')
    o.put(s)
    # floating pebbles vibrating
    f = Obj()
    for x, y, r_, sd in ((20, 26, 3, 1), (78, 22, 2.5, 2), (40, 20, 2, 3), (60, 18, 2, 4)):
        rock(f, x, y, r_, sd, ST)
    f.rim('#e0b0ff', .6, 'br'); f.outline('#04020a'); o.put(f)
    return finish(o, '#c090ff', 71, 20)


# =============================================================== GRENZBRECHER
def card_wende_grenzbrecher():
    cam_id(); light([-0.4, -0.6, 0.7]); RIMMIX[0] = '#ffc060'
    o = bg('#04030a', '#2a1a4a', '#f0e0ff', '#08060e', '#5a4a6a', '#ffc060', '#fff4c0', '#d0a040')
    glow_add(o, 48, 82, 56, '#ffb040', .4)
    # shock rays from the break
    for a_ in np.linspace(0, 2 * np.pi, 14, endpoint=False):
        o.fill(mline([(48 + 10 * np.cos(a_), 82 + 10 * np.sin(a_)), (48 + 40 * np.cos(a_), 82 + 30 * np.sin(a_))]), '#8a5a20')
    # chain across, snapped in the middle
    c = Obj()
    chain_line(c, (-6, 80), (38, 84), 6, 7, 9, 'dsteel')
    chain_line(c, (58, 80), (102, 76), 6, 7, 9, 'dsteel')
    # broken link halves bending away
    link(c, 41, 80, 4, 7, 1.1); link(c, 55, 86, 4, 7, -1.1)
    c.clear(mrect(42, 70, 54, 96) & (np.abs(XX - 48) < 3))
    c.rim('#ffd080', .6, 'tr'); c.outline('#04020a')
    o.put(c)
    # obsidian spear head plunging through
    s = Obj()
    OB = ramp('#020104', '#c0b0e0', 10, '#2a2040')
    sp = mpoly([(48, 104), (38, 70), (40, 40), (48, 30), (56, 40), (58, 70)], smooth=False)
    s.tone(sp, OB, np.where(XX < 48, .75, .35) + .1 * (np.abs(XX - 48) < 2), tex=.06)
    for pts in ([(44, 50), (48, 60), (45, 72)], [(52, 44), (50, 56)]):
        s.fill(mline(pts) & sp, '#ffc040')
    s.fill(mline([(48, 32), (48, 100)]) & sp, OB[8])
    s.rod((48, 30), (48, 2), 5, 'wood')
    for y in range(8, 28, 4):
        s.fill(mline([(45, y), (51, y + 2)]), R['leather'][0])
    s.tone(mrect(43, 26, 53, 32), 'gold', t_cylv(48, 6) + .05)
    s.rim('#ffe0a0', .6, 'tl'); s.outline('#020104')
    o.put(s)
    glow_add(o, 48, 84, 18, '#fff0b0', .55)
    # flying link fragments + sparks
    f = Obj()
    for x, y, a_ in ((28, 60, .6), (70, 104, -.4), (64, 58, 1.2), (30, 108, -1)):
        link(f, x, y, 3, 5, a_)
    f.rim('#ffd080', .6, 'br'); f.outline('#04020a'); o.put(f)
    sk = Obj()
    for a_ in np.linspace(0, 6.28, 11, endpoint=False):
        x, y = 48 + 22 * np.cos(a_), 84 + 16 * np.sin(a_)
        sk.fill(mline([(x, y), (x + 4 * np.cos(a_), y + 4 * np.sin(a_))]), '#ffe080')
    o.put(sk)
    return finish(o, '#ffc060', 72, 24)


# =============================================================== EISENBLUT
def card_wende_eisenblut():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#ff4030'
    o = storm_bg(cd.BGR, cd.SMOKE, '#ff6040', '#ffd0a0', '#c03020')
    glow_add(o, 48, 70, 60, '#ff2010', .3)
    k = Obj()
    AR = ramp('#06060c', '#f4f8ff', 11, '#5c6684')
    body = mpoly([(16, 30), (30, 22), (38, 30), (58, 30), (66, 22), (80, 30), (78, 56), (74, 86), (70, 100), (26, 100), (22, 86), (18, 56)])
    k.tone(body, AR, t_sphere(40, 50, 40, 52) * .95, tex=.08)
    # neck and arm openings
    k.fill(mell(36, 22, 60, 34), '#06040a'); k.tone(edge_m := (mell(34, 20, 62, 36) & ~mell(36, 22, 60, 34)), 'gold', t_sphere(44, 24, 14) + .05)
    for sg in (-1, 1):
        ah = mell(48 + sg * 34 - 6, 26, 48 + sg * 34 + 6, 52); k.fill(ah & body, '#06040a')
    k.fill(mline([(48, 34), (48, 98)]) & body, AR[9]); k.fill(mline([(49, 34), (49, 98)]) & body, AR[3])
    # fauld lames
    for i, y in enumerate((100, 107, 114)):
        lm = mpoly([(26 - i, y), (70 + i, y), (72 + i, y + 7), (24 - i, y + 7)], smooth=False)
        k.tone(lm, AR, t_cylv(44, 28) * .9 - .05 * i, tex=.08)
        k.fill(mline([(24 - i, y + 7), (72 + i, y + 7)]), AR[1])
        for x in (30 - i, 48, 66 + i):
            k.tone(mcircle(x, y + 3.5, 1.1), 'gold', .8)
    scratches(k, body, 30, 9, AR[8], AR[1], 3)
    # dents
    for x, y in ((30, 60), (62, 74)):
        k.tone(mcircle(x, y, 4) & body, AR, t_sphere(x + 2, y + 2, 5) * .7)
    # blood seeping through cracks: glowing red veins in the iron
    veins = [[(48, 40), (42, 52), (46, 62), (38, 74), (42, 88)], [(58, 46), (62, 58), (56, 70)], [(28, 72), (34, 84), (30, 96)]]
    for pts in veins:
        cm = mline(pts) & body
        k.fill(ndimage.binary_dilation(cm) & body & ~cm, '#5a0606'); k.fill(cm, '#ff2a10')
    k.rim('#ff8060', .6, 'tr'); k.rim('#ff3020', .35, 'l')
    k.outline('#04020a')
    o.put(k)
    # blood running down and dripping off the lames
    b = Obj()
    for x0, y0, l in ((42, 88, 34), (56, 70, 50), (30, 96, 26), (66, 110, 18)):
        b.stroke([(x0, y0), (x0 + .5, y0 + l * .5), (x0, y0 + l)], 2.2, 2.8, R['blood'][3])
        b.fill(mcircle(x0, y0 + l + 1, 2), R['blood'][2]); b.px(x0 - 1, y0 + 3, R['blood'][4])
    for x, y in ((44, 132), (58, 136), (32, 130)):
        b.tone(mcircle(x, y, 1.8) | mpoly([(x - 1.2, y - .5), (x, y - 4), (x + 1.2, y - .5)], smooth=False), 'blood', .6)
    b.outline('#1a0204'); o.put(b)
    return finish(o, '#ff6040', 73, 22)


# =============================================================== GOLDADER
def card_wende_goldader():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#ffc060'
    o = storm_bg(GOLDBG, GSMOKE, '#ffc060', '#fff4c0', '#c87a20')
    w = Obj()
    ST = ramp('#060406', '#b8a8a0', 10, '#4a3e40')
    wall = mrect(0, 0, 96, 144)
    # voronoi rock facets
    rng = np.random.RandomState(74)
    seeds = np.array([(rng.uniform(0, 96), rng.uniform(0, 144)) for _ in range(34)])
    d = np.stack([np.hypot(XX - x, YY - y) for x, y in seeds])
    idx = np.argmin(d, 0); ds = np.sort(d, 0)
    shade = rng.uniform(.3, .75, len(seeds))[idx] + .15 * np.clip((ds[1] - ds[0]) / 8, 0, 1)
    w.tone(wall, ST, shade - .2 * np.clip((YY - 100) / 44, 0, 1), tex=.35)
    w.fill((ds[1] - ds[0]) < 1.1, ST[0])
    w.fill(((ds[1] - ds[0]) >= 1.1) & ((ds[1] - ds[0]) < 2) & (np.roll(idx, 1, 0) != idx), ST[6])
    o = w
    glow_add(o, 50, 70, 60, '#ffa030', .25)
    # the gold vein
    g = Obj()
    pts = [(-2, 30), (14, 42), (26, 38), (38, 54), (50, 50), (62, 70), (72, 66), (84, 86), (98, 92)]
    core = mline(pts)
    vm = ndimage.binary_dilation(core, iterations=3)
    g.tone(vm, 'gold', .55 + .35 * NOISE[0], tex=.3)
    g.fill(ndimage.binary_dilation(core, iterations=1), R['gold'][4])
    g.fill(core, '#fffbe0')
    # side branches
    for a, b in (((26, 38), (30, 26)), ((50, 50), (46, 64)), ((72, 66), (80, 56)), ((14, 42), (10, 54))):
        br = mline([a, b, (b[0] + 2, b[1] + 4)])
        g.tone(ndimage.binary_dilation(br), 'gold', .7); g.fill(br, R['gold'][4])
    for x, y, r_ in ((38, 54, 4), (62, 70, 4.5), (14, 42, 3.5), (84, 86, 4)):
        nug(g, x, y, r_, int(x + y))
    g.rim('#fff0b0', .5, 'tl'); g.outline('#1a0c04')
    o.put(g)
    glow_add(o, 50, 60, 30, '#ffe080', .25)
    # pickaxe struck into the wall
    p = Obj()
    p.rod((30, 140), (62, 96), 4.6, 'wood')
    for t in np.linspace(.08, .3, 6):
        x, y = 30 + 32 * t, 140 - 44 * t
        p.fill(mline([(x - 3, y - 1), (x + 3, y + 1)]), R['leather'][0])
    AX = ramp('#08080e', '#ffffff', 10, '#6a7088')
    head = mpoly(bezier((44, 84), (62, 86), (80, 106), 14) + [(82, 110)] + bezier((80, 106), (64, 94), (46, 92), 14)[1:], smooth=False)
    head |= mpoly([(66, 92), (62, 84), (56, 84), (60, 98)], smooth=False)
    p.tone(head, AX, .3 + .55 * np.clip((96 - YY) / 16 + .3, 0, 1), tex=.06)
    p.fill(mline(bezier((45, 85), (62, 87), (79, 105), 14)), '#ffffff')
    p.tone(mcircle(60, 92, 3.2), 'dsteel', .7)
    p.clear(mpoly([(78, 104), (90, 112), (84, 120), (76, 112)]) & False)
    p.rim('#ffd890', .55, 'tl'); p.outline('#06040a')
    o.put(p)
    # falling gold chips + sparks
    f = Obj()
    for x, y, r_ in ((70, 120, 2.5), (82, 130, 2), (60, 128, 2.2), (88, 118, 1.8)):
        nug(f, x, y, r_, int(x * 3 + y))
    f.outline('#1a0c04'); o.put(f)
    sp = Obj()
    for a_ in np.linspace(-2.6, -.6, 6):
        sp.fill(mline([(80 + 3 * np.cos(a_), 108 + 3 * np.sin(a_)), (80 + 9 * np.cos(a_), 108 + 9 * np.sin(a_))]), '#ffe080')
    o.put(sp)
    return finish(o, '#ffd070', 74, 22)


# =============================================================== SAMMELWUT
def card_wende_sammelwut():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#60e0d0'
    o = bg('#020608', '#0e3a40', '#c8fff4', '#040a0c', '#3a5a5a', '#60e0d0', '#e8fff8', '#30b0a0')
    glow_add(o, 48, 74, 60, '#ffd060', .3)
    c = Obj()
    WD = 'wood'
    # chest body
    body = mpoly([(12, 80), (84, 80), (82, 128), (14, 128)], smooth=False)
    c.tone(body, WD, t_cylv(42, 40) * .8, tex=.3)
    for y in (92, 104, 116):
        c.fill(mline([(13, y), (83, y)]) & body, R['wood'][1])
    for x0 in (16, 44, 72):
        b_ = mrect(x0, 80, x0 + 7, 128); c.tone(b_, 'dsteel', t_cylv(x0 + 3, 4) * .9, tex=.1)
        for y in (84, 100, 116, 124):
            c.fill(mcircle(x0 + 3.5, y, 1.1), R['dsteel'][4])
    c.tone(mrect(42, 86, 54, 100), 'gold', t_pillow(mrect(42, 86, 54, 100), 2) + .05)
    c.fill(mrect(47, 92, 49, 97), '#0a0404')
    # open lid tipped back
    lid = mpoly([(10, 80), (14, 62), (82, 62), (86, 80)], smooth=False)
    c.tone(lid, WD, t_cylh(70, 10) * .55, tex=.3)
    c.fill(mpoly([(16, 66), (80, 66), (82, 78), (14, 78)], smooth=False), '#1a0806')
    # overflowing gems heap
    heap = mpoly([(10, 82), (16, 64), (30, 54), (48, 48), (66, 54), (80, 64), (86, 82)])
    c.tone(heap, 'gold', t_sphere(40, 56, 40, 30) * .7, tex=.3)
    rng = np.random.RandomState(75)
    cols = ['red', 'blue', 'emerald', 'purple', 'gold', 'white']
    for y, x in sorted([(rng.uniform(46, 84), rng.uniform(12, 84)) for _ in range(46)]):
        if not heap[int(y), int(x)]:
            continue
        rp_ = cols[rng.randint(len(cols))]
        r_ = rng.uniform(2.6, 4.2)
        if rp_ == 'gold':
            coin3d(c, x, y, r_ * 2, .55)
        else:
            gem(c, x, y, r_, rp_)
    # big crown jewels on top
    gem(c, 48, 46, 6, 'red'); gem(c, 34, 54, 5, 'blue'); gem(c, 62, 54, 5, 'emerald')
    c.rim('#a0fff0', .5, 'tr'); c.outline('#04020a')
    o.put(c)
    glow_add(o, 48, 56, 24, '#fff0c0', .2)
    # gems spilling onto the floor
    f = Obj()
    for x, y, rp_ in ((8, 132, 'purple'), (88, 130, 'red'), (24, 136, 'blue'), (70, 138, 'emerald')):
        gem(f, x, y, 3.4, rp_)
    coin3d(f, 54, 136, 7, .5); coin3d(f, 40, 134, 6, .5)
    f.outline('#04020a'); o.put(f)
    return finish(o, '#80ffe0', 75, 20)


# =============================================================== FASTENSCHWUR
def card_wende_fastenschwur():
    cam_id(); light([-0.4, -0.6, 0.7]); RIMMIX[0] = '#c090ff'
    o = bg('#05030a', '#2a1a4a', '#e8d8ff', '#08060e', '#4a3e5a', '#b080ff', '#ffffff', '#8a60d0')
    glow_add(o, 48, 90, 60, '#ffb050', .25)
    # table
    t = Obj()
    tb = mpoly([(0, 144), (0, 96), (96, 96), (96, 144)], smooth=False)
    t.tone(tb, 'wood', .35 + .25 * np.clip(1 - np.hypot(XX - 48, YY - 108) / 60, 0, 1), tex=.35)
    for y in (104, 116, 130):
        t.fill(mline([(0, y), (96, y + 1)]), R['wood'][1])
    t.fill(mrect(0, 96, 96, 97), R['wood'][4])
    o.put(t)
    # candles
    for x in (12, 84):
        cn = Obj()
        cm = mrect(x - 4, 62, x + 4, 100); cn.tone(cm, 'paper', t_cylv(x - 1, 5) * .95, tex=.1)
        cn.tone(mell(x - 4, 60, x + 4, 64), 'paper', .9)
        cn.stroke([(x + 3, 63), (x + 3.5, 70), (x + 3, 76)], 1.6, 1.2, R['paper'][4])
        cn.tone(mell(x - 7, 98, x + 7, 104), 'dsteel', t_cylh(100, 3) + .1)
        cn.fill(mrect(x, 56, x, 60), '#1a1010')
        flame(cn, x, 58, 12, 3, ramp('#5a1408', '#fffbe0', 7, '#ff9a20'), 0)
        cn.outline('#04020a'); o.put(cn)
        glow_add(o, x, 50, 16, '#ffc060', .35)
    # empty silver plate (perspective)
    p = Obj()
    SV = ramp('#10121c', '#ffffff', 10, '#8a94ac')
    outer = mell(18, 96, 78, 124); inner = mell(28, 101, 68, 119)
    p.tone(outer, SV, t_sphere(36, 104, 36, 16) * .9 + .05, tex=.05)
    p.tone(inner, SV, .45 + .3 * t_radial(42, 106, 24), tex=.08)
    p.fill(edge(inner) & (YY < 110), SV[2]); p.fill(edge(inner) & (YY >= 110), SV[8])
    p.fill(mpoly([(32, 104), (40, 102), (42, 104), (34, 106)]), '#ffffff')
    # crumb, nothing else
    p.px(56, 113, '#c08a40')
    # fork & knife laid crossed beside
    p.rod((6, 132), (22, 112), 2, SV)
    for k_ in (-1, 0, 1):
        p.fill(mline([(22 + k_, 112 + k_), (26 + k_, 106 + k_)]), SV[7])
    p.rod((90, 132), (74, 110), 2.4, SV); p.tone(mpoly([(74, 110), (70, 102), (78, 108)], smooth=False), SV, .85)
    p.rim('#e0d0ff', .5, 'tr'); p.outline('#04020a')
    o.put(p)
    # oath parchment pinned above with seal and a single tear of wax
    s = Obj()
    sh, P = parchment(s, 30, 16, 66, 62, 76)
    lines_text(s, 34, 62, 22, 50, 4, P[1], 76)
    s.fill(mline(bezier((34, 54), (44, 50), (56, 56), 16)), '#3a1010')
    s.tone(mcircle(48, 16, 2.6), 'dsteel', t_sphere(47, 15, 3) + .1)
    seal(s, 60, 58, 7)
    s.stroke([(60, 64), (60.5, 70), (60, 74)], 2, 1.4, R['blood'][3])
    s.rim('#fff0d0', .4, 'tl'); s.outline('#04020a')
    o.put(s)
    return finish(o, '#c0a0ff', 76, 16)


# =============================================================== BLUTSCHULD
def card_wende_blutschuld():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#ff4030'
    o = storm_bg(cd.BGR, cd.SMOKE, '#ff6040', '#ffd0a0', '#c03020')
    glow_add(o, 48, 76, 60, '#ff2010', .3)
    s = Obj()
    sh, P = parchment(s, 20, 14, 70, 124, 77)
    # rolls at top and bottom
    for y in (14, 124):
        rl = mrect(16, y - 4, 74, y + 4); s.tone(rl, P, t_cylh(y, 4) * .95, tex=.15)
        s.tone(mell(12, y - 4, 18, y + 4), P, t_sphere(13, y - 2, 4) * .8)
        s.tone(mell(72, y - 4, 78, y + 4), P, t_sphere(73, y - 2, 4) * .6)
    s.fill(mrect(26, 24, 64, 26), '#4a1010')
    lines_text(s, 26, 64, 32, 92, 4, P[2], 77)
    # blood signature
    s.fill(mline(cubic((28, 104), (36, 96), (40, 112), (50, 100), 30)) | mline(cubic((50, 100), (54, 96), (58, 106), (64, 98), 20)), R['blood'][3])
    s.fill(mline([(26, 110), (60, 110)]), P[1])
    # blood splatter
    for x, y, r_ in ((58, 40, 2.4), (62, 44, 1.4), (30, 70, 1.8)):
        s.fill(mcircle(x, y, r_), R['blood'][2])
    seal(s, 62, 112, 9)
    s.rim('#ffe0c0', .45, 'tl'); s.outline('#1a0204')
    o.put(s)
    # dripping seal
    d = Obj()
    for x0, l in ((58, 18), (66, 12)):
        d.stroke([(x0, 118), (x0 + .4, 118 + l * .5), (x0, 118 + l)], 2.2, 2.8, R['blood'][3])
        d.fill(mcircle(x0, 119 + l, 2), R['blood'][2])
    d.outline('#1a0204'); o.put(d)
    # quill dipped in blood
    q = Obj()
    QW = ramp('#2a1a1a', '#ffffff', 9, '#c8b8b8')
    t2, ac, L, (ux, uy), (nx, ny) = axes((74, 108), (92, 28))
    hw = np.interp(t2 / L, [0, .2, .35, .7, .95, 1], [0, 0, 5, 6.5, 3, 0])
    vm = (t2 >= 0) & (t2 <= L) & (np.abs(ac) <= hw)
    q.tone(vm, QW, .5 + .3 * (ac < 0) + .15 * t2 / L, tex=.1)
    q.fill(vm & (((t2 + np.abs(ac)) % 3.4) < 1), QW[2])
    q.fill(mline([(74, 108), (92, 28)]), QW[8])
    q.fill(mline([(74, 108), (78, 92)]), R['blood'][3]); q.fill(mcircle(74, 109, 1.5), R['blood'][3])
    q.rim('#ffd0c0', .45, 'tl'); q.outline('#1a0204'); o.put(q)
    return finish(o, '#ff6040', 77, 20)


# =============================================================== SCHWEIGEGELUEBDE
def card_wende_schweigegeluebde():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#b070ff'
    o = bg('#04020a', '#2a0e4a', '#e8c8ff', '#08040e', '#4a3060', '#b070ff', '#ffffff', '#8a40e0')
    glow_add(o, 48, 74, 58, '#8a40e0', .35)
    b = Obj()
    VL = ramp('#0a0414', '#e8c0ff', 10, '#5a1e8a')
    # pages edge (right) and spine (left)
    b.tone(mpoly([(78, 28), (84, 32), (84, 126), (78, 122)], smooth=False), 'paper', .7 + .1 * ((YY % 2) == 0))
    cov = mpoly([(14, 26), (78, 26), (80, 122), (16, 124)], smooth=False)
    b.tone(cov, VL, t_sphere(36, 52, 52, 70) * .95, tex=.25)
    b.tone(mrect(12, 26, 20, 124), VL, t_cylv(16, 5) * .7, tex=.2)
    for y in (36, 112):
        b.tone(mrect(12, y - 2, 20, y + 2), 'gold', t_cylh(y, 2) + .05)
    # gold corners
    for cx, cy, sx, sy in ((22, 30, 1, 1), (74, 30, -1, 1), (22, 118, 1, -1), (74, 118, -1, -1)):
        cm = mpoly([(cx - sx * 2, cy - sy * 2), (cx + sx * 12, cy - sy * 2), (cx - sx * 2, cy + sy * 12)], smooth=False)
        b.tone(cm, 'gold', t_pillow(cm, 2) + .1)
    # embossed sewn lips emblem
    lips = mell(34, 62, 62, 78)
    b.tone(lips, VL, t_pillow(lips, 3) * .6 + .2)
    b.fill(mline([(34, 70), (62, 70)]), VL[0])
    for x in range(37, 61, 4):
        b.fill(mline([(x, 65), (x + 2, 75)]), '#e0c080')
    b.fill(np.abs(np.hypot(XX - 48, YY - 70) - 18) < .7, R['gold'][3])
    for k in range(8):
        a_ = k * np.pi / 4; b.tone(mcircle(48 + 18 * np.cos(a_), 70 + 18 * np.sin(a_), 1.4), 'gold', .85)
    b.rim('#e0b0ff', .5, 'tr'); b.outline('#04020a')
    o.put(b)
    # chains crossing + padlock
    c = Obj()
    chain_line(c, (6, 30), (90, 120), 15, 4.5, 6, 'dsteel')
    chain_line(c, (90, 30), (6, 120), 15, 4.5, 6, 'dsteel')
    c.rim('#e0c0ff', .5, 'tr'); c.outline('#04020a'); o.put(c)
    l = Obj()
    shk = (np.abs(np.hypot(XX - 48, YY - 70) - 7) < 1.8) & (YY < 72)
    l.tone(shk, 'steel', t_cylh(64, 5) + .1)
    body = mpoly([(38, 72), (58, 72), (60, 90), (36, 90)], smooth=False)
    l.tone(body, 'gold', t_pillow(body, 3) * .95, tex=.08)
    l.fill(mcircle(48, 79, 2), '#0a0404'); l.fill(mrect(47.5, 80, 48.5, 85), '#0a0404')
    l.rim('#fff0c0', .5, 'tl'); l.outline('#04020a'); o.put(l)
    glow_add(o, 48, 80, 14, '#ffe0a0', .2)
    return finish(o, '#c090ff', 78, 16)


# =============================================================== ARMUTSGELUEBDE
def card_wende_armutsgeluebde():
    cam_id(); light([0.4, -0.6, 0.7]); RIMMIX[0] = '#a0b8ff'
    BL = ['#04040c', '#080a18', '#0c1024', '#121832', '#1a2244', '#222e58', '#2c3c6e', '#3a4e86', '#4c66a0', '#6888bc', '#98b4d8', '#d8e8f8']
    SM = ['#06060e', '#0c0e1a', '#141828', '#1e2438', '#2a324a', '#3a445e', '#4e5a76']
    o = storm_bg(BL, SM, '#8ab8ff', '#ffffff', '#5a8aff')
    # moon
    mo = Obj(); mm = mcircle(72, 26, 12)
    mo.tone(mm, ramp('#3a4060', '#fffff0', 7, '#c8c8a8'), t_sphere(69, 22, 14) + .1, tex=.2)
    mo.clear(mcircle(77, 22, 10)); o.put(mo)
    glow_add(o, 70, 26, 26, '#e0e8ff', .25)
    # hand holding the empty purse upside down
    h = Obj()
    SK = ramp('#1a0a08', '#ffe0c8', 9, '#a07058')
    arm = mpoly([(-2, 14), (24, 24), (30, 32), (22, 38), (-2, 30)], smooth=False)
    h.tone(arm, ramp('#120a08', '#e8d8b8', 9, '#7a6448'), t_cylh(26, 8) * .8, tex=.2)
    hand = mpoly([(24, 22), (36, 22), (42, 28), (40, 36), (30, 38), (24, 34)])
    h.tone(hand, SK, t_sphere(30, 26, 10) * .95, tex=.08)
    for y in (28, 32):
        h.fill(mline([(34, y), (41, y)]) & hand, SK[2])
    h.rim('#c0d0ff', .45, 'tr'); h.outline('#04020a')
    # the purse hanging upside down, mouth open at the bottom
    p = Obj()
    LP = ramp('#120a08', '#e8c8a0', 9, '#6a4a30')
    tendril(p, cubic((34, 32), (40, 40), (36, 44), (40, 50), 14), 2.4, 2, 'leather')
    bag = mpoly([(38, 50), (44, 46), (52, 48), (62, 60), (68, 78), (64, 92), (58, 100), (38, 100), (30, 92), (28, 76), (32, 60)])
    LP = ramp('#120a08', '#f0d8b0', 9, '#8a6640')
    p.tone(bag, LP, t_sphere(40, 66, 26, 34) * .95, tex=.3)
    for x0 in (36, 44, 52, 60):
        p.fill(mline([(44 + (x0 - 44) * .2, 50), (x0, 98)]) & bag, LP[2])
    pt_ = mrect(50, 66, 58, 76); p.tone(pt_, LP, .35, tex=.3)
    for x in range(50, 59, 2):
        p.px(x, 65, '#f0d8b0'); p.px(x, 77, '#f0d8b0')
    p.fill(mcircle(38, 80, 2.2), '#040208')
    # cinched neck at the bottom and frilled open mouth
    nk = mpoly([(40, 98), (56, 98), (54, 104), (42, 104)], smooth=False); p.tone(nk, LP, t_cylv(47, 7) * .8)
    p.tone(mrect(39, 100, 57, 102), 'leather', t_cylh(101, 1.5) + .1)
    fr = mpoly([(36, 104), (60, 104), (64, 114), (56, 110), (48, 116), (40, 110), (32, 114)])
    p.tone(fr, LP, t_pillow(fr, 2) * .8 + .05, tex=.2)
    p.fill(mell(40, 108, 56, 114), '#0a0406')
    for x0, l in ((40, 10), (56, 8)):
        tendril(p, cubic((x0, 101), (x0 - 3, 106), (x0 + 2, 110), (x0 - 1, 101 + l + 6), 12), 1.6, 1.2, 'leather')
    p.rim('#c0d0ff', .5, 'tr'); p.outline('#04020a')
    o.put(p); o.put(h)
    # the very last coin falling out
    c = Obj()
    coin3d(c, 48, 128, 8, .8)
    c.outline('#1a0c04'); o.put(c)
    glow_add(o, 48, 128, 10, '#ffe080', .25)
    for y in (118, 121):
        o.fill(mrect(47, y, 49, y + 1), '#c0a040')
    # a moth fluttering out
    mt = Obj()
    for sg in (-1, 1):
        mt.tone(mell(22 + sg * 3 - 2, 118, 22 + sg * 3 + 2, 123), ramp('#2a2420', '#d8d0c0', 5), .6)
    mt.fill(mrect(22, 119, 22, 123), '#1a1410'); o.put(mt)
    return finish(o, '#a0b8ff', 79, 14)


NAMES = ['resonanz', 'grenzbrecher', 'eisenblut', 'goldader', 'sammelwut', 'fastenschwur', 'blutschuld', 'schweigegeluebde', 'armutsgeluebde']

if __name__ == '__main__':
    names = sys.argv[1:] or NAMES
    for n in names:
        o = globals()['card_wende_' + n]()
        Image.fromarray(o.a, 'RGBA').save(os.path.join(OUTD, 'wende_%s.png' % n))
    g = 4
    sh = Image.new('RGBA', (len(NAMES) * 96 + (len(NAMES) - 1) * g, 144))
    for i, n in enumerate(NAMES):
        p = os.path.join(OUTD, 'wende_%s.png' % n)
        if os.path.exists(p):
            sh.paste(Image.open(p), (i * (96 + g), 0))
    sh.save(os.path.join(OUTD, 'cards_sheet_wende.png'))
    sh.resize((sh.width * 2, sh.height * 2), Image.NEAREST).save(os.path.join(OUTD, 'cards_sheet_wende_x2.png'))
