# move sidebar highlight from "گزارش روزانه" to "درخواست کالا" and paste sidebar on rendered pages
import numpy as np, sys
from PIL import Image
src = np.asarray(Image.open('mockup/desk-daily.jpg').convert('RGB')).astype(float)
sb = src[:, 2500:].copy()
lum = lambda a: a @ [0.299, 0.587, 0.114]
Y0, Y1, DY = 1014, 1114, 318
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
shape = daily.copy(); shape[text] = beige
req = sb[Y0+DY:Y1+DY].copy(); Lr = lum(req)
t = np.clip((255 - Lr) / (255 - lum(plain)), 0, 1)[..., None]
hi = shape * (1 - t) + gold * t
sb[Y0+DY:Y1+DY] = np.where(box[..., None], hi, req)
sbi = Image.fromarray(np.clip(sb, 0, 255).astype('uint8'))
for pg in sys.argv[2:]:
    im = Image.open(f'{sys.argv[1]}/{pg}.png').convert('RGB'); im.paste(sbi, (2500, 0))
    im.save(f'S01-E04/frames/E04-3-{pg}.png')
