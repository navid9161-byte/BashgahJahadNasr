#!/usr/bin/env python3
"""Frames 0-7 s of raw/S01-E08-3 (168 frames): end of video 2 -> laptop, cash-flow forecast: Bahman income grows by
the change order (+1,850,000,000 rial); then cost control: new cost code 307 retaining wall, budget 1,420,000,000.
Usage: e08_3.py <out_dir>   (sample data only)"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51); GREEN = (31, 163, 74)
fr = lambda n: Image.open(os.path.join(ROOT, 'frames', n)).convert('RGB')
LAST = fr('E08-2-last.png').resize((W, H)); CF0, CF1, CC0, CC1 = [fr('E08-3-%s.png' % s) for s in ('cf0', 'cf1', 'cc0', 'cc1')]
BX = (1816, 426, 140, 222); BXL = (1696, 340, 380, 66); NOTE = (138, 1422, 2224, 114); NEW = (90, 762, 2320, 126)   # desktop.html boxes()
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def lerp(a, b, z): return tuple(a[i] + (b[i] - a[i]) * z for i in range(len(a)))
SW, SH = 1000, 625; SX = (W - SW) // 2; SY = 640
b = Image.new('RGB', (W, H), (10, 18, 34)); d = ImageDraw.Draw(b)
for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(18, 28, 48))
for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(18, 28, 48))
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle([SX - 10, SY - 10, SX + SW + 10, SY + SH + 10], 30, fill=GOLD + (150,))
Bg = b.convert('RGBA'); Bg.alpha_composite(g.filter(ImageFilter.GaussianBlur(45))); d = ImageDraw.Draw(Bg)
d.rounded_rectangle([SX - 20, SY - 20, SX + SW + 20, SY + SH + 26], 20, fill=(16, 16, 20))
d.polygon([(SX - 28, SY + SH + 30), (SX + SW + 28, SY + SH + 30), (SX + SW + 70, SY + SH + 70), (SX - 70, SY + SH + 70)], fill=(44, 46, 54))
d.rounded_rectangle([SX - 70, SY + SH + 66, SX + SW + 70, SY + SH + 80], 7, fill=(30, 31, 38))
d.rounded_rectangle([W // 2 - 90, SY + SH + 31, W // 2 + 90, SY + SH + 38], 3, fill=(30, 31, 38))
LAP = Bg.convert('RGB')
def screen(page, v, rings):
    x0, y0, w = v; h = w * 10 / 16; s = SW / w
    scr = page.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((SW, SH), Image.LANCZOS).convert('RGBA')
    for (rx, ry, rw, rh), a, col in rings:
        if a <= 0: continue
        p = 12; box = [max((rx - x0 - p) * s, 8), max((ry - y0 - p) * s, 8), min((rx + rw - x0 + p) * s, SW - 8), min((ry + rh - y0 + p) * s, SH - 8)]
        if box[2] <= box[0] or box[3] <= box[1]: continue           # ring outside the current view
        L = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle(box, 14, outline=col + (int(255 * a),), width=6)
        scr.alpha_composite(L.filter(ImageFilter.GaussianBlur(8))); scr.alpha_composite(L)
    m = LAP.copy(); m.paste(scr.convert('RGB'), (SX, SY)); return m
def cf(t):                                                         # Bahman extra bar grows from its base, then label + note
    p = CF0.copy(); x, y, w, h = BX; z = ease((t - 0.9) / 0.9); hh = int(h * z)
    if hh > 0: p.paste(CF1.crop((x - 20, y + h - hh - 20, x + w + 20, y + h)), (x - 20, y + h - hh - 20))
    for (bx, by, bw, bh), t0 in ((BXL, 1.7), (NOTE, 2.0)):
        a = ease((t - t0) / 0.3)
        if a > 0: r = (bx - 10, by - 10, bx + bw + 10, by + bh + 10); p.paste(Image.blend(CF0.crop(r), CF1.crop(r), a), r[:2])
    return p
V0 = (40, 20, 2400); V1 = (56, 180, 2400); V2 = (1000, 220, 1450); V3 = (40, 60, 2400)
for f in range(168):
    t = f / FPS
    if t < 3.4:
        im = screen(cf(t), lerp(V0, V1, ease((t - 0.3) / 0.5)) if t < 2.3 else lerp(V1, V2, ease((t - 2.3) / 0.6)), [(BX, ease((t - 1.9) / 0.3), GOLD)])
        if t < 0.4: im = Image.blend(LAST, im, ease(t / 0.4))
    else:
        pg = CC0 if t < 4.1 else Image.blend(CC0, CC1, ease((t - 4.1) / 0.3))
        im = screen(pg, V3, [(NEW, ease((t - 4.5) / 0.3), GOLD)])
        if t < 3.6: im = Image.blend(screen(cf(t), V2, [(BX, 1, GOLD)]), im, ease((t - 3.4) / 0.2))
    im.save(os.path.join(out, '%04d.png' % f))
print(168)
