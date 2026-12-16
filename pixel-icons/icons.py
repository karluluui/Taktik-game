from engine import *

FONT = dict(
    W=["X...X", "X...X", "X.X.X", "X.X.X", ".X.X."],
    A=[".X.", "X.X", "XXX", "X.X", "X.X"],
    N=["X..X", "XX.X", "X.XX", "X..X", "X..X"],
    T=["XXX", ".X.", ".X.", ".X.", ".X."],
    E=["XXX", "X..", "XX.", "X..", "XXX"],
    D=["XX.", "X.X", "X.X", "X.X", "XX."],
)


def coin_flat(o, x, y, w=6):
    m = mell(x, y, x + w, y + 3)
    o.fill(m, R['gold'][3])
    o.fill(m & (YY == y + 1) & (XX > x + 1) & (XX < x + w - 1), R['gold'][4])
    o.fill(m & (YY == y + 3), R['gold'][1])
    o.fill(m & (YY == y + 2) & ((XX == x) | (XX == x + w)), R['gold'][2])


def coin_up(o, x, y, r=3):
    m = mcircle(x, y, r + .5)
    o.fill(m, R['gold'][2])
    o.fill(mcircle(x - .5, y - .5, r - .5), R['gold'][3])
    o.fill(mcircle(x, y, r - 1.2) & ~mcircle(x, y, r - 2.2), R['gold'][1])
    o.px(int(x - r / 2), int(y - r / 2), R['gold'][4])


def coin_pile(o, cx, cy, coins):
    for dx, dy, kind in coins:
        if kind == 'f':
            coin_flat(o, cx + dx, cy + dy)
        else:
            coin_up(o, cx + dx, cy + dy)


def gem(o, x, y, ramp, s=3):
    p = R[ramp]
    m = mpoly([(x, y - s), (x + s, y), (x, y + s), (x - s, y)])
    o.fill(m, p[2])
    o.fill(m & (XX < x) & (YY < y + 1), p[3])
    o.fill(m & (XX >= x) & (YY > y), p[1])
    o.px(x - 1, y - 1, p[4])


# 1 ---------------------------------------------------------------- skull
def i_skull():
    sc = card('#8a3cc8')
    P = R['purple']
    w = Obj()
    for bx, ph in ((9, 0), (55, 2), (13, 4), (51, 1)):
        for y in range(10, 56):
            x = int(round(bx + 2.2 * math.sin(y / 4.2 + ph)))
            if (y + ph * 3) % 11 < 7:
                w.px(x, y, P[2] if (y % 5) else P[3])
    for x, y in ((18, 8), (46, 10), (8, 30), (57, 40), (20, 55), (44, 56)):
        w.px(x, y, P[3])
    sc.put(w)
    shadow(sc, 18, 50, 46, 56, mix('#1c1a2e', '#8a3cc8', .45))
    o = Obj()
    cran = mell(15, 8, 49, 42)
    jaw = mpoly([(20, 31), (44, 31), (43, 42), (39, 48), (25, 48), (21, 42)])
    o.tone(jaw, 'bone', t_pillow(jaw, 4))
    o.tone(cran, 'bone', t_sphere(30, 22, 19, 19))
    # temples
    o.fill(mpoly([(15, 30), (19, 29), (21, 36), (17, 36)]) & cran, R['bone'][1])
    o.fill(mpoly([(49, 30), (45, 29), (43, 36), (47, 36)]) & cran, R['bone'][1])
    # cheek shadow under eyes
    o.fill(mline([(20, 34), (24, 36)]) | mline([(44, 34), (40, 36)]), R['bone'][2])
    # teeth
    teeth = mrect(24, 40, 40, 46)
    o.fill(teeth, R['bone'][3])
    o.fill(mrect(24, 40, 40, 40), R['bone'][4])
    o.fill(mrect(24, 43, 40, 43), R['bone'][1])
    for x in (27, 30, 33, 36, 39):
        o.fill(mrect(x, 40, x, 46), R['bone'][1])
    o.fill(mrect(24, 46, 40, 46), R['bone'][2])
    # sockets
    for x0 in (20, 34):
        s = mell(x0, 21, x0 + 10, 32)
        o.fill(s, '#1a0f24')
        o.fill(mell(x0 + 2, 23, x0 + 8, 30), P[1])
        o.fill(mell(x0 + 3, 24, x0 + 7, 29), P[2])
        o.fill(mrect(x0 + 4, 25, x0 + 6, 28), P[3])
        o.fill(mrect(x0 + 4, 26, x0 + 5, 27), P[4])
        o.fill(mrect(x0 + 1, 21, x0 + 9, 21) & s, R['bone'][1])
    # nose
    o.fill(mpoly([(32, 32), (29, 38), (35, 38)]), '#1a0f24')
    o.px(32, 37, R['bone'][1])
    # crack
    o.pts([(39, 10), (38, 11), (38, 12), (37, 13), (38, 14), (38, 15), (39, 16)], R['bone'][1])
    o.pts([(40, 10), (39, 13), (39, 15)], R['bone'][4])
    # highlight
    o.pts([(22, 13), (23, 12), (24, 12), (21, 14)], R['bone'][4])
    o.outline()
    sc.put(o)
    return sc


