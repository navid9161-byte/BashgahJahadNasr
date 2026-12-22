#!/usr/bin/env python3
"""Frames 0-5 s of raw/S01-E05-2 (120 frames): end of video 1 -> Arman in the site office -> desktop monitor with
the consumption-vs-norm page; zoom to the chart, ring on the red north-front bar, then on the 'over limit' card.
Usage: e05_2.py <out_dir>   (sample data only)"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51)
LAST = Image.open(os.path.join(ROOT, 'frames/E05-1-last.png')).convert('RGB')
AR = Image.open(os.path.join(ROOT, 'frames/E05-2-arman.jpg')).convert('RGB')     # 1584x2816
DEV = Image.open(os.path.join(ROOT, 'frames/E05-2-dev.png')).convert('RGB')     # 2880x1800
BN = (1742, 718, 400, 684); OVER = (56, 240, 777, 236)                          # page px from desktop.html boxes()
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def lerp(a, b, z): return tuple(a[i] + (b[i] - a[i]) * z for i in range(len(a)))
# monitor background
SW, SH = 1000, 625; SX = (W - SW) // 2; SY = 560
b = Image.new('RGB', (W, H), (10, 18, 34)); d = ImageDraw.Draw(b)
for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(18, 28, 48))
for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(18, 28, 48))
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle([SX - 10, SY - 10, SX + SW + 10, SY + SH + 10], 30, fill=GOLD + (150,))
B = b.convert('RGBA'); B.alpha_composite(g.filter(ImageFilter.GaussianBlur(45))); d = ImageDraw.Draw(B)
d.rounded_rectangle([SX - 22, SY - 22, SX + SW + 22, SY + SH + 40], 18, fill=(16, 16, 20))        # bezel
d.polygon([(W // 2 - 50, SY + SH + 40), (W // 2 + 50, SY + SH + 40), (W // 2 + 40, SY + SH + 230), (W // 2 - 40, SY + SH + 230)], fill=(40, 42, 50))  # neck
d.rounded_rectangle([W // 2 - 230, SY + SH + 222, W // 2 + 230, SY + SH + 250], 12, fill=(32, 34, 42))  # base
MON = B.convert('RGB')
def screen(v, rings):
    x0, y0, w = v; h = w * 10 / 16; s = SW / w
    scr = DEV.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((SW, SH), Image.LANCZOS).convert('RGBA')
    for (rx, ry, rw, rh), a in rings:
        if a <= 0: continue
        p = 12; box = [max((rx - x0 - p) * s, 8), max((ry - y0 - p) * s, 8), min((rx + rw - x0 + p) * s, SW - 8), min((ry + rh - y0 + p) * s, SH - 8)]
        L = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle(box, 14, outline=GOLD + (int(255 * a),), width=6)
        scr.alpha_composite(L.filter(ImageFilter.GaussianBlur(8))); scr.alpha_composite(L)
    m = MON.copy(); m.paste(scr.convert('RGB'), (SX, SY)); return m
def arman(t):   # slow push-in on the still
    z = 1 + 0.06 * t; w, h = 1584 / z, 2816 / z; dy = -40 * t   # drift up toward his face
    return AR.resize((W, H), Image.LANCZOS, box=(792 - w / 2, 1408 - h / 2 + dy, 792 + w / 2, 1408 + h / 2 + dy))
FULL = (0, 0, 2880); VN = (950, 620, 1500); VO = (0, 140, 1500)   # north bar view, over-limit card view
f = 0
def save(im):
    global f; im.save(os.path.join(out, '%04d.png' % f)); f += 1
# A 0-1.4s: end of video 1 -> Arman at his desk
for i in range(int(1.4 * FPS)):
    t = i / FPS; save(Image.blend(LAST, arman(t), ease(t / 0.5)))
# B 1.4-1.9s: Arman -> monitor
for i in range(int(0.5 * FPS)):
    t = i / FPS; save(Image.blend(arman(1.4 + t), screen(FULL, []), ease(t / 0.5)))
# C 1.9-5.0s: zoom to chart, ring north bar, then the 'over limit' card
while f < 120:
    t = (f - 1.9 * FPS) / FPS
    v = lerp(FULL, VN, ease((t - 0.1) / 0.8)) if t < 2.0 else lerp(VN, VO, ease((t - 2.0) / 0.5))
    if t < 2.0: rings = [(BN, ease((t - 0.9) / 0.3))]
    else: rings = [(OVER, ease((t - 2.4) / 0.3))]
    save(screen(v, rings))
print(f)
