# Builds raw/S01-E04-3 frames: laptop mockup, material-request page -> supplier evaluation (sample data)
import sys, os
from PIL import Image, ImageDraw, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(D)
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
FPS=24; W,H=1080,1920; GOLD=(243,180,51)
REQ=Image.open(os.path.join(ROOT,'frames/E04-3-req.png')).convert('RGB')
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
FULL=(0,0,2880); V1=(0,190,1500); V2=(1010,600,1420)
f=0
def save(im):
    global f; im.save(os.path.join(out,'%04d.png'%f)); f+=1
# A 0-4.5s: request page, hold, zoom to KPI cards, ring on "late"
for i in range(int(4.5*FPS)):
    t=i/FPS; v=lerp(FULL,V1,ease((t-0.6)/1.8))
    save(screen(REQ,v,[(LATE,ease((t-2.5)/0.4))]))
# B 4.5-8.5s: supplier evaluation, zoom to table; ring on D row, then moves to A row
for i in range(int(4.0*FPS)):
    t=i/FPS; v=lerp(FULL,V2,ease(t/0.8))
    r=lerp(RD,RA,ease((t-2.8)/0.5))
    save(screen(SUP,v,[(r,ease((t-0.8)/0.3))]))
# C 8.5-10s: slight zoom out, ring stays on A
for i in range(int(1.5*FPS)):
    t=i/FPS; save(screen(SUP,lerp(V2,(0,180,2720),ease(t/1.5)),[(RA,1)]))
print(f)
