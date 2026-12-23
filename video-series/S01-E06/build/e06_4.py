#!/usr/bin/env python3
"""Frames 2.9-7.0 s of raw/S01-E06-4 (98 frames): monitor with the cheque calendar (Dey 1405), zoom to tomorrow's
three cheques, green ring 'enough balance'. Usage: e06_4.py <out_dir>   (sample data only)"""
import sys, os, json
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51); GREEN = (31, 163, 74)
PG = Image.open(os.path.join(ROOT, 'frames/E06-4-chcal.png')).convert('RGB')
BX = json.load(open(os.path.join(ROOT, 'frames/E06-4-chcal-boxes.json')))
TMR = tuple(BX.get('tmr') or BX[' tmr']); COV = tuple(BX['cov'])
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
    for (rx, ry, rw, rh), a, col in rings:
        if a <= 0: continue
        p = 10; box = [max((rx - x0 - p) * s, 8), max((ry - y0 - p) * s, 8), min((rx + rw - x0 + p) * s, SW - 8), min((ry + rh - y0 + p) * s, SH - 8)]
        L = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle(box, 14, outline=col + (int(255 * a),), width=6)
        scr.alpha_composite(L.filter(ImageFilter.GaussianBlur(8))); scr.alpha_composite(L)
    m = MON.copy(); m.paste(scr.convert('RGB'), (SX, SY)); return m
FULL = (30, 30, 2420); VZ = (0, 330, 1250)
for f in range(98):
    t = f / FPS
    v = lerp(FULL, VZ, ease((t - 1.0) / 0.8))
    rings = [(COV, ease((t - 0.4) / 0.3) * (1 - ease((t - 1.0) / 0.3)), GREEN), (TMR, ease((t - 1.9) / 0.3), GREEN)]
    screen(v, rings).save(os.path.join(out, '%04d.png' % f))
print(98)
