# Montage « Un simple onglet » : vraie partie au doigt, barre de navigateur, 47 onglets, on n'en garde qu'un
import subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; R='/root/w/n26/'; F='/tmp/fnt/inter600.ttf'; ft=lambda s:ImageFont.truetype(F,s)
F0=int(sys.argv[1]); N=660; want=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
TOP,BOT=208,132; BG=(18,18,24)
ease=lambda u:(lambda x:x*x*(3-2*x))(max(0,min(1,u)))
def rr(im,box,r,fill): ImageDraw.Draw(im).rounded_rectangle(box,r,fill=fill)
# --- barres du navigateur (dessin neutre, aucune marque)
bar=Image.new('RGB',(W,TOP),(30,30,38)); d=ImageDraw.Draw(bar)
d.text((56,22),"23:41",font=ft(38),fill=(240,240,245)); d.rounded_rectangle((950,28,1016,58),8,outline=(200,200,208),width=3); d.rectangle((956,34,970,52),fill=(255,84,84)); d.rectangle((1018,37,1023,49),fill=(200,200,208)); d.text((862,24),"12 %",font=ft(32),fill=(240,240,245))
rr(bar,(36,92,900,180),44,(52,52,64)); d.rounded_rectangle((74,130,98,152),4,fill=(200,200,208)); d.arc((77,114,95,142),180,360,fill=(200,200,208),width=4); d.text((124,113),"constancy.fr",font=ft(40),fill=(245,245,250))
def tabicon(d,x,y,t,c=(240,240,245)): d.rounded_rectangle((x,y,x+72,y+72),16,outline=c,width=5); f=ft(34); d.text((x+36-d.textlength(t,font=f)/2,y+15),t,font=f,fill=c)
tabicon(d,956,100,"47")
low=Image.new('RGB',(W,BOT),(30,30,38)); d=ImageDraw.Draw(low)
d.line([(120,42),(96,66),(120,90)],fill=(240,240,245),width=7); d.line([(324,42),(348,66),(324,90)],fill=(110,110,122),width=7); d.line([(540,38),(540,94)],fill=(240,240,245),width=7); d.line([(512,66),(568,66)],fill=(240,240,245),width=7); [d.ellipse((952+i*24-6,60,952+i*24+6,72),fill=(240,240,245)) for i in range(3)]
# --- cartes d'onglets
CW,CH,GX,GY,X0,Y0=490,560,36,36,32,250
TT=["Libérer de la place","Recette de gratin","Suivi de colis","Constancy","Plier un drap housse","1h30 en minutes","Mon chat me fixe","Météo de demain"]
KP=3; pos=lambda k:(X0+(k%2)*(CW+GX),Y0+(k//2)*(CH+GY))
def card(k):
  im=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,CW-1,CH-1),34,fill=(44,44,56)); d.text((30,20),TT[k],font=ft(34),fill=(235,235,240)); d.line([(CW-52,30),(CW-32,50)],fill=(190,190,200),width=5); d.line([(CW-32,30),(CW-52,50)],fill=(190,190,200),width=5)
  if k!=KP:
    d.rounded_rectangle((14,76,CW-15,CH-15),24,fill=(236,236,240)); y=110; g=[(205,205,212),(190,196,208),(212,204,200)][k%3]
    if k in(1,6,4): d.rounded_rectangle((44,y,CW-44,y+170),18,fill=g); y+=205
    if k in(5,): d.text((60,y+20),"= 90 min",font=ft(68),fill=(70,70,84)); y+=150
    if k in(7,): d.ellipse((60,y+10,170,y+120),fill=(214,220,232)); d.text((200,y+20),"-2°",font=ft(80),fill=(70,70,84)); y+=160
    j=0
    while y<CH-60: d.rounded_rectangle((44,y,CW-44-[0,60,20,120][j%4],y+20),10,fill=(208,208,216)); y+=42; j+=1
  return im
CARDS=[card(k) for k in range(8)]
def txt(im,cap,y=1411,f=54):
  if not cap: return
  k=(cap,y); 
  if k not in txt.c:
    o=Image.new('RGBA',(W,H),(0,0,0,0)); s=o.copy(); a,b=ImageDraw.Draw(s),ImageDraw.Draw(o); L=cap.replace(' ?','\u00a0?').split('\n'); y-=len(L)*33
    for i,l in enumerate(L):
      x=(W-b.textlength(l,font=ft(f)))/2; a.text((x,y+i*70+2),l,font=ft(f),fill=(0,0,0,255),stroke_width=6,stroke_fill=(0,0,0,255)); b.text((x,y+i*70),l,font=ft(f),fill=(255,255,255,255),stroke_width=2,stroke_fill=(20,20,34,230))
    txt.c[k]=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(9)),o)
  im.paste(txt.c[k],(0,0),txt.c[k])
