#!/usr/bin/env python3
"""Frames for raw/S01-E07-4 (sample data only).
<out>/a: 0-7.4 s (178 frames): end of video 3 -> Arman's laptop, 'send for approval' click -> gold line to the finance
manager's phone, approve tap -> Niloofar's monitor, payment queue row turns green; hold for the headline.
<out>/c: 31 frames: incoming call 'employer' on Arman's phone (shown after the AI clip; no caller words: not picked up).
Usage: e07_4.py <out_dir>"""
import sys, os, math
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
out = sys.argv[1]; A = os.path.join(out, 'a'); C = os.path.join(out, 'c'); os.makedirs(A, exist_ok=True); os.makedirs(C, exist_ok=True)
FPS = 24; W, H = 1080, 1920; GOLD = (243, 180, 51); GREEN = (31, 163, 74)
fr = lambda n: Image.open(os.path.join(ROOT, 'frames', n)).convert('RGB')
LAST = fr('E07-3-last.png').resize((W, H)); DED, SENT = fr('E07-4-ded.png'), fr('E07-4-sent.png')
PQ, PQOK = fr('E07-4-payq.png'), fr('E07-4-payqok.png'); PH_A, PH_B = fr('E07-4-phone-a.png'), fr('E07-4-phone-b.png'); CALL = fr('E07-4-call.png')
SEND = (56, 128, 343, 108); Q1 = (90, 380, 2320, 122)          # desktop.html boxes()
OKB = (182 + 371, 310 + 860, 313, 119)                            # approve.html okb + phone.html screen origin
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def lerp(a, b, z): return tuple(a[i] + (b[i] - a[i]) * z for i in range(len(a)))
SW, SH = 1000, 625; SX = (W - SW) // 2; SY = 640
def bg():
    b = Image.new('RGB', (W, H), (10, 18, 34)); d = ImageDraw.Draw(b)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(18, 28, 48))
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(18, 28, 48))
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle([SX - 10, SY - 10, SX + SW + 10, SY + SH + 10], 30, fill=GOLD + (150,))
    B = b.convert('RGBA'); B.alpha_composite(g.filter(ImageFilter.GaussianBlur(45))); return B
