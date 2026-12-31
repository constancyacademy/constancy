# « Le même test, en série » épisode 2 (01.01 · 7h) : montage « Elle part en dernier. » · tous les chiffres viennent des trajets lus dans le jeu
# python3 film42.py 0,75,… (essais 360×640) | tout      OUV=B : autre ouverture (de face)      SANSADR=1 : sans « constancy.fr »
import json,subprocess,sys,math,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from marges import verifier
W,H=1080,1920; R='/root/w/t42/v2/'; FN='/tmp/fnt/inter600.ttf'; ID=os.environ.get('ID','dernier_b2'); OUV=os.environ.get('OUV','A')
KS=['citadine','coupe','gt','hyper','nacre']; PX=dict(citadine='0 $',coupe='12 000 $',gt='45 000 $',hyper='180 000 $',nacre='1 000 000 $')
LX=dict(citadine=2.7,coupe=5.5,gt=-5.5,hyper=-2.7,nacre=0.0); HT=dict(citadine=1.65,coupe=1.75,gt=1.4,hyper=1.4,nacre=1.4)
RET=dict(citadine=0,coupe=1.8,gt=3.0,hyper=3.8,nacre=5.7); ZA,ZF=-316,84
LG={k:json.load(open(f'/root/w/t42/p/lg_{k}.json')) for k in KS}
def tligne(k):  # instant exact du passage, entre deux images
  L=LG[k]
  for a,b in zip(L,L[1:]):
    if b[2]>=ZF: return a[0]+(ZF-a[2])/(b[2]-a[2])*(b[0]-a[0])
TL={k:tligne(k) for k in KS}; AR={k:TL[k]+RET[k] for k in KS}; ORD=sorted(KS,key=AR.get)
CAM={n:json.load(open(R+f'cam_{n}.json')) for n in ('A_0','G_8.0','A_9.25','L_12.75')+(('B_0',) if OUV=='B' else ())+(('R_13.75',) if os.path.exists(R+'cam_R_13.75.json') else ())}
def nb(n): return sum(1 for f in os.listdir(R) if f.startswith('C'+n+'_') and f.endswith('.png'))
NB={n:nb(n) for n in CAM}
FPSN={'L':240,'R':120}
def info(n,i): # ligne du journal la plus proche de l'instant réel de l'image (6 pas d'avance, puis l'image)
  L=CAM[n]; t=float(n.split('_')[1])+(i+7)/FPSN.get(n[0],60); r=min(L,key=lambda q:abs(q[0]-t)); assert abs(r[0]-t)<0.03,(n,i,t,r[0]); return r
NBT={'A_0':482,'G_8.0':90,'A_9.25':205,'L_12.75':206,'B_0':110,'R_13.75':210}
F_={}
def F(s):
  if s not in F_: F_[s]=ImageFont.truetype(FN,s)
  return F_[s]
WH,OK,RO,GR=(255,255,255,255),(61,224,255,255),(255,140,205,255),(214,206,240,255)
def txt(L,panel=None):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im); pn=im.copy()
  if panel: ImageDraw.Draw(pn).rounded_rectangle(panel,28,fill=(12,8,34,190))
  for t,f,x,y,col in L:
    if x is None: x=(W-b.textlength(t,font=f))/2
    elif x<0: x=-x-b.textlength(t,font=f)
    s=max(2,f.size//40); a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=s+4,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=col,stroke_width=s,stroke_fill=(20,20,34,235))
  verifier(im,L[0][0]); sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(2.2)).resize((W,H)); return Image.alpha_composite(pn,Image.alpha_composite(sh,im))
C={}
def cache(k,L,panel=None):
  if k not in C: C[k]=txt(L,panel)
  return C[k]
def proj(c,P):
  p,t,f=c[1],c[2],c[3]; d=[t[i]-p[i] for i in range(3)]; n=math.sqrt(sum(a*a for a in d)); d=[a/n for a in d]
  r=[-d[2],0,d[0]]; m=math.hypot(r[0],r[2]); r=[a/m for a in r]; u=[r[1]*d[2]-r[2]*d[1],r[2]*d[0]-r[0]*d[2],r[0]*d[1]-r[1]*d[0]]
  v=[P[i]-p[i] for i in range(3)]; z=sum(a*b for a,b in zip(v,d))
  if z<1: return None
  k=H/2/math.tan(math.radians(f/2)); return W/2+k*sum(a*b for a,b in zip(v,r))/z,H/2-k*sum(a*b for a,b in zip(v,u))/z,z
def prix(im,c,ks):
  """Prix au-dessus de chaque voiture, seulement quand il tient dans les marges et ne touche pas un autre prix."""
  B=[]; Z=dict(zip(KS,c[4]))
  for k in sorted(ks,key=lambda q:Z[q] if c[2][2]>c[1][2] else -Z[q]):
    q=proj(c,(LX[k],HT[k]+0.25,Z[k]))
    if not q or q[2]>62: continue
    s=round(max(34,min(58,620/q[2]))/2)*2; f=F(s); w=f.getlength(PX[k]); x,y=q[0]-w/2,q[1]-s*1.25
    if q[0]<120 or q[0]>W-120: continue
    x=max(198,min(W-198-w,x)); bx=(x-8,y-4,x+w+8,y+s*1.2)
    if bx[1]<700 or bx[3]>1240 or any(bx[0]<o[2] and bx[2]>o[0] and bx[1]<o[3] and bx[3]>o[1] for o in B): continue
    B.append(bx); d=ImageDraw.Draw(im); d.text((x,y+2),PX[k],font=f,fill=(255,255,255),stroke_width=4,stroke_fill=(20,20,34))
