#!/usr/bin/env python3
"""Frames 0-6.6 s of raw/S01-E06-2 (158 frames): end of video 1 -> desktop monitor with the treasury overview;
ring on 'usable' card, pan to tomorrow's three cheques, then to the bank-vs-ledger row with the 150,000 rial gap.
Usage: e06_2.py <out_dir>   (sample data only)"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51)
LAST = Image.open(os.path.join(ROOT, 'frames/E06-1-last.png')).convert('RGB').resize((W, H))
PG = Image.open(os.path.join(ROOT, 'frames/E06-2-treasury.png')).convert('RGB')     # 2880x1800
USABLE = (56, 240, 576, 236); TMR = (1269, 702, 1141, 354); DIFF = (90, 818, 1083, 118)  # desktop.html boxes()
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def lerp(a, b, z): return tuple(a[i] + (b[i] - a[i]) * z for i in range(len(a)))
SW, SH = 1000, 625; SX = (W - SW) // 2; SY = 560
b = Image.new('RGB', (W, H), (10, 18, 34)); d = ImageDraw.Draw(b)
for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(18, 28, 48))
for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(18, 28, 48))
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle([SX - 10, SY - 10, SX + SW + 10, SY + SH + 10], 30, fill=GOLD + (150,))
B = b.convert('RGBA'); B.alpha_composite(g.filter(ImageFilter.GaussianBlur(45))); d = ImageDraw.Draw(B)
d.rounded_rectangle([SX - 22, SY - 22, SX + SW + 22, SY + SH + 40], 18, fill=(16, 16, 20))
d.polygon([(W // 2 - 50, SY + SH + 40), (W // 2 + 50, SY + SH + 40), (W // 2 + 40, SY + SH + 230), (W // 2 - 40, SY + SH + 230)], fill=(40, 42, 50))
d.rounded_rectangle([W // 2 - 230, SY + SH + 222, W // 2 + 230, SY + SH + 250], 12, fill=(32, 34, 42))
MON = B.convert('RGB')
def screen(v, rings):
    x0, y0, w = v; h = w * 10 / 16; s = SW / w
    scr = PG.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((SW, SH), Image.LANCZOS).convert('RGBA')
    for (rx, ry, rw, rh), a in rings:
        if a <= 0: continue
        p = 12; box = [max((rx - x0 - p) * s, 8), max((ry - y0 - p) * s, 8), min((rx + rw - x0 + p) * s, SW - 8), min((ry + rh - y0 + p) * s, SH - 8)]
        L = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle(box, 14, outline=GOLD + (int(255 * a),), width=6)
        scr.alpha_composite(L.filter(ImageFilter.GaussianBlur(8))); scr.alpha_composite(L)
    m = MON.copy(); m.paste(scr.convert('RGB'), (SX, SY)); return m
FULL = (0, 30, 2500); VU = (0, 190, 1300); VT = (1180, 500, 1400); VB = (30, 470, 1300)
f = 0
def save(im):
    global f; im.save(os.path.join(out, '%04d.png' % f)); f += 1
while f < 158:
    t = f / FPS
    if t < 2.4: v = lerp(FULL, VU, ease((t - 1.0) / 0.6)); rings = [(USABLE, ease((t - 1.6) / 0.3))]
    elif t < 4.6: v = lerp(VU, VT, ease((t - 2.4) / 0.6)); rings = [(TMR, ease((t - 3.1) / 0.3))]
    else: v = lerp(VT, VB, ease((t - 4.6) / 0.6)); rings = [(DIFF, ease((t - 5.3) / 0.3))]
    im = screen(v, rings)
    if t < 0.6: im = Image.blend(LAST, im, ease(t / 0.6))
    save(im)
print(f)
