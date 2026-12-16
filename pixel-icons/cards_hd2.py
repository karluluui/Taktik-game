"""Zweite Kartenserie (96x144) im Stil der HD-Karten."""
from cards_hd import *


# =============================================================== FROST SWORD
def card_frost():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#c0f0ff'
    o = Obj()
    sky(o, ramp('#02060c', '#c0f0ff', 11, '#0e3a5a'), (48, 56), 31, .18, 62)
    # ice cave walls with crystals
    IC = ramp('#03080e', '#e0f8ff', 9, '#2a6a8a')
    for pts in ([(0, 0), (22, 0), (16, 30), (24, 60), (14, 96), (20, 144), (0, 144)], [(96, 0), (74, 0), (80, 34), (70, 70), (82, 104), (76, 144), (96, 144)]):
        m = mpoly(pts); o.tone(m, IC, t_pillow(m, 6) * .5, tex=.2)
    for x, y, h, sg in ((10, 50, 18, 1), (16, 80, 12, 1), (84, 40, 16, -1), (78, 90, 14, -1), (6, 112, 14, 1), (90, 120, 12, -1)):
        o.facets((x, y), [(x, y - h), (x + sg * 4, y), (x, y + 3), (x - sg * 3, y)], IC, .1)
    # icicles from the top
    for x, l in ((28, 10), (34, 16), (40, 8), (58, 12), (64, 18), (70, 9)):
        o.tone(mpoly([(x - 2, 0), (x + 2, 0), (x, l)], smooth=False), IC, .55)
    glow_add(o, 48, 60, 50, '#60c8ff', .4)
    # frozen ground with spikes
    gm = YY >= 116
    o.tone(gm, IC, .3 + .35 * np.clip((YY - 116) / 28, 0, 1), tex=.2)
    for x0 in range(0, 96, 9):
        o.fill(mline([(x0, 118), (x0 + 6, 144)]) & gm, IC[6])
    sp = Obj()
    for x, h, w in ((22, 18, 4), (30, 10, 3), (66, 14, 3.5), (74, 22, 4.5), (84, 10, 3), (12, 10, 3)):
        sp.facets((x - .5, 118 - h * .4), [(x, 118 - h), (x + w, 118), (x - w, 118)], IC, .15)
    sp.rim('#e0f8ff', .5, 'tl'); sp.outline(); o.put(sp)
    # sword (point down into ice), crystalline blade
    s = Obj()
    bl = sword(s, (48, 34), (48, 120), 9, 13, 14, 3.5, steel='steel')
    s.tone(bl, ramp('#0a2a4a', '#ffffff', 8, '#80d8ff'), np.where(XX > 48, .85, .5) + .1, tex=0)
    for y in range(40, 112, 7):
        s.fill(mline([(44, y), (48, y + 3), (52, y)]) & bl, '#ffffff')
    s.fill(mline([(48, 36), (48, 112)]) & bl, '#c0f0ff')
    # frost crystals growing on the crossguard & pommel crystal
    for x, sg in ((35, -1), (61, 1)):
        s.facets((x, 33), [(x + sg * 4, 26), (x + sg * 2, 34), (x - sg * 2, 35), (x, 28)], IC, .25)
    s.facets((48, 16), [(48, 9), (51, 15), (48, 20), (45, 15)], IC, .3)
    s.rim('#e0f8ff', .6, 'tl')
    s.outline('#020810')
    o.put(s)
    # ice block cracking at the blade's entry
    c = Obj()
    cr = mpoly([(36, 112), (60, 112), (64, 124), (32, 124)])
    c.tone(cr, IC, t_pillow(cr, 3) * .7 + .2)
    for pts in ([(48, 114), (42, 122)], [(48, 114), (56, 120)], [(48, 116), (50, 124)]):
        c.fill(mline(pts) & cr, IC[1])
    c.outline(); o.put(c)
    glow_add(o, 48, 70, 26, '#c0f0ff', .2)
    # snow & shards
    f = Obj(); rng = np.random.RandomState(31)
    for _ in range(40):
        x, y = rng.randint(8, 88), rng.randint(8, 112)
        f.px(x, y, '#ffffff' if rng.rand() < .5 else '#a0e0ff')
    for x, y in ((30, 40), (66, 52), (26, 76), (70, 84), (36, 96)):
        f.facets((x, y), [(x, y - 3), (x + 1.5, y), (x, y + 3), (x - 1.5, y)], IC, .3)
    o.put(f)
    sparkle_o = Obj(); sparkle(sparkle_o, 48, 14, 3, '#ffffff', '#80d8ff'); sparkle(sparkle_o, 60, 60, 1, '#ffffff', '#80d8ff'); o.put(sparkle_o)
    return finish(o, '#c0f0ff', 31, 6)


