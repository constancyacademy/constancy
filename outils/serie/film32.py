# TikTok 27.12 · 2 : montage « 5 secondes. Jusqu'où ? » (accéléré x2 affiché, vrai chrono, mètres du journal de la physique)
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; R="/root/w/n30/"; FN="/tmp/fnt/inter600.ttf"; ID="cinqsec_b1"
CAR=[('citadine','0 $',0),('coupe','12 000 $',12000),('gt','45 000 $',45000),('hyper','180 000 $',180000),('nacre','1 000 000 $',1000000)]
A0=14 # la première voiture est déjà lancée (chrono 0,5 s), la fin de la boucle rejoue ces images
LG={}; M={}
for c,_,_ in CAR:
  L=json.load(open(R+f'g/lr_C_{c}.json')); i0=max(i for i,q in enumerate(L) if q[0]<.03); L=L[i0:]; LG[c]=L; z0=L[0][2]; M[c]=[q for q in L if q[0]<=5.004][-1][2]-z0; print(c,round(M[c],1),'m',round([q for q in L if q[0]<=5.004][-1][3]*3.6),'km/h')
F=lambda s:ImageFont.truetype(FN,s); f_t,f_r,f_p,f_v,f_s,f_c,f_x=F(66),F(42),F(150),F(84),F(46),F(64),F(110)
def txt(L):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im)
  for t,f,x,y,col in L:
    if x is None: x=(W-b.textlength(t,font=f))/2
    s=max(2,f.size//40); a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=s+4,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=col,stroke_width=s,stroke_fill=(20,20,34,235))
  sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(2.2)).resize((W,H)); return Image.alpha_composite(sh,im)
WH,OK,KO,CY=(255,255,255,255),(126,255,176,255),(255,120,170,255),(140,235,255,255); C={}
eur=lambda n:f'{n:,}'.replace(',',' ')
def ppm(j):
  p=CAR[j][2]/round(M[CAR[j][0]]); return '0 $ le mètre' if p==0 else eur(round(p))+' $ le mètre'
def over(k):
  if k not in C:
    n,ch,d=k[:3]; L=[('5 secondes. Jusqu’où ?',f_t,None,196,WH)]
    if n<5:
      L+=[(CAR[n][1],f_p,None,290,WH),(f'{d} m',f_v,None,474,CY),(f'{ch/10:.1f} s'.replace('.',','),f_s,None,580,WH),('x2',f_x,880,560,KO)]
      if len(k)>3: L+=[(f'12 000 $ pour {round(M["coupe"])-round(M["citadine"])} mètres de plus.',F(54),None,1400,WH)]
      for j in range(n): y=770+j*66; L+=[(CAR[j][1],f_s,50,y,WH),(f'{M[CAR[j][0]]:.0f} m',f_s,340,y,CY)]
    else:
      for j in range(5):
        y=330+j*92; L+=[(CAR[j][1],F(56),90,y,WH)]
        if d>=j+1: t=ppm(j); L+=[(t,F(56),990-ImageDraw.Draw(Image.new('L',(1,1))).textlength(t,font=F(56)),y,OK if j==0 else KO)]
      if d>=6: L+=[('Au mètre, la gratuite\ngagne toujours.'.split('\n')[0],f_c,None,1400,WH),('gagne toujours.',f_c,None,1476,WH)]
    C[k]=txt(L)
  return C[k]
SEQ=[]
for n,(c,_,_) in enumerate(CAR):
  for i in range(A0 if n==0 else 0,150): SEQ.append(('C',c,i,n))
for i in range(FIN:=180): SEQ.append(('B','citadine',i,5))
for i in range(A0): SEQ.append(('C','citadine',i,0))
def frame(q):
  s,c,i,n=q; im=Image.open(R+(f'g/RC_{c}_{i*2:03d}.png' if s=='C' else f'g/RB_{c}_{i:03d}.png')).convert('RGB')
  if n==5: k=(5,0,min(6,i//14+1))
  else: t=(i*2+2)/60; z=[x for x in LG[c] if x[0]<=t+.004][-1][2]; k=(n,int(round(t*10)),round(z-LG[c][0][2]))+((1,) if n==1 and i>=112 else ())
  o=over(k); im.paste(o,(0,0),o); return im
if len(sys.argv)>1 and sys.argv[1]!='tout':
  for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(R+f'k2_{int(w):04d}.jpg')
elif len(sys.argv)>1:
  t0=0; v=[]; g=[]; ev=[]
  for n,(c,a,m) in enumerate([(c,A0 if n==0 else 0,150) for n,(c,_,_) in enumerate(CAR)]+[('citadine',-1,FIN),('citadine',0,A0)]):
    for i in range(0,(m-a) if a>=0 else m,4):
      if a<0: vv=LG['citadine'][-1][3]
      else: t=((a+i)*2+2)/60; vv=[x for x in LG[c] if x[0]<=t+.004][-1][3]
      v.append([t0+i/60+(.002 if i==0 else 0),vv*(.6 if c!='trottinette' else 1.2)]); g.append([t0+i/60,.35 if c=='trottinette' else (.7 if a<0 else 1.)])
    if a>=0 and n<5: ev.append([t0+(m-a)/60-.02,'clic',.5])
    if a<0: ev+=[[t0+(14*j)/60,'clic',.6] for j in range(5)]
    t0+=((m-a) if a>=0 else m)/60
  json.dump(dict(v=v,moteur=g,vent=[[0,.22]],neige=[[0,.7]],ev=ev),open(R+'p32.json','w')); D=len(SEQ)/60; print('duree',D)
  subprocess.run(['python3','/root/rushes/outils/serie/son.py',f'{D:.4f}',R+'a32.wav',R+'p32.json'],check=True)
  out=f'/root/monteur/out/reel_{ID}_q.mp4'
  P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i',R+'a32.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','17','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
  for q in SEQ: P.stdin.write(frame(q).tobytes())
  P.stdin.close(); P.wait(); print(out)
