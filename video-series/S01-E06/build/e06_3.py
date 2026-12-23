#!/usr/bin/env python3
"""All 240 frames of raw/S01-E06-3 (10 s): bank-statement file drops onto the reconciliation page, golden lines join
bank rows to ledger rows, the bank-fee row stays alone, 'record in ledger' adds it, big green check, green particles.
Usage: e06_3.py <out_dir>   (sample data only)"""
import sys, os, math, random
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51); GREEN = (31, 163, 74)
fr = lambda n: Image.open(os.path.join(ROOT, 'frames', n)).convert('RGB')
LAST = fr('E06-2-last.png').resize((W, H)); PA, PB, PC = fr('E06-3-recon-a.png'), fr('E06-3-recon-b.png'), fr('E06-3-recon-c.png')
import json
BX = json.load(open(os.path.join(ROOT, 'frames/E06-3-recon-boxes-b.json'))); BXC = json.load(open(os.path.join(ROOT, 'frames/E06-3-recon-boxes-c.json')))
c = BX['chip']; CHIP = (c[0] - 4, c[1] - 4, c[2] + 8, c[3] + 8); B5 = tuple(BX['b5']); FEE = tuple(BX['feebtn']); RES = tuple(BXC['res'])
ROWS = {k: BX['b%d' % k][1] + BX['b%d' % k][3] / 2 for k in range(1, 6)}       # bank row centre y
LED = {k: BX['l%d' % k][1] + BX['l%d' % k][3] / 2 for k in range(1, 6)}        # ledger row centre y
XB, XL = BX['b1'][0], BX['l1'][0] + BX['l1'][2]
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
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
V = (40, 200, 2420); x0, y0, vw = V; s = SW / vw
def P(x, y): return ((x - x0) * s, (y - y0) * s)
def page_frame(pg, chip_y=None, lines=(), rings=()):
    scr = pg.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vw * 10 / 16))).resize((SW, SH), Image.LANCZOS).convert('RGBA')
    if chip_y is not None:
        cx, cy, cw, ch = CHIP; c = PB.crop((cx, cy, cx + cw, cy + ch)).resize((int(cw * s), int(ch * s)), Image.LANCZOS)
        sh = Image.new('RGBA', scr.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([P(cx, chip_y + 10)[0], P(cx, chip_y + 10)[1], P(cx + cw, chip_y + ch + 14)[0], P(cx + cw, chip_y + ch + 14)[1]], 8, fill=(0, 0, 0, 70))
        scr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); scr.paste(c, tuple(int(v) for v in P(cx, chip_y)))
    L = Image.new('RGBA', scr.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
    for (yb, yl, a) in lines:                                    # cubic curve bank -> ledger, drawn up to fraction a
        if a <= 0: continue
        p0, p3 = (XB, yb), (XL, yl); p1, p2 = (XB - 90, yb), (XL + 90, yl)
        pts = []
        for k in range(int(40 * a) + 1):
            t = k / 40; u = 1 - t
            pts.append(P(u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0], u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
        if len(pts) > 1: dl.line(pts, fill=GOLD + (255,), width=4)
        for q in (pts[0], pts[-1]): dl.ellipse([q[0] - 6, q[1] - 6, q[0] + 6, q[1] + 6], fill=GOLD + (255,))
    for (rx, ry, rw, rh), a, col in rings:
        if a <= 0: continue
        p = 10; bx = [max(P(rx - p, 0)[0], 6), P(0, ry - p)[1], min(P(rx + rw + p, 0)[0], SW - 6), P(0, ry + rh + p)[1]]
        dl.rounded_rectangle(bx, 12, outline=col + (int(255 * a),), width=5)
    scr.alpha_composite(L.filter(ImageFilter.GaussianBlur(5))); scr.alpha_composite(L)
    m = MON.copy(); m.paste(scr.convert('RGB'), (SX, SY)); return m
random.seed(6); PART = [(random.uniform(0, 2 * math.pi), random.uniform(250, 700), random.uniform(6, 16)) for _ in range(140)]
CX, CY = W // 2, SY + SH // 2
def check(im, t):                                                # t from 0: grow; >1.6 dissolve to particles
    o = im.convert('RGBA'); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
    if t < 1.6:
        k = ease(t / 0.35); r = 230 * (k + 0.12 * math.sin(min(t / 0.35, 1) * math.pi))
        dl.ellipse([CX - r, CY - r, CX + r, CY + r], fill=GREEN + (235,))
        if t > 0.2:
            a = ease((t - 0.2) / 0.35); pts = [(CX - 0.48 * r, CY + 0.02 * r), (CX - 0.12 * r, CY + 0.36 * r), (CX + 0.52 * r, CY - 0.34 * r)]
            seg = pts[:2] if a < 0.4 else pts
            if a < 0.4: seg = [pts[0], (pts[0][0] + (pts[1][0] - pts[0][0]) * a / 0.4, pts[0][1] + (pts[1][1] - pts[0][1]) * a / 0.4)]
            else: seg = [pts[0], pts[1], (pts[1][0] + (pts[2][0] - pts[1][0]) * (a - 0.4) / 0.6, pts[1][1] + (pts[2][1] - pts[1][1]) * (a - 0.4) / 0.6)]
            dl.line(seg, fill=(255, 255, 255, 255), width=int(0.16 * r), joint='curve')
    else:
        u = (t - 1.6) / 1.0; fade = max(0, 1 - u)
        for ang, dist, sz in PART:
            rr = 230 * 0.6 + dist * ease(u); x, y = CX + math.cos(ang) * rr, CY + math.sin(ang) * rr - 120 * u
            dl.ellipse([x - sz, y - sz, x + sz, y + sz], fill=GREEN + (int(230 * fade),))
    o.alpha_composite(L.filter(ImageFilter.GaussianBlur(14))); o.alpha_composite(L); return o.convert('RGB')
def lines_at(t, final):
    ls = [(ROWS[k], LED[k], ease((t - (2.2 + 0.55 * i)) / 0.5)) for i, k in enumerate([1, 2, 3, 4])]
    if final: ls.append((ROWS[5], LED[5], ease((t - 6.45) / 0.45)))
    return ls
VR = (840, 800, 1640)
def lerp(a, b, z): return tuple(a[i] + (b[i] - a[i]) * z for i in range(3))
for f in range(240):
    t = f / FPS
    x0, y0, vw = lerp(V, VR, ease((t - 4.5) / 0.5)) if t < 6.9 else lerp(VR, V, ease((t - 6.9) / 0.45)); s = SW / vw
    if t < 1.6:
        cy = -260 + (CHIP[1] - -260) * (1 - (1 - ease((t - 0.5) / 1.0)) ** 2) if t > 0.5 else -400
        im = page_frame(PA, chip_y=cy if t > 0.5 else None)
        if t < 0.5: im = Image.blend(LAST, im, ease(t / 0.5))
    elif t < 2.0:
        im = Image.blend(page_frame(PA, chip_y=CHIP[1]), page_frame(PB), ease((t - 1.6) / 0.4))
    elif t < 6.1:
        rings = [(B5, ease((t - 4.7) / 0.3), GOLD)] if t < 5.6 else [(FEE, ease((t - 5.6) / 0.25), GOLD)]
        im = page_frame(PB, lines=lines_at(t, False), rings=rings)
    elif t < 7.4:
        pg = PC if t > 6.35 else Image.blend(PB, PC, ease((t - 6.1) / 0.25))
        im = page_frame(pg, lines=lines_at(t, True), rings=[(RES, ease((t - 6.9) / 0.3), GREEN)])
    else:
        im = check(page_frame(PC, lines=lines_at(t, True), rings=[(RES, 1, GREEN)]), t - 7.4)
    im.save(os.path.join(out, '%04d.png' % f))
print(240)
