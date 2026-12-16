from engine import *

FONT = dict(
    W=["X...X", "X...X", "X.X.X", "X.X.X", ".X.X."],
    A=[".X.", "X.X", "XXX", "X.X", "X.X"],
    N=["X..X", "XX.X", "X.XX", "X..X", "X..X"],
    T=["XXX", ".X.", ".X.", ".X.", ".X."],
    E=["XXX", "X..", "XX.", "X..", "XXX"],
    D=["XX.", "X.X", "X.X", "X.X", "XX."],
)


def lt(c, k=.3):
    return mix(c, '#ffffff', k)


def coin_flat(o, x, y, w=6):
    m = mell(x, y, x + w, y + 3)
    o.fill(m, R['gold'][3])
    o.fill(m & (YI == y + 1) & (XX > x + 1) & (XX < x + w - 1), R['gold'][4])
    o.fill(m & (YI == y + 3), R['gold'][1])
    o.fill(m & (YI == y + 2) & ((XI == x) | (XI == x + w)), R['gold'][2])


def coin_up(o, x, y, r=3):
    o.fill(mcircle(x, y, r + .5), R['gold'][2])
    o.fill(mcircle(x - .5, y - .5, r - .5), R['gold'][3])
    o.fill(mcircle(x, y, r - 1.2) & ~mcircle(x, y, r - 2.2), R['gold'][1])
    o.px(int(x - r / 2), int(y - r / 2), R['gold'][4])


def gem(o, x, y, ramp, s=3):
    p = R[ramp]
    m = mpoly([(x, y - s), (x + s, y), (x, y + s), (x - s, y)])
    o.fill(m, p[2])
    o.fill(m & (XX < x) & (YY < y + 1), p[3])
    o.fill(m & (XX >= x) & (YY > y), p[1])
    o.px(x - 1, y - 1, p[4])


