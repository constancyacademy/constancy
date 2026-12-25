# TikTok 27.12 · 1 : montage « Freiner avant le bonhomme » (vitesses et distances : journal de la physique, lg_*.json)
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; R='/root/w/n30/'; FN='/tmp/fnt/inter600.ttf'; ID='freiner_b3'
CAR=[('citadine','0 $',24,148),('coupe','12 000 $',0,168),('gt','45 000 $',0,146),('hyper','180 000 $',0,148),('nacre','1 000 000 $',0,156)]; ST=18; PR={}; LEAD=dict(citadine=.75,coupe=.4,gt=.55,hyper=.65,nacre=.75)
LG={c:[q for q in json.load(open(R+('f3/' if c=='nacre' else 'f/')+f'lg_{"S" if c=="nacre" else "C"}_{c}.json')) if q[0]>.05] for c,_,_,_ in CAR}; ZF={}; VA={}; HIT={}
Z0={}; TB=lambda c:LEAD[c]+PR.get(c,6)/60; TI=lambda c,i:(i+1+PR.get(c,6))/60
for c,L in LG.items():
  tb=TB(c); b=[q for q in L if q[0]>=tb-1e-3][0]; pv=[q for q in L if q[0]<tb-1e-3][-1]; b=pv if pv[3]>b[3]+1 else b; Z0[c]=b[2]; VA[c]=b[3]
  st=next((q for q in L if q[0]>tb and q[3]<.5),L[-1]); ZF[c]=st[2]-b[2]; h=[q for q in L if q[4]==1]; HIT[c]=h[0][0] if h else None
  print(c,'km/h',round(VA[c]*3.6),'arret',round(ZF[c],1),'t',st[0],'v',st[3],'choc',HIT[c])
F=lambda s:ImageFont.truetype(FN,s); f_t,f_r,f_p,f_v,f_s,f_c=F(66),F(60),F(150),F(68),F(46),F(64)
def txt(L):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im)
  for t,f,x,y,col in L:
    if x is None: x=(W-b.textlength(t,font=f))/2
    s=max(2,f.size//40); a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=s+4,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=col,stroke_width=s,stroke_fill=(20,20,34,235))
  sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(2.2)).resize((W,H)); return Image.alpha_composite(sh,im)
WH,OK,KO=(255,255,255,255),(126,255,176,255),(255,120,170,255); C={}
def over(k):
  if k not in C:
    n,d,v=k; L=[('Freiner avant le bonhomme',f_t,None,176,WH),('Chacune à sa vitesse max',f_r,None,262,(205,232,255,255))]
    for j,(c,p,_,_) in enumerate(CAR[:n]):
      y=(790+j*66) if n<5 else 392+j*62; X=0 if n<5 else 400; L.append((p,f_s,50+X,y,WH)); L.append((f'{ZF[c]:.0f} m',f_s,(340 if n<5 else 372)+X,y,OK if HIT[c] is None else KO))
    if n<5: L+= [(CAR[n][1],f_p,None,350,WH),(f'{v} km/h'+(f'  ·  {d} m' if d is not None else ''),f_v,None,536,WH)]
    else: L+=[('La seule qui s’arrête avant :',f_c,None,1400,WH),('0 $',F(130),None,1475,OK)] if v else []
    C[k]=txt(L)
  return C[k]
SEQ=[]
for n,(c,p,a,m) in enumerate(CAR):
  for i in range(m): SEQ.append(('C_'+c,a+i,n,c))
  for i in range(ST): SEQ.append(('S_'+c,i,n,c))
for i in range(80): SEQ.append(('K_citadine',i,5,None))
for i in range(24): SEQ.append(('C_citadine',i,0,'citadine'))
def frame(q):
  f,i,n,c=q; im=Image.open(R+('f3/' if f[0]=='S' or 'nacre' in f else 'f/' if 'citadine' in f else 'f2/')+f'F{f}_{i:03d}.png').convert('RGB')
  if n==5: k=(5,None,1)
  else:
    t=99 if f[0]=='S' else TI(c,i); z=[x for x in LG[c] if x[0]<=t+.004][-1][2]; d=z-Z0[c]; k=(n,None if t<TB(c) else round(min(d,ZF[c])),round(VA[c]*3.6))
  o=over(k); im.paste(o,(0,0),o); return im
if len(sys.argv)>1 and sys.argv[1]!='tout':
  for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(R+f'k_{int(w):04d}.jpg')
elif len(sys.argv)>1:
  t0=0; v=[];ev=[]; g=[]
  for n,(c,p,a,m) in enumerate(CAR+[('citadine','',0,24)]):
    if n==5: v+=[[t0,8],[t0+1.3,.3]]; g+=[[t0,.7],[t0+1.33,.5]]; t0+=80/60
    for i in range(0,m,6):
      t=TI(c,a+i); q=[x for x in LG[c] if x[0]<=t+.004][-1]; v.append([t0+i/60+(.002 if i==0 else 0),q[3]*.55]); g.append([t0+i/60,1.0 if t<TB(c) else .45])
    if n<5:
      ev.append([t0+TB(c)-TI(c,a),'frein',.55])
      if HIT[c]: s=t0+HIT[c]-TI(c,a); ev+=[[s,'pouf',1.5],[s,'accroc',.8]]
    if n<5: v.append([t0+m/60+.002,.2]); g.append([t0+m/60,.35])
    t0+=(m+(ST if n<5 else 0))/60
  json.dump(dict(v=v,moteur=g,vent=[[0,.22]],neige=[[0,.8]],ev=ev),open(R+'p31.json','w')); D=len(SEQ)/60; print('duree',D)
  subprocess.run(['python3','/root/rushes/outils/serie/son.py',f'{D:.4f}',R+'a31.wav',R+'p31.json'],check=True)
  out=f'/root/monteur/out/reel_{ID}_q.mp4'
  P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i',R+'a31.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','17','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
  for q in SEQ: P.stdin.write(frame(q).tobytes())
  P.stdin.close(); P.wait(); print(out)