def fin(u):
  L=[('400 m, sans le retard',F(56),None,310,GR)]
  for j,k in enumerate(KS): col=OK if k=='nacre' else WH; L+=[(PX[k],F(60),232,400+j*84,col),(f'{TL[k]:.1f} s'.replace('.',','),F(60),-848,400+j*84,col)]
  if u and not os.environ.get('SANSADR'): L+=[('Le jeu est sur',F(52),None,872,WH),('constancy.fr',F(76),None,934,WH)]
  return cache(('fin',u),L,(200,296,880,830))
SEQ=[]
if OUV=='B': SEQ+=[('B_0',i,1) for i in range(100)]
i0=100 if OUV=='B' else 0
SEQ+=[('A_0',i,1) for i in range(i0,465)]+[('G_8.0',i,1) for i in range(90)]+[('A_9.25',i,1) for i in range(15,200)]
j,st=0,[4]*3+[3]*3+[2]*3
while j<int(os.environ.get('LF','186')): SEQ.append(('L_12.75',j,1 if j>20 else 0)); j+=st.pop(0) if st else 1
if 'R_13.75' in CAM: SEQ+=[('R_13.75',i,1) for i in range(206)]
def frame(q):
  n,i,_=q; im=Image.open(R+f'C{n}_{i:03d}.png').convert('RGB'); c=info(n,i); T=c[0]; Z=dict(zip(KS,c[4]))
  if n[0] in 'ABG':
    prix(im,c,[k for k in KS if k!='nacre' or T<RET['nacre']])
    d=max(0,round(max(Z[k] for k in KS[:4])-Z['nacre']))
    if T<RET['nacre']: s=f"{RET['nacre']-T:.1f} s".replace('.',','); L=[('Elle part en dernier.',F(72),None,292,WH),(PX['nacre'],F(104),None,384,WH),(s,F(170),None,506,RO)]
    else: s=f'{d} m'; L=[('Elle a du retard.' if T<RET['nacre']+2.4 else 'Elle remonte.',F(72),None,292,WH),(PX['nacre'],F(104),None,384,WH),(s,F(170),None,506,WH)]
    o=cache(('t',L[0][0],s),L)
  elif n[0]=='L':
    g=T>=AR['nacre'] and ORD[0]=='nacre'; dv=max(0,round(max(Z[k] for k in KS[:4])-Z['nacre']))
    if g: L=[('Première.',F(72),None,292,OK),(PX['nacre'],F(104),None,384,OK)]
    else: L=[('Elle remonte.',F(72),None,292,WH),(PX['nacre'],F(104),None,384,WH),(f'{dv} m',F(170),None,506,WH)]
    o=cache(('l',g,dv if not g else 0),L)
  else: o=fin(i>=66)
  im.paste(o,(0,0),o); return im
if __name__=='__main__':
  print({k:(round(TL[k],2),round(AR[k],2)) for k in KS},'ordre',ORD,len(SEQ)/60,'s')
  if sys.argv[1]!='tout':
    for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(f'/root/w/t42/k_{int(w):04d}.jpg')
  else:
    D=len(SEQ)/60; ti=lambda RR:next(k for k,q in enumerate(SEQ) if info(q[0],q[1])[0]>=RR)/60
    t=[ti(RET[k]) for k in KS]; tl=ti(12.75); ta=ti(AR['nacre']); tf=next((k for k,q in enumerate(SEQ) if q[0][0]=='R'),len(SEQ)-1)/60
    v=[[0,5],[t[1]-.02,17],[t[1],5],[t[2]-.02,15],[t[2],6],[t[3]-.02,14],[t[3],7],[t[4]-.05,24],[t[4],3]]+[[t[4]+a,.5*LG['nacre'][int(a*60)][3]] for a in (.5,1,2,3,4,5,6,6.8)]+[[tl+.35,40],[tl+.7,17],[tf-.05,14],[tf,40],[D,8]]
    g=[[0,.9],[t[1]-.05,.45],[t[1],.9],[t[2]-.05,.5],[t[2],.95],[t[3]-.05,.6],[t[3],1],[t[4]-.05,.45],[t[4],1.1],[tf-.02,1],[tf,.8],[D,.12]]
    ev=[[x+.05,'frein',.7] for x in t]+[[t[4]-k,'clic',.7] for k in (3,2,1)]+[[t[4],'clic',1.0],[ta,'pouf',.9],[ta+.02,'clic',.9]]
    json.dump(dict(v=v,moteur=g,vent=[[0,.3],[t[4],.35],[tl,.8],[tf,.5],[D,.4]],neige=[[0,.5],[t[4],.9],[tf,.5],[D,.1]],ev=ev),open('/root/w/t42/p42.json','w'))
    subprocess.run(['python3','son.py',f'{D:.4f}','/root/w/t42/a42.wav','/root/w/t42/p42.json'],check=True)
    out=f'/root/monteur/out/reel_{ID}_q.mp4'
    P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i','/root/w/t42/a42.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','18','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as X:
      for k in range(0,len(SEQ),24):
        for im in X.map(frame,SEQ[k:k+24]): P.stdin.write(im.tobytes())
    P.stdin.close(); P.wait(); print(out,D)
