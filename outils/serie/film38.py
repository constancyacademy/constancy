# TikTok 29.12 18h : montage « Le même saut. Avec des taxis dessous. » (compte : journal de la physique, un taxi compte quand l'arrière de la voiture l'a passé)
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; R='/root/w/n37/j/'; FN='/tmp/fnt/inter600.ttf'; ID='sauttaxis_b1'; PRE=7; Z0T,PT=-926.6,2.25; HALF=1.9
NT={"citadine":7,"coupe":11,"gt":18,"hyper":27,"nacre":42}
CAR=[('citadine','0 $',[('R',0,0)]),('coupe','12 000 $',[]),('gt','45 000 $',[]),('hyper','180 000 $',[]),('nacre','1 000 000 $',[])]
LG={(c,m):json.load(open(R+f'lg_{c}_{m}.json')) for c in NT for m in ('R','V') if __import__('os').path.exists(R+f'lg_{c}_{m}.json')}
def fly(k): return [q for q in LG[k] if q[0]>0 and q[1]>-929.6 and q[2]>q[4]+.04]
def n_at(k,t):
  z=[q for q in LG[k] if q[0]<=t+.004][-1][1]; return max(0,min(NT[k[0]],int((z-HALF-1.0-Z0T)//PT)+1))
F=lambda s:ImageFont.truetype(FN,s); f_t,f_p,f_v,f_s=F(66),F(140),F(96),F(46)
def txt(L):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im)
  for t,f,x,y,col in L:
    if x is None: x=(W-b.textlength(t,font=f))/2
    s=max(2,f.size//40); a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=s+4,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=col,stroke_width=s,stroke_fill=(20,20,34,235))
  sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(2.2)).resize((W,H)); return Image.alpha_composite(sh,im)
WH,OK=(255,255,255,255),(126,255,176,255); C={}; ORD=[c[0] for c in CAR]; LAB={c[0]:c[1] for c in CAR}
def over(k):
  if k not in C:
    c,n,done=k; j=ORD.index(c); L=[('Le même saut',f_t,None,190,WH),(LAB[c],f_p,None,280,WH)]
    if n: L.append((f'{n} taxi'+('s' if n>1 else ''),f_v,None,445,OK if done else WH))
    for u,q in enumerate(ORD[:j]): L+=[(LAB[q],f_s,60,1330+u*62,WH),(f'{NT[q]} taxis',f_s,370,1330+u*62,OK)]
    C[k]=txt(L)
  return C[k]
SEQ=[]
for q in json.load(open('/root/w/n37/seq38.json')):  # [caméra, voiture, première image, nombre, ralenti]
  cm,c,a,m,r=q; SEQ+=[(cm,c,a+i) for i in range(m) for _ in range(r)]
def frame(q):
  cm,c,i=q; im=Image.open(R+f'9{cm}_{c}_{i:03d}.png').convert('RGB'); t=(i+PRE)/60; n=n_at((c,cm),t); o=over((c,n,n>=NT[c])); im.paste(o,(0,0),o); return im
if len(sys.argv)>1 and sys.argv[1]!='tout':
  for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(R+f'k_{int(w):04d}.jpg')
elif len(sys.argv)>1:
  v=[];ev=[];g=[]
  for j,(cm,c,i) in enumerate(SEQ):
    k=(c,cm); fl=fly(k); T0,T1=fl[0][0],fl[-1][0]; cut=j==0 or SEQ[j-1][:2]!=(cm,c); t0=j/60; t=(i+PRE)/60
    if cut or j%6==0:
      q=[x for x in LG[k] if x[0]<=t+.004][-1]; v.append([t0+(.002 if cut else 0),q[3]*.55]); g.append([t0,.6 if T0<=t<T1 else 1.0])
    if j and not cut and (SEQ[j-1][2]+PRE)/60<T1<=t: ev+=[[t0,'accroc',1.0],[t0,'pouf',.8]]
  json.dump(dict(v=v,moteur=g,vent=[[0,.35]],neige=[[0,.6]],ev=ev),open('/root/w/n37/p38.json','w')); D=len(SEQ)/60; print('duree',D)
  subprocess.run(['python3','/root/rushes/outils/serie/son.py',f'{D:.4f}','/root/w/n37/a38.wav','/root/w/n37/p38.json'],check=True)
  out=f'/root/monteur/out/reel_{ID}_q.mp4'
  P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i','/root/w/n37/a38.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','18','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
  for q in SEQ: P.stdin.write(frame(q).tobytes())
  P.stdin.close(); P.wait()
  for x in('jeu','yt'): subprocess.run(['cp',out,out.replace('_q.mp4',f'_{x}.mp4')])
  print(out)
print('images',len(SEQ),len(SEQ)/60)
