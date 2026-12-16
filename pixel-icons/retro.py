"""Render cards in the classic 16-bit style: python3 retro.py <name> [...]  (dragon or any card_* name)."""
import sys, os
import engine_card
engine_card.STYLE['retro'] = True
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))


def finalize(arr, ncol=0):
    im = Image.fromarray(arr, 'RGBA')
    if not ncol:
        return im
    rgb = im.convert('RGB').quantize(ncol, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
    out = rgb.convert('RGBA'); out.putalpha(im.getchannel('A'))
    return out


def render(name):
    if name == 'dragon':
        import card_dragon
        return card_dragon.build().a
    for mod in ('cards_hd', 'cards_hd2', 'cards_hd3'):
        m = __import__(mod)
        if hasattr(m, 'card_' + name) and getattr(m, 'card_' + name).__module__ == mod:
            return getattr(m, 'card_' + name)().a
    raise SystemExit('unknown card ' + name)


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'cards_retro'), exist_ok=True)
    for n in sys.argv[1:]:
        finalize(render(n), 0).save(os.path.join(HERE, 'cards_retro', n + '_card.png'))
        print('retro', n)