txt.c={}
CAP=[(0,2.6,"Plus de place\nsur mon téléphone."),(2.95,5.3,"Alors je joue\ndans un onglet."),(5.95,7.05,"J’en ai 47 ouverts."),(8.75,10.85,"Celui-là, je le garde.")]
ORD=[2,0,7,5,6,1,4]; POP=[7.1+i*0.2 for i in range(7)]
def frame(n,g):
  t=n/60; b=ease((t-2.6)/0.45)*(1-ease((t-9.15)/0.45)); z=ease((t-5.35)/0.6)*(1-ease((t-9.0)/0.5))
  scr=g.copy()
  if b>0: scr.paste(bar,(0,int(-TOP*(1-b)))); scr.paste(low,(0,int(H-BOT*b)))
  if z<=0: im=scr
  else:
    px,py=pos(KP); tx,ty,tw=px+14,py+76,CW-29; s=1+(tw/W-1)*z; view=(CH-91)/ (tw/W) # hauteur montrée quand réduit
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); left=47-(0 if t<POP[0] else min(46,int(46*min(1,(t-POP[0])/1.45)))) 
    d.text((40,90),f"{left} onglet"+("s" if left>1 else ""),font=ft(64),fill=(245,245,250))
    for k in range(8):
      if k==KP: continue
      u=ease((t-POP[ORD.index(k)])/0.16); x,y=pos(k)
      if u>=1: continue
      c=CARDS[k]
      if u>0: q=1-u*.6; c=c.resize((int(CW*q),int(CH*q))); c.putalpha(c.getchannel('A').point(lambda v:int(v*(1-u)))); x+=int(CW*(1-q)/2); y+=int(CH*(1-q)/2)
      im.paste(c,(int(x),int(y)),c)
    im.paste(CARDS[KP],(px,py),CARDS[KP])
    hh=int(H*(1-z)+view*z); y0=int(((H-view)*0.42)*z); src=scr.crop((0,y0,W,y0+hh)); w2,h2=max(2,round(W*s)),max(2,round(hh*s)); src=src.resize((w2,h2),Image.LANCZOS if z>.98 else Image.BILINEAR)
    m=Image.new('L',(w2,h2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w2-1,h2-1),int(24*z),fill=255); im.paste(src,(round(tx*z),round(ty*z)),m)
  if z>0:
    o=Image.new('RGB',(W,H),BG); im.paste(o,(0,0),GR.point(lambda v:int(v*z)))
  for a,e,c in CAP:
    if a<=t<e: txt(im,c,y=1411 if c[0]!='J' and c[0]!='C' or z<=0 else 1540)
  return im
GR=Image.new('L',(1,H),0); [GR.putpixel((0,y),int(225*ease((y-1400)/110))) for y in range(H)]; GR=GR.resize((W,H))
g2=lambda n:R+f'gp/q/f_{F0+n:04d}.jpg'
L='lut3d=/root/w/n24/neige.cube:interp=tetrahedral'
if want:
  for n in want:
    raw=subprocess.run(['ffmpeg','-v','error','-i',g2(n),'-vf',f'scale={W}:{H},'+L,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    frame(n,Image.frombytes('RGB',(W,H),raw)).resize((360,640)).save(R+f'kb_{n:04d}.jpg')
else:
  out='/root/monteur/out/reel_essaionglet_b1_q.mp4'
  G=subprocess.Popen(['ffmpeg','-v','error','-framerate','60','-start_number',str(F0),'-i',R+'gp/q/f_%04d.jpg','-frames:v',str(N),'-vf',f'scale={W}:{H},'+L,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
  P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i',R+'aB.wav','-t','11','-c:v','libx264','-preset','medium','-crf','18','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
  for n in range(N): P.stdin.write(frame(n,Image.frombytes('RGB',(W,H),G.stdout.read(W*H*3))).tobytes())
  P.stdin.close(); P.wait(); print(out)