# =============================================================== BLOOD CONTRACT
def card_contract():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#ff8a50'
    o = Obj()
    sky(o, ramp('#080204', '#ff7050', 11, '#4a0a12'), (48, 70), 32, .14, 60)
    # desk
    desk = YY >= 112
    o.tone(desk, 'wood', .25 + .3 * np.clip((YY - 112) / 30, 0, 1), tex=.25)
    for y in (118, 128, 138):
        o.fill(mrect(0, y, W, y), R['wood'][0])
    # candle left
    cd = Obj()
    wax = mrect(10, 86, 16, 112); cd.tone(wax, ramp('#3a0a0a', '#f0a090', 6, '#a02020'), t_cylv(13, 4) + .1)
    cd.fill(mrect(10, 90, 10, 100), R['blood'][3]); cd.outline(); o.put(cd)
    glow_add(o, 13, 76, 26, '#ffb050', .35)
    fl = Obj(); flame(fl, 13, 86, 14, 3.2, ramp('#8a1a06', '#fff6c0', 7, '#ff8a20')); o.put(fl)
    glow_add(o, 50, 72, 44, '#ff6a40', .25)
    # parchment
    p = Obj()
    PA = R['paper']
    sheet = mpoly([(24, 30), (70, 26), (78, 32), (76, 118), (72, 124), (26, 126), (22, 118), (24, 72), (20, 40)])
    p.tone(sheet, 'paper', t_pillow(sheet, 5) * .7 + .25, tex=.25)
    # burnt / torn edges
    edge = sheet & ~ndimage.binary_erosion(sheet, iterations=2)
    p.fill(edge & ((XX * 7 + YY * 3) % 5 < 2), '#5a3a1a')
    # rolled top & bottom
    for y0, sg in ((26, 1), (122, -1)):
        roll = mpoly([(20, y0 - 2), (80, y0 - 6), (80, y0 + 3), (20, y0 + 6)])
        p.tone(roll, 'paper', t_cylh(y0 + 1, 4) * .8 + .1)
    # heading and text lines
    for x in range(32, 64, 4):
        p.fill(mrect(x, 38, x + 2, 41), '#3a1a0a')
    for k, y in enumerate(range(48, 100, 5)):
        x1 = 70 - (k * 7) % 13
        p.fill(mline([(30, y), (x1, y - 1)]), '#6a4a2a' if k % 3 else '#4a2a14')
        for x in range(32, x1, 6):
            p.px(x, y - 1, '#4a2a14')
    # signature in blood
    p.stroke(cubic((32, 108), (38, 100), (44, 114), (54, 104), 20), 1.6, .8, '#8a0a10')
    p.fill(mline([(30, 112), (56, 110)]), '#4a2a14')
    # wax seal with skull
    seal = mpoly([(58, 104), (66, 100), (72, 104), (74, 112), (68, 118), (60, 118), (56, 112)])
    p.tone(seal, 'blood', t_sphere(63, 106, 9) + .05)
    sk = mpoly([(62, 105), (68, 105), (69, 110), (67, 113), (63, 113), (61, 110)])
    p.tone(sk, 'blood', t_pillow(sk, 1.5) + .25)
    for ex in (63, 66):
        p.px(ex, 108, '#2a0204'); p.px(ex + 1, 108, '#2a0204')
    p.fill(mpoly([(74, 112), (78, 116), (76, 118)], smooth=False), R['blood'][2])
    p.outline()
    o.put(p)
    # dagger/sword stabbed through the parchment
    s = Obj()
    bl = sword(s, (49, 22), (49, 72), 7, 10, 12, 3)
    s.tone(bl, 'steel', np.where(XX > 49, .95, .6) + .05, tex=0)
    s.fill(mline([(49, 24), (49, 64)]) & bl, R['steel'][2])
    s.rim('#ffb080', .5, 'tl'); s.outline(); o.put(s)
    # tear around the blade + blood
    b = Obj()
    b.fill(mpoly([(43, 70), (55, 70), (49, 76)], smooth=False), '#2a1208')
    for x0, l in ((46, 18), (51, 28), (48, 10)):
        b.stroke([(x0, 72), (x0 + .5, 72 + l * .5), (x0, 72 + l)], 2, 1.2, R['blood'][3])
        b.fill(mcircle(x0, 72 + l, 1.4), R['blood'][2])
    b.fill(mline([(47, 23), (47, 66)]), '#c02020')
    b.outline(); o.put(b)
    return finish(o, '#ff8a50', 32, 14)


# =============================================================== GREED (crown, gold, skull)
def card_greed():
    cam_id(); light([-0.35, -0.75, 0.55]); RIMMIX[0] = '#ffd070'
    o = Obj()
    sky(o, ramp('#060402', '#ffe090', 11, '#3a2408'), (48, 50), 33, .12, 60)
    rays(o, 48, 46, '#ffe090', 10, 6, 8, 80)
    glow_add(o, 48, 48, 50, '#ffb030', .45)
    # gold mound at the bottom
    g = Obj()
    heap = mpoly([(0, 144), (0, 116), (16, 104), (34, 98), (48, 96), (62, 98), (80, 104), (96, 116), (96, 144)])
    g.tone(heap, 'gold', t_sphere(44, 100, 60, 40) * .9 + .05)
    rng = np.random.RandomState(33)
    pts = sorted([(rng.uniform(2, 94), rng.uniform(98, 142)) for _ in range(220)], key=lambda p: p[1])
    for x, y in pts:
        if heap[int(min(143, y)), int(x)]:
            coin3d(g, x, y, rng.choice([4, 5, 6]), .45, rng.uniform(-.1, .15))
    o.put(g)
    # skull half-buried, coins in its eye sockets
    sk = Obj()
    cr = mpoly([(32, 112), (36, 100), (48, 96), (60, 100), (64, 112), (60, 122), (36, 122)])
    sk.tone(cr, 'bone', t_sphere(44, 100, 20, 16) * .8 + .3)
    for ex in (41, 55):
        sk.fill(mell(ex - 4, 106, ex + 4, 114), '#140a06')
        coin3d(sk, ex, 112, 5, .6)
    sk.fill(mpoly([(48, 114), (46, 119), (50, 119)], smooth=False), '#140a06')
    sk.fill(mline([(52, 98), (56, 104), (54, 108)]), R['bone'][1])
    sk.rim('#ffe090', .5, 'tl'); sk.outline()
    o.put(sk)
    # foreground coins over the skull jaw
    f = Obj()
    for x, y in ((30, 124), (38, 126), (58, 126), (66, 122), (48, 128), (22, 132), (74, 132)):
        coin3d(f, x, y, 6, .45)
    f.outline(); o.put(f)
    # crown floating above, tilted, with gems
    c = Obj()
    G = R['gold']
    band = mpoly([(20, 66), (76, 62), (78, 76), (22, 80)])
    c.tone(band, 'gold', t_cylv(46, 30) * .9 + .05)
    spikes = [(20, 66), (22, 40), (31, 58), (38, 30), (48, 54), (58, 28), (65, 54), (74, 36), (76, 62)]
    sm = mpoly(spikes, smooth=False)
    c.tone(sm, 'gold', t_cylv(46, 30) * .85 + .1)
    for x, y in ((22, 40), (38, 30), (58, 28), (74, 36)):
        c.tone(mcircle(x, y, 2.6), 'gold', t_sphere(x - .6, y - .6, 2.8))
    c.fill(mline([(21, 68), (77, 64)]), G[4]); c.fill(mline([(22, 78), (78, 74)]), G[1])
    for x, rp in ((30, ramp('#060a30', '#c0e0ff', 5, '#3a70f0')), (48, ramp('#300408', '#ff9090', 5, '#e02030')), (66, ramp('#03200c', '#a0ffc0', 5, '#20c060'))):
        gem(c, x, 71 - (x - 20) * .07, 3, rp)
    gem(c, 48, 46, 2.4, ramp('#300408', '#ff9090', 5, '#e02030'), 'dia')
    c.rim('#fff0b0', .6, 'tl')
    c.outline()
    o.put(c)
    # coins raining
    r = Obj(); rng = np.random.RandomState(7)
    for _ in range(18):
        x, y = rng.uniform(12, 84), rng.uniform(10, 92)
        if 18 < x < 78 and 26 < y < 82:
            continue
        coin3d(r, x, y, rng.choice([4, 5]), rng.uniform(.3, .9))
    r.outline(); o.put(r)
    glow_add(o, 48, 60, 24, '#fff0b0', .15)
    s = Obj()
    for x, y, z in ((38, 26, 2), (76, 32, 1), (16, 54, 1), (82, 84, 2), (24, 90, 1)):
        sparkle(s, x, y, z)
    o.put(s)
    return finish(o, '#ffd070', 33, 22)



