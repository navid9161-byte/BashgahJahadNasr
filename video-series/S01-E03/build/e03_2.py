# raw/S01-E03-2.mp4 frames: manager still (0-3s), phone frames (3-7.5s), truck still (7.5-10s)
import sys, os, math, shutil
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out, phone = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
W,H=1080,1920
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def crop(img,cx,cy,cw):
    ch=cw*16/9; return img.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((W,H),Image.LANCZOS)
f=0
def save(im):
    global f; im.save(os.path.join(out,'%04d.png'%f)); f+=1
man=Image.open(os.path.join(D,'frames/E03-2-manager.jpg')).convert('RGB')   # 1584x2816
for i in range(72):
    z=ease(i/72); save(crop(man,792+60*z,1408+120*z,1584-260*z))
for i in range(108):
    shutil.copy(os.path.join(phone,'%04d.png'%i),os.path.join(out,'%04d.png'%f)); f+=1
tr=Image.open(os.path.join(D,'frames/E03-2-truck.jpg')).convert('RGB')
for i in range(60):
    t=i/24; z=ease(t/2.5)
    sx=3*math.sin(t*37); sy=3*math.sin(t*29+1)
    save(crop(tr,792+40*z+sx,1408-60*z+sy,1540-140*z))
print(f)
