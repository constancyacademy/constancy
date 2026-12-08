import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; N=int(sys.argv[2]); TICKS=[float(x) for x in sys.argv[3].split(',')]
os.makedirs(out,exist_ok=True)
W,H=1080,1920; FG='/tmp/fnt/ebg700.ttf'; FG6='/tmp/fnt/ebg600.ttf'
ROSE=(255,63,164,255)
title=["Vacances dans 8 jours.","Ta liste est prête ?"]
rows=["Safari en 4x4","Une villa sur La Palme","Le feu d'artifice de 21 h"]
ft=ImageFont.truetype(FG,64); fr=ImageFont.truetype(FG6,54)
d0=ImageDraw.Draw(Image.new('RGBA',(10,10)))
BX=50; GAP=22
tw=max(d0.textlength(t,font=ft) for t in title); rw=max(d0.textlength(r,font=fr) for r in rows)+BX+GAP
cw=max(tw,rw); x0=int((W-cw)/2); 
TOP=50; TY=[TOP+22,TOP+22+72]; RY=[TOP+22+72*2+18+i*68 for i in range(3)]
PB=RY[-1]+58+22
rx0=int((W-rw)/2)
def base():
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    pl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pl).rounded_rectangle((x0-44,TOP,x0+cw+44,PB),radius=34,fill=(10,8,16,165))
    im=Image.alpha_composite(im,pl)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh)
    for t,y in zip(title,TY): ds.text(((W-d0.textlength(t,font=ft))/2+3,y+6),t,font=ft,fill=(0,0,0,220))
    for r,y in zip(rows,RY): ds.text((rx0+BX+GAP+3,y+6),r,font=fr,fill=(0,0,0,220))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(6))); d=ImageDraw.Draw(im)
    for t,y in zip(title,TY): d.text(((W-d0.textlength(t,font=ft))/2,y),t,font=ft,fill=(255,255,255,255),stroke_width=2,stroke_fill=(15,10,25,255))
    return im
B=base()
def ease(u): return 1-(1-u)**3
for f in range(N):
    t=f/60.0
    im=B.copy(); d=ImageDraw.Draw(im)
    for i,(r,y) in enumerate(zip(rows,RY)):
        tk=TICKS[i]; on=t>=tk; u=t-tk
        s=1.0
        if on and u<0.22: s=1.0+0.45*math.sin(math.pi*u/0.22)
        cx=rx0+BX/2; cy=y+34; h=BX*s/2
        lab=(255,255,255,255) if not on else (255,255,255,255)
        d.text((rx0+BX+GAP,y),r,font=fr,fill=lab,stroke_width=2,stroke_fill=(15,10,25,255))
        if on:
            d.rounded_rectangle((cx-h,cy-h,cx+h,cy+h),radius=int(10*s),fill=ROSE)
            k=s*BX/50
            pts=[(cx-13*k,cy+1*k),(cx-3*k,cy+11*k),(cx+15*k,cy-11*k)]
            d.line(pts,fill=(255,255,255,255),width=max(4,int(7*k)),joint='curve')
            if u<0.35:
                a=int(255*(1-u/0.35)); rr=h+10+70*ease(u/0.35)
                ring=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(ring).ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=(255,63,164,a),width=5)
                im=Image.alpha_composite(im,ring); d=ImageDraw.Draw(im)
            if i==2 and u<0.6:
                a=int(255*(1-u/0.6)); sp=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sp)
                for j in range(14):
                    an=j*2*math.pi/14+0.2; R=h+20+150*ease(min(1,u/0.6))
                    px=cx+R*math.cos(an); py=cy+R*math.sin(an)*0.8
                    col=(255,214,120,a) if j%2 else (255,63,164,a)
                    ds.ellipse((px-6,py-6,px+6,py+6),fill=col)
                im=Image.alpha_composite(im,sp); d=ImageDraw.Draw(im)
        else:
            d.rounded_rectangle((cx-h,cy-h,cx+h,cy+h),radius=10,outline=ROSE,width=5,fill=(10,8,16,120))
    im.save(f"{out}/f{f:04d}.png")
print(x0,cw,PB,PB/H)
