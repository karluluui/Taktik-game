"""Alle Karten (96x144) im Stil der Drachen-Probekarte: Szene + großes Motiv + Bronzerahmen."""
import os, sys, math
import engine_card
sys.modules['engine'] = engine_card          # icons.py zeichnet dann direkt im Kartenraster
from engine_card import *
import icons
from card_dragon import frame, PX0, PY0, PX1, PY1

LIGHT0 = np.array([-0.55, -0.68, 0.48]) / np.linalg.norm([-0.55, -0.68, 0.48])
icons.card = lambda *a, **k: Obj()          # Icon-Hintergrund weglassen
icons.shadow = lambda *a, **k: None


def cam_id():
    set_zoom(1.0, 3, 48, 72, 0, 48, 72)


def ramp(c0, c1, n=10, mid=None):
    if mid:
        a = ramp(c0, mid, n // 2 + 1); b = ramp(mid, c1, n - n // 2)
        return a[:-1] + b
    return [mix(c0, c1, i / (n - 1)) for i in range(n)]


# ---------------------------------------------------------------- environment pieces
def sky(o, rp, glow=(48, 60), seed=0, wave=.14, gr=60):
    y, x = YY + .5, XX + .5
    rng = np.random.RandomState(seed)
    n = ndimage.gaussian_filter(rng.randn(H, W), 1.2); n /= np.abs(n).max()
    u = x * 0.05 + 2.4 * np.sin(y * 0.045 + seed) + 1.2 * np.sin(x * 0.04 - y * 0.05)
    wv = np.sin(u * 1.8 + 0.8 * np.sin(y * 0.09))
    g = np.clip(1 - np.hypot(x - glow[0], y - glow[1]) / gr, 0, 1) ** 1.3
    t = 0.06 + 0.75 * g + wave * wv + 0.05 * n
    if STYLE['retro']:
        rp = rp[::2]; t = 0.06 + 0.75 * g + wave * wv
    o.a[...] = np.array([C(c) for c in rp])[np.clip((t * len(rp)).astype(int), 0, len(rp) - 1)]


def stars(o, n, seed, col='#e8e8ff', ymax=80):
    rng = np.random.RandomState(seed)
    for _ in range(n):
        x, y = rng.randint(PX0, PX1), rng.randint(PY0, ymax)
        o.px(x, y, col if rng.rand() < .5 else mix(col, '#000000', .45))


def moon(o, x, y, r, rp=('#4a4a6a', '#8a8ab0', '#c8cce8', '#f0f0ff'), crescent=False):
    m = mcircle(x, y, r)
    if crescent:
        m &= ~mcircle(x + r * .5, y - r * .3, r * .85)
    o.tone(m, list(rp), t_sphere(x - 1, y - 1, r) + .1)
    for cx, cy, cr in ((x + r * .3, y + r * .2, r * .2), (x - r * .3, y + r * .4, r * .15)):
        o.fill(mcircle(cx, cy, cr) & m, rp[1])


def ridge(o, ybase, amp, col, seed, rough=1.0):
    rng = np.random.RandomState(seed)
    h = np.cumsum(rng.randn(W + 20) * rough); h = ndimage.gaussian_filter1d(h, 3)[:W]
    h = (h - h.min()) / (np.ptp(h) + 1e-6) * amp
    top = ybase - h
    m = YY >= top[None, :].repeat(H, 0)
    o.fill(m, col)
    return m


def ground(o, y0, rp, seed=0):
    m = YY >= y0
    t = .3 + .5 * np.clip((YY - y0) / (H - y0), 0, 1)
    o.tone(m, rp, t * .9, tex=.15)
    return m


def tufts(o, y0, y1, col1, col2, seed, n=30):
    rng = np.random.RandomState(seed)
    for _ in range(n):
        x, y = rng.randint(PX0, PX1), rng.randint(y0, y1)
        c = rng.uniform(-3, 3); h = rng.randint(3, 7)
        o.stroke(bezier((x, y), (x + c / 2, y - h / 2), (x + c, y - h), 8), 1.6, .3, col1 if rng.rand() < .6 else col2)


def clouds(o, items, rp, rim=None):
    c = Obj()
    for cx, cy, r in items:
        m = mell(cx - r * 1.7, cy - r, cx + r * 1.7, cy + r * .6) & ~c.mask()
        c.tone(m, rp, t_sphere(cx - 2, cy - 3, r * 1.7, r + 1))
    if rim:
        c.rim(rim, .4, 'tl')
    o.put(c)


def trees(o, xs, col, seed):
    rng = np.random.RandomState(seed)
    for x, y, s in xs:
        o.fill(mrect(x - s * .15, y - s * 1.2, x + s * .15, H), col)
        for k in range(6):
            o.fill(mcircle(x + rng.uniform(-s * .7, s * .7), y - s * 1.2 - rng.uniform(0, s * .9), s * rng.uniform(.35, .6)), col)


def pillars(o, xs, rp, top=8, bot=144, w=12):
    for x in xs:
        m = mrect(x, top, x + w, bot)
        o.tone(m, rp, t_cylv(x + w / 2, w / 2 + 1) * .8)
        for y in range(top + 6, bot, 14):
            o.fill(mrect(x, y, x + w, y), rp[0])
        o.tone(mrect(x - 2, top, x + w + 2, top + 4), rp, .55)


def planks(o, rp, seed):
    rng = np.random.RandomState(seed)
    x = PX0
    while x < PX1:
        w = rng.randint(9, 14)
        m = mrect(x, 0, x + w - 1, H)
        o.tone(m, rp, t_cylv(x + w / 2, w / 2 + 2) * .7 + rng.uniform(-.05, .05), tex=.2)
        o.fill(mrect(x, 0, x, H), rp[0])
        for k in range(3):
            yy = rng.randint(10, 130); o.fill(mline([(x + 2, yy), (x + w - 3, yy + rng.randint(-1, 2))]), rp[1])
        for yy in (20, 110):
            o.px(x + 2, yy, '#7a7a8a'); o.px(x + w - 3, yy, '#7a7a8a')
        x += w


def shelves(o, seed):
    rng = np.random.RandomState(seed)
    o.fill(mrect(0, 0, W, H), '#1c120e')
    for y0 in range(10, 120, 24):
        x = PX0
        while x < PX1:
            w = rng.randint(3, 6); h = rng.randint(14, 20)
            c = rng.choice(['#5a1a1a', '#1a2a4a', '#2a4a24', '#4a3a1a', '#3a1a3a', '#5a4a2a'])
            m = mrect(x, y0 + 20 - h, x + w - 1, y0 + 19)
            o.tone(m, [mix(c, '#000000', .5), c, mix(c, '#ffffff', .15)], t_cylv(x + w / 2, w / 2 + .5) * .9, tex=0)
            o.fill(mrect(x, y0 + 22 - h, x + w - 1, y0 + 22 - h), '#8a6a3a')
            x += w
        o.tone(mrect(0, y0 + 20, W, y0 + 23), 'wood', t_cylh(y0 + 21.5, 2) * .8)


def rays(o, cx, cy, col, n=7, seed=0, r0=6, r1=70):
    ang = np.arctan2(YY + .5 - cy, XX + .5 - cx); r = np.hypot(XX + .5 - cx, YY + .5 - cy)
    m = (np.sin(ang * n + seed) + .6 * np.sin(ang * 2 * n - seed) > .8) & (r > r0) & (r < r1)
    a = o.a[..., :3].astype(float); c = C(col)[:3].astype(float)
    k = np.clip(1 - r / r1, 0, 1)[..., None] * .35
    a = np.where(m[..., None], a * (1 - k) + c * k, a)
    o.a[..., :3] = a.astype(np.uint8)


def glow_halo(o, motif_mask, col):
    h1 = ndimage.binary_dilation(motif_mask) & ~motif_mask
    h2 = ndimage.binary_dilation(motif_mask, iterations=2) & ~motif_mask & ~h1
    a = o.a[..., :3].astype(float); c = C(col)[:3].astype(float)
    a[h1] = a[h1] * .55 + c * .45; a[h2] = a[h2] * .8 + c * .2
    o.a[..., :3] = a.astype(np.uint8)


def embers(o, n, seed, c1='#ffd080', c2='#f07838'):
    rng = np.random.RandomState(seed)
    for _ in range(n):
        x, y = rng.randint(PX0 + 1, PX1), rng.randint(PY0 + 1, PY1)
        o.px(x, y, c1 if rng.rand() < .4 else c2)
        if rng.rand() < .25:
            o.px(x + 1, y, c2)


def vignette(o):
    r = np.hypot((PX - 47.5) / 48, (PY - 71.5) / 72)
    a = o.a[..., :3].astype(float); a[r > .86] *= .8; a[r > .98] *= .75; o.a[..., :3] = a.astype(np.uint8)


# ---------------------------------------------------------------- scenes
def scene_skull(o):
    sky(o, ramp('#08040e', '#c890f0', 11, '#4a1a6a'), (48, 58), 1)
    ridge(o, 110, 10, '#1a0e24', 3)
    for x, h in ((14, 16), (74, 20), (30, 10), (60, 12)):
        m = mpoly([(x - 5, 112), (x - 5, 112 - h + 4), (x, 112 - h), (x + 5, 112 - h + 4), (x + 5, 112)])
        o.tone(m, ['#120a1a', '#221630', '#34244a', '#4a3a62'], t_pillow(m, 2) * .8)
    ground(o, 110, ramp('#0a0610', '#2a1a3a', 6), 1)
    for y, k in ((116, .25), (124, .4), (132, .55)):
        band = (YY > y + 3 * np.sin(XX * .15 + y)) 
        a = o.a[..., :3].astype(float); a[band] = a[band] * (1 - k) + C('#6a4a8a')[:3] * k; o.a[..., :3] = a.astype(np.uint8)


def scene_turtle(o):
    sky(o, ramp('#06100e', '#c8e8a0', 11, '#1e4a3a'), (48, 50), 2)
    trees(o, [(10, 70, 12), (86, 64, 14), (24, 76, 8)], '#0a1a14', 4)
    ridge(o, 96, 6, '#0e2218', 5)
    m = YY >= 100
    o.tone(m, ramp('#0a1a22', '#4a8a8a', 6), .35 + .3 * np.sin(XX * .3 + YY * .9) * .3, tex=.2)
    for y in range(102, 140, 5):
        o.fill(mline([(PX0 + (y * 7) % 30, y), (PX0 + (y * 7) % 30 + 12, y)]), '#6aa8a0')
    tufts(o, 100, 112, '#2c6430', '#5c9c3c', 6, 20)


def scene_mushroom(o):
    sky(o, ramp('#0a060a', '#f0b070', 11, '#4a1a1a'), (48, 60), 3)
    trees(o, [(8, 90, 14), (90, 84, 16), (76, 96, 9), (20, 100, 8)], '#140a0c', 7)
    ground(o, 108, ramp('#0e0a08', '#4a3420', 6), 3)
    tufts(o, 108, 136, '#2c6430', '#5c9c3c', 8, 40)
    for x, y in ((16, 120), (78, 124), (84, 112)):
        o.tone(mell(x - 3, y - 3, x + 3, y + 1) & (YY < y), 'red', .5); o.fill(mrect(x - 1, y, x, y + 3), R['bone'][3])
    stars(o, 18, 3, '#ffe0a0', 100)


def scene_wanted(o):
    planks(o, ramp('#140c08', '#8a5a34', 7), 5)
    g = np.clip(1 - np.hypot(XX - 48, YY - 60) / 60, 0, 1)
    a = o.a[..., :3].astype(float); a *= (.55 + .6 * g)[..., None]; o.a[..., :3] = np.clip(a, 0, 255).astype(np.uint8)


def scene_feather(o):
    sky(o, ramp('#0c1838', '#e0f0ff', 11, '#3a70b0'), (48, 50), 6, .1, 80)
    clouds(o, [(10, 110, 10), (26, 118, 9), (44, 122, 10), (66, 118, 11), (84, 112, 9), (90, 124, 8), (4, 124, 8)], ramp('#5a6a90', '#ffffff', 6), '#ffffff')
    clouds(o, [(70, 30, 6), (80, 28, 7), (88, 32, 5), (14, 40, 5), (22, 38, 6)], ramp('#6a7aa0', '#f0f4ff', 6))
    for y, x0, l in ((60, 10, 14), (70, 70, 16), (88, 14, 10)):
        o.fill(mrect(x0, y, x0 + l, y), '#ffffff')


def scene_bag(o):
    sky(o, ramp('#140810', '#ffd080', 11, '#8a3a2a'), (48, 70), 7, .1, 70)
    o.tone(mcircle(48, 66, 12), ['#f0a050', '#ffd080', '#fff0b0'], t_radial(46, 64, 12) + .3, tex=0)
    ridge(o, 84, 10, '#2a1424', 8)
    ridge(o, 94, 6, '#1a0e16', 9)
    road = mpoly([(40, 94), (56, 94), (90, 144), (6, 144)], smooth=False)
    ground(o, 94, ramp('#0e140a', '#3a5a24', 6), 7)
    o.tone(road, ramp('#2a1c14', '#9a7a52', 6), .3 + .5 * np.clip((YY - 94) / 50, 0, 1), tex=.15)
    tufts(o, 96, 140, '#2c6430', '#5c9c3c', 9, 30)


def scene_scales(o):
    sky(o, ramp('#0a0806', '#ffe0a0', 11, '#4a3418'), (48, 50), 8)
    pillars(o, [PX0 + 2, PX1 - 14], ramp('#14100c', '#a08a6a', 6))
    o.tone(mrect(0, 118, W, H), ramp('#100c08', '#6a5a44', 6), t_cylh(118, 30) * .7, tex=.1)
    for x in range(PX0, PX1, 12):
        o.fill(mline([(x, 118), (x - 10, 144)]), '#1a140e')
    rays(o, 48, 20, '#ffe0a0', 6, 1)


def scene_owl(o):
    sky(o, ramp('#04060e', '#a0b8f0', 11, '#18264a'), (60, 34), 9, .08, 50)
    moon(o, 62, 30, 13)
    stars(o, 30, 9)
    trees(o, [(6, 100, 14), (90, 96, 13)], '#050810', 10)
    ridge(o, 128, 8, '#070a14', 11)


def scene_books(o):
    shelves(o, 10)
    g = np.clip(1 - np.hypot(XX - 70, YY - 40) / 70, 0, 1)
    a = o.a[..., :3].astype(float); a = a * (.35 + .9 * g)[..., None] + np.array([40, 20, 0]) * g[..., None]
    o.a[..., :3] = np.clip(a, 0, 255).astype(np.uint8)
    o.tone(mrect(0, 120, W, H), 'wood', t_cylh(118, 30) * .6)


def scene_sign(o):
    sky(o, ramp('#060a0c', '#b0d8d0', 11, '#1a3a3c'), (60, 36), 11, .08, 50)
    moon(o, 66, 28, 8, crescent=True)
    stars(o, 20, 11)
    ridge(o, 92, 14, '#0c1416', 12)
    trees(o, [(12, 96, 10), (84, 92, 12)], '#060a0c', 13)
    ground(o, 104, ramp('#0a0e0a', '#3a4a2a', 6), 11)
    road = mpoly([(44, 104), (52, 104), (80, 144), (16, 144)], smooth=False)
    o.tone(road, ramp('#1a1610', '#6a5a40', 6), .3 + .4 * np.clip((YY - 104) / 40, 0, 1), tex=.15)
    o.fill((YY > 96) & (YY < 104) & ((XX * 3 + YY * 5) % 7 < 3), '#4a6a68')


def scene_chest(o):
    sky(o, ramp('#060406', '#ffd070', 11, '#3a2410'), (48, 70), 12, .1, 55)
    for x0, w in ((PX0, 18), (PX1 - 18, 18)):
        m = mrect(x0, 0, x0 + w, H)
        rk = ramp('#08060a', '#4a3a3a', 6)
        o.tone(m, rk, t_pillow(m, 8) * .7, tex=.25)
    for y in range(20, 120, 13):
        for x0 in (PX0, PX1 - 18):
            o.fill(mrect(x0, y, x0 + 18, y), '#0a0808')
    ground(o, 112, ramp('#0a0806', '#4a3a24', 6), 12)
    rays(o, 48, 74, '#ffd070', 8, 2, 10, 60)


def scene_orb(o):
    sky(o, ramp('#0a0208', '#ff8a6a', 11, '#5a0a1e'), (48, 66), 13, .2, 60)
    stars(o, 30, 13, '#ffd0d0', 140)
    for r in (34, 40):
        ring = (np.abs(np.hypot((XX - 48) / 1.0, (YY - 66) / .45) - r) < .6) & ((XX + YY) % 3 == 0)
        o.fill(ring, '#e05a4a')


def scene_heart(o):
    sky(o, ramp('#0a040a', '#ffc0d0', 11, '#5a1a3a'), (48, 56), 14)
    pillars(o, [PX0 + 4, PX1 - 16], ramp('#120c14', '#8a7080', 6))
    o.tone(mrect(0, 112, W, H), ramp('#0c080c', '#5a4a58', 6), t_cylh(112, 30) * .7, tex=.1)
    rays(o, 48, 50, '#ffb0c8', 8, 3)


def scene_chalice(o):
    sky(o, ramp('#080206', '#ff7060', 11, '#4a0a14'), (48, 64), 15)
    moon(o, 24, 26, 10, ('#4a0a12', '#8a1a1e', '#c8302a', '#ff6a50'))
    for x in (PX0 + 2, PX1 - 12):
        o.fill(mpoly([(x, 140), (x, 50), (x + 5, 36), (x + 10, 50), (x + 10, 140)], smooth=False), '#0e0610')
    o.tone(mrect(0, 116, W, H), ramp('#0a0408', '#4a2028', 6), t_cylh(116, 30) * .7, tex=.1)


def scene_sprout(o):
    sky(o, ramp('#040c0a', '#b0ffd8', 11, '#104a38'), (48, 56), 16)
    trees(o, [(8, 92, 14), (88, 88, 15)], '#04100c', 16)
    ground(o, 112, ramp('#08100a', '#2a4a24', 6), 16)
    rays(o, 48, 10, '#a0ffd0', 6, 4, 4, 90)
    stars(o, 26, 16, '#80ffc0', 130)


def scene_spear(o):
    sky(o, ramp('#100608', '#ffc070', 11, '#8a2a1a'), (40, 80), 17, .12, 70)
    ridge(o, 96, 26, '#2a1218', 17, 1.4)
    ridge(o, 108, 14, '#1a0a10', 18, 1.2)
    ground(o, 118, ramp('#0e0806', '#3a2214', 6), 17)
    for x in (16, 30, 74, 84):
        o.fill(mline([(x, 120), (x + 6, 100)]), '#1a0e0a')
        o.fill(mpoly([(x + 6, 100), (x + 9, 96), (x + 7, 102)], smooth=False), '#2a1e1a')


def scene_knight(o):
    sky(o, ramp('#06060c', '#c0c8f0', 11, '#2a2a4a'), (48, 50), 18)
    pillars(o, [PX0 + 1, PX1 - 13], ramp('#0c0c14', '#6a6a80', 6))
    for x in (PX0 + 18, PX1 - 30):
        b = mpoly([(x, 8), (x + 12, 8), (x + 12, 58), (x + 6, 52), (x, 58)], smooth=False)
        o.tone(b, 'blood', t_cylv(x + 6, 7) * .8)
        o.fill(mpoly([(x + 6, 20), (x + 9, 28), (x + 6, 36), (x + 3, 28)], smooth=False), R['gold'][3])
    o.tone(mrect(0, 118, W, H), ramp('#0a0a10', '#4a4a5a', 6), t_cylh(118, 30) * .7, tex=.1)


def scene_stone(o):
    sky(o, ramp('#060806', '#fff0a0', 11, '#2a3a1a'), (48, 30), 19, .1, 70)
    rays(o, 48, 0, '#fff0b0', 5, 1, 0, 120)
    trees(o, [(6, 96, 15), (92, 92, 16)], '#060a06', 19)
    ground(o, 116, ramp('#080c06', '#3a5a24', 6), 19)
    tufts(o, 116, 140, '#2c6430', '#5c9c3c', 19, 30)


def scene_spin(o):
    sky(o, ramp('#04060e', '#a0d8ff', 11, '#163a6a'), (48, 66), 20, .25, 60)
    clouds(o, [(8, 130, 9), (24, 134, 8), (70, 132, 10), (88, 128, 8)], ramp('#0a1426', '#4a6a9a', 6), '#a0d8ff')
    for pts in ([(14, 10), (18, 22), (13, 30), (18, 42)], [(82, 14), (78, 26), (84, 34)]):
        o.fill(mline(pts), '#e0f4ff'); o.fill(ndimage.binary_dilation(mline(pts)) & ~mline(pts), '#3a80c8')


def scene_boot(o):
    sky(o, ramp('#0e1a3a', '#fff0d0', 11, '#5a8ac8'), (48, 60), 21, .1, 80)
    clouds(o, [(6, 116, 10), (20, 124, 10), (40, 128, 11), (62, 124, 10), (82, 118, 11), (92, 130, 9)], ramp('#6a7aa0', '#ffffff', 6), '#ffffff')
    for y, x0, l in ((48, 8, 20), (58, 4, 14), (100, 10, 18), (40, 70, 16)):
        o.fill(mrect(x0, y, x0 + l, y), '#ffffff'); o.fill(mrect(x0 + l + 2, y, x0 + l + 4, y), '#c8dcf0')


def scene_magicbook(o):
    sky(o, ramp('#04040e', '#c0d8ff', 11, '#1a2a6a'), (48, 50), 22, .2, 60)
    stars(o, 40, 22, '#a0c8ff', 140)
    for cx, cy, r in ((48, 50, 26), (48, 50, 32)):
        ring = (np.abs(np.hypot(XX - cx, YY - cy) - r) < .6) & ((np.arctan2(YY - cy, XX - cx) * 6 % 1) < .6)
        o.fill(ring, '#5a8ae8')
    o.tone(mrect(0, 120, W, H), ramp('#08081a', '#3a3a6a', 6), t_cylh(120, 30) * .7, tex=.1)


# name: (scene, icon func, zoom, motif centre in icon space, accent / rim colour)
CARDS = [
    ('skull', scene_skull, icons.i_skull, 1.55, (32, 32), '#c070e0'),
    ('turtle', scene_turtle, icons.i_turtle, 1.5, (33, 36), '#a0e080'),
    ('mushroom', scene_mushroom, icons.i_mushroom, 1.6, (32, 32), '#ffb070'),
    ('wanted', scene_wanted, icons.i_wanted, 1.55, (32, 33), '#ffc070'),
    ('feather', scene_feather, icons.i_feather, 1.55, (32, 32), '#ffffff'),
    ('bag', scene_bag, icons.i_bag, 1.55, (32, 32), '#ffd080'),
    ('scales', scene_scales, icons.i_scales, 1.45, (31, 30), '#ffe0a0'),
    ('owl', scene_owl, icons.i_owl, 1.6, (32, 34), '#a0b8f0'),
    ('books', scene_books, icons.i_books, 1.5, (33, 34), '#ffc070'),
    ('sign', scene_sign, icons.i_sign, 1.6, (32, 34), '#a0d0c8'),
    ('chest', scene_chest, icons.i_chest, 1.5, (32, 35), '#ffd070'),
    ('orb', scene_orb, icons.i_orb, 1.5, (32, 32), '#ff8a6a'),
    ('heart', scene_heart, icons.i_heart, 1.5, (32, 33), '#ffb0c8'),
    ('chalice', scene_chalice, icons.i_chalice, 1.55, (32, 33), '#ff7060'),
    ('sprout', scene_sprout, icons.i_sprout, 1.55, (32, 32), '#a0ffd0'),
    ('spear', scene_spear, icons.i_spear, 1.6, (32, 32), '#ffc070'),
    ('knight', scene_knight, icons.i_knight, 1.6, (32, 32), '#c0c8f0'),
    ('stone', scene_stone, icons.i_stone, 1.5, (32, 32), '#fff0a0'),
    ('spin', scene_spin, icons.i_spin, 1.5, (32, 32), '#a0d8ff'),
    ('boot', scene_boot, icons.i_boot, 1.55, (31, 32), '#ffffff'),
    ('magicbook', scene_magicbook, icons.i_magicbook, 1.55, (32, 30), '#a0c8ff'),
]
GROUND_Y = dict(skull=110, turtle=104, mushroom=118, bag=118, scales=118, books=120, sign=112, chest=118,
                heart=112, chalice=116, sprout=116, spear=120, knight=118, stone=118, magicbook=120)


def build(name, scene, fn, z, c, acc, i):
    LIGHT[:] = LIGHT0
    RIMMIX[0] = acc
    cam_id()
    o = Obj(); scene(o)
    set_zoom(z, i, c[0], c[1], 0, 48, 74)
    mot = fn()
    mm = mot.mask()
    cam_id()
    if name in GROUND_Y:
        gy = GROUND_Y[name]
        cols = np.where(mm.any(0))[0]
        if len(cols):
            o.fill(mell(cols.min() + 4, gy - 3, cols.max() - 4, gy + 5), '#07050a')
    glow_halo(o, mm, acc)
    o.put(mot)
    embers(o, 18, i, mix(acc, '#ffffff', .4), acc)
    vignette(o)
    return frame(o)


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, 'cards')
    only = sys.argv[1:]
    for i, (name, scene, fn, z, c, acc) in enumerate(CARDS):
        if only and name not in only:
            continue
        im = Image.fromarray(build(name, scene, fn, z, c, acc, i).a, 'RGBA')
        im.save(os.path.join(out, name + '_card.png'))
    print('ok')
