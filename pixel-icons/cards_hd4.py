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


CARDS = {k[5:]: v for k, v in dict(globals()).items() if k.startswith('card_') and v.__module__ == __name__}

if __name__ == '__main__':
    for n in sys.argv[1:]:
        o = CARDS[n](); save(o, n)
