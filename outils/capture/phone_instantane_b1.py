# plan 1 de instantane_b1 : la vraie page d'accueil de constancy.fr (capture du jeu V310.246 en mobile 405 × 720 ×2,67) dans un téléphone, le doigt touche « Jouer maintenant »
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W,H=1080,1920; N=75; FPS=60
page=Image.open('/root/w/in/b2/05_home.png').convert('RGB')
q=[16,531,373,52]; K=1080/405  # bouton #quick en px css
SW=860; sc=SW/1080; PH=int(1920*sc); X0=(W-SW)//2; Y0=330; BAR=64
F=ImageFont.truetype('/tmp/fnt/inter600.ttf',30)
def phone():
  im=Image.new('RGB',(W,H),(9,7,14)); d=ImageDraw.Draw(im)
  g=Image.new('L',(W,H),0); ImageDraw.Draw(g).ellipse((80,700,1000,1900),fill=90); g=g.filter(ImageFilter.GaussianBlur(160))
  im=Image.composite(Image.new('RGB',(W,H),(120,30,90)),im,g); d=ImageDraw.Draw(im)
  d.rounded_rectangle((X0-22,Y0-22,X0+SW+22,Y0+BAR+PH+22),radius=78,fill=(14,14,18),outline=(70,66,80),width=4)
  scr=Image.new('RGB',(SW,BAR+PH),(28,26,32)); ds=ImageDraw.Draw(scr)
  ds.rounded_rectangle((150,12,SW-150,BAR-8),radius=20,fill=(58,56,66))
  t='constancy.fr'; b=ds.textbbox((0,0),t,font=F); ds.text(((SW-(b[2]-b[0]))//2+14,(BAR-(b[3]-b[1]))//2-b[1]+2),t,font=F,fill=(235,233,240))
  lx=(SW-(b[2]-b[0]))//2-16; ds.rounded_rectangle((lx-8,30,lx+8,44),radius=3,fill=(235,233,240)); ds.arc((lx-6,20,lx+6,36),180,360,fill=(235,233,240),width=3)
  scr.paste(page.resize((SW,PH),Image.LANCZOS),(0,BAR))
  m=Image.new('L',scr.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,SW,BAR+PH),radius=58,fill=255)
  im.paste(scr,(X0,Y0),m); return im
base=phone()
bx0=X0+q[0]*K*sc; by0=Y0+BAR+q[1]*K*sc; bw=q[2]*K*sc; bh=q[3]*K*sc; BX=bx0+bw/2; BY=by0+bh/2
# fondu vers le noir sous « J'ai déjà un compte » (le bas de la page reste hors champ)
fy0=Y0+BAR+int(612*K*sc); fy1=fy0+110
fade=Image.new('L',(W,H),0); fd=ImageDraw.Draw(fade)
for y in range(fy0,H): fd.line([(0,y),(W,y)],fill=int(255*min(1,(y-fy0)/(fy1-fy0))))
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
for i in range(N):
  t=i/FPS; im=base.copy()
  if t>=0.55:
    k=min(1,(t-0.55)/0.06)*(1-0.6*ease((t-0.72)/0.2)); ov=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(ov).rounded_rectangle((bx0,by0,bx0+bw,by0+bh),radius=int(14*K*sc),fill=(0,0,0,int(70*k)))
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
  im=Image.composite(Image.new('RGB',(W,H),(9,7,14)),im,fade)
  # doigt (repère de toucher)
  u=ease(t/0.5); fx=900+(BX-900)*u; fy=1980+(BY-1980)*u
  r=54*(0.86 if 0.55<=t<0.75 else 1.0)
  ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
  od.ellipse((fx-r,fy-r+10,fx+r,fy+r+10),fill=(0,0,0,70))
  ov=ov.filter(ImageFilter.GaussianBlur(8)); od=ImageDraw.Draw(ov)
  od.ellipse((fx-r,fy-r,fx+r,fy+r),fill=(255,255,255,105),outline=(255,255,255,230),width=5)
  if t>=0.55:
    v=(t-0.55)/0.35
    if v<1: R=r+90*ease(v); od.ellipse((BX-R,BY-R,BX+R,BY+R),outline=(255,255,255,int(200*(1-v))),width=6)
  im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
  # léger zoom avant, puis plongée dans l'écran
  z=1+0.04*ease(t/0.8)
  if t>0.85: z*=1+2.0*ease((t-0.85)/0.4)**1.6
  cx,cy=W/2+(BX-W/2)*0.0, Y0+BAR+PH*0.42
  cw,ch=W/z,H/z; L=cx-cw/2; T=H/2+(cy-H/2)*min(1,(z-1)/0.04)-ch/2; T=max(0,min(H-ch,T))
  im=im.crop((int(L),int(T),int(L+cw),int(T+ch))).resize((W,H),Image.LANCZOS)
  im.save('/root/w/in/ph/P_%03d.png'%i)
print(BX,BY,fy0)
