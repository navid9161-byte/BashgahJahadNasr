#!/usr/bin/env python3
"""Frames 0-6 s of raw/S01-E08-4 (144 frames): end of video 3 -> laptop, project Gantt: the retaining-wall activity is
added (gold) and dependent bars shift; then Hossein's phone on site: notification 'new activity: retaining wall,
start Saturday 6 Dey'.  Usage: e08_4.py <out_dir>   (sample data only)"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51); GREEN = (31, 163, 74)
fr = lambda n: Image.open(os.path.join(ROOT, 'frames', n)).convert('RGB')
LAST = fr('E08-3-last.png').resize((W, H)); G0, G1 = fr('E08-4-g0.png'), fr('E08-4-g1.png'); N0, N1 = fr('E08-4-nt0.png'), fr('E08-4-nt1.png')
NEW = (58, 742, 2384, 130); NOTE = (56, 128, 834, 94)                    # desktop.html boxes() (page with g=1)
NB = (182 + 30, 310 + 470, 656, 230)                                     # notify.html card + phone.html screen origin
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
def ring(im, box, a, col=GOLD, p=14):
    if a <= 0: return im
    x, y, w, h = box; L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(L).rounded_rectangle([x - p, y - p, x + w + p, y + h + p], 40, outline=col + (int(255 * a),), width=7)
    im = im.convert('RGBA'); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(L); return im.convert('RGB')
V0 = (40, 20, 2400); V1 = (900, 240, 1544); V2 = (60, 240, 1544)
for f in range(144):
    t = f / FPS
    if t < 3.2:
        pg = G0 if t < 1.0 else Image.blend(G0, G1, ease((t - 1.0) / 0.35))
        v = lerp(V0, V1, ease((t - 0.3) / 0.5)) if t < 2.2 else lerp(V1, V2, ease((t - 2.2) / 0.6))
        im = screen(pg, v, [(NEW, ease((t - 1.5) / 0.3) * (1 - ease((t - 2.2) / 0.3)), GOLD)])
        if t < 0.4: im = Image.blend(LAST, im, ease(t / 0.4))
    else:
        z = ease((t - 3.6) / 0.35); im = Image.blend(N0, N1, z) if z < 1 else N1
        if t > 3.6:                                                    # notification slides down from the top
            dy = int(-140 * (1 - z)); im2 = N0.copy(); x, y, w, h = NB; card = N1.crop((x - 6, y - 6, x + w + 6, y + h + 6)); im2.paste(card, (x - 6, y - 6 + dy)); im = Image.blend(N0, im2, z)
        im = ring(im, NB, ease((t - 4.2) / 0.3))
        if t < 3.4: im = Image.blend(screen(G1, V2, []), im, ease((t - 3.2) / 0.2))
    im.save(os.path.join(out, '%04d.png' % f))
print(144)
