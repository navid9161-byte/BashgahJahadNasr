#!/usr/bin/env python3
"""Phone segment for S01-E05-1 (5 s, 120 frames).
Usage: e05_1.py <tmp_dir>  -> renders phone frames with mockup/frames.js, then zooms the last 2 s onto the red diff cell.
Output: <tmp_dir>/z/0000.png ..."""
import json, os, subprocess, sys
from PIL import Image
T = sys.argv[1]; raw = os.path.join(T, 'p'); out = os.path.join(T, 'z')
os.makedirs(raw, exist_ok=True); os.makedirs(out, exist_ok=True)
ease = lambda t: t * t * (3 - 2 * t)
RING = "42,613,135,108"  # diff cell [78,939,174,132]px * 0.663, padded
fr = []
for i in range(120):
    t = i / 24
    s = 0.78 + 0.02 * ease(min(t / 3, 1))
    ro = 0 if t < 0.8 else min((t - 0.8) / 0.4, 1)
    fr.append({"img": "../S01-E05/frames/E05-1-count.png", "s": round(s, 4), "ring": RING if ro > 0 else None, "ro": round(ro, 3)})
spec = os.path.join(T, 'spec.json'); json.dump(fr, open(spec, 'w'))
here = os.path.dirname(os.path.abspath(__file__)); mock = os.path.join(here, '..', '..', 'mockup')
subprocess.run(['node', 'frames.js', os.path.abspath(raw), os.path.abspath(spec)], cwd=mock, check=True)
# zoom 3.0-5.0 s toward the ring centre (page px at s=0.8)
CX, CY = 548, 973  # keep the whole cement row in view
for i in range(120):
    im = Image.open(os.path.join(raw, f'{i:04d}.png')).convert('RGB')
    t = i / 24
    z = 1 + 0.6 * ease(min(max((t - 3.0) / 1.6, 0), 1))
    if z > 1.0001:
        w, h = 1080 / z, 1920 / z
        k = (z - 1) / 0.6; cx = 540 + (CX - 540) * k; cy = 960 + (CY - 960) * k
        l = min(max(cx - w / 2, 0), 1080 - w); tp = min(max(cy - h / 2, 0), 1920 - h)
        im = im.resize((1080, 1920), Image.LANCZOS, box=(l, tp, l + w, tp + h))
    im.save(os.path.join(out, f'{i:04d}.png'))
