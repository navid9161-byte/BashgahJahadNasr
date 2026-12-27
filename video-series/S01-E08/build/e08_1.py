#!/usr/bin/env python3
"""First 1.2 s of raw/S01-E08-1 (29 frames): incoming call 'employer' (end of story 7), gold ring on the green button,
tap -> 'in call'. Caller's words are subtitled only after this pickup. Usage: e08_1.py <out_dir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51)
fr = lambda n: Image.open(os.path.join(ROOT, 'frames', n)).convert('RGB')
RING, ON = fr('E08-1-callring.png'), fr('E08-1-callon.png')
ACC = (182 + 462, 310 + 980, 150, 150)                            # call.html acc + phone.html screen origin
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
for f in range(29):
    t = f / FPS
    if t < 0.6:
        im = RING.convert('RGBA'); a = ease((t - 0.1) / 0.25); x, y, w, h = ACC; p = 16
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(L).ellipse([x - p, y - p, x + w + p, y + h + p], outline=GOLD + (int(255 * a),), width=8)
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(L); im = im.convert('RGB')
    else: im = Image.blend(RING, ON, ease((t - 0.6) / 0.15))
    im.save(os.path.join(out, '%04d.png' % f))
print(29)
