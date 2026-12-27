#!/usr/bin/env python3
"""All frames of raw/S01-E08-2 (240 frames): end of video 1 -> laptop, change order 3 (extra work: retaining wall,
1,850,000,000 rial, 12 days), employer's letter attached, sent, approved; contract amount and project end update and
the timeline bar extends by 12 days.  Usage: e08_2.py <out_dir>   (sample data only)"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51); GREEN = (31, 163, 74)
fr = lambda n: Image.open(os.path.join(ROOT, 'frames', n)).convert('RGB')
LAST = fr('E08-1-last.png').resize((W, H)); A, B, B2, C = [fr('E08-2-co-%s.png' % s) for s in ('a', 'b', 'b2', 'c')]
# desktop.html boxes() for page co3
F1, F4, F5, ATT = (1667, 268, 777, 210), (1667, 506, 777, 210), (861, 506, 777, 210), (56, 506, 777, 210)
SEND, STB = (56, 128, 343, 108), (1344, 135, 286, 94); CAMT, CEND = (1889, 778, 279, 70), (102, 778, 166, 70)
TL = (56, 744, 2388, 290); WX0, WX1 = 320, 610                    # timeline extension + its label (wipe right->left)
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
def tl_mix(t):                                                     # page c with the timeline box going from b2 to c
    p = C.copy(); x, y, w, h = TL; old = B2.crop((x, y, x + w, y + h))
    if t < 7.4: p.paste(old, (x, y)); return p
    z = ease((t - 7.4) / 0.15); new = C.crop((x, y, x + w, y + h)); p.paste(Image.blend(old, new, z), (x, y))
    rev = WX1 - (WX1 - WX0) * ease((t - 7.5) / 0.8); cut = int(rev)   # extension wipes in toward the left
    if cut > WX0: p.paste(B2.crop((WX0, y + 100, cut, y + h - 10)), (WX0, y + 100))
    return p
V0 = (40, 20, 2400); V1 = (840, 200, 1620); V2 = (30, 80, 1620); V3 = (860, 60, 1620); V4 = (40, 600, 1560); V5 = (880, 600, 1560)
for f in range(240):
    t = f / FPS
    if t < 3.0:
        im = screen(A, lerp(V0, V1, ease((t - 0.4) / 0.6)), [(F1, ease((t - 1.0) / 0.3), GOLD), (F4, ease((t - 1.7) / 0.3), GOLD), (F5, ease((t - 2.3) / 0.3), GOLD)])
        if t < 0.4: im = Image.blend(LAST, im, ease(t / 0.4))
    elif t < 5.0:
        pg = A if t < 3.6 else (Image.blend(A, B, ease((t - 3.6) / 0.25)) if t < 4.8 else B2)
        im = screen(pg, lerp(V1, V2, ease((t - 3.0) / 0.5)), [(ATT, ease((t - 3.7) / 0.3) * (1 - ease((t - 4.3) / 0.2)), GOLD), (SEND, ease((t - 4.4) / 0.25), GREEN if t >= 4.8 else GOLD)])
    elif t < 7.0:
        pg = B2 if t < 6.2 else Image.blend(B2, tl_mix(t), ease((t - 6.2) / 0.2))
        im = screen(pg, lerp(V2, V3, ease((t - 5.0) / 0.5)), [(STB, ease((t - 5.6) / 0.3), GREEN if t >= 6.2 else GOLD)])
    else:
        v = lerp(V3, V4, ease((t - 7.0) / 0.5)) if t < 8.5 else lerp(V4, V5, ease((t - 8.5) / 0.45))
        im = screen(tl_mix(t), v, [(CEND, ease((t - 8.1) / 0.3), GREEN), (CAMT, ease((t - 9.1) / 0.3), GREEN)])
    im.save(os.path.join(out, '%04d.png' % f))
print(240)
