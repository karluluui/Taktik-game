"""Series 3 redone at dragon detail level: close-up motif, swirl background."""
import sys
from cards_hd3 import *
from cards_hd3 import _j, _perp
import card_dragon as cd

GOLDBG = ['#0b0608', '#140a0c', '#1e0f0e', '#2c1810', '#3e2212', '#542e14', '#6e3c16', '#8e4e18', '#b4681c', '#d88a24', '#f0b040', '#fcd870']
GSMOKE = ['#120c0c', '#201614', '#30221c', '#443028', '#5c4234', '#785844', '#987458']


def coin_pile(o, top, seed=5, x0=2, x1=94, n=420, y1=140, cx=46):
    rng = np.random.RandomState(seed)
    mound = np.zeros((H, W), bool)
    for x in range(W):
        mound[:, x] = YY[:, x] >= np.interp(x, [p[0] for p in top], [p[1] for p in top])
    o.tone(mound, 'gold', t_pillow(mound, 8) * .5)
    coins = sorted((rng.uniform(top[0][1] - 4, y1), rng.uniform(x0, x1)) for _ in range(n))
    ymin = min(p[1] for p in top)
    for y, x in coins:
        w = 3.5 + (y - ymin) / (y1 - ymin) * 5 + rng.uniform(-.8, .8)
        yy, xx = int(y), int(x)
        if not mound[min(H - 1, yy + 1), min(W - 1, int(x + w / 2))]:
            continue
        hgt = max(2, int(w * .45))
        m = mell(xx, yy, xx + int(w), yy + hgt)
        tp = 0.35 + 0.5 * np.clip(1 - np.hypot(x - cx, y - ymin) / 60, 0, 1) + rng.uniform(-.08, .08)
        t = np.full((H, W), tp) + .18 * (YI == yy + 1) - .22 * (YI >= yy + hgt) - .1 * ((XI == xx) | (XI == xx + int(w)))
        o.tone(m, 'gold', t, tex=0.04)
        if rng.rand() < .08:
            o.px(xx + 1, yy + 1, '#ffffff')
    return mound