def wisp(o, p0, p1, p2, p3, w, c1, c2=None, n=40):
    pts = cubic(p0, p1, p2, p3, n)
    o.stroke(pts, w, 0.3, c1)
    if c2:
        o.stroke(pts[:n * 2 // 3], max(1, w - 1.5), 0.3, c2)


# 1 ---------------------------------------------------------------- skull
def i_skull():
    A = '#8a3cc8'; sc = card(A, (32, 30), 1); P = R['purple']
    w = Obj()
    wisp(w, (14, 58), (4, 44), (16, 30), (8, 12), 2.6, P[2], P[3])
    wisp(w, (50, 58), (60, 44), (48, 30), (56, 12), 2.6, P[2], P[3])
    wisp(w, (22, 58), (14, 50), (12, 40), (6, 34), 1.8, P[1])
    wisp(w, (42, 58), (50, 50), (52, 40), (58, 34), 1.8, P[1])
    sc.put(w)
    o = Obj()
    cran = mpoly([(19, 12), (25, 8), (33, 7), (41, 9), (46, 14), (48, 22), (47, 30), (44, 35), (20, 35), (17, 30), (16, 21)])
    cheek = mpoly([(17, 29), (22, 33), (42, 33), (47, 29), (45, 38), (40, 40), (24, 40), (19, 38)])
    jaw = mpoly([(23, 38), (41, 38), (40, 46), (36, 51), (28, 51), (24, 46)])
    o.tone(jaw, 'bone', t_pillow(jaw, 4) * .9)
    o.tone(cheek, 'bone', t_pillow(cheek, 4))
    o.tone(cran, 'bone', t_pillow(cran, 8))
    for pts in ([(16, 23), (19, 26), (20, 33), (17, 31)], mirror([(16, 23), (19, 26), (20, 33), (17, 31)])):
        o.fill(mpoly(pts), R['bone'][1])
    o.fill(mline([(19, 37), (24, 39)]) | mline([(45, 37), (40, 39)]), R['bone'][1])
    teeth = mrect(24, 40, 40, 44)
    o.fill(teeth, R['bone'][3]); o.fill(mrect(24, 40, 40, 40), R['bone'][4])
    o.fill(mrect(24, 44, 40, 44), '#0d0614')
    o.fill(mrect(26, 45, 38, 47), R['bone'][2]); o.fill(mrect(26, 45, 38, 45), R['bone'][3])
    for x in (27, 30, 33, 36):
        o.fill(mrect(x, 40, x, 43), R['bone'][1]); o.fill(mrect(x + 1, 45, x + 1, 47), R['bone'][1])
    le = [(20, 22), (29, 25), (30, 31), (26, 33), (21, 30)]
    for pts in (le, mirror(le)):
        o.fill(mpoly(pts), '#0d0614')
    for x in (24, 37):
        o.fill(mrect(x, 27, x + 3, 30), P[2]); o.fill(mrect(x + 1, 28, x + 2, 29), P[4])
        o.px(x + (3 if x > 30 else 0), 27, P[3])
    o.fill(mpoly([(32, 32), (29, 37), (31, 38), (32, 36), (33, 38), (35, 37)]), '#0d0614')
    o.pts([(38, 8), (37, 9), (37, 10), (36, 11), (37, 12), (38, 13), (38, 14), (37, 15), (37, 16)], R['bone'][1])
    o.pts([(39, 9), (38, 11), (39, 13)], R['bone'][4])
    o.rim(lt(A, .2), .55)
    o.outline()
    sc.put(o)
    f = Obj()
    for sgn in (1, -1):
        x0 = 25 if sgn == 1 else 39
        wisp(f, (x0, 28), (x0 - 6 * sgn, 26), (x0 - 10 * sgn, 22), (x0 - 16 * sgn, 15), 2.2, P[3], P[4])
    sc.put(f)
    return sc


# 2 ---------------------------------------------------------------- turtle
def i_turtle():
    A = '#4e9a50'; sc = card(A, (32, 34), 2)
    shadow(sc, 8, 48, 56, 56, '#0a0910')
    o = Obj()
    for p in [((24, 41), (30, 41), (30, 49), (24, 49)), ((33, 41), (38, 41), (38, 49), (33, 49))]:
        m = mpoly(p); o.tone(m, 'moss', t_pillow(m, 2) * .7)
    for p in [((14, 39), (22, 39), (23, 50), (19, 52), (13, 50)), ((39, 39), (47, 39), (48, 50), (44, 52), (38, 50))]:
        m = mpoly(p); o.tone(m, 'moss', t_pillow(m, 3))
        bx = min(x for x, y in p)
        for cx in (bx, bx + 3, bx + 6):
            o.fill(mpoly([(cx, 50), (cx + 2, 50), (cx + 1, 53)]), R['bone'][3])
    o.fill(mpoly([(5, 44), (14, 38), (15, 43)]), R['moss'][2])
    neck = mpoly([(40, 36), (47, 28), (52, 34), (46, 43)])
    o.tone(neck, 'moss', t_pillow(neck, 3))
    head = mpoly([(45, 30), (49, 24), (56, 23), (60, 27), (59, 32), (55, 35), (48, 37)])
    o.tone(head, 'moss', t_pillow(head, 3))
    o.fill(mpoly([(56, 31), (60, 30), (59, 33), (55, 34)]), R['bone'][3])
    o.fill(mrect(52, 27, 54, 27), R['moss'][0]); o.px(53, 28, '#ffd040'); o.px(54, 28, '#ffd040')
    dome = mell(9, 12, 51, 58) & (YY <= 40)
    o.tone(dome, 'moss', t_pillow(dome, 9) * .9)
    for hx, hy, r in [(30, 28, 7), (18, 33, 6), (42, 33, 6), (23, 18, 6), (37, 18, 6)]:
        pts = [(hx + r * math.cos(a), hy + r * 0.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
        im = Image.new('L', (S, S), 0); ImageDraw.Draw(im).polygon(pts, outline=1)
        o.fill((np.array(im) > 0) & dome, R['moss'][0])
        o.fill(mpoly([(hx - 1.5, hy + 1), (hx, hy - 4), (hx + 1.5, hy + 1)]) & dome, R['bone'][3])
        o.px(int(hx) - 1, int(hy) - 1, R['bone'][4]); o.px(int(hx) + 1, int(hy), R['bone'][2])
    rim = mpoly([(8, 39), (52, 39), (53, 43), (7, 43)])
    o.fill(rim, R['moss'][3]); o.fill(rim & (YY >= 42), R['moss'][2]); o.fill(rim & (YI == 39), R['moss'][4])
    for x in range(13, 51, 6):
        o.fill(mrect(x, 40, x, 43), R['moss'][1])
    o.rim(lt(A, .3), .5)
    o.outline()
    sc.put(o)
    return sc


# 3 ---------------------------------------------------------------- toadstool
def i_mushroom():
    A = '#c03a30'; sc = card(A, (32, 26), 3)
    g = Obj()
    for x, c in ((10, 4), (14, -3), (47, 3), (52, -4), (56, 2)):
        g.stroke(bezier((x, 57), (x + c / 2, 52), (x + c, 47), 10), 2, .3, R['green'][2])
    for i, (x, y) in enumerate(((8, 26), (55, 20), (52, 46), (12, 42), (20, 6), (46, 5))):
        g.px(x, y, '#ffd8a8' if i % 2 else '#ff9a6a')
    sc.put(g)
    o = Obj()
    pts = cubic((30, 56), (40, 48), (24, 42), (31, 31), 30)
    for i, (x, y) in enumerate(pts):
        o.fill(mcircle(x, y, 5.5 - i * .06), R['bone'][3])
    stem = o.mask()
    o.tone(stem, 'bone', t_pillow(stem, 4))
    for a, b in (((26, 52), (34, 47)), ((29, 44), (35, 40)), ((26, 40), (31, 37))):
        o.fill(mline([a, b]) & stem, R['bone'][1])
    for c in ((20, 58), (42, 58)):
        o.stroke(bezier((30, 55), ((30 + c[0]) / 2, 57), c, 10), 3, .5, R['bone'][2])
    gills = mpoly([(11, 31), (53, 31), (46, 37), (18, 37)])
    o.fill(gills, R['paper'][1])
    for x in range(14, 52, 3):
        o.fill(gills & (XI == x) & (YY > 32), R['paper'][0])
    o.fill(gills & (YI == 31), R['paper'][2])
    capp = bezier((7, 33), (9, 13), (30, 6), 14) + bezier((30, 6), (50, 7), (57, 31), 14)[1:] + \
        [(52, 34), (47, 31), (42, 35), (36, 32), (30, 36), (24, 32), (18, 35), (12, 32)]
    cap = mpoly(capp)
    o.tone(cap, 'red', t_pillow(cap, 7) * .85)
    o.fill(cap & ~np.roll(cap, -1, 0), R['red'][1])
    for x, y, s in ((20, 15, 2), (33, 11, 2), (44, 18, 2), (27, 23, 1), (14, 25, 1), (40, 27, 1), (49, 25, 1), (37, 19, 1)):
        m = mpoly([(x, y - s - 1), (x + s + 1, y), (x, y + s), (x - s - 1, y)]) & cap
        o.fill(m, R['bone'][3]); o.px(x - 1 if s > 1 else x, y - 1, '#fff4d8'); o.fill(m & (YY >= y + s - 1) & (XX >= x), R['bone'][2])
    o.rim(lt(A, .3), .5)
    o.outline()
    sc.put(o)
    m2 = Obj()
    c2 = mell(44, 42, 54, 50) & (YY <= 46)
    m2.tone(mrect(48, 46, 50, 54), 'bone', t_cylv(49, 2))
    m2.tone(c2, 'red', t_pillow(c2, 3) * .85)
    m2.px(47, 44, R['bone'][3]); m2.px(51, 43, R['bone'][3])
    m2.outline()
    sc.put(m2)
    return sc


# 4 ---------------------------------------------------------------- dragon eye + hoard
def i_dragon():
    A = '#e07020'; sc = card(A, (32, 26), 4)
    o = Obj()
    mound = mpoly([(5, 60), (9, 50), (19, 42), (32, 39), (45, 42), (55, 50), (59, 60)]) & mrect(4, 4, 59, 59)
    o.tone(mound, 'gold', t_pillow(mound, 6) * .9)
    for x, y in [(18, 42), (28, 39), (37, 40), (10, 49), (45, 46), (23, 47), (33, 45), (50, 52), (14, 54), (40, 52), (27, 54), (6, 56), (52, 57)]:
        coin_flat(o, x, y)
    coin_up(o, 20, 50, 3); coin_up(o, 44, 50, 3); coin_up(o, 33, 52, 3)
    gem(o, 13, 47, 'red', 3); gem(o, 49, 43, 'blue', 2); gem(o, 38, 56, 'emerald', 2)
    o.outline()
    sc.put(o)
    e = Obj()
    cx, cy = 32, 21
    def lens(h, hw, skew=0):
        u = (XX + .5 - cx) / hw
        return (np.abs(YY + .5 - cy + skew * u) <= h * (1 - u * u) ** 1.2) & (np.abs(u) < 1)
    outer = lens(12, 27)
    for pts in ([(10, 18), (3, 6), (17, 13)], [(18, 12), (16, 3), (25, 10)], mirror([(10, 18), (3, 6), (17, 13)]), mirror([(18, 12), (16, 3), (25, 10)])):
        m = mpoly(pts); e.tone(m, 'red', t_pillow(m, 2) * .8)
    e.tone(outer, 'red', t_pillow(outer, 4) * .75)
    for yy in range(9, 34, 3):
        for xx in range(6 + (yy % 2) * 2, 60, 4):
            if outer[yy, xx]:
                e.px(xx, yy, R['red'][0]); e.px(xx + 1, yy - 1, R['red'][2])
    eye = lens(8, 20, 1.5)
    e.tone(eye, 'flame', 0.15 + t_radial(cx, cy, 12) * 1.0)
    e.fill(eye & (np.hypot(XX + .5 - cx, YY + .5 - cy) > 10.5), R['flame'][1])
    u = (YY + .5 - cy) / 8
    e.fill((np.abs(XX + .5 - cx) <= 1.7 * (1 - u * u) + .2) & eye, '#0d0508')
    lid = eye & ~np.roll(eye, 1, 0); lid |= np.roll(lid, 1, 0) & eye
    e.fill(lid, R['flame'][0])
    e.fill(mrect(26, 17, 27, 17) & eye, '#ffffff')
    e.rim(lt(A, .3), .5, 'b')
    e.outline()
    sc.put(e)
    s = Obj()
    sparkle(s, 9, 40, 1); sparkle(s, 56, 37, 2); sparkle(s, 30, 46, 1)
    sc.put(s)
    return sc


# 5 ---------------------------------------------------------------- wanted poster
def i_wanted():
    A = '#a06a30'; sc = card(A, (32, 32), 5)
    o = Obj()
    paper = mpoly([(14, 10), (20, 9), (22, 11), (27, 9), (49, 9), (50, 22), (48, 24), (50, 29), (48, 31), (50, 33), (49, 56), (44, 55), (41, 57), (38, 55), (35, 57), (15, 56), (14, 44), (16, 42), (14, 38), (15, 30), (13, 26)])
    o.tone(paper, 'paper', t_pillow(paper, 3) * .9 + .1)
    for x, y in ((18, 50), (19, 51), (44, 15), (46, 44), (20, 22), (45, 26), (17, 33), (47, 52), (16, 18)):
        o.px(x, y, R['paper'][2])
    o.fill(mpoly([(15, 50), (21, 56), (15, 56)]), R['paper'][0])
    o.fill(mpoly([(15, 50), (21, 56), (21, 51)]), R['paper'][3])
    text(o, 19, 13, "WANTED", '#5a1410', FONT)
    o.fill(mrect(18, 19, 46, 19), R['paper'][1])
    o.fill(mrect(21, 22, 43, 38), R['paper'][1]); o.fill(mrect(22, 23, 42, 37), R['paper'][2])
    sk = Obj()
    cran = mpoly([(27, 25), (30, 23), (34, 23), (37, 25), (38, 29), (36, 33), (28, 33), (26, 29)])
    jaw = mpoly([(28, 32), (36, 32), (35, 36), (29, 36)])
    sk.tone(cran | jaw, 'bone', t_pillow(cran | jaw, 3))
    sk.fill(mpoly([(28, 27), (31, 28), (30, 30), (28, 29)]), '#1a0e12'); sk.fill(mpoly(mirror([(28, 27), (31, 28), (30, 30), (28, 29)])), '#1a0e12')
    sk.px(32, 31, '#1a0e12')
    for x in (30, 32, 34):
        sk.fill(mrect(x, 34, x, 36), R['bone'][1])
    sk.outline('#1a0e12')
    o.put(sk)
    for y, x1 in ((41, 45), (44, 40), (47, 43)):
        o.fill(mrect(19, y, x1, y), R['paper'][1]); o.fill(mrect(19, y, x1, y) & (XI % 5 == 0), R['paper'][3])
    for x, y in ((37, 13), (38, 14), (38, 16), (39, 18), (27, 15), (26, 17)):
        o.px(x, y, R['blood'][2])
    o.fill(mcircle(38.5, 19.5, 1.3), R['blood'][3])
    o.rim(lt(A, .3), .4)
    o.outline()
    sc.put(o)
    c = Obj()
    coin_up(c, 41, 51, 3); coin_up(c, 46, 49, 3)
    c.outline()
    sc.put(c)
    d = Obj()
    d.fill(mrect(31, 10, 33, 14), R['steel'][3]); d.fill(mrect(33, 10, 33, 14), R['steel'][1]); d.px(31, 10, R['steel'][4])
    d.tone(mrect(28, 8, 36, 9), 'gold', t_cylh(8.5, 1.5))
    d.tone(mrect(31, 2, 33, 7), 'leather', t_cylv(32, 2))
    d.px(31, 4, R['leather'][1]); d.px(33, 6, R['leather'][1])
    d.tone(mcircle(32, 1.8, 1.4), 'gold', t_sphere(32, 2, 1.6))
    d.outline()
    sc.put(d)
    return sc


# 6 ---------------------------------------------------------------- feather
def i_feather():
    A = '#4a90d0'; sc = card(A, (32, 32), 6)
    wl = Obj()
    for p in (((4, 44), (12, 40), (18, 42), (22, 38)), ((42, 56), (48, 52), (54, 54), (59, 50))):
        wl.stroke(cubic(*p, 16), 1.2, 1, R['blue'][2])
    sc.put(wl)
    o = Obj()
    path = cubic((12, 58), (30, 46), (18, 22), (54, 6), 70)
    left, right = [], []
    for i in range(len(path) - 1):
        t = i / (len(path) - 1)
        (x, y), (x2, y2) = path[i], path[i + 1]
        dx, dy = x2 - x, y2 - y; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
        u = max(0, (t - 0.15) / 0.85)
        hw = 0 if t < .15 else 9 * math.sin(math.pi * min(1, u ** 0.7)) ** 0.9
        left.append((x + nx * hw, y + ny * hw)); right.append((x - nx * hw * .8, y - ny * hw * .8))
    lv = mpoly([path[0]] + left + [path[-1]] + path[::-1])
    rv = mpoly([path[0]] + right + [path[-1]] + path[::-1])
    o.fill(rv, R['white'][3]); o.fill(lv, R['white'][2])
    for i in range(12, 66, 4):
        x, y = path[i]
        o.fill(mline([(x, y), left[min(i + 4, len(left) - 1)]]) & lv, R['white'][1])
        o.fill(mline([(x, y), right[min(i + 4, len(right) - 1)]]) & rv, R['white'][2])
    o.fill(rv & (~np.roll(rv, 1, 1) | ~np.roll(rv, 1, 0)), R['white'][4])
    for i, side in ((22, right), (36, right), (50, right), (30, left), (44, left)):
        x, y = side[i]; o.clear(mcircle(x, y, 1.7))
    sh = mline([(int(a), int(b)) for a, b in path])
    o.fill(sh, R['white'][4]); o.fill(sh & (YY > 47), R['paper'][3])
    o.rim(lt(A, .3), .5, 'bl')
    o.outline()
    sc.put(o)
    return sc


# 7 ---------------------------------------------------------------- money bag
def i_bag():
    A = '#c08a30'; sc = card(A, (32, 34), 7)
    shadow(sc, 10, 51, 58, 58, '#0a0910')
    o = Obj()
    body = mpoly([(24, 22), (40, 22), (46, 27), (51, 37), (51, 47), (46, 54), (34, 56), (20, 55), (14, 48), (13, 38), (18, 28)])
    o.tone(body, 'leather', t_pillow(body, 8))
    for p in (((26, 24), (20, 34), (21, 46)), ((38, 24), (45, 34), (44, 44)), ((32, 46), (28, 52), (24, 54))):
        o.stroke(bezier(*p, 14), 1.6, .4, R['leather'][1])
    o.stroke(bezier((27, 25), (22, 33), (22, 40), 10), 1, .3, R['leather'][4])
    neck = mpoly([(26, 15), (38, 15), (36, 22), (28, 22)])
    o.tone(neck, 'leather', t_cylv(31, 6))
    flap = mpoly([(19, 6), (24, 11), (27, 4), (31, 10), (35, 3), (38, 10), (44, 5), (41, 16), (23, 16)])
    o.tone(flap, 'leather', t_pillow(flap, 3))
    rope = mrect(25, 16, 39, 19)
    o.tone(rope, 'paper', t_cylh(17.5, 2.5))
    for x in range(25, 40, 3):
        o.px(x, 18, R['paper'][1]); o.px(x + 1, 17, R['paper'][1])
    o.stroke(cubic((38, 19), (42, 22), (40, 26), (43, 30), 12), 2, 1, R['paper'][2])
    em = mpoly([(32, 32), (38, 38), (32, 46), (26, 38)])
    o.facets((32, 38.5), [(32, 32), (38, 38), (32, 46), (26, 38)], 'gold')
    o.fill(mpoly([(32, 35), (35, 38.5), (32, 43), (29, 38.5)]), R['gold'][1])
    o.px(32, 38, R['gold'][4]); o.px(32, 39, R['gold'][3])
    o.rim(lt(A, .3), .5)
    o.outline()
    sc.put(o)
    c = Obj()
    for k, y in enumerate((53, 51, 49, 47)):
        coin_flat(c, 49 - (k % 2), y)
    coin_flat(c, 8, 53); coin_up(c, 13, 51, 3)
    c.outline()
    sc.put(c)
    return sc


# 8 ---------------------------------------------------------------- scales
def i_scales():
    A = '#b88a38'; sc = card(A, (32, 28), 8)
    o = Obj()
    base = mpoly([(20, 57), (44, 57), (40, 53), (36, 52), (34, 48), (30, 48), (28, 52), (24, 53)])
    o.tone(base, 'gold', t_pillow(base, 3))
    o.tone(mrect(30, 14, 33, 49), 'gold', t_cylv(32, 2.5))
    o.facets((31.5, 33), [(31.5, 29), (35, 33), (31.5, 37), (28, 33)], 'gold')
    beam = cubic((9, 21), (20, 12), (43, 12), (55, 21), 40)
    o.stroke(beam, 3, 3, R['gold'][3])
    bm = o.mask()
    o.stroke(beam, 1, 1, R['gold'][4])
    o.fill(mline([(int(x), int(y) + 1) for x, y in beam]) & bm, R['gold'][1])
    o.facets((32, 8), [(32, 1), (35, 8), (32, 14), (29, 8)], 'gold')
    for x in (9, 55):
        o.facets((x, 21), [(x, 18), (x + 2, 21), (x, 24), (x - 2, 21)], 'gold')
    for x in (9, 55):
        o.fill(mline([(x, 23), (x - 6, 36)]) | mline([(x, 23), (x + 6, 36)]), R['gold'][2])
    for x0 in (2, 47):
        pan = mpoly([(x0, 36), (x0 + 15, 36), (x0 + 12, 41), (x0 + 3, 41)])
        o.tone(pan, 'gold', t_pillow(pan, 2))
        o.fill(mrect(x0, 36, x0 + 15, 36), R['gold'][4])
    o.rim(lt(A, .3), .45)
    o.outline()
    sc.put(o)
    p = Obj()
    bot = mpoly([(9, 25), (13, 25), (17, 31), (15, 35), (7, 35), (5, 31)])
    p.tone(bot, 'purple', t_pillow(bot, 3) + .1)
    p.fill(bot & (YY >= 31), R['purple'][3]); p.fill(bot & (YI == 31), R['purple'][4])
    p.tone(mrect(10, 21, 12, 25), 'white', t_cylv(11, 2) * .9)
    p.tone(mrect(10, 19, 12, 20), 'wood', t_cylv(11, 2))
    p.px(7, 30, '#ffffff'); p.px(12, 33, '#ffffff')
    p.outline()
    sc.put(p)
    g = Obj()
    for x, y in ((6, 15), (9, 11), (12, 16)):
        g.px(x, y, R['purple'][4])
    sc.put(g)
    c = Obj()
    for x, y in ((48, 32), (54, 32), (51, 30), (50, 28)):
        coin_flat(c, x, y, 5)
    c.outline()
    sc.put(c)
    return sc


# 9 ---------------------------------------------------------------- owl
def i_owl():
    A = '#3e5cb0'; sc = card(A, (32, 28), 9)
    st = Obj()
    moon = mcircle(50, 13, 7) & ~mcircle(53, 11, 6)
    st.fill(moon, '#c8cce8'); st.fill(moon & (XX + YY > 64), '#8a90b8')
    for x, y in ((9, 9), (12, 34), (55, 30), (7, 20), (40, 5), (57, 42)):
        st.px(x, y, '#cfd8ff')
    sc.put(st)
    br = Obj()
    branch = mpoly([(4, 51), (20, 49), (40, 50), (59, 46), (59, 51), (42, 54), (20, 54), (4, 56)])
    br.tone(branch, 'wood', t_pillow(branch, 2))
    br.stroke(bezier((50, 48), (54, 42), (52, 37), 10), 2, .5, R['wood'][2])
    br.stroke(bezier((10, 52), (6, 46), (9, 41), 10), 2, .5, R['wood'][2])
    br.fill(mline([(10, 52), (17, 52)]) | mline([(40, 51), (48, 50)]), R['wood'][1])
    br.outline()
    sc.put(br)
    o = Obj()
    for pts in ([(23, 16), (14, 2), (28, 13)], mirror([(23, 16), (14, 2), (28, 13)])):
        m = mpoly(pts); o.tone(m, 'owl', t_pillow(m, 2))
    body = mpoly([(32, 12), (41, 14), (46, 22), (47, 34), (44, 44), (38, 51), (32, 53), (26, 51), (20, 44), (17, 34), (18, 22), (23, 14)])
    o.tone(body, 'owl', t_pillow(body, 7) * .9)
    belly = mpoly([(32, 32), (39, 34), (40, 44), (36, 50), (28, 50), (24, 44), (25, 34)])
    o.fill(belly, R['owl'][3])
    for y in (36, 40, 44, 48):
        for x in range(26 + (y % 8) // 2, 39, 4):
            o.pts([(x, y), (x + 1, y + 1), (x + 2, y)], R['owl'][1])
    lw = [(18, 24), (25, 30), (28, 46), (27, 57), (21, 48), (16, 36)]
    for k, pts in enumerate((lw, mirror(lw))):
        m = mpoly(pts); o.tone(m, 'owl', t_pillow(m, 3) * .75)
        for y in range(34, 54, 4):
            xa = 18 if k == 0 else 46
            o.fill(mline([(xa, y), (xa + (6 if k == 0 else -6), y + 3)]) & m, R['owl'][0])
    disc = mpoly([(32, 18), (38, 14), (45, 17), (46, 25), (41, 31), (32, 33), (23, 31), (18, 25), (19, 17), (26, 14)])
    o.tone(disc, 'owl', t_pillow(disc, 3) + .15)
    o.fill(disc & ~np.roll(disc, -1, 0) | disc & ~np.roll(disc, 1, 0), R['owl'][2])
    le = [(20, 21), (29, 23), (30, 28), (25, 29), (21, 26)]
    for pts in (le, mirror(le)):
        o.fill(mpoly(pts), R['gold'][3])
    o.fill(mrect(24, 24, 26, 27), '#0d0508'); o.fill(mrect(38, 24, 40, 27), '#0d0508')
    o.px(22, 23, R['gold'][4]); o.px(41, 23, R['gold'][4])
    o.fill(mline([(18, 19), (30, 23)], 1) | mline([(46, 19), (34, 23)], 1), R['owl'][0])
    o.fill(mpoly([(31, 26), (34, 26), (34, 30), (32, 33), (31, 30)]), R['gold'][2]); o.px(31, 26, R['gold'][4])
    o.rim(lt(A, .3), .55)
    o.outline()
    for x in (26, 28, 36, 38):
        o.fill(mrect(x, 51, x, 53), R['bone'][3])
    sc.put(o)
    return sc


# 10 --------------------------------------------------------------- books + candle
def book(o, x0, y0, x1, y1, ramp):
    m = mrect(x0, y0, x1, y1)
    o.tone(m, ramp, t_cylh((y0 + y1) / 2, (y1 - y0) / 2 + 1) * .9)
    for bx in (x0 + 3, x1 - 4):
        o.tone(mrect(bx, y0, bx + 1, y1), 'gold', t_cylh((y0 + y1) / 2, (y1 - y0) / 2 + 1))
    lx = (x0 + x1) // 2
    o.fill(mrect(lx - 5, y0 + 2, lx + 5, y1 - 2), R['gold'][1])
    o.fill(mrect(lx - 4, y0 + 3, lx + 4, y1 - 3), R['paper'][2])
    o.fill(mrect(lx - 3, y0 + 4, lx + 2, y0 + 4), R['paper'][0])
    o.fill(mrect(x0, y1, x1, y1), R[ramp][0])


def i_books():
    A = '#d08a30'; sc = card(A, (48, 18), 10)
    shadow(sc, 6, 52, 60, 58, '#0a0910')
    sm = Obj()
    sm.stroke(cubic((48, 8), (44, 4), (54, 2), (50, -3), 14), 1.4, .4, '#4a4258')
    sc.put(sm)
    o = Obj()
    book(o, 7, 46, 41, 54, 'red'); book(o, 11, 38, 39, 46, 'blue'); book(o, 9, 30, 36, 38, 'green')
    sk = Obj()
    cr = mpoly([(17, 20), (21, 18), (26, 19), (28, 23), (27, 27), (18, 27), (16, 23)])
    jw = mpoly([(19, 26), (26, 26), (25, 30), (20, 30)])
    sk.tone(cr | jw, 'bone', t_pillow(cr | jw, 3))
    sk.fill(mrect(18, 23, 20, 24), '#0d0614'); sk.fill(mrect(23, 23, 25, 24), '#0d0614'); sk.px(22, 26, '#0d0614')
    sk.fill(mrect(21, 28, 21, 30) | mrect(23, 28, 23, 30), R['bone'][1])
    o.put(sk)
    o.rim(lt(A, .3), .4)
    o.outline()
    sc.put(o)
    c = Obj()
    c.tone(mpoly([(40, 52), (58, 52), (55, 56), (43, 56)]), 'gold', t_pillow(mpoly([(40, 52), (58, 52), (55, 56), (43, 56)]), 2))
    wax = mrect(45, 27, 52, 52)
    c.tone(wax, 'paper', t_cylv(48, 5) * .95 + .1)
    c.fill(mrect(45, 27, 52, 27), R['paper'][2])
    for x, l in ((46, 9), (47, 4), (51, 6), (49, 2)):
        c.fill(mrect(x, 27, x, 27 + l), R['paper'][4]); c.px(x, 28 + l, R['paper'][3])
    c.fill(mrect(48, 23, 48, 26), '#0d0508')
    c.rim(lt(A, .3), .5, 'l')
    c.outline()
    sc.put(c)
    f = Obj()
    flame = mpoly(bezier((45, 22), (44, 14), (50, 6), 10) + bezier((50, 6), (49, 13), (52, 17), 6) + bezier((52, 17), (53, 22), (49, 24), 6))
    f.tone(flame, 'flame', 0.35 + t_radial(48.5, 21, 10) * 1.0)
    f.fill(mrect(48, 21, 49, 23), R['blue'][3])
    sc.put(f)
    s = Obj()
    sparkle(s, 40, 14, 1); s.px(42, 22, '#fff6c0'); s.px(55, 18, '#ffc83c'); s.px(53, 10, '#ffc83c')
    sc.put(s)
    return sc


# 11 --------------------------------------------------------------- signpost + crow
def i_sign():
    A = '#3a9088'; sc = card(A, (32, 30), 11)
    o = Obj()
    mound = mell(10, 49, 54, 64) & (YY <= 57)
    o.tone(mound, 'moss', t_pillow(mound, 3) * .8)
    for x, c in ((14, -4), (18, 3), (42, -3), (47, 4), (51, 2)):
        o.stroke(bezier((x, 52), (x + c / 2, 49), (x + c, 46), 8), 1.6, .3, R['moss'][2])
    o.facets((40, 53), [(37, 55), (38, 51), (42, 50), (44, 54)], 'stone')
    o.outline()
    sc.put(o)
    p = Obj()
    post = mpoly([(29, 55), (34, 55), (35, 32), (34, 12), (30, 11), (30, 32)])
    p.tone(post, 'wood', t_pillow(post, 3) * .9)
    for y in (22, 36, 46):
        p.fill(mrect(31, y, 32, y), R['wood'][1])
    p.stroke(bezier((34, 44), (40, 42), (43, 37), 10), 2, .4, R['wood'][2])
    p.outline()
    sc.put(p)
    for pts, k in (([(18, 17), (47, 15), (55, 19), (48, 25), (19, 27), (21, 22)], 0),
                   ([(46, 31), (17, 33), (9, 38), (17, 43), (46, 41), (43, 36)], 1)):
        b = Obj(); m = mpoly(pts)
        b.tone(m, 'wood', t_pillow(m, 2) * (.95 - .1 * k))
        y0 = int(pts[0][1]) + 4
        b.fill(mline([(22 - k * 8, y0 - k), (40 - k * 10, y0 - 1 - k)]) & m, R['wood'][1])
        b.fill(mline([(28 - k * 10, y0 + 4 - k), (45 - k * 12, y0 + 3 - k)]) & m, R['wood'][1])
        for nx in (24 - k * 6, 43 - k * 6):
            b.px(nx, y0 + 1, R['steel'][3]); b.px(nx, y0 + 2, R['steel'][1])
        b.rim(lt(A, .3), .45)
        b.outline()
        sc.put(b)
    cr = Obj()
    body = mpoly([(28, 11), (31, 6), (35, 5), (38, 8), (37, 11), (33, 12)])
    cr.fill(body, '#1a1624'); cr.fill(mpoly([(28, 11), (22, 13), (26, 9)]), '#141019')
    cr.fill(mcircle(36.5, 5, 2.3), '#1a1624')
    cr.fill(mpoly([(38, 4), (42, 5), (38, 6)]), '#6a6478')
    cr.px(37, 4, '#ff3030')
    cr.fill(mline([(32, 7), (36, 8)]), '#3a3450')
    cr.rim(lt(A, .4), .6, 'tl')
    cr.outline('#07060b')
    sc.put(cr)
    return sc


# 12 --------------------------------------------------------------- chest
def i_chest():
    A = '#e0a030'; sc = card(A, (32, 26), 12)
    rays = Obj()
    for a in (-150, -120, -90, -60, -30):
        r = math.radians(a)
        for d in range(6, 22, 2):
            rays.px(int(32 + d * 1.4 * math.cos(r)), int(28 + d * math.sin(r)), mix('#0f0d17', A, .45))
    sc.put(rays)
    o = Obj()
    body = mrect(11, 32, 53, 53)
    o.tone(body, 'wood', t_pillow(body, 3) * .85)
    for y in (38, 44, 49):
        o.fill(mrect(12, y, 52, y), R['wood'][0]); o.fill(mrect(12, y + 1, 52, y + 1), R['wood'][3])
    lid = mell(11, 12, 53, 42) & (YY <= 27)
    o.tone(lid, 'wood', t_cylh(27, 15) * .9)
    o.fill(mrect(11, 27, 53, 27), R['wood'][0])
    o.fill(mrect(12, 28, 52, 31), R['flame'][3]); o.fill(mrect(12, 29, 52, 30), R['flame'][4])
    for x0 in (15, 46):
        band = mrect(x0, 8, x0 + 3, 53) & (lid | body)
        o.tone(band & lid, 'dsteel', t_cylh(27, 15))
        o.tone(band & body, 'dsteel', t_cylv(x0 + 1.5, 2.5))
        for y in (16, 22, 35, 41, 47):
            o.px(x0 + 1, y, R['dsteel'][4]); o.px(x0 + 2, y + 1, R['dsteel'][0])
    o.tone(mrect(11, 51, 53, 53), 'dsteel', t_cylh(52, 2))
    for cx in (11, 53):
        o.fill(mpoly([(cx - 2, 53), (cx + 2, 53), (cx, 57)]), R['dsteel'][3])
    plate = mpoly([(28, 33), (36, 33), (36, 40), (32, 44), (28, 40)])
    o.tone(plate, 'gold', t_pillow(plate, 2))
    o.fill(mrect(31, 35, 33, 37), '#0d0508'); o.fill(mrect(32, 38, 32, 40), '#0d0508'); o.px(32, 36, R['flame'][3])
    o.rim(lt(A, .3), .45)
    o.outline()
    sc.put(o)
    c = Obj()
    for x, y in ((5, 54), (11, 55), (7, 51), (47, 55), (53, 54), (50, 51)):
        coin_flat(c, x, y)
    coin_up(c, 17, 54, 3); gem(c, 44, 55, 'red', 2)
    c.outline()
    sc.put(c)
    return sc


# 13 --------------------------------------------------------------- orb + arrow
def i_orb():
    A = '#c0283c'; sc = card(A, (32, 32), 13)
    a = Obj(); a.rod((11, 53), (50, 14), 2.6, 'wood'); a.outline(); sc.put(a)
    o = Obj()
    orb = mcircle(32, 32, 15)
    o.tone(orb, 'red', t_sphere(30, 30, 16) * .9)
    for p in (((20, 38), (26, 26), (38, 30)), ((44, 28), (38, 40), (26, 38))):
        o.stroke(bezier(*p, 16), 2, .4, R['red'][1])
    for pts in ([(32, 32), (37, 37), (38, 42), (42, 45)], [(32, 32), (26, 36), (22, 35)], [(32, 32), (36, 27), (41, 26)], [(32, 32), (30, 25), (26, 22)]):
        o.fill(mline(pts) & orb, '#ffd070')
    o.fill(mcircle(32, 32, 1.8), '#fff6c0')
    o.fill(mpoly([(21, 25), (25, 20), (28, 20), (23, 25)]), R['red'][4]); o.px(24, 21, '#ffffff')
    o.rim(lt(A, .3), .5)
    o.outline()
    sc.put(o)
    b = Obj()
    b.rod((44, 20), (50, 14), 2.6, 'wood')
    head = mpoly([(58, 5), (47, 10), (50, 11), (48, 15), (53, 13), (53, 16)])
    b.tone(head, 'steel', t_pillow(head, 2) + .05)
    b.fill(mline([(57, 6), (50, 13)]), R['steel'][4])
    for pts in ([(15, 47), (8, 44), (5, 49), (12, 51)], [(17, 49), (19, 56), (14, 59), (13, 52)]):
        m = mpoly(pts); b.tone(m, 'blood', t_pillow(m, 2) + .1)
    b.rod((9, 55), (18, 46), 2.2, 'wood')
    b.outline()
    sc.put(b)
    return sc


# 14 --------------------------------------------------------------- crystal heart
def i_heart():
    A = '#d0406a'; sc = card(A, (32, 24), 14)
    p = Obj()
    top = mpoly([(16, 44), (48, 44), (45, 48), (19, 48)])
    p.tone(top, 'stone', t_pillow(top, 2) + .05)
    col = mrect(23, 48, 41, 53); p.tone(col, 'stone', t_cylv(31, 10))
    for x in (27, 32, 37):
        p.fill(mrect(x, 49, x, 52), R['stone'][1])
    base = mpoly([(19, 54), (45, 54), (49, 58), (15, 58)]); p.tone(base, 'stone', t_pillow(base, 2))
    for x in (16, 48):
        p.facets((x, 41), [(x, 36), (x + 2, 41), (x, 44), (x - 2, 41)], 'stone')
    p.fill(mrect(19, 44, 45, 44), mix(R['stone'][3], A, .45))
    p.outline()
    sc.put(p)
    o = Obj()
    hp = [(32, 15), (27, 9), (19, 8), (13, 14), (13, 22), (20, 31), (32, 41), (44, 31), (51, 22), (51, 14), (45, 8), (37, 9)]
    o.facets((30, 22), hp, 'red', .02)
    inner = [(32, 19), (28, 15), (23, 15), (20, 19), (21, 24), (32, 33), (43, 24), (44, 19), (41, 15), (36, 15)]
    o.facets((31, 22), inner, 'red', .18)
    for q in inner:
        o.fill(mline([(31, 22), q]), R['red'][3])
    o.pts([(19, 11), (20, 10), (21, 10), (17, 13), (17, 14)], '#ffd8d0')
    o.rim(lt(A, .3), .5)
    o.outline()
    sc.put(o)
    s = Obj()
    sparkle(s, 10, 12, 2, '#ffe0e8', '#ff7aa0'); sparkle(s, 54, 32, 1, '#ffe0e8', '#ff7aa0'); sparkle(s, 52, 6, 1, '#ffe0e8', '#ff7aa0')
    sc.put(s)
    return sc


# 15 --------------------------------------------------------------- chalice
def i_chalice():
    A = '#a01828'; sc = card(A, (32, 22), 15)
    o = Obj()
    foot = mpoly([(28, 45), (36, 45), (44, 52), (40, 55), (24, 55), (20, 52)])
    o.tone(foot, 'gold', t_pillow(foot, 3))
    o.tone(mrect(30, 34, 33, 46), 'gold', t_cylv(31.5, 2.5))
    o.facets((31.5, 40), [(31.5, 36), (38, 40), (31.5, 44), (25, 40)], 'gold')
    bowl = mpoly([(15, 13), (49, 13), (46, 24), (40, 32), (35, 35), (29, 35), (24, 32), (18, 24)])
    o.tone(bowl, 'gold', t_cylv(30, 17) * .95)
    o.fill(mline([(17, 21), (47, 21)]) & bowl, R['gold'][1]); o.fill(mline([(17, 20), (47, 20)]) & bowl, R['gold'][4])
    for x in (20, 26, 32, 38, 44):
        o.fill(mpoly([(x - 2, 22), (x + 2, 22), (x, 27)]) & bowl, R['gold'][1])
    o.tone(mell(14, 10, 50, 16), 'gold', t_cylv(30, 18) + .1)
    o.tone(mell(16, 11, 48, 15), 'blood', t_radial(24, 12, 20) + .25)
    o.fill(mrect(21, 12, 25, 12), R['blood'][4])
    for x, l in ((19, 7), (36, 12), (44, 5), (28, 4)):
        d = mrect(x, 15, x + 1, 15 + l) | mcircle(x + 1, 16 + l, 1.5)
        o.fill(d, R['blood'][2]); o.fill(mrect(x, 15, x, 14 + l), R['blood'][3])
    gem(o, 32, 28, 'red', 3); gem(o, 23, 25, 'blue', 2); gem(o, 41, 25, 'emerald', 2)
    o.rim(lt(A, .35), .5)
    o.outline()
    sc.put(o)
    s = Obj()
    for x, y in ((24, 59), (25, 59), (36, 59), (37, 58)):
        s.px(x, y, R['blood'][2])
    sparkle(s, 10, 20, 1); sparkle(s, 54, 40, 1)
    sc.put(s)
    return sc


# 16 --------------------------------------------------------------- thorn sprout
def i_sprout():
    A = '#30a070'; sc = card(A, (32, 28), 16)
    soil = Obj()
    m = mell(13, 47, 51, 64) & (YY <= 57)
    soil.tone(m, 'wood', t_pillow(m, 3) * .8)
    for x, y in ((20, 52), (35, 54), (42, 51), (27, 55)):
        soil.px(x, y, R['wood'][0]); soil.px(x + 1, y, R['wood'][3])
    soil.outline()
    sc.put(soil)
    o = Obj()
    stem = cubic((32, 53), (24, 42), (38, 28), (32, 12), 40)
    for i in range(len(stem) - 1):
        o.rod(stem[i], stem[i + 1], 3 - i * .03, 'green')
    for i in range(6, 36, 5):
        (x, y), (x2, y2) = stem[i], stem[i + 1]
        sg = 1 if (i // 5) % 2 else -1
        o.fill(mpoly([(x, y - 1), (x + sg * 4, y - 2), (x, y + 1)]), R['bone'][3])
    for base, tip, w, bend in (((30, 44), (10, 38), 5, -4), ((33, 36), (53, 28), 5, 4), ((32, 26), (16, 16), 4, -3), ((33, 20), (47, 10), 4, 3)):
        pts, _ = leaf_poly(base, tip, w, bend, 18)
        pts = [(x, y) if j % 3 else (x + (2 if x > 32 else -2) * .5, y - 1) for j, (x, y) in enumerate(pts)]
        lm = mpoly(pts)
        o.tone(lm, 'green', t_pillow(lm, 3))
        o.fill(mline([base, tip]) & lm, R['green'][1])
    bud = mpoly(leaf_poly((32, 14), (32, 4), 3)[0])
    o.tone(bud, 'emerald', t_pillow(bud, 2) + .15)
    o.rim(lt(A, .3), .5)
    o.outline()
    sc.put(o)
    g = Obj()
    gem(g, 11, 22, 'emerald', 3); gem(g, 53, 42, 'emerald', 3); gem(g, 52, 13, 'emerald', 2); gem(g, 14, 48, 'emerald', 2)
    g.outline()
    sparkle(g, 22, 7, 1, '#ffffff', '#3cd0a0'); sparkle(g, 42, 5, 1, '#ffffff', '#3cd0a0')
    sc.put(g)
    return sc


# 17 --------------------------------------------------------------- spear
def i_spear():
    A = '#d07038'; sc = card(A, (40, 24), 17)
    r = Obj()
    for k, (dx, c) in enumerate(((0, (22, 50)), (3, (30, 52)), (-2, (18, 42)))):
        r.stroke(cubic((38, 27), (36 + dx, 34), (c[0] + 8, c[1] - 6), c, 18), 2.6, .5, R['red'][2 + (k % 2)])
    r.outline()
    sc.put(r)
    o = Obj()
    o.rod((7, 58), (42, 23), 3.2, 'wood')
    o.facets((7, 58), [(4, 58), (7, 55), (10, 58), (7, 61)], 'dsteel')
    for k in range(4):
        cx, cy = 41 - k * 2.2, 24 + k * 2.2
        o.fill(mline([(cx - 2, cy - 2), (cx + 2, cy + 2)]), R['leather'][3 if k % 2 else 2])
    o.rod((41, 24), (45, 20), 3.8, 'dsteel')
    for pts in ([(42, 19), (38, 13), (45, 17)], [(46, 23), (52, 27), (44, 21)]):
        m = mpoly(pts); o.tone(m, 'steel', t_pillow(m, 1.5) * .9)
    d, sd, t, (nx, ny) = seg((43, 22), (59, 4))
    hw = 4.6 * (1 - t) ** .6 * (1 + .3 * np.sin(t * 3 * math.pi))
    head = (np.abs(sd) <= hw + .3) & (t > 0) & (t < 1) & (d < 5.5)
    o.fill(head, R['steel'][3])
    o.fill(head & (sd > 0.5), R['steel'][2]); o.fill(head & (sd > 2), R['steel'][1])
    o.fill(head & (sd < -1.8), R['steel'][4])
    o.fill(head & (np.abs(sd) < .6), R['steel'][4])
    o.rim(lt(A, .3), .5)
    o.outline()
    sc.put(o)
    s = Obj(); sparkle(s, 55, 14, 1, '#ffffff', '#9aa4bc'); sc.put(s)
    return sc


# 18 --------------------------------------------------------------- dark knight
def i_knight():
    A = '#5a6aa0'; sc = card(A, (32, 26), 18)
    cp = Obj()
    cape = mpoly([(17, 30), (47, 30), (52, 56), (48, 53), (45, 58), (41, 54), (36, 59), (31, 54), (26, 58), (22, 53), (17, 57), (13, 55)])
    cp.tone(cape, 'blood', t_pillow(cape, 4) * .85)
    for x in (22, 30, 38, 44):
        cp.fill(mline([(x, 34), (x + (x - 32) // 4, 52)]) & cape, R['blood'][1])
    cp.outline()
    sc.put(cp)
    o = Obj()
    plate = mpoly([(21, 29), (43, 29), (42, 40), (37, 50), (27, 50), (22, 40)])
    o.tone(plate, 'dsteel', t_cylv(31, 12))
    o.fill(mrect(32, 31, 32, 49) & plate, R['dsteel'][4]); o.fill(mrect(33, 31, 33, 49) & plate, R['dsteel'][1])
    for y in (42, 46):
        o.fill(mline([(23 + (y - 42), y), (41 - (y - 42), y)]), R['dsteel'][0])
        o.fill(mline([(23 + (y - 42), y + 1), (41 - (y - 42), y + 1)]), R['dsteel'][3])
    o.fill(mpoly([(25, 32), (29, 32), (31, 39), (25, 36)]), R['dsteel'][3])
    lp = [(10, 31), (17, 24), (27, 26), (28, 32), (22, 37), (13, 38)]
    lp2 = [(12, 37), (23, 36), (21, 42), (14, 42)]
    for pts in (lp2, mirror(lp2), lp, mirror(lp)):
        m = mpoly(pts); o.tone(m, 'dsteel', t_pillow(m, 3))
        o.fill(m & ~np.roll(m, -1, 0), R['dsteel'][0])
    for pts in ([(14, 26), (11, 18), (18, 24)], mirror([(14, 26), (11, 18), (18, 24)])):
        o.fill(mpoly(pts), R['dsteel'][3])
    helm = mpoly([(32, 3), (39, 6), (42, 13), (42, 24), (38, 29), (26, 29), (22, 24), (22, 13), (25, 6)])
    o.tone(helm, 'dsteel', t_pillow(helm, 5))
    o.fill(mrect(32, 4, 32, 28) & helm, R['dsteel'][4]); o.fill(mrect(33, 5, 33, 28) & helm, R['dsteel'][1])
    o.fill(mpoly([(24, 14), (31, 16), (31, 18), (24, 17)]), '#07050a'); o.fill(mpoly(mirror([(24, 14), (31, 16), (31, 18), (24, 17)])), '#07050a')
    o.fill(mrect(26, 16, 28, 16), '#ff3a2a'); o.fill(mrect(36, 16, 38, 16), '#ff3a2a'); o.px(27, 16, '#ffb080'); o.px(37, 16, '#ffb080')
    for x in (27, 29, 35, 37):
        o.px(x, 23, '#07050a'); o.px(x, 25, '#07050a')
    o.rim(lt(A, .35), .55)
    o.outline()
    sc.put(o)
    return sc


# 19 --------------------------------------------------------------- sword in stone
def i_stone():
    A = '#d8a838'; sc = card(A, (32, 24), 19)
    s0 = Obj()
    for k in range(6):
        a = math.radians(-165 + k * 30)
        for rr in range(16, 27, 2):
            s0.px(int(32 + rr * math.cos(a)), int(24 + rr * math.sin(a)), mix('#0f0d17', A, .4))
    sc.put(s0)
    o = Obj()
    blade = mpoly([(29, 22), (35, 22), (35, 44), (29, 44)])
    o.fill(blade, R['steel'][3]); o.fill(blade & (XX <= 31), R['steel'][4]); o.fill(blade & (XX >= 34), R['steel'][2])
    o.fill(mrect(35, 22, 35, 44), R['steel'][1]); o.fill(mrect(32, 23, 32, 38), R['steel'][1])
    for y in (26, 30, 34):
        o.px(32, y, '#7ad0ff'); o.px(32, y + 1, '#3c88d0')
    for sg in (1, -1):
        o.stroke(cubic((32, 21), (32 + sg * 8, 22), (32 + sg * 12, 21), (32 + sg * 15, 15), 16), 3.2, 1.6, R['gold'][3])
    g = o.mask() & ~blade
    o.tone(g, 'gold', t_cylh(20, 3))
    o.tone(mrect(30, 9, 34, 19), 'leather', t_cylv(32, 3))
    for y in range(10, 19, 2):
        o.px(30, y, R['leather'][1]); o.px(31, y + 1, R['leather'][1]); o.px(33, y, R['leather'][1])
    o.facets((32, 6), [(32, 1), (35, 6), (32, 9), (29, 6)], 'gold')
    o.px(32, 6, R['red'][3])
    o.rim(lt(A, .3), .45)
    o.outline()
    sc.put(o)
    st = Obj()
    rp = [(7, 59), (9, 50), (15, 43), (24, 40), (31, 39), (38, 38), (47, 41), (54, 48), (57, 59)]
    st.fill(mpoly(rp) & mrect(4, 4, 59, 59), R['stone'][2])
    st.facets((33, 50), rp[:-1] + [(57, 59)], 'stone')
    st.clear(~mrect(4, 4, 59, 59))
    for pts in ([(14, 50), (18, 53), (17, 58)], [(46, 46), (49, 52)], [(28, 46), (31, 50), (30, 56)]):
        st.fill(mline(pts), R['stone'][0])
    for x, y in ((12, 47), (13, 46), (14, 46), (15, 45), (20, 42), (21, 42), (22, 41), (44, 40), (45, 41)):
        st.px(x, y, R['moss'][3]); st.px(x, y + 1, R['moss'][2])
    st.fill(mrect(29, 39, 35, 39), R['stone'][0])
    st.rim(lt(A, .3), .35)
    st.outline()
    sc.put(st)
    s = Obj()
    sparkle(s, 12, 18, 2); sparkle(s, 52, 12, 2); sparkle(s, 22, 32, 1); sparkle(s, 45, 32, 1)
    sc.put(s)
    return sc


# 20 --------------------------------------------------------------- whirling blade
def slash(o, cx, cy, r, a0, a1, wmax, cols, n=40):
    pts = [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(a0, a1, n)]
    for i, (x, y) in enumerate(pts):
        w = wmax * math.sin(math.pi * i / (n - 1)) ** 0.8 * (i / (n - 1)) ** .4
        if w > .5:
            o.fill(mcircle(x, y, w / 2), cols[0])
    for i, (x, y) in enumerate(pts):
        w = (wmax - 2) * math.sin(math.pi * i / (n - 1)) * (i / (n - 1)) ** .6
        if w > .6:
            o.fill(mcircle(x, y, w / 2), cols[1])


def i_spin():
    A = '#3a80c8'; sc = card(A, (32, 32), 20)
    b = Obj()
    slash(b, 32, 32, 23, math.radians(150), math.radians(290), 5, (R['blue'][2], R['blue'][4]))
    slash(b, 32, 32, 23, math.radians(-30), math.radians(110), 5, (R['blue'][2], R['blue'][4]))
    slash(b, 32, 32, 17, math.radians(200), math.radians(300), 3, (R['blue'][1], R['blue'][3]))
    sc.put(b)
    o = Obj()
    o.rod((24, 40), (50, 14), 4.2, 'steel', bevel=True)
    o.fill(mline([(26, 38), (48, 16)]), R['steel'][1])
    tip = mpoly([(48, 13), (57, 6), (51, 16)])
    o.tone(tip, 'steel', t_pillow(tip, 1.5) + .1)
    o.stroke(cubic((18, 34), (22, 38), (26, 42), (30, 46), 12), 2.8, 2.8, R['gold'][3])
    o.fill(mpoly([(16, 31), (19, 34), (17, 35)]) | mpoly([(33, 48), (30, 45), (29, 47)]), R['gold'][2])
    o.rod((23, 41), (16, 48), 2.6, 'leather')
    o.facets((14.5, 49.5), [(14.5, 46), (18, 49.5), (14.5, 53), (11, 49.5)], 'gold')
    o.rim(lt(A, .35), .55)
    o.outline()
    sc.put(o)
    f = Obj()
    sparkle(f, 12, 14, 1, '#ffffff', '#4c98e8'); sparkle(f, 52, 50, 2, '#ffffff', '#4c98e8'); sparkle(f, 8, 40, 1, '#ffffff', '#4c98e8')
    sc.put(f)
    return sc


# 21 --------------------------------------------------------------- winged boot
def i_boot():
    A = '#4a98d0'; sc = card(A, (30, 30), 21)
    shadow(sc, 16, 53, 60, 58, '#0a0910')
    w = Obj()
    for tip, wd in (((9, 3), 3.6), ((4, 11), 4), ((3, 20), 4), ((6, 28), 3.6), ((12, 35), 3)):
        pts, _ = leaf_poly((24, 22), tip, wd, -2.5)
        m = mpoly(pts); w.tone(m, 'white', t_pillow(m, 2) + .05)
        w.fill(mline([(24, 22), tip]) & m, R['white'][1])
    cov = mpoly([(14, 14), (22, 12), (27, 18), (25, 28), (17, 26)])
    w.tone(cov, 'white', t_pillow(cov, 3) + .1)
    for y in (17, 21, 25):
        w.fill(mline([(16, y), (21, y - 2)]) & cov, R['white'][2])
    w.rim(lt(A, .3), .5, 'bl')
    w.outline()
    sc.put(w)
    o = Obj()
    boot = mpoly([(21, 15), (37, 15), (37, 38), (45, 41), (52, 42), (58, 38), (58, 44), (52, 50), (21, 51)])
    o.tone(boot, 'leather', t_pillow(boot, 4))
    cuff = mpoly([(18, 8), (23, 12), (28, 8), (33, 12), (38, 8), (40, 17), (19, 17)])
    o.tone(cuff, 'leather', t_pillow(cuff, 2.5) + .1)
    o.fill(mrect(19, 17, 39, 17), R['leather'][0])
    for y in (24, 33):
        o.tone(mrect(21, y, 37, y + 2), 'leather', t_cylh(y + 1, 2) * .7)
        bk = mrect(31, y - 1, 35, y + 3)
        o.tone(bk, 'gold', t_pillow(bk, 1.5))
        o.px(31, y - 1, R['gold'][4])
    o.fill(mline([(25, 48), (52, 48)]), R['leather'][2])
    o.tone(mrect(20, 50, 55, 53), 'leather', t_cylh(51.5, 2.5) * .5)
    o.tone(mpoly([(20, 50), (28, 50), (27, 57), (21, 57)]), 'leather', .3)
    o.fill(mrect(44, 42, 50, 42), R['leather'][4])
    o.rim(lt(A, .3), .45)
    o.outline()
    sc.put(o)
    return sc


# 22 --------------------------------------------------------------- grimoire
def i_magicbook():
    A = '#4070d8'; sc = card(A, (32, 22), 22)
    t = Obj()
    for x, y0, y1 in ((25, 31, 43), (29, 28, 45), (35, 28, 45), (39, 31, 43)):
        for y in range(y0, y1):
            if (y + x) % 5 < 2:
                t.px(x, y, R['blue'][3] if (y + x) % 5 == 0 else R['blue'][2])
    for x, y in ((27, 34), (37, 37), (33, 31), (30, 40), (24, 36), (40, 33)):
        t.px(x, y, R['blue'][4])
    sc.put(t)
    o = Obj()
    cover = mpoly([(5, 45), (32, 50), (59, 45), (59, 51), (32, 57), (5, 51)])
    o.tone(cover, 'purple', t_pillow(cover, 2) * .65)
    for x in (6, 57):
        o.fill(mrect(x - 1, 50, x + 1, 52), R['gold'][3])
    pl = [(32, 43), (24, 39), (15, 38), (7, 41), (7, 48), (15, 46), (24, 47), (32, 51)]
    o.fill(mpoly(pl), R['paper'][3]); o.fill(mpoly(mirror(pl)), R['paper'][2])
    o.fill(mpoly(pl) & (XX > 28), R['paper'][2]); o.fill(mpoly(mirror(pl)) & (XX < 36), R['paper'][1])
    for row in (0, 2, 4):
        for x in list(range(10, 27)) + list(range(38, 55)):
            xx = x if x < 32 else 64 - x
            y = 42 + row - (1 if 15 < xx < 25 else 0) + (1 if xx > 27 else 0)
            if (x + row) % 6:
                o.px(x, y, R['paper'][0] if x > 32 else R['paper'][1])
    o.fill(mline([(32, 44), (32, 51)]), R['paper'][0])
    o.rim(lt(A, .35), .5)
    o.outline()
    sc.put(o)
    g = Obj()
    g.fill(mcircle(32, 20, 7.5), R['blue'][1]); g.fill(mcircle(32, 20, 5.8), R['blue'][2])
    g.fill(mcircle(31.5, 19.5, 4), R['blue'][3]); g.fill(mcircle(31, 19, 2.2), R['blue'][4]); g.px(30, 18, '#ffffff')
    for a in range(0, 360, 45):
        r = math.radians(a + 22)
        for d in (10, 12):
            g.px(int(32 + d * math.cos(r)), int(20 + d * math.sin(r) * .8), R['blue'][3] if d == 10 else R['blue'][2])
    sc.put(g)
    s = Obj()
    for x, y, k in ((12, 12, 2), (52, 10, 1), (48, 33, 1), (15, 32, 1), (42, 4, 1), (22, 5, 1)):
        sparkle(s, x, y, k, '#ffffff', '#4c98e8')
    sc.put(s)
    return sc


ICONS = [i_skull, i_turtle, i_mushroom, i_dragon, i_wanted, i_feather, i_bag, i_scales,
         i_owl, i_books, i_sign, i_chest, i_orb, i_heart, i_chalice, i_sprout,
         i_spear, i_knight, i_stone, i_spin, i_boot, i_magicbook]
