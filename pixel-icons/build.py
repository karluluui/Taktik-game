import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image
from icons import ICONS, S
from engine import set_zoom, frame
here = os.path.dirname(os.path.abspath(__file__))
cols = 8; rows = (len(ICONS) + cols - 1) // cols
sheet = Image.new('RGBA', (cols * S, rows * S), (0, 0, 0, 0))
for i, f in enumerate(ICONS):
    set_zoom(1.1, i)
    im = Image.fromarray(frame(f()).a, 'RGBA')
    sheet.paste(im, ((i % cols) * S, (i // cols) * S))
sheet.save(os.path.join(here, 'icons_sheet.png'))
sheet.resize((sheet.width * 4, sheet.height * 4), Image.NEAREST).save(os.path.join(here, 'icons_sheet_x4.png'))
print(sheet.size)