def crack(o, pts, m, glow='#ffd060', core='#fff4c0', halo=None):
    c = mline(pts) & m
    if halo:
        o.fill(ndimage.binary_dilation(c) & ~c & m, halo)
    o.fill(c, glow)
    o.px(*pts[len(pts) // 2], core)


# =============================================================== 11 PIGGY (epic)
def card_piggy():
    cam_id(); light([-0.45, -0.35, 0.82]); RIMMIX[0] = '#ffc060'
    o = storm_bg(GOLDBG, GSMOKE, '#ffc060', '#fff4c0', '#c87a20')
    glow_add(o, 48, 66, 60, '#ffb040', .3)
    p = Obj()
    PK = ramp('#12030c', '#ffc8d0', 10, '#9a3450')
    HL = ramp('#2a0812', '#ff9aaa', 8, '#a03048')
    ed, hl = cd.scale_tex(4, 4)
    # ears (behind head)
    for pts, k in (([(16, 44), (10, 18), (14, 12), (34, 30)], .7), ([(80, 44), (86, 18), (82, 12), (62, 30)], .75)):
        e = mpoly(pts); p.tone(e, PK, t_pillow(e, 4) * k, tex=.04)
    for pts in ([(18, 38), (14, 20), (16, 17), (30, 32)], [(78, 38), (82, 20), (80, 17), (66, 32)]):
        e = mpoly(pts); p.tone(e, HL, t_pillow(e, 2) * .5)
    # body bulges at the sides (seen from front)
    body = mell(4, 50, 92, 118)
    p.tone(body & ~p.mask(), PK, t_sphere(36, 64, 48, 44, amb=.06) * .75, tex=.05)
    # head
    head = mpoly([(20, 34), (48, 24), (76, 34), (84, 58), (80, 84), (66, 100), (48, 104), (30, 100), (16, 84), (12, 58)])
    p.tone(head, PK, t_sphere(36, 48, 40, 46, amb=.08) * 1.0, tex=.05)
    # glaze: subtle mottled speckles + gloss highlight
    rng = np.random.RandomState(51)
    for _ in range(90):
        x, y = rng.randint(6, 90), rng.randint(26, 116)
        if p.mask()[y, x]:
            p.px(x, y, PK[3] if rng.rand() < .5 else PK[6])
    p.fill(mpoly([(26, 40), (34, 34), (40, 34), (32, 42)]), PK[8])
    p.fill(mpoly([(28, 38), (32, 36), (30, 39)]), '#ffffff')
    # brows/forehead folds
    for pts in ([(26, 50), (34, 47), (43, 51)], [(70, 50), (62, 47), (53, 51)]):
        b_ = Obj(); b_.stroke(pts, 3, 2, '#ffffff'); bm = b_.mask() & head
        p.tone(bm, PK, t_pillow(bm, 1.5) * .6 + .1)
    p.fill(mline([(42, 38), (48, 36), (54, 38)]) & head, PK[3])
    # eyes – small, sly, golden
    for ex, sg in ((35, 1), (61, -1)):
        e = mpoly([(ex - 6, 54 - sg * 0), (ex + 6, 54), (ex + 4, 58), (ex - 4, 58)], smooth=False)
        p.fill(e, '#1a0608')
        p.fill(mell(ex - 3, 54, ex + 3, 58), '#f0a020'); p.fill(mell(ex - 1, 54, ex + 1, 58), '#2a0a04')
        p.px(ex - 2, 55, '#ffffff')
        lid = mpoly([(ex - 7, 53), (ex + 7, 52 + sg * 1), (ex + 6, 54), (ex - 6, 55)], smooth=False)
        p.tone(lid, PK, .35)
        p.fill(mline([(ex - 6, 58), (ex + 5, 58)]), PK[2])
    # cheeks
    for cx in (24, 72):
        ch = mell(cx - 9, 62, cx + 9, 78); p.tone(ch & head, HL, t_sphere(cx - 2, 66, 9, 8) * .7 + .15)
    # snout
    sn = mell(30, 62, 66, 88)
    p.tone(sn, PK, t_sphere(44, 70, 18, 13) * .95 + .05, tex=.02)
    p.fill(sn & ~ndimage.binary_erosion(sn, iterations=1), PK[3])
    for nx in (40, 56):
        n = mell(nx - 4, 70, nx + 4, 81); p.fill(n, '#1a0408'); p.fill(n & (YY < 73), '#3a0a14')
        p.fill(n & ~ndimage.binary_erosion(n) & (YY > 77), PK[4])
    p.px(36, 66, '#ffffff'); p.px(37, 66, PK[8])
    # mouth – smug grin
    p.fill(mline(bezier((30, 91), (48, 99), (66, 91), 20), 1) & head, '#2a0610')
    p.fill(mline(bezier((32, 93), (48, 99), (64, 93), 20)) & head & ~mline(bezier((30, 92), (48, 98), (66, 92), 20)), PK[6])
    # coin slot on top of head + coin dropping in
    slot = mpoly([(36, 28), (60, 28), (59, 31), (37, 31)], smooth=False)
    p.fill(slot, '#120204'); p.fill(mline([(37, 32), (59, 32)]) & head, PK[7])
    # front hooves
    for x in (26, 70):
        lg = mpoly([(x - 9, 104), (x + 9, 104), (x + 8, 120), (x - 8, 120)])
        p.tone(lg & ~head, PK, t_cylv(x - 2, 9) * .75)
        hv = mrect(x - 8, 118, x + 8, 123); p.tone(hv, 'horn', t_cylh(120, 3) * .8)
        p.fill(mline([(x, 119), (x, 123)]), R['horn'][0])
    # golden kintsugi cracks with light leaking out
    for pts in ([(74, 34), (71, 39), (73, 43)], [(84, 78), (80, 82), (81, 87)], [(9, 70), (13, 73), (12, 77)]):
        crack(p, pts, p.mask(), '#ffc840', '#fff4c0', None)
    p.rim('#ffc060', .55, 'tr'); p.rim('#ff8a60', .3, 'bl')
    p.outline('#140408')
    # coin hoard
    h = Obj()
    coin_pile(h, [(0, 112), (20, 116), (48, 120), (76, 116), (96, 110)], seed=51, y1=140)
    h.outline()
    o.put(p); o.put(h)
    # foreground coins on the pile, partly over hooves
    c = Obj()
    for x, y in ((10, 122), (86, 120), (48, 128)):
        coin3d(c, x, y, 7, .5)
    coin3d(c, 48, 14, 9, .95); coin3d(c, 48, 4, 8, .95)
    c.outline(); o.put(c)
    glow_add(o, 48, 20, 14, '#ffe080', .25)
    s = Obj()
    for x, y, z in ((60, 10, 2), (36, 20, 1), (20, 112, 1), (78, 108, 1)):
        sparkle(s, x, y, z)
    o.put(s)
    return finish(o, '#ffc060', 51, 18)


def bg(dark, mid, hi, sdark, shi, rim, core, halo):
    return storm_bg(ramp(dark, hi, 12, mid), ramp(sdark, shi, 7), rim, core, halo)


def axes(p0, p1):
    hx, hy = p0; dx, dy = p1[0] - hx, p1[1] - hy; L = np.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    al = (XX + .5 - hx) * ux + (YY + .5 - hy) * uy
    ac = (XX + .5 - hx) * nx + (YY + .5 - hy) * ny
    return al, ac, L, (ux, uy), (nx, ny)


def scratches(o, m, n, seed, c1, c2, ln=3):
    rng = np.random.RandomState(seed)
    ys, xs = np.nonzero(m)
    for _ in range(n):
        i = rng.randint(len(xs)); x, y = xs[i], ys[i]; a = rng.rand() * 6.28
        o.fill(mline([(x, y), (x + ln * np.cos(a), y + ln * np.sin(a))]) & m, c1 if rng.rand() < .5 else c2)


# =============================================================== 1 TALLY SWORD (epic)
def card_tally():
    cam_id(); light([-0.5, -0.55, 0.67]); RIMMIX[0] = '#ff5030'
    o = storm_bg(cd.BGR, cd.SMOKE, '#ff6040', '#ffd0a0', '#c03020')
    glow_add(o, 52, 60, 56, '#ff3010', .3)
    s = Obj()
    hilt, tip = (32, 112), (72, 8)
    al, ac, L, (ux, uy), (nx, ny) = axes(hilt, tip)
    hw = np.where(al < L - 16, 8.5 - 2.2 * al / L, (8.5 - 2.2 * (L - 16) / L) * np.clip((L - al) / 16, 0, 1))
    bl = (al >= 0) & (al <= L) & (np.abs(ac) <= hw)
    # nicks in the edges
    rng = np.random.RandomState(3)
    for t in (.22, .41, .63, .8):
        sd = 1 if rng.rand() < .5 else -1
        px_, py_ = hilt[0] + ux * L * t + nx * sd * 8, hilt[1] + uy * L * t + ny * sd * 8
        bl &= ~mpoly([(px_ - ux * 2.5, py_ - uy * 2.5), (px_ - nx * sd * 3, py_ - ny * sd * 3), (px_ + ux * 2, py_ + uy * 2)], smooth=False)
    lit_side = ac < 0
    rel = np.abs(ac) / np.maximum(hw, .1)
    t = np.where(lit_side, .78, .42) + .14 * (1 - rel) - .12 * (rel > .78)
    s.tone(bl, ramp('#0a0a12', '#f4f8ff', 10, '#6a7088'), t, tex=.04)
    fuller = bl & (np.abs(ac) < 1.6) & (al > 4) & (al < L * .78)
    s.tone(fuller, ramp('#0a0a12', '#f4f8ff', 10, '#6a7088'), np.where(ac > 0, .55, .25))
    s.fill(bl & (np.abs(ac + hw - .6) < .6) & (al < L - 2), '#ffffff')
    scratches(s, bl, 26, 7, '#aab0c8', '#3a3e52')
    # blood smear on the lower blade
    sm = bl & (al < 26) & (ac > 0) & (NOISE[0] + .25 * np.sin(al * .5) > .15)
    s.tone(sm, 'blood', .35 + .25 * (ac < 0) + .1 * NOISE[0], tex=.1)
    # glowing tally marks engraved on the blade: 3 groups of IIII + strike
    for g, a0 in enumerate((40, 64)):
        for k in range(4):
            a = a0 + k * 3.2
            c = mline([(hilt[0] + ux * a + nx * 4.5, hilt[1] + uy * a + ny * 4.5), (hilt[0] + ux * a - nx * 4.5, hilt[1] + uy * a - ny * 4.5)]) & bl
            s.fill(np.roll(c, 1, 0) & bl & ~c, '#4a0806'); s.fill(c, '#ff4020')
        c = mline([(hilt[0] + ux * (a0 - 2) + nx * 5, hilt[1] + uy * (a0 - 2) + ny * 5), (hilt[0] + ux * (a0 + 12) - nx * 5, hilt[1] + uy * (a0 + 12) - ny * 5)]) & bl
        s.fill(c, '#ffb060')
    # crossguard: dark iron, curved, gold trim + skull boss
    G = ramp('#06040a', '#b8b0c8', 8, '#3a3448')
    gpts = [(hilt[0] + nx * k_ + ux * (abs(k_) ** 1.7 * .05 - 1), hilt[1] + ny * k_ + uy * (abs(k_) ** 1.7 * .05 - 1)) for k_ in np.linspace(-19, 19, 30)]
    gg = Obj(); gg.stroke(gpts, 5.5, 5.5, '#ffffff'); gm = gg.mask()
    gg2 = Obj(); gg2.stroke(gpts[:3], 7, 6, '#ffffff'); gg2.stroke(gpts[-3:], 6, 7, '#ffffff'); gm |= gg2.mask()
    s.tone(gm, 'gold', t_pillow(gm, 2) * .9, tex=.08)
    s.fill(gm & ~ndimage.binary_erosion(gm) & (YY > hilt[1] + 1), R['gold'][1])
    sk = mell(hilt[0] - 5, hilt[1] - 6, hilt[0] + 5, hilt[1] + 4)
    s.tone(sk, 'bone', t_sphere(hilt[0] - 1, hilt[1] - 3, 6) * .95)
    for ex in (-2, 2):
        s.fill(mcircle(hilt[0] + ex, hilt[1] - 1.5, 1.2), '#120404'); s.px(hilt[0] + ex, hilt[1] - 2, '#ff3010')
    s.fill(mrect(hilt[0] - 1, hilt[1] + 2, hilt[0] + 1, hilt[1] + 3), R['bone'][1])
    # grip + pommel
    g0 = (hilt[0] - ux * 5, hilt[1] - uy * 5); g1 = (hilt[0] - ux * 22, hilt[1] - uy * 22)
    s.rod(g0, g1, 3.2, 'leather')
    for t_ in np.linspace(0, 1, 8):
        x, y = g0[0] + (g1[0] - g0[0]) * t_, g0[1] + (g1[1] - g0[1]) * t_
        s.fill(mline([(x + nx * 3, y + ny * 3), (x - nx * 3 + ux * 1.5, y - ny * 3 + uy * 1.5)]) & ndimage.binary_dilation(s.mask()), R['leather'][0])
    pc = (g1[0] - ux * 4, g1[1] - uy * 4)
    pm = mcircle(*pc, 4.6); s.tone(pm, G, t_sphere(pc[0] - 1, pc[1] - 1, 5))
    s.fill(mcircle(*pc, 2.2), R['blood'][3]); s.px(int(pc[0] - 1), int(pc[1] - 1), '#ffc0a0')
    s.rim('#ff8060', .55, 'tr'); s.outline('#0a0204')
    o.put(s)
    # blood drops falling from the guard
    d = Obj()
    for x0, y0, l in ((14, 106, 8), (16, 120, 5), (50, 122, 6), (48, 134, 4)):
        d.stroke([(x0, y0), (x0, y0 + l)], 1.2, 2.4, R['blood'][3]); d.px(x0, y0 + l - 1, R['blood'][4])
    d.outline('#1a0204'); o.put(d)
    return finish(o, '#ff6040', 41, 18)


# =============================================================== 2 DICE (epic bone dice)
def bone_die(o, cx, cy, a, pips, rp, seed):
    """cube seen from above-front; pips = (top, left, right); returns mask"""
    T = [(cx, cy - a * .62), (cx + a, cy - a * .12), (cx, cy + a * .4), (cx - a, cy - a * .12)]
    Lf = [(cx - a, cy - a * .12), (cx, cy + a * .4), (cx, cy + a * 1.45), (cx - a, cy + a * .92)]
    Rf = [(cx, cy + a * .4), (cx + a, cy - a * .12), (cx + a, cy + a * .92), (cx, cy + a * 1.45)]
    full = mpoly([T[0], T[1], Rf[2], Rf[3], Lf[3], T[3]], smooth=False)
    for pts, base in ((T, .9), (Lf, .62), (Rf, .36)):
        m = mpoly(pts, smooth=False) & full
        o.tone(m, rp, base + .22 * (t_pillow(m, 2.2) - .6), tex=.12)
    # chipped corners and cracks
    rng = np.random.RandomState(seed)
    for (x, y) in ((T[1][0] - 1, T[1][1]), (Rf[3][0], Rf[3][1] - 1)):
        o.clear(mcircle(x, y, 1.6 + rng.rand()))
    for _ in range(3):
        x, y = cx + rng.uniform(-a * .8, a * .8), cy + rng.uniform(0, a * 1.2)
        o.fill(mline([(x, y), (x + rng.randint(-3, 4), y + rng.randint(2, 5)), (x + rng.randint(-4, 5), y + rng.randint(4, 8))]) & full, rp[1])
    def face_pip(p0, p1, p3, uv, shade):
        for u, v in uv:
            x = p0[0] + (p1[0] - p0[0]) * u + (p3[0] - p0[0]) * v
            y = p0[1] + (p1[1] - p0[1]) * u + (p3[1] - p0[1]) * v
            r_ = a * .13
            o.fill(mcircle(x, y, r_ + .4) & full, rp[1])
            o.fill(mcircle(x, y, r_) & full, '#3a0408')
            o.fill(mcircle(x + .5, y + .6, r_ * .6) & full, '#ff2a10' if shade > .5 else '#c01808')
            o.px(int(x + .5), int(y + .5), '#ffb070')
    P = {1: [(.5, .5)], 2: [(.25, .25), (.75, .75)], 3: [(.22, .22), (.5, .5), (.78, .78)], 4: [(.25, .25), (.75, .25), (.25, .75), (.75, .75)],
         5: [(.24, .24), (.76, .24), (.5, .5), (.24, .76), (.76, .76)], 6: [(.25, .2), (.25, .5), (.25, .8), (.75, .2), (.75, .5), (.75, .8)]}
    face_pip(T[3], T[0], T[2], P[pips[0]], 1)
    face_pip(Lf[0], Lf[1], Lf[3], P[pips[1]], .6)
    face_pip(Lf[1], Rf[1], Rf[3], P[pips[2]], .3)
    return full


def card_dice():
    cam_id(); light([-0.45, -0.7, 0.55]); RIMMIX[0] = '#9aff70'
    o = bg('#020604', '#1c6a2a', '#d8ffb0', '#040a06', '#4a7a50', '#9aff70', '#eaffd0', '#3ac040')
    glow_add(o, 48, 72, 58, '#60e050', .22)
    # ghostly green fire trails behind the tumbling dice
    f = Obj()
    GF = ramp('#041a08', '#e8ffd0', 7, '#40c040')
    for pts, w in ((cubic((10, 10), (14, 30), (20, 40), (30, 48), 30), 5), (cubic((20, 62), (34, 76), (44, 86), (56, 94), 30), 6)):
        f.stroke(pts, 1, w, GF[2]); f.stroke(pts, .5, w * .5, GF[4])
    o.put(f); glow_add(o, 34, 52, 26, '#80ff60', .2); glow_add(o, 60, 98, 28, '#80ff60', .2)
    BN = ramp('#1a1210', '#fff8e8', 9, '#b8a888')
    d = Obj()
    bone_die(d, 34, 40, 21, (1, 3, 5), BN, 1)
    d.rim('#d0ffb0', .55, 'tr'); d.outline('#0a0604'); o.put(d)
    d2 = Obj()
    bone_die(d2, 60, 84, 23, (6, 2, 4), BN, 2)
    d2.rim('#d0ffb0', .55, 'tr'); d2.outline('#0a0604'); o.put(d2)
    return finish(o, '#a0ff80', 42, 18)


# =============================================================== 3 OVERGROWN SHIELD (epic)
def card_shield():
    cam_id(); light([-0.35, -0.75, 0.55]); RIMMIX[0] = '#c8ff90'
    o = bg('#020604', '#1e5a24', '#f0ffc0', '#040806', '#506a40', '#c8ff90', '#f4ffe0', '#5ab040')
    glow_add(o, 48, 40, 60, '#c0ff80', .25)
    s = Obj()
    SH = ramp('#060608', '#e0e0d8', 10, '#5a5e64')
    sh = mpoly([(12, 22), (48, 12), (84, 22), (84, 72), (74, 102), (48, 130), (22, 102), (12, 72)])
    s.tone(sh, SH, t_sphere(38, 44, 52, 80) * .95, tex=.35)
    scratches(s, sh, 40, 11, SH[7], SH[2], 4)
    # thick iron rim with rivets
    rimm = sh & ~ndimage.binary_erosion(sh, iterations=4)
    s.tone(rimm, 'dsteel', t_pillow(rimm, 2) * .9 + .05, tex=.1)
    s.fill(rimm & ~ndimage.binary_erosion(sh, iterations=3) & ndimage.binary_erosion(sh, iterations=2) & (YY > 30), R['dsteel'][1])
    ys, xs = np.nonzero(ndimage.binary_erosion(sh, iterations=2) & ~ndimage.binary_erosion(sh, iterations=3))
    for i in range(0, len(xs), 23):
        s.fill(mcircle(xs[i], ys[i], 1.3), R['dsteel'][2]); s.px(xs[i], ys[i], R['dsteel'][4])
    # raised emblem: rampant boar-cross relief (cross with dragon-wing flares)
    cr = mpoly([(43, 28), (53, 28), (53, 50), (70, 50), (70, 60), (53, 60), (53, 104), (48, 112), (43, 104), (43, 60), (26, 60), (26, 50), (43, 50)], smooth=False)
    s.tone(cr, 'gold', t_pillow(cr, 3) * .85, tex=.15)
    s.fill(cr & ~ndimage.binary_erosion(cr), R['gold'][1])
    s.fill(mcircle(48, 55, 4.5), R['blood'][2]); s.tone(mcircle(48, 55, 3.6), 'blood', t_sphere(47, 54, 4) + .15)
    s.px(46, 53, '#ffe0d0')
    # cracks
    for pts in ([(24, 26), (30, 40), (26, 54), (32, 68), (28, 80)], [(76, 34), (66, 48), (72, 64)], [(58, 108), (52, 118), (54, 124)]):
        s.fill(mline(pts) & sh, SH[0]); s.fill(mline([(x + 1, y + 1) for x, y in pts]) & sh, SH[7])
    # thick moss growing over it
    mossm = sh & (((NOISE[0] * 1.6 + (YY - 60) / 40 + np.abs(XX - 48) / 50) > 1.05) | mell(54, 78, 86, 112) & (NOISE[0] > -.3) | mell(10, 16, 34, 36) & (NOISE[0] > 0))
    MS = ramp('#081006', '#c8e870', 8, '#3a6a20')
    s.tone(mossm, MS, t_pillow(mossm, 2.5) * .7 + .15 * NOISE[0] + .1, tex=.45)
    rng = np.random.RandomState(43)
    ys, xs = np.nonzero(mossm)
    for _ in range(26):
        i = rng.randint(len(xs)); s.px(xs[i], ys[i], MS[7] if rng.rand() < .6 else MS[1])
    s.rim('#e0ffc0', .5, 'tl'); s.outline('#040604')
    o.put(s)
    # ivy wrapping around the shield
    v = Obj()
    LV = ramp('#041404', '#b0f070', 7, '#2a7a20')
    for pts, sd in ((cubic((4, 138), (18, 96), (64, 84), (80, 26), 60), 0), (cubic((92, 134), (76, 100), (26, 76), (16, 18), 60), 1),
                    (cubic((48, 140), (44, 120), (58, 110), (60, 92), 30), 2)):
        v.stroke(pts, 2.2, 1.2, '#1a3a12')
        for i in range(2, len(pts), 3):
            x, y = pts[i]; sg = 1 if (i // 3) % 2 else -1
            ang = np.arctan2(pts[min(i + 1, len(pts) - 1)][1] - y, pts[min(i + 1, len(pts) - 1)][0] - x) + sg * 1.1
            tipp = (x + 4.2 * np.cos(ang), y + 4.2 * np.sin(ang))
            lp, _ = leaf_poly((x, y), tipp, 3.2, sg * .5)
            lm = mpoly(lp) & ~v.mask()
            v.tone(lm, LV, t_pillow(lm, 1.4) * .8 + .1)
            v.fill(mline([(x, y), tipp]) & lm, LV[1])
    # little white flowers
    v.rim('#e8ffc0', .45, 'tl'); v.outline('#041004'); o.put(v)
    return finish(o, '#d0ffa0', 43, 16)


# =============================================================== 4 TOWER (epic, low angle)
def card_tower():
    cam_id(); light([-0.55, -0.5, 0.67]); RIMMIX[0] = '#90b0ff'
    BL = ['#04040c', '#080a18', '#0c1024', '#121832', '#1a2244', '#222e58', '#2c3c6e', '#3a4e86', '#4c66a0', '#6888bc', '#98b4d8', '#d8e8f8']
    SM = ['#06060e', '#0c0e1a', '#141828', '#1e2438', '#2a324a', '#3a445e', '#4e5a76']
    o = storm_bg(BL, SM, '#8ab8ff', '#ffffff', '#5a8aff')
    li = Obj(); bolt(li, (84, 4), 12, 9); bolt(li, (10, 10), 8, 4); o.put(li)
    moon_ = Obj(); mm = mcircle(70, 30, 11); moon_.tone(mm, ramp('#3a4060', '#f8f8ff', 7, '#a0a8c8'), t_sphere(66, 26, 13) + .1, tex=.2)
    for x, y, r_ in ((66, 26, 2), (73, 34, 1.6), (72, 24, 1.2)):
        moon_.fill(mcircle(x, y, r_), '#8088a8')
    o.put(moon_); glow_add(o, 70, 30, 24, '#c0d0ff', .25)
    t = Obj()
    TS = ramp('#050508', '#c8c0b8', 10, '#4a4652')
    y0, y1 = 140, 40
    def hw(y): return 13 + (y - y1) / (y0 - y1) * 13
    cx = 46
    hwm = hw(YY)
    body = (YY >= y1) & (YY <= y0) & (np.abs(XX + .5 - cx) <= hwm)
    u = np.clip((XX + .5 - cx) / hwm, -1, 1)
    base = lit(u, 0 * u, np.sqrt(1 - u * u))
    row = np.floor((YY - y1) / 5).astype(int)
    colw = np.floor((u + 1) * 5 + (row % 2) * .5).astype(int)
    rng = np.random.RandomState(44)
    shade = rng.uniform(-.09, .09, (40, 20))[np.clip(row, 0, 39), np.clip(colw, 0, 19)]
    t.tone(body, TS, base * .95 + shade, tex=.3)
    mortar = body & (((YY - y1) % 5 == 0) | (np.diff(np.pad(colw, ((0, 0), (1, 0)), 'edge'), axis=1) != 0))
    t.fill(mortar, TS[1])
    # moss creeping at the base and cracks
    mb = body & (YY > 116 + 10 * NOISE[0])
    t.tone(mb, 'moss', .35 + .3 * (u < 0) + .1 * NOISE[0], tex=.4)
    for pts in ([(56, 60), (52, 70), (55, 80)], [(34, 96), (38, 106)]):
        t.fill(mline(pts) & body, TS[0])
    # overhanging crown with machicolations & battlements
    cw = mpoly([(26, 40), (66, 40), (68, 30), (24, 30)], smooth=False)
    t.tone(cw, TS, t_cylv(cx, 22) * .95 + .02, tex=.25)
    t.fill(mline([(24, 30), (68, 30)]), TS[7])
    for x in range(27, 66, 5):
        t.fill(mpoly([(x, 40), (x + 3, 40), (x + 1.5, 44)], smooth=False), TS[1])
    for x in range(24, 68, 7):
        mm_ = mrect(x, 20, x + 4, 30)
        t.tone(mm_, TS, t_cylv(x + 2, 3) * .5 + t_cylv(cx, 22) * .45, tex=.2)
    # conical roof stub with spike + torn banner
    t.fill(mline([(46, 20), (46, 2)]), R['wood'][1])
    flg = mpoly([(47, 3), (64, 5), (58, 9), (66, 13), (47, 13)])
    t.tone(flg, 'blood', t_pillow(flg, 2) + .15, tex=.1)
    t.fill(mpoly([(60, 5), (64, 5), (61, 8)], smooth=False) & flg, '#00000000') if False else None
    # lit windows (arched) and gate
    for wx, wy, ww in ((46, 52, 3), (36, 78, 3), (56, 92, 3), (46, 66, 2)):
        w = mpoly([(wx - ww, wy + 8), (wx - ww, wy), (wx, wy - ww), (wx + ww, wy), (wx + ww, wy + 8)], smooth=False)
        t.fill(ndimage.binary_dilation(w) & ~w, TS[7]); t.fill(w, '#ffc050')
        t.fill(w & (YY > wy + 4), '#ff8a20'); t.fill(mrect(wx, wy - ww + 1, wx, wy + 8), '#4a2010')
    gate = mpoly([(38, 140), (38, 124), (46, 116), (54, 124), (54, 140)], smooth=False)
    t.fill(ndimage.binary_dilation(gate, iterations=2) & ~gate & body, TS[6])
    t.tone(gate, 'wood', .3 + .15 * ((XX % 3) == 0), tex=.2)
    t.fill(mline([(38, 128), (54, 128)]), R['dsteel'][2]); t.fill(mline([(38, 136), (54, 136)]), R['dsteel'][2])
    t.rim('#a0c0ff', .55, 'tr')
    t.outline('#030308')
    o.put(t)
    for wx, wy in ((46, 56), (36, 82), (56, 96), (46, 69)):
        glow_add(o, wx, wy, 10, '#ffb050', .3)
    # crows circling
    c = Obj()
    for x, y in ((18, 40), (24, 34), (80, 54)):
        c.fill(mline([(x - 3, y - 1), (x, y + 1), (x + 3, y - 1)]), '#05050a')
    o.put(c)
    return finish(o, '#a0c0ff', 44, 14)


def rock(o, x, y, r, seed, rp='stone', k=.9):
    rng = np.random.RandomState(seed)
    pts = [(x + r * (.7 + .4 * rng.rand()) * np.cos(a), y + r * (.7 + .4 * rng.rand()) * np.sin(a)) for a in np.linspace(0, 6.28, 7, endpoint=False)]
    m = mpoly(pts, smooth=False)
    o.facets((x - r * .2, y - r * .2), pts, rp, -.1)
    return m


# =============================================================== 5 GROUND SLAM (epic)
def card_slam():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#ffa040'
    o = bg('#060302', '#7a3a10', '#ffe0a0', '#0e0806', '#7a5a40', '#ffa040', '#fff0c0', '#d06a18')
    glow_add(o, 48, 104, 60, '#ff8a20', .35)
    # shattered ground plate
    g = Obj()
    GR = ramp('#060404', '#a08870', 8, '#3a2c24')
    gm = mpoly([(0, 144), (0, 100), (20, 94), (48, 92), (76, 94), (96, 100), (96, 144)])
    g.tone(gm, GR, .3 + .45 * np.clip(1 - np.hypot(XX - 48, (YY - 104) * 2) / 70, 0, 1), tex=.4)
    # radial cracks glowing with molten light
    rng = np.random.RandomState(45)
    for a_ in np.linspace(0, 2 * np.pi, 11, endpoint=False):
        r0 = 6; pts = [(48 + 30 * np.cos(a_), 106 + 4 * np.sin(a_))]
        for r in (34, 42, 54):
            pts.append((48 + r * np.cos(a_ + rng.uniform(-.15, .15)), 106 + r * np.sin(a_) / 2.2 + rng.uniform(-1, 1)))
        c = mline(pts) & gm
        g.fill(ndimage.binary_dilation(c) & gm & ~c, '#8a2a08'); g.fill(c, '#ffb030')
        g.fill(c & (np.hypot(XX - 48, (YY - 106) * 2.2) < 20), '#fff0a0')
    # raised broken slabs around the impact
    for x, y, r_, sd in ((22, 110, 7, 1), (74, 110, 7, 2), (34, 126, 6, 3), (64, 128, 6, 4), (12, 128, 6, 5), (86, 126, 6, 6)):
        rock(g, x, y, r_, sd, GR)
    g.outline('#0a0604')
    o.put(g)
    # shockwave ring
    for r_, col in ((20, '#fff0b0'), (34, '#ffb050')):
        ring = (np.abs(np.hypot(XX - 48, (YY - 104) * 2.6) - r_) < 1.2) & (YY < 112)
        o.fill(ring, col)
    glow_add(o, 48, 104, 26, '#ffd070', .45)
    # flying debris
    d = Obj()
    for x, y, r_, sd in ((14, 76, 4, 11), (82, 70, 5, 12), (26, 58, 3, 13), (72, 50, 3, 14), (8, 92, 3, 15), (90, 90, 3, 16)):
        rock(d, x, y, r_, sd, GR)
    d.rim('#ffc060', .6, 'br'); d.outline('#0a0604'); o.put(d)
    # giant war hammer smashed into the ground
    a = Obj()
    a.rod((48, 84), (70, 2), 5, 'wood')
    for t in np.linspace(.12, .4, 8):
        x, y = 48 + 22 * t, 84 - 82 * t
        a.fill(mline([(x - 3, y + 1), (x + 3, y - 1)]), R['leather'][0])
    AX = ramp('#08080e', '#ffffff', 10, '#6a7088')
    head = mpoly([(14, 84), (82, 84), (84, 88), (84, 108), (12, 108), (12, 88)], smooth=False)
    a.tone(head, AX, .25 + .5 * np.clip(1 - (YY - 84) / 24, 0, 1) * (XX < 48) + .3 * np.clip(1 - (YY - 84) / 24, 0, 1), tex=.1)
    for x0, x1 in ((12, 18), (78, 84)):
        f = mrect(x0, 86, x1, 108); a.tone(f, AX, t_cylv((x0 + x1) / 2, 4) * .7, tex=.1)
    a.fill(mrect(13, 85, 83, 86), AX[9])
    for x0 in (24, 66):
        bnd = mrect(x0 - 2, 84, x0 + 2, 108); a.tone(bnd, 'gold', t_cylv(x0, 3) * .95)
        for y in (88, 96, 104):
            a.fill(mcircle(x0, y, 1), R['gold'][4])
    collar = mpoly([(38, 78), (58, 78), (60, 110), (36, 110)], smooth=False); a.tone(collar, 'dsteel', t_cylv(48, 11) * .95, tex=.1)
    a.fill(mrect(38, 80, 58, 81), R['gold'][3])
    a.fill(mcircle(48, 94, 4.5), R['gold'][2]); a.tone(mcircle(48, 94, 3.2), 'blood', t_sphere(47, 93, 4) + .2); a.px(46, 92, '#ffe0d0')
    scratches(a, head, 20, 5, AX[8], AX[2], 3)
    # glowing runes on the faces
    for x0 in (32, 64):
        for k in range(3):
            a.fill(mline([(x0 - 2 + k * 2, 90), (x0 + k * 2, 96), (x0 - 2 + k * 2, 102)]) & head, '#ff8a20')
    a.clear(YY > 106)
    a.rim('#ffd890', .6, 'tl'); a.outline('#06040a'); o.put(a)
    # dust burst over the impact line
    soft_clouds(o, [(14, 104, 6), (82, 104, 6), (26, 110, 5), (70, 112, 5)], ramp('#2a1a10', '#e0c090', 6), '#ffc070', .5)
    # slimes blasted away
    sl = Obj()
    for x, y, r_ in ((16, 38, 6), (84, 30, 5)):
        slime(sl, x, y, r_)
    sl.rim('#e0ffc0', .4, 'tl'); sl.outline('#041004'); o.put(sl)
    return finish(o, '#ffb050', 45, 24)


# =============================================================== 6 GIANT MUSHROOM (epic)
def card_shroom():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#80ffc0'
    o = bg('#020806', '#0e4a3a', '#c8ffe8', '#040a08', '#3a6a5a', '#80ffc0', '#e8fff4', '#30b080')
    glow_add(o, 48, 40, 60, '#80ffc0', .22)
    m = Obj()
    # stem with fibres
    stem = mpoly([(34, 132), (38, 110), (40, 76), (56, 76), (58, 110), (64, 132)])
    m.tone(stem, 'paper', t_cylv(48, 13) * .9, tex=.25)
    rng = np.random.RandomState(46)
    for _ in range(18):
        x = rng.uniform(38, 58); y = rng.uniform(80, 126)
        m.fill(mline([(x, y), (x + rng.uniform(-1, 1), y + rng.uniform(4, 9))]) & stem, R['paper'][2] if rng.rand() < .6 else R['paper'][4])
    skirt = mpoly([(36, 82), (60, 82), (66, 94), (60, 90), (54, 96), (48, 92), (42, 96), (36, 90), (30, 94)])
    m.tone(skirt, 'paper', t_pillow(skirt, 2.5) * .75 + .15, tex=.15)
    for x in range(34, 64, 4):
        m.fill(mline([(x, 84), (x - 1, 93)]) & skirt, R['paper'][1])
    # gills
    gl = mpoly([(2, 70), (24, 76), (48, 78), (72, 76), (94, 70), (74, 86), (48, 90), (22, 86)])
    m.tone(gl, ramp('#1a0e0a', '#f0d8b8', 7, '#7a5a44'), .32 + .25 * (1 - np.abs(XX - 48) / 48), tex=.1)
    for x in range(2, 96, 2):
        m.fill(mline([(48, 90), (x, 72)]) & gl, '#3a2418')
    # cap: huge dome, glossy
    cap = mpoly([(0, 72), (4, 46), (18, 24), (36, 12), (48, 10), (60, 12), (78, 24), (92, 46), (96, 72), (72, 78), (48, 80), (24, 78)])
    m.tone(cap, ramp('#1a0408', '#ffb0a0', 10, '#a8182a'), t_sphere(34, 24, 60, 52) * 1.0, tex=.15)
    m.fill(mpoly([(20, 28), (30, 18), (38, 16), (26, 30)]), '#ff9a8a'); m.px(30, 20, '#ffffff'); m.px(31, 20, '#ffffff')
    # raised warts/spots, bigger near the top
    for x, y, r_ in ((26, 36, 5), (48, 22, 6), (70, 34, 5), (12, 58, 4), (36, 54, 5), (60, 56, 4.5), (84, 58, 3.5), (54, 40, 3), (40, 32, 2.5), (80, 46, 3)):
        sp = mell(x - r_, y - r_ * .75, x + r_, y + r_ * .75) & cap
        m.tone(sp, 'bone', t_sphere(x - 1.5, y - 1.5, r_ + .5) * .95 + .1, tex=.2)
        m.fill(sp & ~ndimage.binary_erosion(sp) & (YY > y), R['bone'][1])
    # bioluminescent speckles on the rim
    for _ in range(20):
        x = rng.uniform(4, 92); y = 70 + rng.uniform(-6, 4)
        if cap[int(y), int(x)]:
            m.px(int(x), int(y), '#a0ffd0')
    m.rim('#a0ffd0', .55, 'tl'); m.rim('#ff8060', .3, 'r')
    m.outline('#060204')
    # mossy mound
    gm = mpoly([(0, 144), (0, 128), (20, 124), (48, 122), (76, 124), (96, 128), (96, 144)])
    gr = Obj(); gr.tone(gm, ramp('#020a04', '#80c050', 7, '#1e4a1c'), .3 + .4 * np.clip(1 - np.abs(XX - 48) / 60, 0, 1) + .1 * NOISE[0], tex=.4)
    for _ in range(40):
        x = rng.uniform(0, 96); y = rng.uniform(122, 132)
        if gm[min(143, int(y) + 2), int(x)]:
            gr.fill(mline([(x, y + 3), (x + rng.uniform(-1.5, 1.5), y - rng.uniform(1, 4))]), '#5a9a3a' if rng.rand() < .5 else '#2c6a24')
    o.put(gr)
    o.put(m)
    # tiny knight looking up (scale)
    knight_fig(o, _j(head=(74, 118), neck=(74, 122), hip=(74, 129), lsh=(71, 123), lel=(69, 127), lha=(68, 130),
                     rsh=(77, 123), rel=(79, 119), rha=(80, 115), lhip=(73, 129), lkn=(72, 133), lft=(71, 138),
                     rhip=(75, 129), rkn=(76, 133), rft=(77, 138), face=-1), .7, '#c0ffd0', (84, 106))
    # glowing spores drifting
    sp = Obj()
    for x, y in ((14, 96), (24, 110), (84, 100), (70, 92), (90, 112), (8, 112), (30, 100)):
        sp.fill(mcircle(x, y, 1.2), '#80ffc0'); sp.px(x, y, '#ffffff')
    o.put(sp)
    for x, y in ((14, 96), (84, 100), (30, 100)):
        glow_add(o, x, y, 6, '#80ffc0', .3)
    return finish(o, '#a0ffd0', 46, 16)


def knight_bust(rimc='#b0c8ff', rim2='#6080ff'):
    k = Obj()
    AR = ramp('#06060c', '#f4f8ff', 11, '#5c6684')
    # pauldrons (layered lames)
    for cx, sg in ((22, -1), (74, 1)):
        for i, (dy, r_) in enumerate(((0, 18), (8, 17), (15, 15))):
            pm = mell(cx - r_ - 2, 42 + dy, cx + r_ + 2, 70 + dy) & ~k.mask()
            k.tone(pm, AR, t_sphere(cx - 6, 48 + dy, r_ + 4, 14) * .95 - i * .06, tex=.08)
            k.fill(pm & ~ndimage.binary_erosion(pm) & (YY > 54 + dy), AR[1])
        k.fill(mell(cx - 17, 47, cx + 17, 50) & mell(cx - 18, 46, cx + 18, 66), R['gold'][3])
        for x in (cx - 10, cx, cx + 10):
            k.fill(mcircle(x, 52, 1.1), R['gold'][4])
    # arms down to the sword grip
    for sh, el, ha in (((20, 70), (18, 98), (40, 104)), ((76, 70), (78, 98), (56, 104))):
        k.rod(sh, el, 12, AR); k.rod(el, ha, 10, AR)
        am = k.mask()
        for y in range(76, 96, 5):
            k.fill(mline([(sh[0] - 6, y), (sh[0] + 6, y + 1)]) & am & (np.abs(XX - sh[0]) < 7), AR[2])
        k.tone(mcircle(*el, 7), AR, t_sphere(el[0] - 2, el[1] - 2, 8))
        k.fill(mcircle(*el, 2), R['gold'][3])
    # breastplate with ridge
    br = mpoly([(26, 56), (48, 52), (70, 56), (72, 96), (62, 120), (48, 126), (34, 120), (24, 96)])
    k.tone(br & ~k.mask() | br, AR, t_sphere(40, 70, 34, 50) * .95, tex=.08)
    k.fill(mline([(48, 54), (48, 124)]), AR[9]); k.fill(mline([(49, 56), (49, 124)]), AR[3])
    for y in (100, 108, 116):
        k.fill(mline(bezier((26, y - 6), (48, y + 4), (70, y - 6), 20)) & br, AR[2])
    # engraved gold filigree + emblem
    k.fill(mline(bezier((30, 66), (38, 80), (44, 72), 16)) & br, R['gold'][3]); k.fill(mline(bezier((66, 66), (58, 80), (52, 72), 16)) & br, R['gold'][3])
    em = mpoly([(48, 60), (51, 67), (58, 70), (51, 73), (48, 80), (45, 73), (38, 70), (45, 67)], smooth=False)
    k.tone(em, 'gold', t_pillow(em, 1.5) + .1)
    k.tone(mcircle(48, 70, 2.4), 'blood', t_sphere(47, 69, 3) + .2); k.px(47, 69, '#ffe0d0')
    scratches(k, br, 24, 7, AR[8], AR[2], 3)
    # gorget
    gg = mell(34, 44, 62, 58); k.tone(gg, AR, t_cylh(50, 7) * .9)
    for y in (49, 53):
        k.fill(mline([(35, y), (61, y)]) & gg, AR[2])
    # great helm
    hm = mpoly([(34, 48), (32, 22), (36, 12), (48, 8), (60, 12), (64, 22), (62, 48), (48, 52)])
    k.tone(hm, AR, t_cylv(44, 18) * .9 + .05 * t_sphere(44, 20, 20), tex=.06)
    k.fill(mline([(48, 9), (48, 51)]) & hm, AR[9])
    band = (YY >= 22) & (YY <= 24) & hm; k.tone(band, 'gold', t_cylv(44, 18) + .1)
    slit = mrect(35, 28, 61, 31) & hm
    k.fill(slit, '#02020a'); k.fill(mrect(47, 31, 49, 44) & hm, '#02020a')
    for x in range(38, 60, 3):
        k.px(x, 38, '#02020a'); k.px(x, 41, '#02020a')
    k.fill(mrect(38, 29, 44, 30), '#9ae0ff'); k.fill(mrect(52, 29, 58, 30), '#9ae0ff')
    k.px(40, 29, '#ffffff'); k.px(54, 29, '#ffffff')
    # crest horns
    for pts in ([(36, 16), (28, 8), (24, 0)], [(60, 16), (68, 8), (72, 0)]):
        hn = Obj(); hn.stroke(cubic(pts[0], pts[1], pts[1], pts[2], 14), 5, 1, '#ffffff'); h_ = hn.mask() & ~hm
        k.tone(h_, 'horn', t_pillow(h_, 2) * .9)
    # sword: hands on the crossguard, blade down
    sw = Obj()
    blade = mpoly([(44, 110), (52, 110), (52, 140), (44, 140)], smooth=False)
    sw.tone(blade, AR, np.where(XX < 48, .85, .45), tex=.03); sw.fill(mrect(48, 110, 48, 140), AR[2])
    gd = mpoly([(28, 104), (68, 104), (70, 108), (26, 108)], smooth=False); sw.tone(gd, 'gold', t_cylh(106, 3) * .95)
    grip = mrect(46, 84, 50, 104); sw.tone(grip, 'leather', t_cylv(48, 3))
    sw.tone(mcircle(48, 82, 3.5), 'gold', t_sphere(47, 81, 4))
    for cx in (40, 56):
        gl = mell(cx - 7, 96, cx + 7, 108); sw.tone(gl, AR, t_sphere(cx - 2, 98, 8) * .9, tex=.05)
        for x in range(cx - 5, cx + 6, 3):
            sw.fill(mline([(x, 100), (x, 107)]) & gl, AR[2])
    k.put(sw)
    k.rim(rimc, .6, 'tr'); k.rim(rim2, .3, 'l')
    k.outline('#04040a')
    return k


# =============================================================== 7 GIANT KNIGHT (epic close-up)
def card_bigknight():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#a0b8ff'
    o = bg('#04040a', '#2a3460', '#e0e8ff', '#06060c', '#4a5470', '#a0b8ff', '#ffffff', '#6a8aff')
    glow_add(o, 48, 40, 56, '#8aa0e0', .25)
    cp = Obj()
    CP = ramp('#100206', '#ff6a5a', 8, '#7a0c18')
    cape = mpoly([(10, 56), (86, 56), (94, 100), (90, 144), (80, 136), (72, 144), (24, 144), (16, 136), (6, 144), (2, 100)])
    cp.tone(cape, CP, .3 + .25 * np.sin(XX * .35) * np.clip((YY - 60) / 60, 0, 1) + .15 * (XX < 30), tex=.1)
    cp.rim('#ff9070', .4, 'l'); cp.outline('#06020a'); o.put(cp)
    k = knight_bust()
    o.put(k)
    glow_add(o, 48, 29, 14, '#8ad0ff', .3)
    # clouds drifting in front of the giant's body + birds for scale
    soft_clouds(o, [(10, 126, 8), (30, 132, 8), (66, 130, 9), (88, 124, 8), (50, 138, 9)], ramp('#1a1e30', '#c8d0f0', 7), '#c0d0ff', .5)
    b = Obj()
    for x, y in ((12, 86, ), (18, 80), (86, 40)):
        b.fill(mline([(x - 2, y - 1), (x, y + 1), (x + 2, y - 1)]), '#04040a')
    o.put(b)
    return finish(o, '#b0c0ff', 47, 14)


def nug(o, x, y, r, seed):
    rng = np.random.RandomState(seed)
    m = np.zeros((H, W), bool)
    for _ in range(4):
        a = rng.rand() * 6.28; d = rng.rand() * r * .45
        rr = r * (.55 + .3 * rng.rand())
        m |= mell(x + d * np.cos(a) - rr, y + d * np.sin(a) * .8 - rr * .8, x + d * np.cos(a) + rr, y + d * np.sin(a) * .8 + rr * .8)
    t = t_sphere(x - r * .3, y - r * .4, r * 1.3, r * 1.1) * .7 + t_pillow(m, max(1.5, r * .4)) * .35
    o.tone(m, 'gold', t, tex=.25)
    ys, xs = np.nonzero(m & (t > .8))
    for i in rng.choice(len(xs), min(len(xs), max(1, int(r))), replace=False) if len(xs) else []:
        o.px(xs[i], ys[i], '#fffbe0')
    return m


# =============================================================== 8 GOLD NUGGETS MULTIPLY (epic)
def card_nuggets():
    cam_id(); light([-0.4, -0.65, 0.65]); RIMMIX[0] = '#c090ff'
    o = bg('#05030a', '#3a1a6a', '#f0d8ff', '#08060e', '#5a4a7a', '#c090ff', '#fff0ff', '#9a5aff')
    glow_add(o, 48, 64, 56, '#ffc040', .25)
    # rune circle behind
    rc = Obj()
    for r_ in (30, 36):
        rc.fill(np.abs(np.hypot(XX - 48, YY - 60) - r_) < .7, '#b080ff')
    for k in range(12):
        a_ = k * np.pi / 6; x, y = 48 + 33 * np.cos(a_), 60 + 33 * np.sin(a_)
        rc.fill(mline([(x - 1.5, y - 1.5), (x + 1.5, y), (x - 1, y + 1.5)]), '#e0c0ff')
    o.put(rc)
    # big glowing nugget splitting into two
    n = Obj()
    GL = 'gold'
    nug(n, 36, 54, 13, 1); nug(n, 62, 62, 12, 2)
    rng = np.random.RandomState(48)
    n.rim('#fff0c0', .6, 'tl'); n.rim('#c090ff', .5, 'br'); n.outline('#1a0c04')
    # pile of nuggets below
    p = Obj()
    base = mpoly([(0, 144), (0, 122), (24, 112), (48, 108), (72, 112), (96, 122), (96, 144)])
    p.tone(base, 'gold', .3 + .3 * NOISE[0], tex=.3)
    pts = sorted([(rng.uniform(104, 142), rng.uniform(0, 96)) for _ in range(170)])
    for y, x in pts:
        if y < 110 + abs(x - 48) * .28:
            continue
        nug(p, x, y, 3 + (y - 96) / 44 * 4 + rng.rand() * 1.5, int(x * 7 + y))
    p.rim('#fff0c0', .4, 'tl'); p.outline('#1a0c04')
    o.put(p)
    glow_add(o, 48, 60, 28, '#fff0b0', .2)
    o.put(n)
    # split energy between the halves + falling copies
    e = Obj()
    for pts_ in ([(46, 48), (49, 54), (47, 60), (50, 66)],):
        c = mline(pts_); e.fill(ndimage.binary_dilation(c) & ~c, '#c080ff'); e.fill(c, '#ffffff')
    f = Obj()
    for x, y, r_ in ((20, 84, 4), (78, 86, 4), (48, 90, 5), (30, 26, 3), (70, 30, 3)):
        nug(f, x, y, r_, int(x + y))
    f.rim('#fff0c0', .5, 'tl'); f.outline('#1a0c04'); o.put(f)
    o.put(e)
    return finish(o, '#ffe080', 48, 22)


# =============================================================== 9 ALARM BELL (epic)
def card_bell():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#ffc870'
    BL = ['#04040c', '#080a18', '#0c1024', '#121832', '#1a2244', '#222e58', '#2c3c6e', '#3a4e86', '#4c66a0', '#6888bc', '#98b4d8', '#d8e8f8']
    SM = ['#06060e', '#0c0e1a', '#141828', '#1e2438', '#2a324a', '#3a445e', '#4e5a76']
    o = storm_bg(BL, SM, '#8ab8ff', '#ffffff', '#5a8aff')
    glow_add(o, 48, 74, 60, '#ffb040', .3)
    # sound shock rings
    for r_, c in ((34, '#ffe0a0'), (41, '#ffb050'), (48, '#c07a30')):
        for sg in (-1, 1):
            arc = (np.abs(np.hypot(XX - 48, YY - 78) - r_) < .9) & (np.abs(np.arctan2(YY - 78, (XX - 48) * sg)) < .7)
            o.fill(arc, c)
    b = Obj()
    # heavy beam with iron straps
    beam = mrect(0, 6, 96, 16); b.tone(beam, 'wood', t_cylh(11, 6) * .85, tex=.35)
    for y in (8, 12):
        b.fill(mline([(0, y), (96, y + 1)]) & beam, R['wood'][1])
    for x0 in (34, 58):
        st = mrect(x0, 5, x0 + 4, 22); b.tone(st, 'dsteel', t_cylv(x0 + 2, 3) * .9)
        b.fill(mcircle(x0 + 2, 10, 1), R['dsteel'][4]); b.fill(mcircle(x0 + 2, 18, 1), R['dsteel'][4])
    yoke = mpoly([(32, 18), (64, 18), (60, 28), (36, 28)], smooth=False); b.tone(yoke, 'dsteel', t_cylh(23, 5) * .9, tex=.1)
    # bell body
    BZ = ramp('#1a0a04', '#fff4c0', 11, '#a8641c')
    prof = [(36, 26), (60, 26), (66, 36), (68, 62), (74, 92), (84, 108), (86, 114), (10, 114), (12, 108), (22, 92), (28, 62), (30, 36)]
    bell = mpoly(prof)
    def hw(y): return np.interp(y, [26, 36, 62, 92, 108, 114], [12, 18, 20, 26, 36, 38])
    u = np.clip((XX + .5 - 48) / hw(YY), -1, 1)
    b.tone(bell, BZ, lit(u, 0 * u, np.sqrt(1 - u * u)) * 1.05 - .22 + .25 * np.clip(1 - np.abs(u + .45) * 3, 0, 1), tex=.12)
    # verdigris streaks
    rng = np.random.RandomState(49)
    for _ in range(9):
        x = rng.uniform(24, 72); y0 = rng.choice([41, 87, 99]); L = rng.uniform(5, 14)
        vg = bell & (np.abs(XX - x) < 1 + (YY - y0) / L * .5) & (YY > y0) & (YY < y0 + L)
        b.tone(vg, ramp('#0a1a14', '#a0e0c0', 6, '#3a8a6a'), .35 + .25 * (XX < 48) - .2 * (YY - y0) / L)
    # moulded rings
    for y in (34, 40, 86, 98):
        r = bell & (np.abs(YY - y) < 1); b.tone(r, BZ, lit(u, 0 * u - .9, np.sqrt(1 - u * u) * .4) * .9)
        b.fill(bell & (YY == y + 1), BZ[2])
    # rune band
    for x in range(28, 70, 5):
        b.fill(mline([(x, 89), (x + 2, 92), (x, 95)]) & bell, BZ[2]); b.px(x + 1, 90, BZ[9])
    # relief medallion: roaring lion head
    md = mcircle(48, 64, 11); b.tone(md, BZ, t_sphere(45, 60, 12) * .95)
    b.fill(np.abs(np.hypot(XX - 48, YY - 64) - 10) < .6, BZ[2])
    mane = mcircle(48, 64, 8); b.tone(mane & ~mcircle(48, 65, 5), BZ, t_pillow(mane, 2) * .7 + .1)
    face = mcircle(48, 65, 5); b.tone(face, BZ, t_sphere(47, 63, 5.5) + .05)
    b.px(46, 63, BZ[1]); b.px(50, 63, BZ[1]); b.fill(mrect(46, 67, 50, 68), BZ[1])
    # lip and dark mouth
    lip = mell(8, 108, 88, 120); mouth = mell(14, 110, 82, 118)
    b.tone(lip & ~mouth, BZ, t_cylh(114, 6) + .1)
    b.fill(mouth, '#120602'); b.fill(mouth & (YY < 112), '#2a1206')
    # clapper swinging out
    b.rod((50, 112), (58, 124), 2.4, 'dsteel')
    b.tone(mcircle(59, 126, 5), 'dsteel', t_sphere(57, 124, 5.5) + .1)
    b.fill(mline([(32, 34), (30, 60), (26, 90)]) & bell, BZ[9])
    b.rim('#ffe0a0', .55, 'tl'); b.rim('#8ab8ff', .45, 'r')
    b.outline('#060204')
    o.put(b)
    # impact sparks where the clapper strikes
    sp = Obj()
    for a_ in np.linspace(-.6, 1.6, 7):
        sp.fill(mline([(64 + 3 * np.cos(a_), 120 + 3 * np.sin(a_)), (64 + 9 * np.cos(a_), 120 + 9 * np.sin(a_))]), '#ffe080')
    o.put(sp); glow_add(o, 64, 122, 10, '#fff0a0', .4)
    return finish(o, '#ffd890', 49, 14)


# =============================================================== 10 STORM (epic lightning strike)
def card_storm():
    cam_id(); light([0, -0.8, 0.6]); RIMMIX[0] = '#a0c8ff'
    BL = ['#020208', '#04060e', '#080c1a', '#0e1428', '#141c36', '#1c2848', '#24345c', '#304474', '#3e5890', '#5a78b0', '#90b0e0', '#e0f0ff']
    SM = ['#04040a', '#080a14', '#0e1220', '#161c30', '#202a42', '#2e3a56', '#40506e']
    o = storm_bg(BL, SM, '#a0c8ff', '#ffffff', '#5a8aff')
    glow_add(o, 50, 70, 64, '#6a90ff', .35)
    # thick storm clouds, layered
    CL = ramp('#04060c', '#b8c8e8', 9, '#3a4868')
    cl = Obj()
    rng = np.random.RandomState(50)
    for layer, (y0, k) in enumerate(((10, .55), (22, .75), (34, .95))):
        for x in range(-6, 104, 12):
            cx, cy, r = x + rng.uniform(-3, 3), y0 + rng.uniform(-4, 4), rng.uniform(8, 12)
            m = mell(cx - r * 1.3, cy - r, cx + r * 1.3, cy + r * .7) & ~cl.mask()
            cl.tone(m, CL, (t_sphere(cx - 2, cy + 6, r * 1.6, r * 1.2) * .5 + .1) * k + .12 * (YY > cy), tex=.15)
    cl.rim('#c8e0ff', .5, 'b'); o.put(cl)
    glow_add(o, 50, 38, 26, '#c0d8ff', .35)
    # ground at the bottom with impact
    g = Obj()
    gm = mpoly([(0, 144), (0, 128), (30, 122), (50, 120), (70, 122), (96, 128), (96, 144)])
    g.tone(gm, ramp('#020206', '#4a5878', 6), .3 + .4 * np.clip(1 - np.hypot(XX - 50, (YY - 124) * 2) / 50, 0, 1), tex=.35)
    g.outline('#020204'); o.put(g)
    # the main bolt
    z = Obj()
    main = [(48, 34), (58, 46), (42, 58), (60, 74), (44, 88), (58, 102), (48, 114), (52, 124)]
    core = mline(main)
    for it, col in ((3, '#2a3a8a'), (2, '#5a7ae8'), (1, '#c0d8ff')):
        z.fill(ndimage.binary_dilation(core, iterations=it) & ~z.mask(), col)
    z.fill(ndimage.binary_dilation(core) , '#ffffff')
    for st, n, sd, dx in (((42, 58), 7, 3, (-6, 2)), ((60, 74), 7, 5, (-1, 6)), ((44, 88), 5, 9, (-6, 2))):
        bolt(z, st, n, sd, '#e8f0ff', '#4a6ad0', dx, (2, 4))
    o.put(z)
    # impact flash and splashing sparks
    glow_add(o, 52, 124, 30, '#c0e0ff', .6)
    sp = Obj()
    for a_ in np.linspace(np.pi * 1.05, np.pi * 1.95, 9):
        L = rng.uniform(6, 14)
        sp.fill(mline([(52 + 4 * np.cos(a_), 124 + 3 * np.sin(a_)), (52 + L * np.cos(a_), 124 + L * .7 * np.sin(a_))]), '#e0f0ff')
    o.put(sp)
    o.fill(mell(44, 122, 60, 127), '#ffffff')
    # rain
    r = Obj()
    for _ in range(60):
        x, y = rng.randint(4, 96), rng.randint(36, 126)
        r.fill(mline([(x, y), (x - 1, y + 4)]), '#5a70a8' if rng.rand() < .6 else '#90a8d8')
    o.put(r)
    return finish(o, '#c0d8ff', 50, 12)


# =============================================================== 12 RAGE (epic burning helm)
def card_rage():
    cam_id(); light([-0.3, 0.55, 0.78]); RIMMIX[0] = '#ff6a20'
    o = storm_bg(cd.BGR, cd.SMOKE, '#ff6040', '#ffd0a0', '#c03020')
    glow_add(o, 48, 70, 64, '#ff4010', .4)
    FL = ramp('#2a0402', '#fff8c0', 9, '#e04a0c')
    # big flames behind the helm
    f = Obj()
    for x, base, h, w, ln in ((48, 50, 46, 18, 0), (24, 70, 40, 10, -10), (72, 70, 40, 10, 10), (14, 100, 30, 8, -8), (82, 100, 30, 8, 8)):
        m = flame(f, x, base, h, w, FL, ln)
        f.tone(m, FL, .15 + t_radial(x, base - h * .2, h * .9) * .9, tex=.08)
    o.put(f)
    k = Obj()
    DS = ramp('#040306', '#e8e0e8', 10, '#4a4456')
    # horns
    for pts in (((24, 50), (8, 44), (4, 26), (12, 10)), ((72, 50), (88, 44), (92, 26), (84, 10))):
        hn = Obj(); hn.stroke(cubic(*pts, 30), 9, 1.5, '#ffffff'); hm_ = hn.mask()
        k.tone(hm_, 'horn', t_pillow(hm_, 3) * .9, tex=.1)
        pp = cubic(*pts, 30)
        for i in range(3, 26, 4):
            x, y = pp[i]; k.fill(mcircle(x + .6, y + .6, (9 - 7.5 * i / 30) / 2 + .3) & hm_ & ~mcircle(x - .6, y - .6, (9 - 7.5 * i / 30) / 2), R['horn'][1])
    helm = mpoly([(22, 100), (18, 66), (24, 42), (48, 32), (72, 42), (78, 66), (74, 100), (60, 112), (48, 116), (36, 112)])
    k.tone(helm, DS, t_sphere(46, 80, 34, 44) * .9, tex=.08)
    scratches(k, helm, 30, 12, DS[7], DS[1], 3)
    k.fill(mline([(48, 33), (48, 115)]) & helm, DS[8]); k.fill(mline([(49, 34), (49, 115)]) & helm, DS[2])
    band = mpoly([(18, 60), (48, 64), (78, 60), (78, 66), (48, 70), (18, 66)], smooth=False) & helm
    k.tone(band, 'gold', t_cylh(64, 3) * .85)
    for x in range(22, 76, 6):
        k.fill(mcircle(x, 63 + (abs(x - 48) < 30) * 1, .9) & band, R['gold'][4])
    # lava cracks
    for pts in ([(30, 44), (34, 52), (30, 58)], [(66, 42), (62, 50), (66, 56)], [(26, 84), (32, 92), (28, 100)], [(70, 86), (64, 94), (68, 102)]):
        c = mline(pts) & helm; k.fill(ndimage.binary_dilation(c) & helm & ~c, '#6a1006'); k.fill(c, '#ffa030')
    # eye slit with burning eyes
    slit = mpoly([(24, 72), (44, 78), (52, 78), (72, 72), (72, 78), (52, 84), (44, 84), (24, 78)], smooth=False) & helm
    k.fill(slit, '#030104')
    for ex, sg in ((35, 1), (61, -1)):
        e = mpoly([(ex - 8, 74 - sg * 2), (ex + 8, 76 + sg * 2), (ex + 6, 80 + sg * 1.5), (ex - 6, 79 - sg * 1.5)], smooth=False)
        k.fill(e & slit, '#ff3a10'); k.fill(mell(ex - 4, 76, ex + 4, 80) & slit, '#ffe060'); k.px(ex, 77, '#ffffff')
    # breathing holes
    for sg in (-1, 1):
        for r_, y in enumerate(range(90, 106, 4)):
            for c_ in range(3):
                x = 48 + sg * (6 + c_ * 4 + r_)
                k.fill(mrect(x, y, x + 1, y + 1), '#030104'); k.px(x + 1, y + 2, '#ff8a40')
    glow_add(k, 48, 120, 64, '#ff6020', .35, within=helm)
    k.rim('#ff7a30', .7, 'b'); k.rim('#ffd080', .4, 't')
    k.outline('#020102')
    o.put(k)
    # flames licking up from the bottom
    f2 = Obj()
    for x, h, w in ((6, 34, 7), (20, 24, 6), (34, 30, 6), (62, 30, 6), (76, 24, 6), (90, 34, 7)):
        m = flame(f2, x, 146, h, w, FL, (x - 48) * .15)
        f2.tone(m, FL, .15 + t_radial(x, 146 - h * .2, h * .8) * .85, tex=.05)
    o.put(f2)
    for ex in (35, 61):
        glow_add(o, ex, 77, 14, '#ff5020', .35)
    return finish(o, '#ff6a20', 52, 26)


# =============================================================== 13 PHOENIX (epic)
def card_phoenix():
    cam_id(); light([0, -0.7, 0.7]); RIMMIX[0] = '#ffd070'
    o = storm_bg(GOLDBG, GSMOKE, '#ffc060', '#fff4c0', '#c87a20')
    glow_add(o, 48, 60, 62, '#ff7020', .45)
    FR = ramp('#3a0402', '#fffbe0', 10, '#ff6a10')
    FD = ramp('#1a0202', '#ffb060', 8, '#a01808')
    p = Obj()
    # tail flames (long, flowing down)
    for x1, ln in ((48, 0), (38, -10), (58, 10), (30, -18), (66, 18)):
        pts = cubic((48, 80), (48 + ln * .3, 100), (x1 + ln * .6, 118), (x1 + ln, 142), 30)
        m = tendril(p, pts, 9, 1, FR, .05) & ~p.mask() if False else tendril(p, pts, 9, 1, FR, .05)
        p.tone(m, FR, t_pillow(m, 3) * .8 + .25 - .45 * np.clip((YY - 80) / 60, 0, 1), tex=.05)
        p.fill(m & ~ndimage.binary_erosion(m) , FD[3])
    # wings: three feather rows along each arm
    for sg in (-1, 1):
        arm = cubic((48 + sg * 4, 58), (48 + sg * 18, 40), (48 + sg * 30, 20), (48 + sg * 44, 10), 30)
        for row, (Lk, wk, shade) in enumerate(((1.0, 3.6, 0), (.7, 3.2, .12), (.42, 2.8, .22))):
            for i in range(29, 0, -2):
                x, y = arm[i]
                L = (12 + 30 * (i / 29)) * Lk
                a_ = np.radians(15 + 45 * i / 29)
                tip = (x + sg * L * np.sin(a_), y + L * np.cos(a_))
                pts, _ = leaf_poly((x, y), tip, wk, sg * 1.2)
                m = mpoly(pts) & ~p.mask() if row == 0 else mpoly(pts)
                d = np.hypot(XX - x, YY - y) / max(L, 1)
                p.tone(m, FR if row else FD, .95 - .6 * d + shade, tex=.05)
                p.fill(mline([(x, y), tip]) & m, FD[3])
        p.stroke(arm, 4, 2, FR[8])
    # body
    body = mpoly([(40, 52), (48, 46), (56, 52), (58, 66), (54, 82), (48, 88), (42, 82), (38, 66)])
    p.tone(body, FR, t_sphere(46, 60, 12, 20) * .95 + .05, tex=.05)
    for y in range(56, 86, 4):
        for x in range(40, 58, 4):
            p.fill(mline([(x + (y // 4) % 2 * 2, y), (x + 2 + (y // 4) % 2 * 2, y + 2)]) & body, FR[5])
    # neck & head
    nk = mpoly([(44, 52), (44, 40), (48, 30), (52, 40), (52, 52)]); p.tone(nk, FR, t_cylv(48, 5) + .05)
    hd = mell(42, 22, 54, 34); p.tone(hd, FR, t_sphere(46, 26, 7) + .05)
    bk = mpoly([(52, 27), (60, 30), (52, 32)], smooth=False); p.tone(bk, 'gold', t_pillow(bk, 1) + .2)
    p.fill(mcircle(49, 27, 1.2), '#2a0402'); p.px(49, 26, '#ffffff')
    # crest of flame feathers
    for tip in ((38, 6), (44, 4), (50, 6), (34, 12)):
        pts, _ = leaf_poly((46, 24), tip, 2.6, 0); m = mpoly(pts)
        p.tone(m, FR, .6 + .3 * t_radial(46, 24, 20), tex=.05)
    p.rim('#fff8c0', .55, 't'); p.outline('#2a0402')
    o.put(p)
    glow_add(o, 48, 60, 24, '#fff0a0', .3)
    # flame embers rising from ashes at the bottom
    a = Obj()
    ash = mell(24, 134, 72, 146); a.tone(ash, ramp('#060204', '#6a5a5a', 6), .4, tex=.3)
    a.fill(ash & (NOISE[0] > .4), '#ff6a10')
    o.put(a)
    return finish(o, '#ffd070', 53, 30)


# =============================================================== 14 HEART AMULET (epic)
def card_amulet():
    cam_id(); light([-0.45, -0.6, 0.65]); RIMMIX[0] = '#ff6080'
    o = bg('#08020a', '#5a0a2a', '#ffc0d0', '#0c0408', '#6a3a4a', '#ff6080', '#fff0f4', '#e02050')
    glow_add(o, 48, 78, 60, '#ff2050', .35)
    a = Obj()
    # heavy chain
    for p0, p1 in (((10, 0), (36, 46)), ((86, 0), (60, 46))):
        for i, t in enumerate(np.linspace(0, 1, 13)):
            x, y = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t + 5 * np.sin(np.pi * t)
            if i % 2:
                lk = mell(x - 1.6, y - 3.2, x + 1.6, y + 3.2) & ~mell(x - .6, y - 1.8, x + .6, y + 1.8)
            else:
                lk = mell(x - 3, y - 2, x + 3, y + 2) & ~mell(x - 1.6, y - .7, x + 1.6, y + .7)
            a.tone(lk, 'gold', t_sphere(x - 1, y - 1, 3.5) + .05)
    bail = mell(42, 42, 54, 54) & ~mell(45, 45, 51, 51); a.tone(bail, 'gold', t_sphere(46, 46, 7) + .05)
    # ornate gold frame
    def heart(cx, cy, s_):
        return [(cx + s_ * x, cy + s_ * y) for x, y in ((0, -14), (-6, -21), (-17, -22), (-25, -13), (-25, 0), (-17, 14), (0, 32), (17, 14), (25, 0), (25, -13), (17, -22), (6, -21))]
    fr = mpoly(heart(48, 80, 1.42))
    a.tone(fr, 'gold', t_sphere(40, 66, 44, 46) * .95 + .05, tex=.1)
    inn = mpoly(heart(48, 80, 1.08))
    a.fill(fr & ~inn & ~mpoly(heart(48, 80, 1.36)), R['gold'][1])
    # filigree curls on the frame
    rng = np.random.RandomState(54)
    band = fr & ~mpoly(heart(48, 80, 1.14))
    ys, xs = np.nonzero(band)
    for i in range(0, len(xs), 37):
        x, y = xs[i], ys[i]
        a.fill(np.abs(np.hypot(XX - x, YY - y) - 1.6) < .5, R['gold'][1]); a.px(x, y, R['gold'][4])
    # small gems around the frame
    for t, rp in ((0, 'blue'), (2, 'emerald'), (4, 'blue'), (8, 'emerald'), (10, 'blue')):
        x, y = heart(48, 80, 1.25)[t]
        gem(a, x, y, 2.4, rp)
    # the faceted heart ruby
    HR = ramp('#1a0208', '#ffd0dc', 10, '#c0183a')
    a.facets((42, 74), heart(48, 80, 1.04), HR, .05)
    inner = mpoly(heart(48, 80, .7))
    a.facets((44, 76), heart(48, 80, .7), HR, .2)
    core = mpoly(heart(48, 80, .36))
    a.tone(core, ramp('#ff2050', '#ffffff', 6), .35 + t_radial(46, 78, 12), tex=0)
    a.fill(mpoly([(32, 64), (38, 60), (40, 62), (34, 68)]), '#ffe0ea'); a.px(35, 63, '#ffffff')
    a.rim('#ffd0e0', .55, 'tl'); a.outline('#1a0208')
    o.put(a)
    glow_add(o, 48, 82, 22, '#ff90b0', .3)
    # heartbeat pulse ring
    o.fill(np.abs(np.hypot(XX - 48, (YY - 84) * 1.1) - 44) < .7, '#ff6a8a')
    return finish(o, '#ff90a0', 54, 20)


# =============================================================== 15 MIDAS TOUCH (epic)
def card_midas():
    cam_id(); light([-0.4, -0.6, 0.7]); RIMMIX[0] = '#fff0b0'
    o = storm_bg(GOLDBG, GSMOKE, '#ffc060', '#fff4c0', '#c87a20')
    glow_add(o, 48, 50, 60, '#ffc040', .4)
    h = Obj()
    GD = ramp('#2a1004', '#fffbe0', 11, '#d0901c')
    SK = ramp('#1a0a08', '#ffe0c8', 9, '#b07058')
    arm = mpoly([(30, 144), (34, 118), (36, 96), (60, 96), (62, 118), (66, 144)])
    palm = mpoly([(28, 100), (28, 70), (34, 60), (62, 60), (68, 70), (68, 100), (58, 108), (38, 108)])
    fingers = []
    for fx, top, w in ((34, 26, 3.4), (43, 16, 3.6), (53, 18, 3.6), (62, 28, 3.2)):
        fingers.append(mpoly([(fx - w, 64), (fx - w, top + 4), (fx, top), (fx + w, top + 4), (fx + w, 64)]))
    thumb = mpoly([(30, 92), (18, 82), (12, 68), (16, 62), (24, 68), (34, 80)])
    hand = arm | palm | thumb
    for f in fingers:
        hand |= f
    # base shading: gold everywhere above the wrist, flesh below a ragged line
    gold_line = 112 + 8 * np.sin(XX * .5) + 5 * NOISE[0]
    isgold = YY < gold_line
    shade_palm = t_sphere(44, 74, 24, 30)
    h.tone(arm & ~isgold, SK, t_cylv(46, 16) * .9, tex=.1)
    h.tone(arm & isgold, GD, t_cylv(46, 16) * .95, tex=.06)
    h.tone(palm, GD, shade_palm * .95, tex=.05)
    for f, (fx, top, w) in zip(fingers, ((34, 26, 3.4), (43, 16, 3.6), (53, 18, 3.6), (62, 28, 3.2))):
        h.tone(f, GD, t_cylv(fx - .8, w + .5) * .95 + .02, tex=.05)
        for y in (top + 12, top + 24):
            h.fill(mline([(fx - w + .5, y), (fx + w - .5, y + 1)]) & f, GD[3]); h.fill(mline([(fx - w + .5, y + 1), (fx + w - .5, y + 2)]) & f, GD[8])
        h.fill(mell(fx - w + 1, top + 1, fx + w - 1, top + 5) & f, GD[7])
    h.tone(thumb, GD, t_pillow(thumb, 3) * .9 + .1, tex=.05)
    h.fill(mline(bezier((36, 88), (46, 80), (60, 86), 10)) & palm, GD[3])
    h.fill(mline(bezier((36, 76), (48, 72), (62, 76), 10)) & palm, GD[3])
    # gold creeping edge with glowing cracks into the skin
    edge = arm & (np.abs(YY - gold_line) < 1.2)
    h.fill(edge, '#fff0a0')
    for x0 in (38, 46, 54, 60):
        pts = [(x0, int(np.interp(x0, np.arange(W), gold_line[0]) if False else 112)), (x0 + 2, 120), (x0 - 1, 128), (x0 + 1, 136)]
        h.fill(mline(pts) & arm & ~isgold, '#ffc030')
    # drips of molten gold from the fingers
    for x0, y0, l in ((36, 64, 8), (64, 66, 6)):
        h.stroke([(x0, y0), (x0, y0 + l)], 1.6, 2.6, GD[7])
    h.rim('#fffbe0', .6, 'tl'); h.rim('#ff9a40', .3, 'r'); h.outline('#2a1404')
    o.put(h)
    glow_add(o, 46, 40, 34, '#fff0b0', .2)
    # sparks around the fingertips
    sp = Obj()
    for x, y in ((28, 18), (48, 8), (70, 20), (22, 40), (76, 44)):
        sp.fill(mline([(x - 2, y), (x + 2, y)]) | mline([(x, y - 2), (x, y + 2)]), '#fff4c0'); sp.px(x, y, '#ffffff')
    o.put(sp)
    return finish(o, '#fff0b0', 55, 24)


# =============================================================== 16 REAPER (epic)
def card_reaper():
    cam_id(); light([-0.4, -0.6, 0.7]); RIMMIX[0] = '#60e0ff'
    o = bg('#02060a', '#0e3a4a', '#c0f4ff', '#04080c', '#3a5a6a', '#60e0ff', '#e8ffff', '#2aa0d0')
    glow_add(o, 48, 54, 60, '#40c0e0', .3)
    r = Obj()
    # scythe behind: long snath diagonally, huge blade over the top
    r.rod((84, 144), (22, 10), 3.4, 'wood')
    for t in np.linspace(.25, .4, 5):
        x, y = 84 - 62 * t, 144 - 134 * t
        r.fill(mline([(x - 3, y - 1), (x + 3, y + 1)]), R['leather'][1])
    BL = ramp('#06080e', '#ffffff', 10, '#6a7a90')
    bl = mpoly(bezier((22, 12), (56, -6), (92, 22), 20) + bezier((92, 22), (60, 6), (26, 20), 20)[1:], smooth=False)
    r.tone(bl, BL, .35 + .55 * np.clip((22 - YY) / 20 + .4, 0, 1), tex=.06)
    r.fill(mline(bezier((24, 11), (56, -5), (91, 21), 20)), '#ffffff')
    scratches(r, bl, 8, 4, BL[8], BL[2], 2)
    r.tone(mcircle(22, 13, 3.4), 'dsteel', t_sphere(21, 12, 4) + .05)
    # hooded robe
    RB = ramp('#020204', '#6a7a8a', 8, '#1e2630')
    robe = mpoly([(6, 144), (8, 104), (14, 80), (22, 70), (32, 64), (30, 44), (36, 30), (48, 20), (60, 30), (66, 44), (64, 64), (74, 70), (82, 80), (88, 104), (90, 144)])
    r.tone(robe, RB, t_sphere(42, 50, 40, 70) * .85, tex=.15)
    for pts in ([(30, 80), (26, 110), (24, 144)], [(62, 80), (68, 112), (70, 144)], [(44, 90), (40, 120), (42, 144)]):
        r.fill(mline(pts) & robe, RB[0]); r.fill(mline([(x + 1, y) for x, y in pts]) & robe, RB[4])
    # tattered hem
    for x in range(10, 88, 6):
        r.clear(mpoly([(x, 145), (x + 3, 136 + (x * 7) % 5), (x + 6, 145)], smooth=False))
    hood = mpoly([(30, 66), (30, 44), (36, 30), (48, 20), (60, 30), (66, 44), (66, 66), (48, 74)])
    r.tone(hood, RB, t_sphere(42, 36, 26, 34) * .95, tex=.15)
    r.fill(hood & ~ndimage.binary_erosion(hood) & (YY > 60), RB[0])
    # sleeve reaching to the snath
    sl = mpoly([(60, 72), (72, 74), (70, 92), (62, 98), (54, 94), (56, 82)])
    r.tone(sl, RB, t_pillow(sl, 3) * .8, tex=.15); r.fill(sl & ~ndimage.binary_erosion(sl), RB[0])
    face = mpoly([(38, 46), (48, 40), (58, 46), (60, 60), (54, 70), (42, 70), (36, 60)])
    r.fill(ndimage.binary_dilation(face) & ~face, RB[5]); r.fill(face, '#020203')
    # skull inside the hood
    sk = mpoly([(40, 50), (48, 45), (56, 50), (57, 58), (54, 64), (51, 68), (45, 68), (42, 64), (39, 58)])
    r.tone(sk, 'bone', t_sphere(46, 52, 11, 12) * .85, tex=.08)
    for ex in (44, 52):
        r.fill(mell(ex - 2.5, 54, ex + 2.5, 59), '#020203'); r.fill(mcircle(ex, 56.5, 1.2), '#60f0ff'); r.px(ex, 56, '#ffffff')
    r.fill(mpoly([(47, 61), (49, 61), (48, 63)], smooth=False), '#020203')
    for x in range(44, 53, 2):
        r.fill(mrect(x, 65, x, 67), R['bone'][1])
    # bony hand gripping the snath
    r.rod((65, 102), (43, 55), 3.4, 'wood')
    for k_, (x, y) in enumerate(((54, 88), (57, 91), (60, 94), (63, 97))):
        r.tone(mell(x - 2, y - 3, x + 2, y + 1), 'bone', t_sphere(x - 1, y - 2, 3) + .05)
        r.rim('#80f0ff', .55, 'tr'); r.rim('#2a80a0', .3, 'l'); r.outline('#010204')
    o.put(r)
    glow_add(o, 48, 56, 12, '#60f0ff', .35)
    # souls swirling around
    w = Obj()
    SL = ramp('#0a4a6a', '#ffffff', 6, '#40c0e0')
    for x0, y0, sg in ((14, 60, 1), (84, 72, -1), (18, 110, 1), (80, 118, -1), (30, 130, 1)):
        tail = cubic((x0, y0), (x0 + sg * 4, y0 + 6), (x0 - sg * 3, y0 + 10), (x0 + sg * 2, y0 + 16), 14)
        w.stroke(tail, 4, .5, SL[2]); w.stroke(tail[:8], 2, .5, SL[3])
        w.tone(mell(x0 - 3.5, y0 - 4, x0 + 3.5, y0 + 3), SL, .3 + t_radial(x0 - 1, y0 - 1, 5), tex=0)
        w.fill(mrect(x0 - 2, y0 - 1, x0 - 1, y0), '#06303a'); w.fill(mrect(x0 + 1, y0 - 1, x0 + 2, y0), '#06303a')
        w.fill(mell(x0 - 1, y0 + 1, x0 + 1, y0 + 2), '#06303a')
    o.put(w)
    for x0, y0 in ((14, 60), (84, 72), (18, 110), (80, 118), (30, 130)):
        glow_add(o, x0, y0, 9, '#80e0ff', .35)
    return finish(o, '#80e0ff', 56, 18)


# =============================================================== 17 CLONES (epic)
def card_clones():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#c090ff'
    o = bg('#05030a', '#3a1a6a', '#f0d8ff', '#08060e', '#5a4a7a', '#c090ff', '#fff0ff', '#9a5aff')
    glow_add(o, 48, 70, 60, '#8a50ff', .35)
    for k_, (tx, ty, z, col) in enumerate(((14, 56, .6, '#3a2470'), (82, 56, .6, '#3a2470'), (28, 64, .74, '#6a40c0'), (68, 64, .74, '#6a40c0'))):
        set_zoom(z, 57, 48, 72, 0, tx, ty + 6)
        c = knight_bust('#e0c0ff', '#e0c0ff')
        cam_id()
        m = c.mask()
        lum = c.a[..., :3].astype(float).mean(-1) / 255
        tint = np.array(C(col)[:3], float)
        c.a[m, :3] = np.clip(tint * (.45 + lum[m, None] * 1.1), 0, 255).astype(np.uint8)
        c.fill(m & ~ndimage.binary_erosion(m), mix(col, '#ffffff', .45))
        # ghostly scanlines
        o.put(c)
    cam_id()
    set_zoom(.9, 57, 48, 72, 0, 48, 80)
    k = knight_bust('#e0d0ff', '#a070ff')
    cam_id()
    o.put(k)
    glow_add(o, 48, 54, 12, '#b0a0ff', .25)
    # magic swirl at the bottom
    for r_ in (38, 30):
        o.fill(np.abs(np.hypot(XX - 48, (YY - 136) * 3) - r_) < .8, '#c090ff')
    return finish(o, '#c090ff', 57, 20)


# =============================================================== SLOT MACHINE (epic)
def crown_icon(o, cx, cy, sc=1.0):
    pts = [(cx - 7 * sc, cy + 4 * sc), (cx - 8 * sc, cy - 4 * sc), (cx - 4 * sc, cy), (cx, cy - 7 * sc), (cx + 4 * sc, cy), (cx + 8 * sc, cy - 4 * sc), (cx + 7 * sc, cy + 4 * sc)]
    m = mpoly(pts, smooth=False)
    o.tone(m, 'gold', t_pillow(m, 1.5) * .9 + .1)
    band = mrect(cx - 7 * sc, cy + 2 * sc, cx + 7 * sc, cy + 5 * sc)
    o.tone(band, 'gold', t_cylh(cy + 3.5 * sc, 2 * sc) + .05)
    for x in (cx - 4 * sc, cx, cx + 4 * sc):
        o.fill(mcircle(x, cy + 3.5 * sc, .9), R['blood'][3])
    for x, y in ((cx - 8 * sc, cy - 4 * sc), (cx, cy - 7 * sc), (cx + 8 * sc, cy - 4 * sc)):
        o.fill(mcircle(x, y, 1.1), R['gold'][4])
    o.fill(m & ~ndimage.binary_erosion(m), R['gold'][1])


def card_slots():
    cam_id(); light([-0.45, -0.55, 0.7]); RIMMIX[0] = '#ff5040'
    o = storm_bg(cd.BGR, cd.SMOKE, '#ff6040', '#ffd0a0', '#c03020')
    glow_add(o, 46, 70, 62, '#ff4020', .3)
    m = Obj()
    WD = ramp('#0a0406', '#d8a070', 9, '#5a2a1a')
    # cabinet body
    cab = mpoly([(14, 46), (78, 46), (80, 120), (12, 120)], smooth=False)
    m.tone(cab, WD, t_cylv(42, 40) * .85, tex=.3)
    for x in range(16, 80, 4):
        m.fill(mline([(x, 48), (x + 1, 118)]) & cab & (NOISE[0] > .1), WD[2])
    # gold side pillars
    for x0 in (12, 74):
        pl = mrect(x0, 46, x0 + 6, 122); m.tone(pl, 'gold', t_cylv(x0 + 3, 4) * .95, tex=.08)
        for y in range(52, 120, 8):
            m.fill(mline([(x0, y), (x0 + 6, y + 2)]) & pl, R['gold'][1])
    # domed top with velvet + light bulbs and dragon crest
    dome = mpoly([(10, 48), (14, 34), (26, 24), (46, 20), (66, 24), (78, 34), (82, 48)])
    m.tone(dome, ramp('#1a0206', '#ff8a7a', 9, '#8a0e1a'), t_sphere(38, 26, 40, 26) * .95, tex=.1)
    trim = mpoly([(8, 46), (84, 46), (84, 50), (8, 50)], smooth=False); m.tone(trim, 'gold', t_cylh(48, 2.5) + .05)
    bulbs = []
    for a_ in np.linspace(np.pi * 1.06, np.pi * 1.94, 11):
        x, y = 46 + 34 * np.cos(a_), 47 + 25 * np.sin(a_)
        bulbs.append((x, y))
        m.tone(mcircle(x, y, 1.8), ramp('#6a3a04', '#ffffff', 5, '#ffc040'), t_sphere(x - .5, y - .5, 2) + .25)
    crest = mpoly([(40, 22), (46, 10), (52, 22)], smooth=False)
    m.tone(crest, 'gold', t_pillow(crest, 2) + .1)
    gem(m, 46, 18, 2.6, 'red')
    # reel window frame
    win = mrect(18, 56, 74, 86)
    m.tone(win, 'gold', t_pillow(win, 2.5) * .9 + .05)
    for i, x0 in enumerate((21, 40, 59)):
        reel = mrect(x0, 59, x0 + 15, 83)
        cyl = np.clip((YY - 71) / 13, -1, 1)
        m.tone(reel, ramp('#2a2018', '#fffaf0', 8, '#c8b8a0'), lit(0 * cyl, cyl, np.sqrt(1 - cyl * cyl)) * .95)
        crown_icon(m, x0 + 7.5, 72, .85)
        # partial symbols rolling at top/bottom
        m.fill(mrect(x0 + 3, 59, x0 + 12, 60), R['gold'][2] if i != 1 else R['blood'][2])
        m.fill(mrect(x0 + 3, 82, x0 + 12, 83), R['blood'][2] if i != 1 else R['gold'][2])
        m.fill(reel & ((YY < 61) | (YY > 81)), WD[1]) if False else None
    m.fill(mrect(18, 71, 74, 71) & ~ndimage.binary_dilation(m.mask() & (YY == 72)), '#ff3010')
    # jackpot payline glow
    m.fill(mrect(18, 71, 20, 72) | mrect(72, 71, 74, 72), '#ff3010')
    # face plate with a skull coin slot
    sk = mell(38, 90, 54, 102); m.tone(sk, 'bone', t_sphere(44, 93, 9) * .9)
    for ex in (43, 49):
        m.fill(mcircle(ex, 95, 1.4), '#120404'); m.px(ex, 95, '#ff4020')
    m.fill(mrect(44, 99, 48, 100), R['bone'][1])
    # payout tray
    tray = mpoly([(22, 106), (70, 106), (74, 120), (18, 120)], smooth=False)
    m.tone(tray, 'gold', t_cylh(110, 6) * .8, tex=.05)
    m.fill(mpoly([(26, 108), (66, 108), (68, 114), (24, 114)], smooth=False), '#0a0204')
    # lever on the right
    m.rod((84, 84), (88, 32), 2.6, 'steel')
    m.tone(mrect(80, 80, 86, 90), 'gold', t_cylv(83, 4) + .05)
    m.tone(mcircle(88, 28, 4.5), ramp('#2a0206', '#ffd0c8', 7, '#c01020'), t_sphere(86, 26, 5) + .1)
    m.px(86, 26, '#ffffff')
    m.rim('#ffb080', .55, 'tl'); m.rim('#ff5030', .3, 'r'); m.outline('#0a0204')
    o.put(m)
    for x, y in bulbs[::2]:
        glow_add(o, x, y, 5, '#ffd060', .35)
    glow_add(o, 46, 72, 26, '#fff0b0', .15)
    # gold spilling from the tray onto a pile
    p = Obj()
    base = mpoly([(0, 144), (0, 132), (24, 124), (48, 122), (72, 124), (96, 132), (96, 144)])
    p.tone(base, 'gold', .3 + .3 * NOISE[0], tex=.3)
    rng = np.random.RandomState(61)
    for y, x in sorted([(rng.uniform(122, 144), rng.uniform(0, 96)) for _ in range(110)]):
        if y < 124 + abs(x - 48) * .2:
            continue
        nug(p, x, y, 2.5 + (y - 120) / 24 * 3 + rng.rand(), int(x * 13 + y))
    for x, y, r_ in ((36, 114, 3.5), (48, 116, 4), (58, 113, 3.5), (44, 120, 3)):
        nug(p, x, y, r_, int(x + y * 3))
    p.rim('#fff0c0', .45, 'tl'); p.outline('#1a0804')
    o.put(p)
    sp = Obj()
    for x, y in ((14, 18), (78, 14), (8, 64)):
        sp.fill(mline([(x - 2, y), (x + 2, y)]) | mline([(x, y - 2), (x, y + 2)]), '#fff4c0'); sp.px(x, y, '#ffffff')
    o.put(sp)
    return finish(o, '#ff8050', 61, 20)


CARDS = {k[5:]: v for k, v in dict(globals()).items() if k.startswith('card_') and v.__module__ == __name__}

if __name__ == '__main__':
    for n in sys.argv[1:]:
        o = CARDS[n](); save(o, n)
