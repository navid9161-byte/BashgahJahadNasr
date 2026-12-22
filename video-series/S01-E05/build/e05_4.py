#!/usr/bin/env python3
"""Frames 3.5-10 s of raw/S01-E05-4 (156 frames): phone receipt toast (60) -> laptop three-way match, cement row now
matched (58) -> finance desk with chequebook, slow push-in (38).  Usage: e05_4.py <out_dir>   (sample data only)"""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True); tmp = os.path.join(out, '_p'); os.makedirs(tmp, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51)
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def lerp(a, b, z): return tuple(a[i] + (b[i] - a[i]) * z for i in range(len(a)))
# B: phone (mockup/frames.js); toast box tst [36,1320,1008,168]px * 0.663, padded
fr = []
for i in range(60):
    t = i / FPS; ro = ease((t - 0.5) / 0.3)
    fr.append({"img": "../S01-E05/frames/E05-4-rcv.png", "s": round(0.78 + 0.02 * ease(t / 2.5), 4), "ring": "14,865,688,131" if ro > 0 else None, "ro": round(ro, 3)})
spec = os.path.join(tmp, 'spec.json'); json.dump(fr, open(spec, 'w'))
subprocess.run(['node', 'frames.js', os.path.abspath(tmp), os.path.abspath(spec)], cwd=os.path.join(ROOT, '..', 'mockup'), check=True)
f = 0
def save(im):
    global f; im.save(os.path.join(out, '%04d.png' % f)); f += 1
for i in range(60): save(Image.open(os.path.join(tmp, '%04d.png' % i)).convert('RGB'))
# C: laptop (same mockup as build/e05_3.py)
M3 = Image.open(os.path.join(ROOT, 'frames/E05-4-match3.png')).convert('RGB')
ROW = (90, 648, 2320, 166); PART = (1264, 240, 576, 236)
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
FULL = (0, 0, 2880); VR = (40, 150, 2400)
for i in range(58):
    t = i / FPS
    r = lerp(ROW, PART, ease((t - 1.4) / 0.4))
    save(screen(M3, lerp(FULL, VR, ease(t / 0.7)), [(r, ease((t - 0.6) / 0.3))]))
# D: finance desk still, slow push-in toward the chequebook
CQ = Image.open(os.path.join(ROOT, 'frames/E05-4-cheque.jpg')).convert('RGB'); cw, ch = CQ.size
for i in range(38):
    t = i / FPS; z = 1 + 0.08 * t / 1.6; w, h = cw / z, ch / z
    save(CQ.resize((W, H), Image.LANCZOS, box=((cw - w) / 2, (ch - h) / 2, (cw + w) / 2, (ch + h) / 2)))
print(f)
