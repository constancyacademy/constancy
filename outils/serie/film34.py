# TikTok 28.12 10h : montage « Le même saut. En ambulance ? » (distances : journal de la physique, lg_*.json)
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; R='/root/w/n34/f/'; FN='/tmp/fnt/inter600.ttf'; ID='sautdeux_b1'
# véhicule, étiquette, ligne du tableau, plans (caméra, première image, nombre)
CAR=[('voiture','AMBULANCE','Ambulance',[('M',24,111)]),('tank','CHAR','Char',[('M',14,40),('U',46,84)]),('suv','15 000 $','15 000 $',[('N',0,145)]),('minuit','450 000 $','450 000 $',[('N',2,148)]),('or','750 000 $','750 000 $',[('N',2,150)])]
FIN=[('or','V',22,100)]; PRE=7
LG={c[0]:json.load(open(R+f'lg_{c[0]}.json')) for c in CAR}; DD={}; T0={}; T1={}
for c,L in LG.items():
  g=[q for q in L if q[0]>0 and q[1]>-929.6 and q[2]>q[4]+.04]; T0[c]=g[0][0]; T1[c]=g[-1][0]; DD[c]=(g[0][1],g[-1][1]); print(c,round(g[-1][1]-g[0][1],1),'m','decolle',T0[c],'pose',T1[c],'km/h',round(g[0][3]*3.6))
F=lambda s:ImageFont.truetype(FN,s); f_t,f_p,f_v,f_s,f_c=F(72),F(140),F(96),F(46),F(64)
def dist(c,t):
  a,b=DD[c]
  if t<T0[c]: return None
  if t>=T1[c]: return b-a
  z=[q for q in LG[c] if q[0]<=t+.004][-1][1]; return z-a
def txt(L):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im)
  for t,f,x,y,col in L:
    if x is None: x=(W-b.textlength(t,font=f))/2
    s=max(2,f.size//40); a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=s+4,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=col,stroke_width=s,stroke_fill=(20,20,34,235))
  sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(2.2)).resize((W,H)); return Image.alpha_composite(sh,im)
WH,OK,KO=(255,255,255,255),(126,255,176,255),(255,120,170,255); C={}
M=lambda c:round(DD[c][1]-DD[c][0])
def over(k):
  if k not in C:
    n,d,done=k; L=[('Le même saut',f_t,None,190,WH)]
    for j,c in enumerate(CAR[:n]):
      y=(1290+j*62) if n<5 else 330+j*66; X=0 if n<5 else 250; L.append((c[2],f_s,50+X,y,WH)); L.append((f'{M(c[0])} m',f_s,340+X,y,KO if c[0]=='tank' else WH))
    if n<5:
      L.append((CAR[n][1],f_p,None,290,WH))
      if d is not None: L.append((f'{d} m',f_v,None,455,(OK if CAR[n][0]!='tank' else KO) if done else WH))
    else: L+=[('300 000 $ de plus :',f_c,None,1330,WH),(f'{M("or")-M("minuit")} mètres',F(120),None,1410,OK)]
    C[k]=txt(L)
  return C[k]
SEQ=[]
for n,(c,_,_,P) in enumerate(CAR):
  for cm,a,m in P: SEQ+=[(cm,c,a+i,n) for i in range(m)]
for c,cm,a,m in FIN: SEQ+=[(cm,c,a+i,5) for i in range(m) for _ in (0,1)]
SEQ+=[('M','voiture',i,0) for i in range(24)] # la dernière image précède la première
def frame(q):
  cm,c,i,n=q; im=Image.open((R if cm!='V' else '/root/w/n34/v/')+f'9{cm}_{c}_{i:03d}.png').convert('RGB')
  if cm=='U': im=im.resize((W,H),Image.LANCZOS,box=(100,250,900,1672))
  if n==5: k=(5,None,1)
  else: t=(i+PRE)/60; d=dist(c,t); k=(n,None if d is None else round(d),t>=T1[c])
  o=over(k); im.paste(o,(0,0),o); return im
if len(sys.argv)>1 and sys.argv[1]!='tout':
  for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(R+f'k_{int(w):04d}.jpg')
elif len(sys.argv)>1:
  t0=0; v=[];ev=[];g=[]
  for q0,(cm,c,i,n) in enumerate(SEQ):
    cut=q0==0 or SEQ[q0-1][:2]!=(cm,c) ; t0=q0/60; t=(i+PRE)/60
    if cut or q0%6==0:
      q=[x for x in LG[c] if x[0]<=t+.004][-1]; air=T0[c]<=t<T1[c]; v.append([t0+(.002 if cut else 0),q[3]*(.75 if c in('voiture','tank') else .55)]); g.append([t0,.6 if air else 1.0])
    if n<5 and q0 and not cut and (i-1+PRE)/60<T1[c]<=t: ev+=[[t0,'accroc',1.3 if c=='tank' else 1.0],[t0,'pouf',.8]]
  json.dump(dict(v=v,moteur=g,vent=[[0,.35]],neige=[[0,.6]],ev=ev),open('/root/w/n34/p34.json','w')); D=len(SEQ)/60; print('duree',D)
  subprocess.run(['python3','/root/rushes/outils/serie/son.py',f'{D:.4f}','/root/w/n34/a34.wav','/root/w/n34/p34.json'],check=True)
  out=f'/root/monteur/out/reel_{ID}_q.mp4'
  P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i','/root/w/n34/a34.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','17','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
  for q in SEQ: P.stdin.write(frame(q).tobytes())
  P.stdin.close(); P.wait(); print(out)
print('images',len(SEQ),len(SEQ)/60)