def castle(o, base_y, rp, win, seed=0, scale=1.0, cx=48):
    """front-view castle silhouette with towers, battlements and lit windows; returns mask"""
    c = Obj()
    S_ = scale
    def X(x): return cx + (x - 48) * S_
    def Y(y): return base_y - (base_y - y) * S_
    parts = []
    # main keep
    parts.append(mrect(X(34), Y(base_y - 40), X(62), base_y))
    # side towers
    for tx, tw, th in ((22, 10, 52), (74, 10, 52), (48, 12, 64)):
        parts.append(mrect(X(tx - tw / 2), Y(base_y - th), X(tx + tw / 2), base_y))
        roof = mpoly([(X(tx - tw / 2 - 1.5), Y(base_y - th)), (X(tx), Y(base_y - th - 14)), (X(tx + tw / 2 + 1.5), Y(base_y - th))], smooth=False)
        parts.append(roof)
    # walls
    parts.append(mrect(X(14), Y(base_y - 24), X(82), base_y))
    m = np.zeros((H, W), bool)
    for p in parts:
        m |= p
    # battlements
    for x in np.arange(14, 82, 4):
        m &= ~mrect(X(x), Y(base_y - 24), X(x + 1.5), Y(base_y - 22)) | ~((XX >= X(28)) & (XX <= X(68))) | True
    c.tone(m, rp, t_cylv(cx - 6 * S_, 40 * S_) * .6 + .05, tex=.15)
    for x in np.arange(14, 34, 4):
        c.fill(mrect(X(x), Y(base_y - 26), X(x + 2), Y(base_y - 24)), rp[2])
    for x in np.arange(62, 82, 4):
        c.fill(mrect(X(x), Y(base_y - 26), X(x + 2), Y(base_y - 24)), rp[2])
    # brick lines
    for y in np.arange(base_y - 60, base_y, 5):
        c.fill(mline([(X(10), Y(y)), (X(86), Y(y))]) & m, rp[1])
    # windows
    for wx, wy in ((22, base_y - 40), (74, base_y - 40), (48, base_y - 52), (40, base_y - 30), (56, base_y - 30), (48, base_y - 36)):
        c.fill(mrect(X(wx - .8), Y(wy), X(wx + .8), Y(wy - 3)), win)
    # gate
    c.fill(mpoly([(X(44), base_y), (X(44), Y(base_y - 8)), (X(48), Y(base_y - 12)), (X(52), Y(base_y - 8)), (X(52), base_y)], smooth=False), rp[0])
    # flags
    for tx, th in ((22, 52), (74, 52), (48, 64)):
        x0, y0 = X(tx), Y(base_y - th - 14)
        c.fill(mline([(x0, y0), (x0, y0 - 5 * S_)]), rp[1])
        c.fill(mpoly([(x0, y0 - 5 * S_), (x0 + 5 * S_, y0 - 4 * S_), (x0, y0 - 2.5 * S_)], smooth=False), '#c02030')
    c.outline(rp[0])
    o.put(c)
    return c.mask()


