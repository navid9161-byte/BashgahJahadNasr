# raw/S01-E03-3.mp4 frames: loader still (0-3s), fleet phone frames (3-7s), office still push to phone (7-10s)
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
ld=Image.open(os.path.join(D,'frames/E03-3-loader.jpg')).convert('RGB')
for i in range(72):
    t=i/24; z=ease(i/72); a=2*min(1,max(0,t-0.4))  # engine shake after start
    sx=a*math.sin(t*41); sy=a*math.sin(t*33+1)
    save(crop(ld,792+sx,1408-40*z+sy,1584-180*z))
for i in range(96):
    shutil.copy(os.path.join(phone,'%04d.png'%i),os.path.join(out,'%04d.png'%f)); f+=1
of=Image.open(os.path.join(D,'frames/E03-3-office.jpg')).convert('RGB')
for i in range(34):   # 7.0-8.4s phone rings, push toward phone
    z=ease(i/34); save(crop(of,792-92*z,1408+242*z,1584-284*z))
an=Image.open(os.path.join(D,'frames/E03-3-answer.jpg')).convert('RGB')
for i in range(38):   # 8.4-10s handset at ear
    z=ease(i/38); save(crop(an,792-40*z,1408-60*z,1584-160*z))
print(f)