# 2 ---------------------------------------------------------------- turtle
def i_turtle():
    sc = card('#58a03c')
    shadow(sc, 8, 47, 56, 56)
    o = Obj()
    legs = [((15, 40), (22, 40), (22, 51), (14, 51)), ((39, 40), (46, 40), (47, 51), (39, 51))]
    far = [((24, 42), (30, 42), (30, 49), (24, 49)), ((32, 42), (37, 42), (37, 49), (32, 49))]
    for p in far:
        m = mpoly(p); o.tone(m, 'moss', t_pillow(m, 2) * .8)
    for p in legs:
        m = mpoly(p); o.tone(m, 'moss', t_pillow(m, 3))
        o.fill(m & (YY == 51), R['moss'][1])
    o.fill(mpoly([(9, 43), (15, 39), (15, 44)]), R['moss'][2])
    neck = mpoly([(40, 36), (48, 29), (53, 36), (45, 43)])
    o.tone(neck, 'moss', t_pillow(neck, 3))
    head = mell(45, 24, 59, 37)
    o.tone(head, 'moss', t_sphere(51, 30, 7, 7))
    o.fill(mrect(53, 29, 54, 30), OUT); o.px(53, 29, '#ffffff')
    o.fill(mrect(52, 34, 57, 34), R['moss'][1])
    o.px(56, 32, R['moss'][1])
    # shell
    dome = mell(10, 12, 50, 56) & (YY <= 40)
    o.tone(dome, 'green', t_sphere(28, 38, 21, 26))
    # scutes
    sc_l = Obj()
    hexes = [(30, 27, 7), (18, 33, 6), (42, 33, 6), (23, 17, 6), (37, 17, 6)]
    for hx, hy, r in hexes:
        pts = [(hx + r * math.cos(a), hy + r * 0.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
        im = Image.new('L', (S, S), 0); ImageDraw.Draw(im).polygon(pts, outline=1)
        edge = (np.array(im) > 0) & dome
        sc_l.fill(edge, R['green'][1])
        hl = mpoly(pts) & dome & ~edge
        hl2 = hl & ~np.roll(hl, -1, 0) | hl & ~np.roll(hl, 1, 1)
        # light inner rim (top-left)
        rim = hl & (~np.roll(hl, 1, 0) | ~np.roll(hl, 1, 1))
        sc_l.fill(rim, R['green'][4] if hy < 25 else R['green'][3])
    o.put(sc_l)
    rim = mpoly([(9, 39), (51, 39), (52, 43), (8, 43)])
    o.fill(rim, R['moss'][3])
    o.fill(rim & (YY >= 42), R['moss'][2])
    o.fill(rim & (YY == 39), R['moss'][4])
    for x in range(14, 50, 7):
        o.fill(mrect(x, 40, x, 43), R['moss'][1])
    o.outline()
    sc.put(o)
    return sc


# 3 ---------------------------------------------------------------- mushroom
def i_mushroom():
    sc = card('#d0402e')
    shadow(sc, 14, 50, 50, 58)
    g = Obj()
    for x, h in ((12, 5), (15, 7), (18, 4), (44, 4), (47, 6), (51, 3), (8, 3)):
        g.fill(mline([(x, 56), (x + 1, 56 - h)]), R['green'][3])
        g.px(x + 1, 56 - h, R['green'][4])
    sc.put(g)
    o = Obj()
    stem = mpoly([(26, 33), (38, 33), (38, 47), (42, 55), (22, 55), (26, 47)])
    o.tone(stem, 'bone', t_cylv(31, 10))
    o.fill(stem & (YY == 55), R['bone'][1])
    skirt = mpoly([(24, 39), (40, 39), (42, 43), (22, 43)])
    o.tone(skirt, 'bone', t_cylv(31, 11) + .1)
    o.fill(skirt & (YY == 43), R['bone'][2])
    gills = mpoly([(11, 31), (53, 31), (48, 36), (16, 36)])
    o.fill(gills, R['paper'][2])
    for x in range(14, 52, 3):
        o.fill(gills & (XX == x) & (YY > 32), R['paper'][1])
    o.fill(gills & (YY == 31), R['paper'][3])
    cap = mell(9, 7, 55, 49) & (YY <= 31)
    o.tone(cap, 'red', t_sphere(30, 29, 24, 23) * .82)
    for x, y, r in ((21, 15, 3.5), (34, 12, 3.2), (45, 21, 3.5), (28, 24, 2.5), (15, 26, 2.5), (40, 28, 2), (47, 13, 1.6), (12, 20, 1.5)):
        m = mcircle(x, y, r) & cap
        o.tone(m, 'white', t_sphere(x, y, r + .5) * 1.1, lo=2)
    o.outline()
    sc.put(o)
    c = Obj()
    c.fill(mline([(50, 56), (51, 51), (50, 48)]), R['green'][2])
    for lx, ly in ((47, 44), (52, 44), (47, 48), (52, 48)):
        m = mcircle(lx, ly, 2.6); c.tone(m, 'green', t_sphere(lx, ly, 3) + .1)
    c.px(49, 46, R['green'][1]); c.px(50, 46, R['green'][1])
    c.outline()
    sc.put(c)
    s = Obj()
    sparkle(s, 10, 11, 2); sparkle(s, 55, 37, 1); sparkle(s, 52, 8, 1)
    sc.put(s)
    return sc


# 4 ---------------------------------------------------------------- dragon eye + hoard
def i_dragon():
    sc = card('#e07020', (32, 34))
    o = Obj()
    mound = mpoly([(5, 60), (9, 50), (19, 42), (32, 39), (45, 42), (55, 50), (59, 60)]) & mrect(4, 4, 59, 59)
    o.tone(mound, 'gold', t_pillow(mound, 6))
    coins = [(18, 42, 'f'), (28, 39, 'f'), (37, 40, 'f'), (10, 49, 'f'), (45, 46, 'f'), (23, 47, 'f'), (33, 45, 'f'),
             (50, 52, 'f'), (14, 54, 'f'), (40, 52, 'f'), (27, 54, 'f'), (6, 56, 'f'), (52, 57, 'f')]
    for x, y, k in coins:
        coin_flat(o, x, y)
    coin_up(o, 20, 50, 3); coin_up(o, 44, 50, 3); coin_up(o, 33, 52, 3)
    gem(o, 13, 47, 'red', 3); gem(o, 49, 43, 'blue', 2); gem(o, 38, 56, 'emerald', 2)
    o.outline(R['gold'][0])
    sc.put(o)
    e = Obj()
    cx, cy = 32, 19
    def lens(h, hw):
        u = (XX + .5 - cx) / hw
        return (np.abs(YY + .5 - cy) <= h * (1 - u * u)) & (np.abs(u) < 1)
    outer = lens(13, 26)
    e.tone(outer, 'red', t_pillow(outer, 4) * .7)
    # scales
    for yy in range(8, 32, 3):
        for xx in range(6 + (yy % 2) * 2, 60, 4):
            if outer[yy, xx]:
                e.px(xx, yy, R['red'][0])
    eye = lens(9, 20)
    tr = t_radial(cx, cy, 12)
    e.tone(eye, 'flame', 0.15 + tr * 1.0)
    e.fill(eye & (np.hypot(XX + .5 - cx, YY + .5 - cy) > 10.5), R['flame'][1])
    # pupil
    u = (YY + .5 - cy) / 9
    pupil = (np.abs(XX + .5 - cx) <= 1.9 * (1 - u * u) + .2) & eye
    e.fill(pupil, OUT)
    # lid shadow
    lid = eye & ~np.roll(eye, 1, 0)
    lid |= np.roll(lid, 1, 0) & eye
    e.fill(lid, R['flame'][0])
    e.fill(mrect(27, 14, 28, 15) & eye, '#ffffff'); e.px(29, 14, R['flame'][4])
    e.outline()
    sc.put(e)
    s = Obj()
    sparkle(s, 9, 40, 1); sparkle(s, 56, 37, 2); sparkle(s, 30, 46, 1)
    sc.put(s)
    return sc


# 5 ---------------------------------------------------------------- wanted poster
def i_wanted():
    sc = card('#b07838')
    o = Obj()
    paper = mpoly([(14, 9), (49, 8), (50, 29), (48, 31), (50, 33), (49, 56), (41, 57), (38, 55), (35, 57), (15, 56), (14, 40), (16, 38), (14, 36)])
    o.tone(paper, 'paper', t_pillow(paper, 3, amb=.35) * .9 + .12)
    for x, y in ((18, 50), (19, 50), (44, 14), (46, 44), (20, 22), (45, 26), (17, 33)):
        o.px(x, y, R['paper'][2])
    # curled corner
    o.fill(mpoly([(15, 50), (21, 56), (15, 56)]), R['paper'][1])
    o.fill(mpoly([(15, 50), (21, 56), (21, 51)]), R['paper'][4])
    text(o, 19, 12, "WANTED", '#5a2418', FONT)
    o.fill(mrect(18, 18, 46, 18), R['paper'][1])
    # portrait
    o.fill(mrect(21, 21, 43, 38), R['paper'][2])
    o.fill(mrect(22, 22, 42, 37), R['paper'][3])
    sk = Obj()
    cran = mell(26, 22, 38, 33); jaw = mrect(28, 30, 36, 35)
    sk.tone(jaw | cran, 'bone', t_sphere(31, 27, 8, 8))
    sk.fill(mrect(28, 26, 30, 28), '#2a1a22'); sk.fill(mrect(34, 26, 36, 28), '#2a1a22')
    sk.px(32, 30, '#2a1a22')
    for x in (29, 31, 33, 35):
        sk.fill(mrect(x, 33, x, 35), R['bone'][1])
    sk.outline('#2a1a22')
    o.put(sk)
    for y, x1 in ((41, 45), (44, 40), (47, 43)):
        o.fill(mrect(19, y, x1, y), R['paper'][1])
        o.fill(mrect(19, y, x1, y) & (XX % 5 == 0), R['paper'][3])
    o.outline('#1e140e')
    sc.put(o)
    c = Obj()
    coin_up(c, 41, 51, 3); coin_up(c, 46, 49, 3)
    c.outline(R['gold'][0])
    sc.put(c)
    n = Obj()
    n.fill(mcircle(32, 10, 2), R['steel'][2]); n.px(31, 9, R['steel'][4]); n.px(32, 11, R['steel'][1])
    n.outline()
    sc.put(n)
    return sc


# 6 ---------------------------------------------------------------- feather
def i_feather():
    sc = card('#5aa8e0')
    wl = Obj()
    for x0, y, l in ((6, 40, 6), (8, 45, 9), (5, 50, 5), (44, 50, 8), (48, 54, 6)):
        wl.fill(mrect(x0, y, x0 + l, y), R['blue'][3]); wl.px(x0 + l, y, R['blue'][4])
    sc.put(wl)
    o = Obj()
    p0, p1, p2 = (13, 57), (26, 26), (52, 8)
    path = bezier(p0, p1, p2, 60)
    left, right = [], []
    for i in range(len(path) - 1):
        t = i / (len(path) - 1)
        (x, y), (x2, y2) = path[i], path[i + 1]
        dx, dy = x2 - x, y2 - y; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
        if t < 0.16:
            hw = 0
        else:
            u = (t - 0.16) / 0.84
            hw = 9.5 * math.sin(math.pi * min(1, u ** 0.75)) ** 0.8
        left.append((x + nx * hw * 1.0, y + ny * hw * 1.0)); right.append((x - nx * hw * .85, y - ny * hw * .85))
    lv = mpoly([path[0]] + left + [path[-1]] + path[::-1])
    rv = mpoly([path[0]] + right + [path[-1]] + path[::-1])
    o.fill(rv, R['white'][3]); o.fill(lv, R['white'][2])
    # barbs
    for i in range(12, 58, 4):
        x, y = path[i]
        tipL = left[min(i + 3, len(left) - 1)]; tipR = right[min(i + 3, len(right) - 1)]
        o.fill(mline([(x, y), tipL]) & lv, R['white'][1])
        o.fill(mline([(x, y), tipR]) & rv, R['white'][2])
    # edge highlights on right (lit) side
    rim = rv & ~np.roll(rv, 1, 1)
    o.fill(rim & rv, R['white'][4])
    rimt = rv & ~np.roll(rv, 1, 0)
    o.fill(rimt, R['white'][4])
    # notches
    for i in (24, 40):
        x, y = right[i]; o.clear(mcircle(x, y, 1.6))
    x, y = left[33]; o.clear(mcircle(x, y, 1.6))
    sh = mline([(int(a), int(b)) for a, b in path])
    o.fill(sh, R['white'][4])
    o.fill(sh & (YY > 46), R['paper'][3])
    o.outline('#1a1c34')
    sc.put(o)
    return sc


# 7 ---------------------------------------------------------------- money bag
def i_bag():
    sc = card('#d09838')
    shadow(sc, 10, 51, 58, 58)
    o = Obj()
    body = mell(13, 21, 51, 56) | mpoly([(24, 23), (40, 23), (45, 30), (19, 30)])
    o.tone(body, 'leather', t_sphere(30, 38, 20, 18))
    o.fill(mline([(21, 30), (17, 40), (18, 48)]), R['leather'][1])
    o.fill(mline([(43, 31), (46, 40)]), R['leather'][1])
    neck = mpoly([(26, 16), (38, 16), (36, 22), (28, 22)])
    o.tone(neck, 'leather', t_cylv(31, 6))
    flap = mpoly([(20, 7), (25, 11), (29, 7), (33, 11), (37, 7), (42, 11), (44, 8), (40, 17), (24, 17)])
    o.tone(flap, 'leather', t_pillow(flap, 3))
    o.fill(flap & (YY == 16), R['leather'][1])
    rope = mrect(25, 17, 39, 20)
    o.tone(rope, 'gold', t_cylh(18.5, 2.5))
    for x in range(26, 40, 3):
        o.px(x, 19, R['gold'][1]); o.px(x + 1, 18, R['gold'][1])
    o.fill(mline([(38, 20), (41, 26)], 2), R['gold'][2]); o.px(41, 27, R['gold'][1]); o.px(40, 21, R['gold'][4])
    em = mcircle(32, 39, 6.5)
    o.tone(em, 'gold', t_sphere(32, 39, 7))
    o.fill(mcircle(32, 39, 5) & ~mcircle(32, 39, 4), R['gold'][1])
    o.fill(mpoly([(32, 35), (35, 39), (32, 43), (29, 39)]), R['gold'][1])
    o.fill(mpoly([(32, 36), (34, 39), (32, 42), (30, 39)]), R['gold'][4])
    o.outline()
    sc.put(o)
    c = Obj()
    for k, y in enumerate((53, 51, 49, 47)):
        coin_flat(c, 49 - (k % 2), y)
    coin_flat(c, 8, 53); coin_up(c, 13, 51, 3)
    c.outline(R['gold'][0])
    sc.put(c)
    return sc


# 8 ---------------------------------------------------------------- scales
def i_scales():
    sc = card('#c89030', (32, 30))
    o = Obj()
    base = mpoly([(22, 56), (42, 56), (38, 50), (26, 50)])
    o.tone(base, 'gold', t_pillow(base, 3))
    o.tone(mrect(19, 55, 45, 57), 'gold', t_cylh(56, 2))
    o.tone(mrect(30, 15, 33, 50), 'gold', t_cylv(32, 2.5))
    o.tone(mell(28, 31, 35, 36), 'gold', t_sphere(31.5, 33.5, 4))
    o.tone(mrect(11, 15, 52, 17), 'gold', t_cylh(16, 2))
    for x in (11, 52):
        o.tone(mcircle(x + .5, 16.5, 2.4), 'gold', t_sphere(x + .5, 16.5, 2.5))
    o.tone(mcircle(32, 11.5, 3.2), 'gold', t_sphere(32, 11.5, 3.4))
    o.px(31, 10, R['gold'][4])
    for x in (11, 52):
        o.fill(mline([(x, 18), (x - 6, 35)]) | mline([(x + 1, 18), (x + 7, 35)]), R['gold'][1])
    for x0 in (4, 45):
        pan = mell(x0, 30, x0 + 15, 41) & (YY >= 35)
        o.tone(pan, 'gold', t_sphere(x0 + 7, 35, 8, 6))
        o.fill(mrect(x0, 35, x0 + 15, 35), R['gold'][4])
    o.outline()
    sc.put(o)
    p = Obj()
    bot = mell(6, 24, 16, 35)
    p.tone(bot, 'purple', t_sphere(10, 28, 6))
    p.fill(bot & (YY >= 31), R['purple'][2])
    p.tone(mrect(9, 20, 12, 24), 'white', t_cylv(10, 2.5) * .9)
    p.tone(mrect(9, 18, 12, 19), 'wood', t_cylv(10, 2.5))
    p.px(8, 27, '#ffffff'); p.px(8, 28, R['purple'][4])
    p.px(11, 29, R['purple'][4]); p.px(13, 31, R['purple'][4])
    p.outline()
    sc.put(p)
    c = Obj()
    for x, y in ((47, 31), (53, 31), (50, 29), (49, 27)):
        coin_flat(c, x, y, 5)
    c.outline(R['gold'][0])
    sc.put(c)
    return sc


# 9 ---------------------------------------------------------------- owl
def i_owl():
    sc = card('#4a68c0', (32, 30))
    st = Obj()
    for x, y in ((9, 9), (52, 12), (12, 34), (55, 30), (7, 20), (47, 6), (57, 22)):
        st.px(x, y, '#cfd8ff')
    sparkle(st, 53, 40, 1, '#ffffff', '#8aa0e0'); sparkle(st, 10, 44, 1, '#ffffff', '#8aa0e0')
    sc.put(st)
    br = Obj()
    branch = mpoly([(4, 50), (59, 47), (59, 52), (4, 55)])
    br.tone(branch, 'wood', t_pillow(branch, 2))
    br.fill(mline([(10, 51), (16, 51)]) | mline([(40, 50), (48, 50)]), R['wood'][1])
    lf = mpoly(leaf_poly((52, 48), (58, 42), 2)[0]); br.fill(lf, R['green'][3])
    br.outline()
    sc.put(br)
    o = Obj()
    body = mell(17, 14, 47, 52)
    o.tone(body, 'owl', t_sphere(30, 30, 16, 20))
    o.fill(mpoly([(18, 10), (25, 18), (18, 22)]), R['owl'][2])
    o.fill(mpoly([(46, 10), (39, 18), (46, 22)]), R['owl'][1])
    o.px(19, 12, R['owl'][3])
    for x0, d in ((14, 0), (40, 1)):
        wg = mell(x0, 24, x0 + 10, 50)
        o.tone(wg, 'owl', t_sphere(x0 + 4, 34, 6, 14) * .8)
        for y in range(32, 50, 4):
            o.fill(mline([(x0 + 2, y), (x0 + 8, y + 2)]) & wg, R['owl'][0 + d])
    belly = mell(24, 31, 40, 50)
    o.fill(belly, R['owl'][3])
    for y in (35, 40, 45):
        for x in range(26, 39, 4):
            o.pts([(x, y), (x + 1, y + 1), (x + 2, y)], R['owl'][1])
    for x0 in (18, 31):
        o.fill(mell(x0, 15, x0 + 15, 31), R['owl'][4])
    o.fill(mline([(25, 16), (32, 21), (39, 16)]), R['owl'][2])
    for x0 in (20, 34):
        o.fill(mell(x0, 18, x0 + 10, 28), R['gold'][1])
        o.fill(mell(x0 + 1, 19, x0 + 9, 27), R['gold'][3])
        o.fill(mell(x0 + 1, 19, x0 + 6, 23), R['gold'][4])
        o.fill(mell(x0 + 3, 21, x0 + 7, 25), OUT)
        o.px(x0 + 4, 22, '#ffffff')
    o.fill(mpoly([(30, 26), (34, 26), (32, 31)]), R['gold'][2]); o.px(31, 26, R['gold'][4])
    o.outline()
    for x in (26, 28, 36, 38):
        o.fill(mrect(x, 50, x, 52), R['gold'][2])
    sc.put(o)
    return sc


# 10 --------------------------------------------------------------- books + candle
def book(o, x0, y0, x1, y1, ramp):
    m = mrect(x0, y0, x1, y1)
    o.tone(m, ramp, t_cylh((y0 + y1) / 2, (y1 - y0) / 2 + 1))
    for bx in (x0 + 3, x1 - 4):
        o.tone(mrect(bx, y0, bx + 1, y1), 'gold', t_cylh((y0 + y1) / 2, (y1 - y0) / 2 + 1))
    lx = (x0 + x1) // 2
    o.fill(mrect(lx - 5, y0 + 2, lx + 5, y1 - 2), R['gold'][1])
    o.fill(mrect(lx - 4, y0 + 3, lx + 4, y1 - 3), R['paper'][3])
    o.fill(mrect(lx - 3, y0 + 4, lx + 2, y0 + 4), R['paper'][1])
    o.fill(mrect(x0, y1, x1, y1), R[ramp][0])


def i_books():
    sc = card('#e0a040', (47, 20))
    shadow(sc, 6, 52, 60, 58)
    o = Obj()
    book(o, 7, 46, 41, 54, 'red')
    book(o, 11, 38, 39, 46, 'blue')
    book(o, 9, 30, 36, 38, 'green')
    o.outline()
    sc.put(o)
    c = Obj()
    c.tone(mell(40, 50, 58, 56), 'gold', t_sphere(49, 52, 9, 4))
    c.fill(mrect(41, 55, 57, 55) & mell(40, 50, 58, 56), R['gold'][1])
    wax = mrect(45, 27, 52, 52)
    c.tone(wax, 'paper', t_cylv(48, 5) * .95 + .12)
    c.fill(mell(45, 26, 52, 29), R['paper'][3]); c.fill(mell(46, 27, 51, 28), R['paper'][2])
    c.fill(mrect(46, 29, 46, 35) | mrect(47, 29, 47, 31) | mrect(51, 29, 51, 33), R['paper'][4])
    c.px(46, 36, R['paper'][3])
    c.fill(mrect(48, 23, 48, 26), OUT)
    c.outline()
    sc.put(c)
    f = Obj()
    flame = mell(45, 14, 52, 24) | mpoly([(48.5, 8), (45.5, 17), (51.5, 17)])
    f.tone(flame, 'flame', 0.35 + t_radial(48.5, 21, 9) * 1.0)
    f.fill(mrect(48, 21, 49, 23), R['blue'][3])
    sc.put(f)
    s = Obj()
    sparkle(s, 40, 14, 1); sparkle(s, 56, 10, 1); s.px(42, 22, '#fff6c0'); s.px(55, 18, '#ffc83c')
    sc.put(s)
    return sc


# 11 --------------------------------------------------------------- signpost
def i_sign():
    sc = card('#3ca098')
    o = Obj()
    mound = mell(10, 49, 54, 64) & (YY <= 57)
    o.tone(mound, 'green', t_pillow(mound, 3))
    for x, h in ((14, 3), (18, 4), (42, 3), (47, 4), (50, 2)):
        o.fill(mline([(x, 51), (x, 51 - h)]), R['green'][3])
    o.tone(mell(38, 52, 44, 56), 'stone', t_sphere(40, 53, 3)); o.tone(mell(19, 53, 23, 56), 'stone', t_sphere(20, 54, 2.5))
    o.outline()
    sc.put(o)
    p = Obj()
    post = mrect(29, 12, 34, 54)
    p.tone(post, 'wood', t_cylv(31, 4))
    p.fill(mpoly([(28, 12), (31.5, 8), (35, 12)]), R['wood'][3]); p.px(32, 10, R['wood'][2]); p.px(33, 11, R['wood'][2])
    for y in (30, 42):
        p.fill(mrect(30, y, 31, y), R['wood'][1])
    p.outline()
    sc.put(p)
    for pts, shift in (([(19, 15), (48, 15), (55, 20.5), (48, 26), (19, 26)], 0),
                       ([(45, 30), (16, 30), (9, 35.5), (16, 41), (45, 41)], 1)):
        b = Obj()
        m = mpoly(pts)
        b.tone(m, 'wood', t_pillow(m, 2) - .08 * shift)
        y0 = int(pts[0][1])
        for yy, x0, x1 in ((y0 + 3, 22 - shift * 8, 34 - shift * 8), (y0 + 7, 30 - shift * 10, 46 - shift * 10)):
            b.fill(mrect(x0, yy, x1, yy) & m, R['wood'][1])
            b.px(x1 + 1, yy - 1, R['wood'][3])
        for nx in (23 - shift * 6, 42 - shift * 6):
            b.px(nx, y0 + 5, R['steel'][3]); b.px(nx, y0 + 6, R['steel'][1])
        b.outline()
        sc.put(b)
    return sc


# 12 --------------------------------------------------------------- chest
def i_chest():
    sc = card('#e0a030', (32, 28))
    o = Obj()
    body = mrect(11, 31, 53, 53)
    o.tone(body, 'wood', t_pillow(body, 3) * .95)
    for y in (37, 43, 48):
        o.fill(mrect(12, y, 52, y), R['wood'][1])
        o.fill(mrect(12, y + 1, 52, y + 1), R['wood'][3])
    lid = mell(11, 14, 53, 46) & (YY <= 30)
    o.tone(lid, 'wood', t_cylh(30, 16))
    o.fill(mrect(11, 30, 53, 30), R['wood'][0])
    o.fill(mrect(11, 29, 53, 29) & lid, R['wood'][1])
    for x0 in (15, 46):
        band = mrect(x0, 10, x0 + 3, 53) & (lid | body)
        o.tone(band & lid, 'gold', t_cylh(30, 16) * .95)
        o.tone(band & body, 'gold', t_cylv(x0 + 1.5, 2.5) * .9)
        for y in (34, 40, 46, 51):
            o.px(x0 + 1, y, R['gold'][4]); o.px(x0 + 2, y + 1, R['gold'][1])
    o.tone(mrect(11, 51, 53, 53), 'gold', t_cylh(52, 2))
    plate = mrect(28, 26, 36, 37)
    o.tone(plate, 'gold', t_pillow(plate, 2))
    o.fill(mrect(31, 29, 33, 31), OUT); o.fill(mrect(32, 32, 32, 34), OUT)
    o.outline()
    sc.put(o)
    c = Obj()
    for x, y in ((5, 54), (11, 55), (7, 51), (47, 55), (53, 54), (50, 51)):
        coin_flat(c, x, y)
    coin_up(c, 17, 54, 3); gem(c, 44, 55, 'red', 2)
    c.outline(R['gold'][0])
    sc.put(c)
    s = Obj()
    sparkle(s, 10, 12, 2); sparkle(s, 54, 9, 1); sparkle(s, 57, 26, 1)
    sc.put(s)
    return sc


# 13 --------------------------------------------------------------- orb + arrow
def i_orb():
    sc = card('#c0283c')
    a = Obj()
    a.rod((11, 53), (50, 14), 2.6, 'wood')
    a.outline()
    sc.put(a)
    o = Obj()
    orb = mcircle(32, 32, 15)
    o.tone(orb, 'red', t_sphere(30, 30, 16))
    o.fill(mcircle(32, 32, 15) & ~mcircle(31, 31, 13.6) & (XX + YY > 66), R['red'][0])
    for pts in ([(32, 32), (37, 37), (38, 42), (42, 45)], [(32, 32), (26, 36), (22, 35)], [(32, 32), (36, 27), (41, 26)], [(32, 32), (30, 25), (26, 22)]):
        o.fill(mline(pts) & orb, '#ffd070')
    o.fill(mcircle(32, 32, 1.8), '#fff6c0')
    o.fill(mell(22, 21, 28, 25), R['red'][4]); o.fill(mrect(23, 22, 24, 22), '#ffffff')
    o.outline()
    sc.put(o)
    b = Obj()
    b.rod((44, 20), (50, 14), 2.6, 'wood')
    head = mpoly([(57, 6), (47, 11), (52, 16)])
    b.tone(head, 'steel', t_pillow(head, 2) + .05)
    b.fill(mline([(56, 7), (50, 13)]), R['steel'][4])
    for pts in ([(15, 47), (9, 46), (6, 50), (12, 51)], [(17, 49), (18, 55), (14, 58), (13, 52)]):
        m = mpoly(pts); b.tone(m, 'white', t_pillow(m, 2) + .05)
    b.rod((9, 55), (18, 46), 2.2, 'wood')
    b.outline()
    sc.put(b)
    s = Obj()
    sparkle(s, 12, 14, 2, '#ffd8c8', '#e5543c'); sparkle(s, 52, 48, 1, '#ffd8c8', '#e5543c')
    sc.put(s)
    return sc


# 14 --------------------------------------------------------------- heart
def i_heart():
    sc = card('#e04a6a', (32, 26))
    p = Obj()
    top = mrect(17, 44, 47, 47); col = mrect(22, 48, 42, 53); base = mrect(15, 54, 49, 57)
    p.tone(top, 'stone', t_pillow(top, 2) + .1)
    p.tone(col, 'stone', t_cylv(31, 11))
    for x in (26, 31, 36):
        p.fill(mrect(x, 49, x, 52), R['stone'][1])
    p.tone(base, 'stone', t_pillow(base, 2) + .05)
    p.fill(mrect(18, 44, 46, 44), mix(R['stone'][4], '#e04a6a', .4))
    p.outline()
    sc.put(p)
    o = Obj()
    heart = mcircle(24, 18, 8.5) | mcircle(40, 18, 8.5) | mpoly([(15.6, 21), (48.4, 21), (32, 40)])
    ang = np.arctan2(YY + .5 - 23, XX + .5 - 32)
    sector = np.floor((ang + math.pi) / (2 * math.pi / 10))
    sa = (sector + .5) * (2 * math.pi / 10) - math.pi
    t = lit(np.cos(sa) * .75, np.sin(sa) * .75, np.full_like(sa, .66), .12)
    o.tone(heart, 'red', t)
    inner = mcircle(26, 20, 4) | mcircle(38, 20, 4) | mpoly([(22, 22), (42, 22), (32, 31)])
    o.fill(inner, R['red'][3])
    o.fill(inner & (YY < 19) & (XX < 32), R['red'][4])
    o.pts([(20, 13), (21, 12), (22, 12), (19, 14), (19, 15)], '#ffe0d8')
    o.outline()
    sc.put(o)
    s = Obj()
    sparkle(s, 11, 12, 2, '#ffe0e8', '#ff7aa0'); sparkle(s, 53, 30, 1, '#ffe0e8', '#ff7aa0'); sparkle(s, 50, 8, 1, '#ffe0e8', '#ff7aa0')
    sc.put(s)
    return sc


# 15 --------------------------------------------------------------- chalice
def i_chalice():
    sc = card('#a01828', (32, 24))
    o = Obj()
    foot = mpoly([(27, 46), (37, 46), (43, 51), (21, 51)]) | mell(20, 49, 44, 55)
    o.tone(foot, 'gold', t_sphere(30, 49, 13, 6))
    o.fill(foot & (YY == 55), R['gold'][1])
    o.tone(mrect(30, 34, 34, 47), 'gold', t_cylv(32, 3))
    o.tone(mell(26, 38, 38, 44), 'gold', t_sphere(31, 40, 6, 3.5))
    bowl = mell(16, 2, 48, 38) & (YY >= 17)
    o.tone(bowl, 'gold', t_cylv(30, 17))
    o.fill(mrect(17, 22, 47, 22) & bowl, R['gold'][1]); o.fill(mrect(17, 21, 47, 21) & bowl, R['gold'][4])
    rim = mell(16, 13, 48, 21)
    o.tone(rim, 'gold', t_cylv(30, 17) + .15)
    blood = mell(18, 14, 46, 20)
    o.tone(blood, 'blood', t_radial(26, 15, 18) + .25)
    o.fill(mrect(22, 15, 25, 15), R['blood'][4])
    for x, l in ((21, 6), (38, 9), (43, 4)):
        d = mrect(x, 19, x + 1, 19 + l) | mcircle(x + 1, 20 + l, 1.6)
        o.fill(d, R['blood'][2]); o.fill(mrect(x, 19, x, 18 + l), R['blood'][3])
    gem(o, 32, 29, 'red', 3); gem(o, 23, 27, 'blue', 2); gem(o, 41, 27, 'emerald', 2)
    o.outline()
    sc.put(o)
    s = Obj()
    sparkle(s, 10, 20, 1); sparkle(s, 54, 40, 1)
    sc.put(s)
    return sc


# 16 --------------------------------------------------------------- sprout
def i_sprout():
    sc = card('#3cb070', (32, 30))
    soil = Obj()
    m = mell(13, 47, 51, 64) & (YY <= 57)
    soil.tone(m, 'wood', t_pillow(m, 3) * .9)
    for x, y in ((20, 52), (35, 54), (42, 51), (27, 55)):
        soil.px(x, y, R['wood'][1]); soil.px(x + 1, y, R['wood'][3])
    soil.outline()
    sc.put(soil)
    o = Obj()
    stem = bezier((32, 53), (27, 34), (33, 13), 30)
    for i in range(len(stem) - 1):
        o.rod(stem[i], stem[i + 1], 2.8, 'green')
    for base, tip, w, bend in (((31, 42), (12, 34), 5.5, -3), ((31, 35), (51, 27), 5.5, 3), ((30, 25), (17, 15), 4.5, -2), ((32, 21), (46, 12), 4.5, 2)):
        pts, (nx, ny) = leaf_poly(base, tip, w, bend)
        lm = mpoly(pts)
        o.tone(lm, 'green', t_pillow(lm, 3) + .05)
        o.fill(mline([base, tip]) & lm, R['green'][2])
    bud = mpoly(leaf_poly((33, 15), (33, 6), 2.5)[0])
    o.tone(bud, 'green', t_pillow(bud, 2) + .1)
    o.outline()
    sc.put(o)
    g = Obj()
    gem(g, 11, 20, 'emerald', 3); gem(g, 53, 41, 'emerald', 3); gem(g, 50, 10, 'emerald', 2); gem(g, 15, 46, 'emerald', 2)
    g.outline()
    sparkle(g, 20, 8, 1, '#ffffff', '#48dcae'); sparkle(g, 56, 22, 1, '#ffffff', '#48dcae')
    sc.put(g)
    return sc


# 17 --------------------------------------------------------------- spear
def i_spear():
    sc = card('#e08040')
    o = Obj()
    o.rod((8, 57), (42, 23), 3.2, 'wood')
    o.rod((6, 59), (10, 55), 3.6, 'steel')
    for k in range(4):
        cx, cy = 42 - k * 2.2, 23 + k * 2.2
        o.fill(mline([(cx - 2, cy - 2), (cx + 2, cy + 2)]), R['leather'][3 if k % 2 else 2])
    o.rod((41, 24), (45, 20), 3.6, 'steel')
    pts, _ = leaf_poly((44, 21), (58, 5), 4.2)
    head = mpoly(pts)
    o.tone(head, 'steel', t_pillow(head, 2.5) + .05)
    d, sd, t, _ = seg((44, 21), (58, 5))
    o.fill(head & (np.abs(sd) < .6), R['steel'][4])
    o.fill(head & (sd > .6) & (sd < 1.6), R['steel'][2])
    o.outline()
    sc.put(o)
    r = Obj()
    for k, (dx, l) in enumerate(((0, 9), (2, 11), (4, 8))):
        pts = bezier((37 + dx, 27), (36 + dx, 31 + l // 2), (33 + dx, 29 + l), 12)
        r.fill(mline(pts, 2), R['red'][2 + (k % 2)])
    r.outline()
    sc.put(r)
    s = Obj()
    sparkle(s, 55, 14, 1, '#ffffff', '#aab6cc'); sparkle(s, 49, 4 + 5, 1, '#ffffff', '#aab6cc')
    sc.put(s)
    return sc


# 18 --------------------------------------------------------------- knight
def i_knight():
    sc = card('#6878a8')
    o = Obj()
    o.tone(mrect(30, 50, 33, 57), 'wood', t_cylv(31.5, 2.5))
    o.tone(mrect(23, 56, 40, 58), 'wood', t_cylh(57, 2))
    plate = mpoly([(21, 29), (43, 29), (42, 41), (38, 50), (26, 50), (22, 41)])
    o.tone(plate, 'steel', t_cylv(31, 12))
    o.fill(mrect(32, 31, 32, 48) & plate, R['steel'][4]); o.fill(mrect(33, 31, 33, 48) & plate, R['steel'][1])
    o.fill(mline([(23, 43), (40, 43)]), R['steel'][1]); o.fill(mline([(24, 44), (39, 44)]), R['steel'][3])
    o.fill(mline([(25, 47), (38, 47)]), R['steel'][1])
    o.tone(mrect(26, 26, 38, 30), 'steel', t_cylv(31, 7) * .9)
    for cx in (18, 46):
        pa = mcircle(cx, 32, 7.5)
        o.tone(pa, 'steel', t_sphere(cx - 1, 31, 8))
        o.fill(pa & ~mcircle(cx, 35, 7) & (YY > 33), R['steel'][1])
        o.fill(mcircle(cx, 38, 6) & pa & ~mcircle(cx, 37, 6.5), R['steel'][1])
    helm = mell(23, 6, 41, 29)
    o.tone(helm, 'steel', t_sphere(30, 15, 10, 12))
    o.fill(mrect(32, 7, 32, 15) & helm, R['steel'][4]); o.fill(mrect(33, 8, 33, 15) & helm, R['steel'][2])
    o.fill(mrect(25, 17, 39, 18), OUT); o.fill(mrect(25, 19, 39, 19) & helm, R['steel'][4])
    for x in (27, 30, 34, 37):
        o.px(x, 23, OUT); o.px(x, 24, R['steel'][3])
    pl = mpoly([(30, 8), (32, 4), (37, 2), (45, 3), (52, 7), (55, 13), (50, 11), (47, 14), (44, 9), (38, 8), (35, 10)])
    o.tone(pl, 'red', t_pillow(pl, 2.5) + .05)
    o.fill(mline([(34, 6), (42, 5), (49, 8)]), R['red'][1])
    o.fill(mline([(33, 4), (40, 3)]), R['red'][4])
    o.outline()
    sc.put(o)
    return sc


# 19 --------------------------------------------------------------- sword in stone
def i_stone():
    sc = card('#e0b040', (32, 26))
    s0 = Obj()
    for k in range(5):
        a = math.radians(-160 + k * 35)
        for r in range(15, 26, 2):
            s0.px(int(32 + r * math.cos(a)), int(26 + r * math.sin(a)), mix('#1c1a2e', '#f4c63c', .35))
    sc.put(s0)
    o = Obj()
    blade = mrect(29, 22, 35, 44)
    o.fill(blade, R['steel'][3]); o.fill(blade & (XX <= 31), R['steel'][4]); o.fill(blade & (XX >= 34), R['steel'][2])
    o.fill(mrect(35, 22, 35, 44), R['steel'][1]); o.fill(mrect(32, 23, 32, 42), R['steel'][2])
    guard = mpoly([(19, 19), (45, 19), (47, 21), (45, 23), (19, 23), (17, 21)])
    o.tone(guard, 'gold', t_cylh(21, 2.5))
    o.tone(mrect(30, 9, 34, 18), 'leather', t_cylv(32, 3))
    for y in range(10, 18, 2):
        o.px(30, y, R['leather'][1]); o.px(31, y + 1, R['leather'][1]); o.px(33, y, R['leather'][1])
    o.tone(mcircle(32, 7, 3.2), 'gold', t_sphere(31.5, 6.5, 3.4))
    o.px(32, 7, R['red'][3]); o.px(31, 6, '#ffffff')
    o.outline()
    sc.put(o)
    st = Obj()
    rock = mpoly([(7, 59), (9, 49), (16, 42), (26, 39), (38, 38), (48, 42), (55, 49), (57, 59)]) & mrect(4, 4, 59, 59)
    st.tone(rock, 'stone', t_pillow(rock, 6))
    for pts in ([(14, 50), (18, 53), (17, 57)], [(46, 47), (49, 52)], [(30, 47), (33, 50), (32, 55)]):
        st.fill(mline(pts), R['stone'][1])
    for x, y in ((12, 47), (13, 46), (14, 46), (15, 45), (20, 42), (21, 42), (22, 41), (44, 41), (45, 42)):
        st.px(x, y, R['green'][3]); st.px(x, y + 1, R['green'][2])
    st.fill(mrect(29, 39, 35, 39), R['stone'][0])
    st.outline()
    sc.put(st)
    s = Obj()
    sparkle(s, 12, 18, 2); sparkle(s, 52, 14, 2); sparkle(s, 22, 30, 1); sparkle(s, 45, 31, 1)
    sc.put(s)
    return sc


# 20 --------------------------------------------------------------- spinning sword
def ring(o, cx, cy, rx, ry, rot, front, col_f, col_b, dash=3):
    c, s = math.cos(rot), math.sin(rot)
    seen = set()
    for k, a in enumerate(np.linspace(0, 2 * math.pi, 220)):
        x, y = rx * math.cos(a), ry * math.sin(a)
        X, Y = int(round(cx + x * c - y * s)), int(round(cy + x * s + y * c))
        isfront = math.sin(a) > 0
        if (X, Y) in seen or isfront != front:
            continue
        seen.add((X, Y))
        if (len(seen) // dash) % 2 == 0:
            o.px(X, Y, col_f if front else col_b)


def i_spin():
    sc = card('#3c88d0')
    b = Obj()
    ring(b, 32, 32, 25, 10, math.radians(-38), False, R['blue'][4], R['blue'][2])
    ring(b, 32, 32, 18, 6, math.radians(25), False, R['blue'][3], R['blue'][1], 2)
    sc.put(b)
    o = Obj()
    o.rod((24, 40), (51, 13), 4.2, 'steel', bevel=True)
    tip = mpoly([(49, 12), (56, 7), (52, 15)])
    o.tone(tip, 'steel', t_pillow(tip, 1.5) + .1)
    o.rod((19, 35), (29, 45), 2.6, 'gold')
    o.rod((23, 41), (16, 48), 2.6, 'leather')
    o.tone(mcircle(14.5, 49.5, 2.6), 'gold', t_sphere(14, 49, 2.8))
    o.outline()
    sc.put(o)
    f = Obj()
    ring(f, 32, 32, 25, 10, math.radians(-38), True, R['blue'][4], R['blue'][2])
    ring(f, 32, 32, 18, 6, math.radians(25), True, R['blue'][3], R['blue'][1], 2)
    sparkle(f, 32, 32, 2, '#ffffff', '#56a4ee')
    sparkle(f, 12, 14, 1, '#ffffff', '#56a4ee'); sparkle(f, 52, 50, 1, '#ffffff', '#56a4ee')
    sc.put(f)
    return sc


# 21 --------------------------------------------------------------- winged boot
def i_boot():
    sc = card('#58a8e0')
    shadow(sc, 16, 52, 58, 58)
    wl = Obj()
    for y, x0, l in ((44, 4, 8), (48, 6, 9), (52, 4, 6)):
        wl.fill(mrect(x0, y, x0 + l, y), R['white'][2]); wl.px(x0 + l, y, R['white'][4])
    sc.put(wl)
    w = Obj()
    for tip, wd in (((8, 5), 4.2), ((5, 14), 4.6), ((5, 23), 4.4), ((8, 31), 4.0), ((14, 37), 3.4)):
        pts, _ = leaf_poly((22, 27), tip, wd, -2.5)
        m = mpoly(pts); w.tone(m, 'white', t_pillow(m, 2.2) + .1)
        w.fill(mline([(24, 26), tip]) & m, R['white'][2])
    cov = mell(13, 17, 26, 32)
    w.tone(cov, 'white', t_sphere(17, 22, 7) + .1)
    for y in (21, 25, 29):
        w.fill(mline([(15, y), (20, y - 2)]) & cov, R['white'][2])
    w.outline('#1a1c34')
    sc.put(w)
    o = Obj()
    boot = mpoly([(21, 15), (37, 15), (37, 39), (46, 41), (53, 45), (54, 51), (21, 51)])
    o.tone(boot, 'leather', t_pillow(boot, 4))
    cuff = mpoly([(18, 10), (40, 10), (39, 18), (19, 18)])
    o.tone(cuff, 'leather', t_pillow(cuff, 2.5) + .1)
    o.fill(mrect(19, 17, 39, 17), R['leather'][1])
    for y in range(21, 39, 4):
        o.fill(mline([(32, y), (36, y + 2)]) | mline([(36, y), (32, y + 2)]), R['paper'][3])
    o.fill(mline([(25, 49), (52, 49)]), R['leather'][2])
    o.tone(mrect(20, 50, 55, 53), 'leather', t_cylh(51.5, 2.5) * .55)
    o.tone(mrect(20, 50, 28, 56), 'leather', t_pillow(mrect(20, 50, 28, 56), 2) * .6)
    o.fill(mrect(45, 43, 49, 43), R['leather'][4])
    o.outline()
    sc.put(o)
    return sc


# 22 --------------------------------------------------------------- magic book
def i_magicbook():
    sc = card('#4a78e0', (32, 24))
    beam = Obj()
    for x, y0, y1 in ((24, 30, 42), (28, 26, 44), (36, 26, 44), (40, 30, 42), (32, 30, 45)):
        beam.fill(mrect(x, y0, x, y1) & ((YY + x) % 4 != 0), R['blue'][2] if x != 32 else R['blue'][3])
    sc.put(beam)
    o = Obj()
    cover = mpoly([(5, 45), (32, 50), (59, 45), (59, 51), (32, 57), (5, 51)])
    o.tone(cover, 'red', t_pillow(cover, 2) * .7)
    pl = mpoly([(32, 43), (24, 39), (15, 38), (7, 41), (7, 48), (15, 46), (24, 47), (32, 51)])
    pr = mpoly([(64 - x, y) for x, y in [(32, 43), (24, 39), (15, 38), (7, 41), (7, 48), (15, 46), (24, 47), (32, 51)]])
    o.fill(pl, R['paper'][3]); o.fill(pr, R['paper'][3])
    o.fill(pr & (XX > 50), R['paper'][2]); o.fill(pl & (XX > 28), R['paper'][2]); o.fill(pr & (XX < 35), R['paper'][2])
    o.fill(pl & (YY >= 47) & (XX < 20), R['paper'][2])
    for row in (0, 2, 4):
        for x0, x1, sgn in ((10, 27, 1), (37, 54, -1)):
            pts = [(x, 42 + row - (1 if 15 < (x if sgn > 0 else 64 - x) < 25 else 0) + (1 if (x if sgn > 0 else 64 - x) > 27 else 0)) for x in range(x0, x1)]
            for x, y in pts:
                if (x + row) % 6 != 0:
                    o.px(x, y, R['paper'][1])
    o.fill(mline([(32, 44), (32, 51)]), R['paper'][1])
    o.outline()
    sc.put(o)
    g = Obj()
    g.fill(mcircle(32, 22, 8), R['blue'][1])
    g.fill(mcircle(32, 22, 6.2), R['blue'][2])
    g.fill(mcircle(31.5, 21.5, 4.4), R['blue'][3])
    g.fill(mcircle(31, 21, 2.4), R['blue'][4])
    g.px(30, 20, '#ffffff')
    ring(g, 32, 22, 13, 4, math.radians(-15), True, R['blue'][4], R['blue'][2], 2)
    sc.put(g)
    s = Obj()
    for x, y, k in ((14, 12, 2), (50, 10, 1), (47, 31, 1), (17, 30, 1), (40, 6, 1), (24, 7, 1)):
        sparkle(s, x, y, k, '#ffffff', '#56a4ee')
    sc.put(s)
    return sc


ICONS = [i_skull, i_turtle, i_mushroom, i_dragon, i_wanted, i_feather, i_bag, i_scales,
         i_owl, i_books, i_sign, i_chest, i_orb, i_heart, i_chalice, i_sprout,
         i_spear, i_knight, i_stone, i_spin, i_boot, i_magicbook]
