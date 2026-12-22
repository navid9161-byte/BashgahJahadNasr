# v1 opening frames (0-4.8 s, 115 frames): v5-4 last frame crossfades to Niloofar's desk, then slow push-in on the calendar with three sticky notes.
# Usage: python3 build/e06_1.py <out_dir>
import sys, os
from PIL import Image
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
prev = Image.open('frames/E05-4-last.png').convert('RGB').resize((1080, 1920))
still = Image.open('frames/E06-1-niloofar.jpg').convert('RGB')  # 1584x2816
W, H = still.size; CX, CY = 675, 2318  # calendar area
def view(z):
    w, h = W / z, H / z
    x = min(max(CX - w / 2, 0), W - w); y = min(max(CY - h / 2, 0), H - h)
    return still.resize((1080, 1920), Image.LANCZOS, box=(x, y, x + w, y + h))
N = 115
for i in range(N):
    t = i / 24
    e = min(max((t - 0.8) / 4.0, 0), 1); e = e * e * (3 - 2 * e)
    f = view(1 + 1.3 * e)
    if t < 1.0:
        f = Image.blend(prev, f, min(t / 1.0, 1) ** 1.2)
    f.save(f'{out}/{i:04d}.png')
