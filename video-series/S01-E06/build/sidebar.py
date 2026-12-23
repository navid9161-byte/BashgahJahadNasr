# move sidebar highlight from "گزارش روزانه" down by DY px (318 درخواست کالا, 398 مالی) and paste on rendered pages
# Usage: python3 S01-E06/build/sidebar.py <in_dir> <DY> <out_dir> pages...
import numpy as np, sys
from PIL import Image
src = np.asarray(Image.open('mockup/desk-daily.jpg').convert('RGB')).astype(float)
sb = src[:, 2500:].copy()
lum = lambda a: a @ [0.299, 0.587, 0.114]
Y0, Y1, DY = 1014, 1114, int(sys.argv[2])
daily = sb[Y0:Y1].copy(); L = lum(daily)
beige = np.array([248, 243, 223.]); pr = sb[1014+DY:1114+DY]; plain = pr[lum(pr) < 120].mean(0)
# box mask: non-white pixels of the highlight box
box = (np.abs(daily - 255).max(2) > 6)
xs = np.arange(daily.shape[1])[None, :]
bar = (xs >= 12) & (xs <= 30) & box & (L < 215)
text = box & ~bar & (L < 236)
gold = daily[text & (L < 190)].mean(0)
# 1) un-highlight daily row
t = np.clip((239 - L) / (239 - 190), 0, 1)[..., None]
out = 255 * (1 - t) + plain * t
out[box & (xs > 3) & (xs < 45)] = 255
sb[Y0:Y1] = np.where(box[..., None], out, daily)
# 2) highlight request row
ys = np.arange(daily.shape[0])[:, None]
shape = daily.copy(); shape[box & ~bar & (xs > 40) & (xs < daily.shape[1] - 30) & (ys > 8) & (ys < daily.shape[0] - 8)] = beige
req = sb[Y0+DY:Y1+DY].copy(); Lr = lum(req)
t = np.clip((255 - Lr) / (255 - lum(plain)), 0, 1)[..., None]
hi = shape * (1 - t) + gold * t
sb[Y0+DY:Y1+DY] = np.where(box[..., None], hi, req)
sbi = Image.fromarray(np.clip(sb, 0, 255).astype('uint8'))
for pg in sys.argv[4:]:
    im = Image.open(f'{sys.argv[1]}/{pg}.png').convert('RGB'); im.paste(sbi, (2500, 0))
    im.save(f'{sys.argv[3]}/{pg}.png')
