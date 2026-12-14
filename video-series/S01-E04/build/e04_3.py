# Builds raw/S01-E04-3 frames: Kaveh -> late request row -> supplier evaluation -> row reassigned to supplier B -> Kaveh calls site (sample data)
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(D)
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
FPS=24; W,H=1080,1920; GOLD=(243,180,51)
REQ=Image.open(os.path.join(ROOT,'frames/E04-3-req.png')).convert('RGB')
REQ2=Image.open(os.path.join(ROOT,'frames/E04-3-req2.png')).convert('RGB')
LAST=Image.open(os.path.join(ROOT,'frames/E04-2-last.png')).convert('RGB')      # last frame of video 2 (1080x1920)
CALL=Image.open(os.path.join(ROOT,'frames/E04-3-call.jpg')).convert('RGB')      # 1584x2816, laptop kept out of crop
ROWQ=(90,1272,2320,130); SPST=(90,1272,1168,130)
SUP=Image.open(os.path.join(ROOT,'frames/E04-3-sup.png')).convert('RGB')
LATE=(56,372,777,236); RD=(98,764,2304,104); RA=(98,868,2304,104)   # page px (x,y,w,h) from desktop.html boxes()
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def lerp(a,b,z): return tuple(a[i]+(b[i]-a[i])*z for i in range(len(a)))
# laptop background
SW,SH=1000,625; SX=(W-SW)//2; SY=640
b=Image.new('RGB',(W,H),(10,18,34)); d=ImageDraw.Draw(b)
for x in range(0,W,60): d.line([(x,0),(x,H)],fill=(18,28,48))
for y in range(0,H,60): d.line([(0,y),(W,y)],fill=(18,28,48))
g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle([SX-10,SY-10,SX+SW+10,SY+SH+10],30,fill=GOLD+(150,))
B=b.convert('RGBA'); B.alpha_composite(g.filter(ImageFilter.GaussianBlur(45))); d=ImageDraw.Draw(B)
d.rounded_rectangle([SX-20,SY-20,SX+SW+20,SY+SH+26],20,fill=(16,16,20))           # lid bezel
d.polygon([(SX-28,SY+SH+30),(SX+SW+28,SY+SH+30),(SX+SW+70,SY+SH+70),(SX-70,SY+SH+70)],fill=(44,46,54))  # base
d.rounded_rectangle([SX-70,SY+SH+66,SX+SW+70,SY+SH+80],7,fill=(30,31,38))
d.rounded_rectangle([W//2-90,SY+SH+31,W//2+90,SY+SH+38],3,fill=(30,31,38))         # hinge notch
LAP=B.convert('RGB')
def screen(page,v,rings):
    x0,y0,w=v; h=w*10/16; s=SW/w
    scr=page.crop((int(x0),int(y0),int(x0+w),int(y0+h))).resize((SW,SH),Image.LANCZOS).convert('RGBA')
    for (rx,ry,rw,rh),a in rings:
        if a<=0: continue
        p=10; box=[max((rx-x0-p)*s,8),(ry-y0-p)*s,min((rx+rw-x0+p)*s,SW-8),(ry+rh-y0+p)*s]
        L=Image.new('RGBA',(SW,SH),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle(box,14,outline=GOLD+(int(255*a),),width=6)
        G=L.filter(ImageFilter.GaussianBlur(8)); scr.alpha_composite(G); scr.alpha_composite(L)
    m=LAP.copy(); m.paste(scr.convert('RGB'),(SX,SY)); return m
def crop_at(img,cx,cy,cw):
    ch=cw*16/9
    return img.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((W,H),Image.LANCZOS)
FULL=(0,0,2880); VL=(40,300,2400); V2=(1010,600,1420); VU=(40,300,2400)
f=0
def save(im):
    global f; im.save(os.path.join(out,'%04d.png'%f)); f+=1
# A 0-1.2s: Kaveh (end of video 2) -> fade to laptop
for i in range(int(1.2*FPS)):
    t=i/FPS; a=ease((t-0.6)/0.6)
    k=LAST.crop((int(40*t),int(70*t),int(1080-40*t),int(1920-70*t))).resize((W,H),Image.LANCZOS)
    save(Image.blend(k,screen(REQ,FULL,[]),a))
# B 1.2-4.2s: request list, zoom to the late row (red)
for i in range(int(3.0*FPS)):
    t=i/FPS; save(screen(REQ,lerp(FULL,VL,ease((t-0.2)/1.2)),[(ROWQ,ease((t-1.3)/0.3))]))
# C 4.2-6.8s: supplier evaluation; ring D row, then A row
for i in range(int(2.6*FPS)):
    t=i/FPS; v=lerp(FULL,V2,ease(t/0.6)); r=lerp(RD,RA,ease((t-1.5)/0.4))
    save(screen(SUP,v,[(r,ease((t-0.5)/0.3))]))
# D 6.8-8.4s: request row updated: supplier B, on the way
for i in range(int(1.6*FPS)):
    t=i/FPS; save(screen(REQ2,VU,[(SPST,ease((t-0.2)/0.3))]))
# E 8.4-10s: Kaveh calls the site (crop keeps laptop out of frame)
for i in range(240-f):
    t=i/FPS; z=ease(t/1.6); save(crop_at(CALL,620,1200-20*z,1000-60*z))
print(f)