# =============================================================== MIRROR / ILLUSION CASTLE
def card_mirror():
    cam_id(); light([-0.4, -0.6, 0.7]); RIMMIX[0] = '#c0a0ff'
    o = Obj()
    WL = 74                                    # waterline
    sky(o, ramp('#06040e', '#d0b8ff', 11, '#2a1a5a'), (48, 40), 34, .14, 60)
    stars(o, 30, 34, '#e0d8ff', WL - 4)
    moon(o, 72, 18, 8)
    ridge(o, WL, 10, '#120c24', 34)
    # real castle on a rock
    rock = mpoly([(14, WL), (20, 64), (32, 60), (64, 60), (76, 64), (82, WL)])
    o.tone(rock, ramp('#06040c', '#6a5a8a', 7), t_pillow(rock, 4) * .6, tex=.3)
    cm = castle(o, 62, ramp('#0e0a1a', '#b0a0d0', 8, '#4a3e6a'), '#ffd070', 34, .72)
    # lake below: mirrored copy of the upper half, tinted + rippled
    up = o.a.copy()
    lake = YY > WL
    rows = np.clip(2 * WL - PY - 4, 0, H - 1)
    shift = np.round(.9 * np.sin(PY * .45)).astype(int)
    cols = np.clip(PX + shift, 0, W - 1)
    refl = up[rows, cols]
    tint = np.array(C('#6a40c0')[:3], float)
    rf = refl[..., :3].astype(float) * .75 + tint * .18
    o.a[lake, :3] = rf[lake].astype(np.uint8)
    # the illusion: reflected castle glows (lit windows → magic purple, ghostly outline)
    mcm = cm[rows, cols] & lake
    o.tone(mcm, ramp('#2a1660', '#f0d8ff', 6, '#8a5ad8'), .6 - .3 * np.clip((YY - WL) / 60, 0, 1), tex=.15)
    for y in range(WL + 2, 144, 4):
        o.fill(mcm & (YY == y), '#4a2a90')
    o.fill(mcm & ~ndimage.binary_erosion(mcm), '#c090ff')
    mag = lake & (refl[..., 0] > 200)
    o.fill(mag, '#ffe0ff')
    glow_add(o, 48, 98, 34, '#a070ff', .3, within=lake)
    # ripple lines on the water
    for y in range(WL + 3, 144, 5):
        o.fill(lake & (YY == y) & (np.sin(XX * .5 + y) > .3), '#8a70d0')
    o.fill(mline([(0, WL), (W, WL)]), '#c0a8ff')
    # mist band at the waterline
    soft_clouds(o, [(10, WL, 6), (30, WL + 1, 5), (64, WL, 6), (86, WL + 1, 5)], ramp('#2a1e4a', '#a090d0', 6), None, .35)
    # white swan gliding on the lake
    sw = Obj()
    body = mpoly([(60, 118), (66, 112), (76, 112), (80, 116), (76, 120), (64, 121)])
    sw.tone(body, 'white', t_sphere(68, 113, 10, 6) * .9 + .1)
    sw.stroke(cubic((64, 114), (60, 108), (66, 102), (62, 98), 14), 2, 1.4, '#ffffff')
    sw.fill(mpoly([(62, 97), (58, 98), (62, 99)], smooth=False), '#f0a020')
    sw.px(63, 98, '#000000')
    sw.fill(mline([(68, 116), (76, 114)]), R['white'][2])
    sw.rim('#c0a0ff', .5, 'tl'); sw.outline('#1a1030'); o.put(sw)
    o.fill(mell(58, 120, 82, 123) & lake, '#4a3a8a')
    sp = Obj()
    for x, y, z in ((30, 90, 1), (60, 86, 2), (40, 104, 1), (20, 100, 1)):
        sparkle(sp, x, y, z, '#ffffff', '#c080ff')
    o.put(sp)
    return finish(o, '#c0a0ff', 34, 8)


# =============================================================== ROYAL BANNER
def card_kingdom():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#ffc070'
    o = Obj()
    ST = ramp('#060406', '#7a6460', 8, '#2a2024')
    o.tone(np.ones((H, W), bool), ST, np.full((H, W), .3), tex=.25)
    for r_, y in enumerate(range(0, 144, 10)):
        o.fill(mrect(0, y, W, y), '#08060a')
        off = (r_ % 2) * 9
        for x in range(off - 18, W, 18):
            blk = mrect(x + 1, y + 1, x + 17, y + 9)
            o.tone(blk, ST, t_pillow(blk, 3) * .5 + .04 * ((x + y) % 3), tex=.3)
            o.fill(mrect(x, y, x, y + 9), '#08060a')
    # torches
    for tx in (14, 82):
        t = Obj(); t.rod((tx, 70), (tx, 56), 2.2, 'wood'); t.tone(mrect(tx - 3, 66, tx + 3, 69), 'dsteel', t_cylh(67.5, 2)); t.outline(); o.put(t)
        glow_add(o, tx, 46, 30, '#ff9a30', .35)
        f = Obj(); flame(f, tx, 56, 12, 3.4, ramp('#8a1a06', '#fff6c0', 7, '#ff8a20'), lean=1); o.put(f)
    glow_add(o, 48, 60, 44, '#ffb050', .2)
    # crossed spears behind the banner
    sp = Obj()
    for p0, p1 in (((8, 130), (84, 14)), ((88, 130), (12, 14))):
        sp.rod(p0, p1, 2.6, 'wood')
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = np.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
        tip = (p1[0] + ux * 10, p1[1] + uy * 10)
        head = mpoly([(p1[0] + nx * 3, p1[1] + ny * 3), tip, (p1[0] - nx * 3, p1[1] - ny * 3), (p1[0] - ux * 2, p1[1] - uy * 2)], smooth=False)
        sp.tone(head, 'steel', t_pillow(head, 1.5) + .15)
        sp.fill(mline([(p1[0] - ux * 2 + nx * 3, p1[1] - uy * 2 + ny * 3), (p1[0] - ux * 2 - nx * 3, p1[1] - uy * 2 - ny * 3)]), R['gold'][3])
    sp.rim('#ffc070', .4, 'tl'); sp.outline(); o.put(sp)
    # banner
    b = Obj()
    rod = mrect(18, 12, 78, 15); b.tone(rod, 'gold', t_cylh(13.5, 2) + .05)
    for x in (18, 78):
        b.tone(mcircle(x, 13.5, 3), 'gold', t_sphere(x - .6, 13, 3.2))
    b.fill(mline([(48, 12), (48, 2)]), R['gold'][2])
    cloth = mpoly([(22, 15), (74, 15), (75, 104), (62, 112), (48, 124), (34, 112), (21, 104)], smooth=False)
    wave = np.sin((XX - 22) * .35) * .5 + .5
    b.tone(cloth, 'blood', (t_cylv(46, 30) * .7 + wave * .25) * .95, tex=.08)
    for x in range(26, 74, 6):
        b.fill(mline([(x, 16), (x + 1, 104)]) & cloth, R['blood'][1])
        b.fill(mline([(x + 2, 16), (x + 3, 104)]) & cloth, R['blood'][4])
    # gold trim border
    tr = cloth & ~ndimage.binary_erosion(cloth, iterations=2)
    b.tone(tr, 'gold', .65)
    # fringe & tassel
    for x in range(22, 76, 2):
        yb = 104 + (8 if abs(x - 48) < 14 else 0) * (1 - abs(x - 48) / 14) * 2.5 if abs(x - 48) < 14 else 104 + (0 if x < 34 or x > 62 else 0)
    tz = Obj()
    tz.fill(mline([(48, 124), (48, 130)]), R['gold'][3])
    tz.tone(mpoly([(46, 130), (50, 130), (52, 138), (44, 138)]), 'gold', .7)
    b.put(tz)
    # embroidered crown emblem
    em = mpoly([(32, 64), (34, 40), (40, 52), (48, 34), (56, 52), (62, 40), (64, 64)], smooth=False)
    b.tone(em, 'gold', t_cylv(46, 18) * .85 + .1)
    cb = mrect(32, 64, 64, 72); b.tone(cb, 'gold', t_cylh(68, 4) * .8 + .1)
    for x, y in ((34, 40), (48, 34), (62, 40)):
        b.tone(mcircle(x, y, 2.2), 'gold', t_sphere(x - .5, y - .5, 2.4))
    for x, rp in ((38, ramp('#060a30', '#c0e0ff', 5, '#3a70f0')), (48, ramp('#03200c', '#a0ffc0', 5, '#20c060')), (58, ramp('#060a30', '#c0e0ff', 5, '#3a70f0'))):
        gem(b, x, 68, 1.8, rp)
    # laurel below emblem
    for sg in (-1, 1):
        for k in range(5):
            x = 48 + sg * (6 + k * 4); y = 84 - k * 2.5
            lp, _ = leaf_poly((x, y), (x + sg * 3, y - 3), 1.6)
            b.tone(mpoly(lp), 'gold', .6)
    b.rim('#ffc070', .5, 'tl')
    b.outline()
    o.put(b)
    return finish(o, '#ffc070', 35, 14)


