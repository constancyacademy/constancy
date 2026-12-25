# TikTok 28.12 · « LVL 1. LVL 5. LVL 100. » : montage (compteur : bonshommes touchés dans le journal du jeu)
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; R='/root/w/n30/'; FN='/tmp/fnt/inter600.ttf'; ID='lvl_b1'; A=18
LG={k:[q for q in json.load(open(R+f'v/lv_C_{k}.json')) if q[0]>.02] for k in (1,5,100)}
for k,L in LG.items(): b=[q for q in L if q[3]>0][0]; print(k,'choc 1',b[0],'fin',L[-1])
F=lambda s:ImageFont.truetype(FN,s); f_l,f_s,f_c,f_p=F(170),F(76),F(84),F(58)
def txt(L):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im)
  for t,f,x,y,col in L:
    if x is None: x=(W-b.textlength(t,font=f))/2
    s=max(2,f.size//40); a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=s+4,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=col,stroke_width=s,stroke_fill=(20,20,34,235))
  sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(2.2)).resize((W,H)); return Image.alpha_composite(sh,im)
WH,OK,CY=(255,255,255,255),(126,255,176,255),(140,235,255,255); C={}
def over(k):
  if k not in C:
    lv,n,fin=k; L=[(f'LVL {lv}',f_l,None,190,WH),(f'{n} / {lv}',f_s,None,392,OK if n==lv else CY),('Voiture à 0 $',f_p,None,496,WH)]
    if fin: L.append(('Il en reste un.',f_c,None,1420,WH))
    C[k]=txt(L)
  return C[k]
SEQ=[(1,i) for i in range(A,int(sys.argv[2]) if len(sys.argv)>2 else 150)]+[(5,i) for i in range(int(sys.argv[3]) if len(sys.argv)>3 else 180)]+[(100,i) for i in range(530)]+[(100,530+i//2) for i in range(60)]+[(1,i) for i in range(A)]
def etat(k,i):
  t=(i+3)/60; return [x for x in LG[k] if x[0]<=t+.004][-1]
def frame(q):
  k,i=q; im=Image.open(R+f'v/VC_{k}_{i:03d}.png').convert('RGB'); s=etat(k,i); o=over((k,s[3],k==100 and s[2]<10 and i>300)); im.paste(o,(0,0),o); return im
if len(sys.argv)>1 and sys.argv[1]!='tout':
  for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(R+f'k3_{int(w):04d}.jpg')
elif len(sys.argv)>1:
  v=[];g=[];ev=[];pk=None;n0=0
  for j,(k,i) in enumerate(SEQ):
    s=etat(k,i)
    if (k,i==0)!=pk or j%4==0: v.append([j/60,s[2]*.6]); g.append([j/60,.45 if k==100 and i>345 else 1.])
    if j and SEQ[j-1][0]!=k: n0=s[3]
    if s[3]>n0:
      n0=s[3]
      if k<100: ev+=[[j/60,'pouf',1.3],[j/60,'accroc',.7]]
      elif n0%3==1: ev+=[[j/60,'pouf',.9],[j/60,'accroc',.35]]
    pk=(k,False)
  tb=next(j for j,(k,i) in enumerate(SEQ) if k==100 and i>300 and etat(k,i)[2]<38.5); ev.append([tb/60,'frein',.7])
  json.dump(dict(v=v,moteur=g,vent=[[0,.22]],neige=[[0,.8]],ev=ev),open(R+'p33.json','w')); D=len(SEQ)/60; print('duree',D)
  subprocess.run(['python3','/root/rushes/outils/serie/son.py',f'{D:.4f}',R+'a33.wav',R+'p33.json'],check=True)
  out=f'/root/monteur/out/reel_{ID}_q.mp4'
  P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i',R+'a33.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','17','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
  for q in SEQ: P.stdin.write(frame(q).tobytes())
  P.stdin.close(); P.wait(); print(out)
