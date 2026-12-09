# Builds raw/S01-E02-4.mp4 frames: office still + streak, monitor mockup, office close-up
import sys, os, math
from PIL import Image, ImageDraw, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(D)
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
FPS=24; W,H=1080,1920
office=Image.open(os.path.join(ROOT,'frames/E02-4-office.png')).convert('RGB')  # 1584x2816
desk=Image.open(os.path.join(ROOT,'../mockup/desk-daily.jpg')).convert('RGB')    # 2880x1800
GOLD=(243,180,51)
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def crop_at(img,cx,cy,cw):
    ch=cw*16/9
    return img.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((W,H),Image.LANCZOS)
# streak in office source coords: window -> monitor edge
P0=(330,520); PC=(1250,380); P1=(1400,1020)
def streak(img,p):
    if p<=0: return img
    L=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(L)
    n=max(2,int(60*p)); pts=[]
    for k in range(n+1):
        u=p*k/n; pts.append(((1-u)**2*P0[0]+2*(1-u)*u*PC[0]+u*u*P1[0],(1-u)**2*P0[1]+2*(1-u)*u*PC[1]+u*u*P1[1]))
    x,y=pts[-1]
    d.line(pts,fill=GOLD+(255,),width=9,joint='curve')
    d.ellipse([x-16,y-16,x+16,y+16],fill=(255,230,160,255))
    g=L.filter(ImageFilter.GaussianBlur(22))
    base=img.convert('RGBA'); base.alpha_composite(g); base.alpha_composite(g); base.alpha_composite(L)
    return base.convert('RGB')
# monitor mockup background
def bg():
    b=Image.new('RGB',(W,H),(10,18,34)); d=ImageDraw.Draw(b)
    for x in range(0,W,60): d.line([(x,0),(x,H)],fill=(18,28,48))
    for y in range(0,H,60): d.line([(0,y),(W,y)],fill=(18,28,48))
    return b
SW,SH=1000,625; SX=(W-SW)//2; SY=640
BG=bg(); glow=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(glow).rounded_rectangle([SX-10,SY-10,SX+SW+10,SY+SH+10],30,fill=GOLD+(150,))
glow=glow.filter(ImageFilter.GaussianBlur(45)); B2=BG.convert('RGBA'); B2.alpha_composite(glow)
d=ImageDraw.Draw(B2)
d.rounded_rectangle([SX-22,SY-22,SX+SW+22,SY+SH+40],22,fill=(16,16,20))
d.polygon([(W//2-50,SY+SH+40),(W//2+50,SY+SH+40),(W//2+80,SY+SH+150),(W//2-80,SY+SH+150)],fill=(28,28,34))
d.rounded_rectangle([W//2-200,SY+SH+145,W//2+200,SY+SH+170],10,fill=(28,28,34))
MON=B2.convert('RGB')
# screen views (x0,y0,width) in desk coords, 16:10
V0=(0,0,2880); V1=(1240,480,1260)   # full -> manpower chart
f=0
def save(im):
    global f; im.save(os.path.join(out,'%04d.png'%f)); f+=1
# A: 0-3.2s office wide, push in, streak 0.3-1.8s
for i in range(int(3.2*FPS)):
    t=i/FPS; z=ease(t/3.2)
    img=streak(office,ease((t-0.3)/1.5))
    im=crop_at(img,792+(900-792)*z,1408+(1250-1408)*z,1584-200*z); save(im)
# B: 3.2-7.2s monitor, hold 0.8s then zoom to chart
for i in range(int(4.0*FPS)):
    t=i/FPS; z=ease((t-0.5)/2.6)
    x0=V0[0]+(V1[0]-V0[0])*z; y0=V0[1]+(V1[1]-V0[1])*z; w=V0[2]+(V1[2]-V0[2])*z
    scr=desk.crop((int(x0),int(y0),int(x0+w),int(y0+w*10/16))).resize((SW,SH),Image.LANCZOS)
    m=MON.copy(); m.paste(scr,(SX,SY)); save(m)
import numpy as np
ga=np.zeros((H,W,4),'uint8'); ga[...,:3]=(10,18,34)
for yy in range(560): ga[yy,:,3]=int(200*(1-yy/560)**1.5)
TOPG=Image.fromarray(ga,'RGBA')
# C: 7.2-10s office close (face + radio), slow push
for i in range(int(2.8*FPS)+1):
    t=i/FPS; z=ease(t/2.8)
    im=crop_at(office,650+30*z,1520-30*z,1180-80*z).convert('RGBA'); im.alpha_composite(TOPG); save(im.convert('RGB'))
print(f)