# =============================================================== DARKNESS
def card_darkness():
    cam_id(); light([0, -0.6, 0.8]); RIMMIX[0] = '#8a5aff'
    o = Obj()
    o.fill(np.ones((H, W), bool), '#030206')
    # swirling void
    d = np.hypot(XX - 48, YY - 68); ang = np.arctan2(YY - 68, XX - 48)
    sw = np.sin(ang * 3 + d * .16)
    DK = ['#030206', '#07040e', '#0c0818', '#120c24', '#1a1232', '#241844']
    t = np.clip((d / 70) * .9 + sw * .18, 0, .999)
    o.a[..., :3] = np.array([C(c)[:3] for c in DK])[(t * len(DK)).astype(int)]
    # shadow tendrils reaching inward from the edges
    tn = Obj()
    for k in range(9):
        a0 = k * 2 * np.pi / 9 + .3
        r0, r1 = 72, 26
        p0 = (48 + r0 * np.cos(a0), 68 + r0 * np.sin(a0) * 1.2)
        p3 = (48 + r1 * np.cos(a0 + .9), 68 + r1 * np.sin(a0 + .9) * 1.2)
        p1 = (48 + 55 * np.cos(a0 + .5), 68 + 55 * np.sin(a0 + .5) * 1.2)
        p2 = (48 + 36 * np.cos(a0 + .2), 68 + 36 * np.sin(a0 + .2) * 1.2)
        tn.stroke(cubic(p0, p1, p2, p3, 30), 6, .6, '#000000')
    tm = tn.mask(); tn = Obj()
    tn.fill(tm, '#010103')
    tn.fill(tm & ~ndimage.binary_erosion(tm) , '#2a1a4a')
    o.put(tn)
    # the last light being swallowed: tiny dying candle at the bottom
    c = Obj()
    wax = mrect(45, 116, 51, 126); c.tone(wax, 'paper', t_cylv(48, 4) * .6)
    c.fill(mell(40, 125, 56, 129), '#1a140c'); c.outline(); o.put(c)
    glow_add(o, 48, 110, 16, '#ff9a40', .3)
    f = Obj(); flame(f, 48, 116, 6, 1.6, ramp('#3a0a06', '#ffd080', 6, '#c05010'), lean=-2); o.put(f)
    sm = Obj(); sm.stroke(cubic((47, 109), (52, 100), (44, 92), (50, 84), 16), 1.2, .4, '#3a2a40'); o.put(sm)
    # glowing eyes deep inside the dark
    e = Obj()
    for ex, sg in ((38, 1), (58, -1)):
        eye = mpoly([(ex - 7, 62 - sg * 2), (ex, 58), (ex + 7, 62 + sg * 2), (ex, 64)])
        e.tone(eye, ramp('#3a0a6a', '#ffffff', 6, '#b070ff'), .3 + t_radial(ex, 61, 7), tex=0)
        e.fill(mell(ex - 1, 58, ex + 1, 64) & eye, '#06020c')
    o.put(e)
    glow_add(o, 38, 61, 12, '#a060ff', .25); glow_add(o, 58, 61, 12, '#a060ff', .25)
    # faint grin
    o.fill(mline(bezier((36, 80), (48, 88), (60, 80), 20)), '#2a1a4a')
    for x in range(40, 58, 3):
        y = 80 + 8 * (1 - ((x - 48) / 12) ** 2) * .9
        o.fill(mpoly([(x, y - 1), (x + 1.5, y - 1), (x + .7, y + 2)], smooth=False), '#4a3a6a')
    # motes
    m = Obj(); rng = np.random.RandomState(36)
    for _ in range(16):
        m.px(rng.randint(10, 86), rng.randint(10, 134), '#5a3a8a')
    o.put(m)
    vignette(o)
    return frame(o)



def _perp(p0, p1):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = max(np.hypot(dx, dy), 1e-6)
    return -dy / L, dx / L


def limb(o, p0, p1, w0, w1, rp, bands=2):
    nx, ny = _perp(p0, p1)
    m = mpoly([(p0[0] + nx * w0, p0[1] + ny * w0), (p1[0] + nx * w1, p1[1] + ny * w1),
               (p1[0] - nx * w1, p1[1] - ny * w1), (p0[0] - nx * w0, p0[1] - ny * w0)], smooth=False)
    m |= mcircle(p0[0], p0[1], w0 * .95) | mcircle(p1[0], p1[1], w1 * .95)
    o.tone(m, rp, t_pillow(m, max(1.2, w0 * .8)) * .95 + .02, tex=.02)
    for t in np.linspace(0, 1, bands + 2)[1:-1]:
        x, y = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t
        o.fill(mline([(x + nx * w0, y + ny * w0), (x - nx * w0, y - ny * w0)]) & m, rp[1])
    return m