B = bg(); d = ImageDraw.Draw(B)                                    # laptop (Arman)
d.rounded_rectangle([SX - 20, SY - 20, SX + SW + 20, SY + SH + 26], 20, fill=(16, 16, 20))
d.polygon([(SX - 28, SY + SH + 30), (SX + SW + 28, SY + SH + 30), (SX + SW + 70, SY + SH + 70), (SX - 70, SY + SH + 70)], fill=(44, 46, 54))
d.rounded_rectangle([SX - 70, SY + SH + 66, SX + SW + 70, SY + SH + 80], 7, fill=(30, 31, 38))
d.rounded_rectangle([W // 2 - 90, SY + SH + 31, W // 2 + 90, SY + SH + 38], 3, fill=(30, 31, 38))
LAP = B.convert('RGB')
M = bg(); d = ImageDraw.Draw(M)                                    # desktop monitor (Niloofar)
d.rounded_rectangle([SX - 22, SY - 22, SX + SW + 22, SY + SH + 40], 18, fill=(16, 16, 20))
d.rectangle([W // 2 - 45, SY + SH + 40, W // 2 + 45, SY + SH + 170], fill=(40, 42, 50))
d.rounded_rectangle([W // 2 - 220, SY + SH + 165, W // 2 + 220, SY + SH + 190], 10, fill=(30, 31, 38))
MON = M.convert('RGB')
def screen(base, page, v, rings):
    x0, y0, w = v; h = w * 10 / 16; s = SW / w
    scr = page.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((SW, SH), Image.LANCZOS).convert('RGBA')
    for (rx, ry, rw, rh), a, col in rings:
        if a <= 0: continue
        p = 12; box = [max((rx - x0 - p) * s, 8), max((ry - y0 - p) * s, 8), min((rx + rw - x0 + p) * s, SW - 8), min((ry + rh - y0 + p) * s, SH - 8)]
        L = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); ImageDraw.Draw(L).rounded_rectangle(box, 14, outline=col + (int(255 * a),), width=6)
        scr.alpha_composite(L.filter(ImageFilter.GaussianBlur(8))); scr.alpha_composite(L)
    m = base.copy(); m.paste(scr.convert('RGB'), (SX, SY)); return m
def ring(im, box, a, col=GOLD, p=14):
    if a <= 0: return im
    x, y, w, h = box; L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(L).rounded_rectangle([x - p, y - p, x + w + p, y + h + p], 30, outline=col + (int(255 * a),), width=7)
    im = im.convert('RGBA'); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(L); return im.convert('RGB')
def pulse(im, t, x0, y0, x1, y1):                                 # gold signal travelling along a line, t 0..1
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
    tx, ty = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
    dl.line([(x0, y0), (tx, ty)], fill=GOLD + (230,), width=8)
    dl.ellipse([tx - 22, ty - 22, tx + 22, ty + 22], fill=GOLD + (255,))
    im = im.convert('RGBA'); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(12))); im.alpha_composite(L); return im.convert('RGB')
def zoom(im, z, cy=H / 2):                                         # scale about centre, background fill
    if abs(z - 1) < 1e-3: return im
    w2, h2 = int(W * z), int(H * z); s = im.resize((w2, h2), Image.LANCZOS)
    o = Image.new('RGB', (W, H), (10, 18, 34)); o.paste(s, ((W - w2) // 2, int(cy - h2 / 2))); return o
VL = (30, 40, 1900); VQ = (60, 250, 2380); VQ2 = (60, 300, 1500)
for f in range(178):
    t = f / FPS
    if t < 1.6:                                                    # laptop: ring on send, click at 1.0
        im = screen(LAP, SENT if t >= 1.0 else DED, lerp((40, 20, 2400), VL, ease((t - 0.2) / 0.5)), [(SEND, ease((t - 0.55) / 0.3), GREEN if t >= 1.0 else GOLD)])
        if t < 0.4: im = Image.blend(LAST, im, ease(t / 0.4))
        if t > 1.2: im = pulse(im, ease((t - 1.2) / 0.4), SX + 120, SY + 80, W // 2, -40)
    elif t < 3.4:                                                  # finance manager's phone
        ph = PH_B if t >= 2.7 else PH_A
        im = zoom(ph, 0.92 + 0.08 * ease((t - 1.6) / 0.5))
        if t < 2.0: im = pulse(im, ease((t - 1.6) / 0.4), W // 2, -40, W // 2, 300)
        if 2.1 < t < 2.7: im = ring(zoom(PH_A, 1.0), OKB, ease((t - 2.1) / 0.25))
        if t < 1.8: im = Image.blend(screen(LAP, SENT, VL, []), im, ease((t - 1.6) / 0.2))
        if t > 3.0: im = pulse(im, ease((t - 3.0) / 0.4), W // 2, 1600, W // 2, H + 40)
    else:                                                          # Niloofar's monitor: payment queue
        im = screen(MON, PQOK if t >= 4.3 else PQ, lerp(VQ, VQ2, ease((t - 4.6) / 0.6)), [(Q1, ease((t - 3.8) / 0.3), GREEN if t >= 4.3 else GOLD)])
        if t < 3.6: im = Image.blend(zoom(PH_B, 1.0), im, ease((t - 3.4) / 0.2))
    im.save(os.path.join(A, '%04d.png' % f))
for f in range(31):                                                # incoming call: phone pulses gently
    t = f / FPS; z = 1 + 0.015 * math.sin(t * 2 * math.pi * 2.5)
    zoom(CALL, z).save(os.path.join(C, '%04d.png' % f))
print(178, 31)
