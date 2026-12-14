# raw/S01-E04-2.mp4 video frames 0-5s: Kaveh still push-in (crop excludes the desk phone at bottom right)
# end crop = (40,104,1200,2133) in 1584x2816 coords; the AI clip (5-10s) uses the same fixed crop
import sys, os
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out=sys.argv[1]; os.makedirs(out, exist_ok=True)
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
im=Image.open(os.path.join(D,'frames/E04-2-kaveh.jpg')).convert('RGB')
for i in range(120):
    z=ease(i/119); cw=1260-60*z; cx=630+10*z; cy=1180-10*z; ch=cw*16/9
    im.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((1080,1920),Image.LANCZOS).save(os.path.join(out,'%04d.png'%i))