def knight_fig(o, j, s=1.0, rim='#ffffff', sword_to=None, plume='#c01818', outline='#06060c'):
    """armoured knight from joint dict; returns Obj"""
    k = Obj()
    ST = ramp('#0a0a14', '#f4f6ff', 9, '#707898')
    DK = ramp('#06060c', '#a0a8c8', 8, '#3e4460')
    f_ = j.get('face', 1)
    def boot(o2, ft, kn, rp):
        dx = ft[0] - kn[0]
        sb = mpoly([(ft[0] - 1.8 * s * f_, ft[1] - 2 * s), (ft[0] + 1.6 * s * f_, ft[1] - 2 * s), (ft[0] + 4.4 * s * f_, ft[1] + 1.2 * s), (ft[0] - 2 * s * f_, ft[1] + 1.4 * s)], smooth=False)
        o2.tone(sb, rp, t_pillow(sb, 1.2 * s) + .05)
    def knee(o2, p, rp):
        o2.tone(mcircle(p[0], p[1], 2.1 * s), rp, t_sphere(p[0] + LIGHT[0] * s, p[1] + LIGHT[1] * s, 2.4 * s))
        o2.px(int(p[0]), int(p[1]), rp[-1])
    # back limbs (darker)
    limb(k, j['lhip'], j['lkn'], 2.3 * s, 1.9 * s, DK); limb(k, j['lkn'], j['lft'], 1.9 * s, 1.5 * s, DK)
    knee(k, j['lkn'], DK); boot(k, j['lft'], j['lkn'], DK)
    limb(k, j['lsh'], j['lel'], 1.8 * s, 1.6 * s, DK, 1); limb(k, j['lel'], j['lha'], 1.6 * s, 1.4 * s, DK, 1)
    knee(k, j['lel'], DK)
    k.tone(mcircle(j['lha'][0], j['lha'][1], 1.7 * s), DK, .55)
    # torso: breastplate tapering to the waist
    n, h = j['neck'], j['hip']
    nx, ny = _perp(n, h)
    m1 = ((n[0] * .6 + h[0] * .4), (n[1] * .6 + h[1] * .4))
    tor = mpoly([(n[0] + nx * 4.6 * s, n[1] + ny * 4.6 * s), (m1[0] + nx * 4.4 * s, m1[1] + ny * 4.4 * s), (h[0] + nx * 3 * s, h[1] + ny * 3 * s),
                 (h[0] - nx * 3 * s, h[1] - ny * 3 * s), (m1[0] - nx * 4.4 * s, m1[1] - ny * 4.4 * s), (n[0] - nx * 4.6 * s, n[1] - ny * 4.6 * s)])
    k.tone(tor, ST, t_sphere(m1[0] + LIGHT[0] * 2.5 * s, m1[1] + LIGHT[1] * 2.5 * s, 5.5 * s, 7 * s) * .95)
    k.fill(mline([n, m1]) & tor, ST[7])
    # faulds (plate skirt) + red tabard flap
    fl = mpoly([(h[0] + nx * 3.4 * s, h[1] + ny * 3.4 * s), (h[0] - nx * 3.4 * s, h[1] - ny * 3.4 * s),
                (h[0] - nx * 4 * s + (h[0] - n[0]) * .18, h[1] - ny * 4 * s + (h[1] - n[1]) * .18),
                (h[0] + nx * 4 * s + (h[0] - n[0]) * .18, h[1] + ny * 4 * s + (h[1] - n[1]) * .18)], smooth=False)
    k.tone(fl, ST, t_pillow(fl, 1.5 * s) * .8)
    tab = mpoly([(h[0] + nx * 1.6 * s, h[1] + ny * 1.6 * s), (h[0] - nx * 1.6 * s, h[1] - ny * 1.6 * s),
                 (h[0] - nx * 1.6 * s + (h[0] - n[0]) * .3, h[1] - ny * 1.6 * s + (h[1] - n[1]) * .3),
                 (h[0] + nx * 1.6 * s + (h[0] - n[0]) * .3, h[1] + ny * 1.6 * s + (h[1] - n[1]) * .3)], smooth=False)
    k.tone(tab, 'blood', t_pillow(tab, 1.2 * s) * .8 + .1)
    k.fill(mline([(h[0] - nx * 3.2 * s, h[1] - ny * 3.2 * s), (h[0] + nx * 3.2 * s, h[1] + ny * 3.2 * s)]), R['gold'][2])
    # front leg
    limb(k, j['rhip'], j['rkn'], 2.3 * s, 1.9 * s, ST); limb(k, j['rkn'], j['rft'], 1.9 * s, 1.5 * s, ST)
    knee(k, j['rkn'], ST); boot(k, j['rft'], j['rkn'], ST)
    # helm + plume
    hd = j['head']
    pl = Obj()
    pts = cubic((hd[0], hd[1] - 3.5 * s), (hd[0] - f_ * 2 * s, hd[1] - 8 * s), (hd[0] - f_ * 6 * s, hd[1] - 8 * s), (hd[0] - f_ * 9 * s, hd[1] - 4 * s), 16)
    pl.stroke(pts, 1.8 * s, .7 * s, '#000000')
    pm = pl.mask(); pl = Obj(); pl.tone(pm, ramp('#2a0202', '#ff7a5a', 6, plume), t_pillow(pm, 1.2) + .1)
    k.put(pl)
    helm = mpoly([(hd[0] - 3.4 * s, hd[1] + 3.6 * s), (hd[0] - 3.6 * s, hd[1] - 1.5 * s), (hd[0] - 2 * s, hd[1] - 4 * s), (hd[0] + 2 * s, hd[1] - 4 * s),
                  (hd[0] + 3.6 * s, hd[1] - 1.5 * s), (hd[0] + 3.4 * s, hd[1] + 3.6 * s)])
    k.tone(helm, ST, t_sphere(hd[0] + LIGHT[0] * 1.5 * s, hd[1] - 1.5 * s, 4 * s, 5 * s) * .95)
    vx0, vx1 = (hd[0] - .5 * s, hd[0] + 3.4 * s) if f_ > 0 else (hd[0] - 3.4 * s, hd[0] + .5 * s)
    k.fill(mrect(vx0, hd[1] - .4 * s, vx1, hd[1] + .3 * s) & helm, '#04040a')
    for i in range(2):
        k.px(int(hd[0] + f_ * (1 + i * 1.2) * s), int(hd[1] + 2 * s), ST[1])
    # sword arm + pauldron
    limb(k, j['rsh'], j['rel'], 1.8 * s, 1.6 * s, ST, 1); limb(k, j['rel'], j['rha'], 1.6 * s, 1.4 * s, ST, 1)
    knee(k, j['rel'], ST)
    pd = mell(j['rsh'][0] - 3.4 * s, j['rsh'][1] - 2.6 * s, j['rsh'][0] + 3.4 * s, j['rsh'][1] + 2.4 * s)
    k.tone(pd, ST, t_sphere(j['rsh'][0] + LIGHT[0] * s, j['rsh'][1] - s, 3.6 * s, 2.8 * s))
    k.fill(pd & ~ndimage.binary_erosion(pd) & (YY > j['rsh'][1]), R['gold'][2])
    if sword_to:
        sword(k, j['rha'], sword_to, 2.2 * s, 3.2 * s, 2.6 * s, 1.1 * s)
    k.tone(mcircle(j['rha'][0], j['rha'][1], 1.7 * s), ST, .5)
    k.rim(rim, .55, 'tl')
    k.outline(outline)
    o.put(k)
    return k


