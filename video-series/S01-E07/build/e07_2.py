#!/usr/bin/env python3
"""Frames 0-6 s of raw/S01-E07-2 (144 frames): end of video 1 -> laptop with progress statement 7; ring on the
roof-slab concrete row (claimed 210, daily reports 185), click opens the daily-report photos (65+60+60 = 185).
Usage: e07_2.py <out_dir>   (sample data only)"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51)
fr = lambda n: Image.open(os.path.join(ROOT, 'frames', n)).convert('RGB')
LAST = fr('E07-1-last.png').resize((W, H)); PA, PB = fr('E07-2-pay7.png'), fr('E07-2-pay7pop.png')
R1 = (90, 500, 2320, 118); SUM = (168, 1106, 2164, 64)          # desktop.html boxes()
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def lerp(a, b, z): return tuple(a[i] + (b[i] - a[i]) * z for i in range(len(a)))
SW, SH = 1000, 625; SX = (W - SW) // 2; SY = 640
b = Image.new('RGB', (W, H), (10, 18, 34)); d = ImageDraw.Draw(b)
for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(18, 28, 48))
for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(18, 28, 48))
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle([SX - 10, SY - 10, SX + SW + 10, SY + SH + 10], 30, fill=GOLD + (150,))
B = b.convert('RGBA'); B.alpha_composite(g.filter(ImageFilter.GaussianBlur(45))); d = ImageDraw.Draw(B)
d.rounded_rectangle([SX - 20, SY - 20, SX + SW + 20, SY + SH + 26], 20, fill=(16, 16, 20))
d.polygon([(SX - 28, SY + SH + 30), (SX + SW + 28, SY + SH + 30), (SX + SW + 70, SY + SH + 70), (SX - 70, SY + SH + 70)], fill=(44, 46, 54))
d.rounded_rectangle([SX - 70, SY + SH + 66, SX + SW + 70, SY + SH + 80], 7, fill=(30, 31, 38))
d.rounded_rectangle([W // 2 - 90, SY + SH + 31, W // 2 + 90, SY + SH + 38], 3, fill=(30, 31, 38))
LAP = B.convert('RGB')
def screen(page, v, rings):
    x0, y0, w = v; h = w * 10 / 16; s = SW / w
    scr = page.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((SW, SH), Image.LANCZOS).convert('RGBA')
    for (rx, ry, rw, rh), a in rings:
        if a <= 0: continue
        p = 12; box = [max((rx - x0 - p) * s, 8), max((ry - y0 - p) * s, 8), min((rx + rw - x0 + p) * s, SW - 8), min((ry + rh - y0 + p) * s, SH - 8)]
        L = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle(box, 14, outline=GOLD + (int(255 * a),), width=6)
        scr.alpha_composite(L.filter(ImageFilter.GaussianBlur(8))); scr.alpha_composite(L)
    m = LAP.copy(); m.paste(scr.convert('RGB'), (SX, SY)); return m
V0 = (40, 20, 2400); V1 = (700, 280, 1760); V2 = (100, 360, 2300)
for f in range(144):
    t = f / FPS
    if t < 2.7:
        v = lerp(V0, V1, ease((t - 0.8) / 0.7)); im = screen(PA, v, [(R1, ease((t - 1.5) / 0.3))])
        if t < 0.5: im = Image.blend(LAST, im, ease(t / 0.5))
    else:
        v = lerp(V1, V2, ease((t - 2.7) / 0.5))
        pg = PB if t > 3.0 else Image.blend(PA, PB, ease((t - 2.7) / 0.3))
        im = screen(pg, v, [(SUM, ease((t - 4.0) / 0.3))])
    im.save(os.path.join(out, '%04d.png' % f))
print(144)
