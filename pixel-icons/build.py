import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image
from icons import ICONS, S
from engine import set_zoom, frame, epic
# per-icon camera: zoom, world centre x/y, rotation (deg)
CAMS = dict(
    i_skull=(1.4, 32, 31, -6), i_turtle=(1.45, 42, 30, -8), i_mushroom=(1.3, 31, 28, 5), i_dragon=(1.75, 32, 22, 0),
    i_wanted=(1.3, 32, 28, -7), i_feather=(1.3, 32, 32, 8), i_bag=(1.35, 32, 34, 6), i_scales=(1.15, 32, 30, 7),
    i_owl=(1.55, 32, 26, -4), i_books=(1.35, 36, 30, -5), i_sign=(1.35, 32, 24, 6), i_chest=(1.4, 32, 34, -4),
    i_orb=(1.35, 34, 30, 0), i_heart=(1.25, 32, 30, -5), i_chalice=(1.35, 32, 28, 6), i_sprout=(1.3, 32, 30, -4),
    i_spear=(1.55, 44, 22, -6), i_knight=(1.5, 32, 22, 0), i_stone=(1.3, 32, 30, 0), i_spin=(1.2, 32, 32, 0),
    i_boot=(1.15, 33, 32, -8), i_magicbook=(1.3, 32, 32, 0),
)
here = os.path.dirname(os.path.abspath(__file__))
cols = 8; rows = (len(ICONS) + cols - 1) // cols
sheet = Image.new('RGBA', (cols * S, rows * S), (0, 0, 0, 0))
for i, f in enumerate(ICONS):
    z, cx, cy, rot = CAMS.get(f.__name__, (1.0, 32, 32, 0))
    set_zoom(z, i, cx, cy, rot)
    im = Image.fromarray(frame(epic(f(), i)).a, 'RGBA')
    sheet.paste(im, ((i % cols) * S, (i // cols) * S))
sheet.save(os.path.join(here, 'icons_sheet.png'))
sheet.resize((sheet.width * 4, sheet.height * 4), Image.NEAREST).save(os.path.join(here, 'icons_sheet_x4.png'))
print(sheet.size)