def _j(**kw):
    return kw


# =============================================================== GIANT vs tiny knight
def card_giant():
    cam_id(); light([.6, -0.5, 0.62]); RIMMIX[0] = '#ff8a40'
    o = Obj()
    sky(o, ramp('#060204', '#ff9a50', 11, '#4a1408'), (60, 70), 37, .16, 70)
    ridge(o, 112, 12, '#1a0a08', 37)
    # fires on the horizon
    for x in (12, 26, 80):
        f = Obj(); flame(f, x, 112, 10, 3, ramp('#5a0a04', '#fff0a0', 7, '#ff6a10')); o.put(f)
    glow_add(o, 70, 70, 60, '#ff7030', .3)
    gm = YY >= 116
    o.tone(gm, ramp('#0a0604', '#5a3a24', 7), .25 + .35 * np.clip((YY - 116) / 28, 0, 1), tex=.25)
    # GIANT: huge dark figure towering over the scene
    g = Obj()
    GR = ramp('#040203', '#8a5a48', 8, '#2a1610')
    body = mpoly([(6, 144), (4, 98), (10, 70), (22, 56), (38, 50), (58, 50), (74, 56), (86, 70), (92, 98), (90, 144)])
    g.tone(body, GR, t_pillow(body, 14) * .5, tex=.2)
    # belly / chest muscles
    for c in (((30, 70), (40, 76), (48, 74)), ((66, 70), (56, 76), (48, 74)), ((36, 94), (48, 100), (60, 94))):
        g.fill(mline(bezier(*c, 12)) & body, GR[0])
    # belt with skull
    belt = mpoly([(8, 112), (88, 112), (88, 120), (8, 120)], smooth=False) & body
    g.tone(belt, 'leather', t_cylh(116, 4) * .5)
    sk = mpoly([(44, 110), (52, 110), (53, 116), (50, 120), (46, 120), (43, 116)]); g.tone(sk, 'bone', t_pillow(sk, 2) * .6 + .15)
    # head small and brutish with horns
    head = mpoly([(36, 52), (34, 34), (40, 24), (48, 21), (56, 24), (62, 34), (60, 52), (48, 58)])
    g.tone(head, GR, t_sphere(52, 32, 16, 20) * .6, tex=.2)
    HN = ramp('#0a0604', '#d0c0a0', 6)
    for sg in (-1, 1):
        hp = cubic((48 + sg * 10, 30), (48 + sg * 20, 26), (48 + sg * 22, 14), (48 + sg * 16, 6), 20)
        hm = Obj(); hm.stroke(hp, 3.4, .8, '#000000'); g.tone(hm.mask(), HN, t_pillow(hm.mask(), 1.5) * .8)
    # glowing red eyes and brow
    for ex in (42, 54):
        g.fill(mell(ex - 3, 36, ex + 3, 39), '#ff2a10'); g.fill(mrect(ex - 1, 37, ex + 1, 37), '#ffe080')
    g.fill(mline([(38, 34), (47, 37)]) | mline([(58, 34), (49, 37)]), GR[0])
    # tusks
    for x, sg in ((42, -1), (54, 1)):
        g.tone(mpoly([(x - 1, 48), (x + 1, 48), (x + sg * 1, 42)], smooth=False), 'bone', .7)
    # club raised on the right
    cl = Obj()
    cl.stroke(cubic((80, 90), (86, 70), (88, 40), (82, 12), 30), 5, 9, '#000000')
    cm = cl.mask(); g.tone(cm, 'wood', t_pillow(cm, 3) * .6, tex=.3)
    for x, y in ((84, 24), (80, 16), (86, 34)):
        g.tone(mpoly([(x, y), (x + 4, y - 2), (x + 2, y + 2)], smooth=False), 'dsteel', .6)
    # giant hand on the club
    g.tone(mell(74, 80, 86, 94), GR, t_sphere(80, 84, 7) * .6)
    g.rim('#ff8a40', .7, 'tr')
    g.outline('#020101')
    o.put(g)
    glow_add(o, 48, 37, 14, '#ff3a10', .25)
    # tiny brave knight at the bottom, facing the giant (back view-ish, sword raised)
    knight_fig(o, _j(head=(46, 116), neck=(46, 121), hip=(46, 130), lsh=(42, 122), lel=(39, 127), lha=(38, 131),
                     rsh=(50, 122), rel=(53, 117), rha=(55, 112), lhip=(44, 130), lkn=(42, 135), lft=(41, 141),
                     rhip=(48, 130), rkn=(51, 135), rft=(53, 141), face=1), .8, '#ffc070', (60, 98))
    o.fill(mell(36, 140, 60, 143), '#0a0604')
    return finish(o, '#ff8a40', 37, 20)


# =============================================================== DASH / CHARGE
def card_dash():
    cam_id(); light([-0.4, -0.6, 0.7]); RIMMIX[0] = '#ffc060'
    o = Obj()
    sky(o, ramp('#080406', '#ffc070', 11, '#4a2410'), (40, 60), 38, .14, 70)
    ridge(o, 104, 16, '#1e0e0c', 38)
    gm = YY >= 112
    o.tone(gm, ramp('#0a0604', '#5a3a24', 7), .25 + .35 * np.clip((YY - 112) / 30, 0, 1), tex=.25)
    # cracks with lightning in the ground
    z = Obj()
    for st_, sd in (((30, 112), 1), ((52, 114), 2), ((68, 112), 3)):
        bolt(z, st_, 6, sd, '#fff0a0', '#c06a20', (-3, 4), (2, 5))
    o.put(z)
    glow_add(o, 50, 124, 28, '#ffb040', .3)
    # speed lines
    sp = Obj()
    for y, x0, l in ((40, 8, 26), (50, 4, 30), (60, 10, 22), (70, 6, 28), (80, 12, 20), (90, 6, 18)):
        sp.fill(mrect(x0, y, x0 + l, y), '#ffd890'); sp.fill(mrect(x0 + l + 2, y, x0 + l + 4, y), '#c08040')
    o.put(sp)
    # dust trail
    soft_clouds(o, [(14, 108, 6), (24, 104, 5), (8, 98, 4), (32, 110, 4)], ramp('#2a1a10', '#b08a60', 6), '#ffc070', .5)
    # knight leaping forward (to the right), big
    knight_fig(o, _j(head=(58, 40), neck=(55, 47), hip=(46, 68), lsh=(50, 50), lel=(40, 56), lha=(32, 54),
                     rsh=(60, 50), rel=(70, 42), rha=(78, 34), lhip=(44, 68), lkn=(30, 76), lft=(20, 90),
                     rhip=(48, 68), rkn=(62, 78), rft=(60, 94), face=1), 2.0, '#ffd890', (90, 14))
    glow_add(o, 86, 18, 12, '#fff0c0', .3)
    s2 = Obj(); sparkle(s2, 88, 16, 2); o.put(s2)
    # rocks kicked up
    r = Obj()
    for x, y in ((22, 98), (28, 92), (16, 104), (36, 100)):
        rk = mpoly([(x, y), (x + 3, y - 2), (x + 4, y + 1), (x + 1, y + 3)], smooth=False)
        r.tone(rk, 'stone', .5)
    r.outline(); o.put(r)
    return finish(o, '#ffc060', 38, 18)


# =============================================================== ICE SLIDE
def card_slide():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#c0e8ff'
    o = Obj()
    sky(o, ramp('#040814', '#c8e8ff', 11, '#1a3a5a'), (48, 40), 39, .12, 60)
    stars(o, 30, 39, '#e8f4ff', 60)
    trees(o, [(6, 70, 14), (18, 66, 12), (82, 68, 14), (94, 72, 12)], '#06101a', 39)
    # snowy treetops
    ridge(o, 74, 6, '#0e1a2a', 39)
    # frozen lake (perspective)
    ice = YY >= 74
    IC = ramp('#0a1a2a', '#f0faff', 9, '#6aa0c8')
    o.tone(ice, IC, .35 + .45 * np.clip((YY - 74) / 70, 0, 1), tex=.12)
    for k in range(-6, 8):
        o.fill(mline([(48 + k * 4, 74), (48 + k * 22, 144)]) & ice & ((YY % 3) == 0), IC[5])
    # cracks
    for pts in ([(10, 120), (20, 126), (18, 134), (28, 140)], [(70, 132), (78, 128), (86, 136)], [(40, 138), (46, 132)]):
        o.fill(mline(pts), IC[1]); o.fill(mline([(x + 1, y + 1) for x, y in pts]), IC[8])
    # sliding streak + snow spray
    o.fill(mline([(10, 118), (40, 112)]), '#ffffff'); o.fill(mline([(10, 120), (40, 114)]), IC[6])
    soft_clouds(o, [(30, 112, 4), (24, 108, 3), (36, 108, 3)], ramp('#6a90b0', '#ffffff', 5), None, .6)
    # knight sliding, arms spread for balance, sword in hand
    knight_fig(o, _j(head=(52, 66), neck=(52, 72), hip=(50, 88), lsh=(47, 74), lel=(38, 70), lha=(30, 68),
                     rsh=(57, 74), rel=(66, 70), rha=(74, 64), lhip=(48, 88), lkn=(42, 98), lft=(38, 110),
                     rhip=(52, 88), rkn=(60, 98), rft=(66, 108), face=1), 1.7, '#e0f4ff', (86, 48))
    # reflection on ice
    o.fill(mell(32, 108, 72, 114) & ice, IC[6])
    # snowfall
    f = Obj(); rng = np.random.RandomState(39)
    for _ in range(40):
        f.px(rng.randint(8, 88), rng.randint(8, 136), '#ffffff' if rng.rand() < .6 else '#a0c8e8')
    o.put(f)
    return finish(o, '#c0e8ff', 39, 6)


if __name__ == '__main__':
    todo = sys.argv[1:] or [n[5:] for n in dir() if n.startswith('card_') and n in globals() and globals()[n].__module__ == '__main__']
    for n in todo:
        save(globals()['card_' + n](), n)
        print('built', n)
