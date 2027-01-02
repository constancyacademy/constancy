# « Le même test, en série » épisode 4 (03.01 · 7h) : « Reste dans le cercle » · chrono lu dans le journal de la physique · invitation à jouer dès le départ de la dernière voiture
# python3 film46.py 0,75,… (essais) | tout      OUV=B : autre ouverture (de face)
import json,subprocess,sys,math,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from marges import verifier
W,H=1080,1920; R='/root/w/t46/f3/'; FN='/tmp/fnt/inter600.ttf'; ID=os.environ.get('ID','cercle_b1'); OUV=os.environ.get('OUV','A')
KS=['citadine','coupe','gt','hyper','nacre']; PX=dict(citadine='0 $',coupe='12 000 $',gt='45 000 $',hyper='180 000 $',nacre='1 000 000 $')
LG={}
def lg(p):
  if p not in LG: LG[p]=json.load(open(R+p))
  return LG[p]
# prise : dossier, caméra, voiture, images d'avance (PRE)
P={'R_citadine':('a','R','citadine',270),'H_citadine':('b','H','citadine',531),'R_coupe':('a','R','coupe',270),'H_coupe':('b','H','coupe',531),'R_gt':('a','R','gt',270),'H_gt':('b','H','gt',531),'R_hyper':('a','R','hyper',270),'H_hyper':('b','H','hyper',531),
   'H_0':('h','H','citadine',471),'O':('o','R','citadine',270),'N1':('a','R','nacre',17),'N2':('b','H','nacre',149),'N3':('c','R','nacre',287),'N4':('d6','H','nacre',379)}
def png(q): d,c,k,_=P[q[0]]; return R+f'{d}/6{c}_{k}_{q[1]:03d}.png'
def tps(q): return (q[1]+P[q[0]][3]+1)/60
def log(q): d,c,k,_=P[q[0]]; t=tps(q); return min(lg(f'{d}/lg_{k}_{c}.json'),key=lambda r:abs(r[0]-t))
SEQ=[('H_0',i) for i in range(140)] if OUV=='H' else ([('O',i) for i in range(78)] if OUV=='B' else [('R_citadine',i) for i in range(70)])+[('H_citadine',i) for i in range(80)]
for k in ('coupe','gt','hyper'): SEQ+=[('R_'+k,i) for i in range(54)]+[('H_'+k,i) for i in range(80)]
IN=len(SEQ)
def suite(a,b,n): return [(a,i) for i in range(b,n)]
SEQ+=suite('N1',0,132)+suite('N2',0,138)+suite('N3',0,92)+suite('N4',0,52)
F_={}
def F(s):
  if s not in F_: F_[s]=ImageFont.truetype(FN,s)
  return F_[s]
WH,OK,RO,GR=(255,255,255,255),(61,224,255,255),(255,140,205,255),(214,206,240,255); C={}
def txt(L,panel=None):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im); pn=im.copy()
  if panel: ImageDraw.Draw(pn).rounded_rectangle(panel,28,fill=(12,8,34,190))
  for t,f,x,y,col in L:
    if x is None: x=(W-b.textlength(t,font=f))/2
    elif x<0: x=-x-b.textlength(t,font=f)
    s=max(2,f.size//40); a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=s+4,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=col,stroke_width=s,stroke_fill=(20,20,34,235))
  verifier(im,L[0][0]); sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(2.2)).resize((W,H)); return Image.alpha_composite(pn,Image.alpha_composite(sh,im))
vg=lambda t:f'{t:.1f} s'.replace('.',',')
TS=5.5667  # sortie de la voiture à 1 000 000 $ : centre de la voiture sur la ligne d'or (journal)
INV=[("À toi d'essayer",F(60),None,1072,WH),('constancy.fr',F(80),None,1142,WH)]
def frame(q,j=None):
  n=q[0]; k=P[n][2]; im=Image.open(png(q)).convert('RGB'); t=tps(q); last=n[0]=='N'; r=log(q)
  if n=='N4':
    L=[('Reste dans le cercle',F(54),None,574,GR)]
    for u,c in enumerate(KS): col=RO if c=='nacre' else WH; L+=[(PX[c],F(56),232,650+u*70,col),('5,6 s' if c=='nacre' else '10,0 s',F(56),-848,650+u*70,RO if c=='nacre' else OK)]
    key,pan='fin',(200,558,880,1018)
  else:
    if last: out=t>=TS; s=vg(min(t,5.6) if out else math.floor(t*10)/10); col=RO if out else WH; ti='Dehors' if out else 'Reste dans le cercle'
    else: ok=t>=10; s=vg(10 if ok else math.floor(t*10)/10); col=WH; ti='Dedans' if ok else 'Reste dans le cercle'
    haut=P[n][1]=='H'; L=[(ti,F(62),None,290,col if last and out else OK if ti=='Dedans' else WH),(PX[k],F(88),None,362,WH),(s,F(150),None,790,col) if haut else (s,F(118),None,464,col)]; key,pan=(haut,n[0]=='N',k,s,ti,col),None
  if last: L+=INV
  if key not in C: C[key]=txt(L,pan)
  o=C[key]; im.paste(o,(0,0),o); return im
if __name__=='__main__':
  print(len(SEQ),len(SEQ)/60,'s · invitation à',IN/60,'reste',(len(SEQ)-IN)/60)
  if sys.argv[1]!='tout':
    for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(f'/root/w/t46/k_{OUV}{int(w):04d}.jpg')
  else:
    v=[];g=[];ev=[]; D=len(SEQ)/60
    for j,q in enumerate(SEQ):
      cut=j==0 or SEQ[j-1][0]!=q[0]; t0=j/60; r=log(q)
      if cut or j%6==0: v.append([t0+(.002 if cut else 0),r[3]*.6]); g.append([t0,1.0 if q[0][0] in 'RO' or q[0] in('N1','N3') else .75])
      if j and not cut and q[0][0]=='H' and tps(SEQ[j-1])<10<=tps(q): ev+=[[t0,'clic',1.0]]
      if j and not cut and q[0]=='N3' and tps(SEQ[j-1])<TS<=tps(q): ev+=[[t0,'frein',1.0],[t0,'pouf',.9]]
    ev+=[[IN/60,'clic',.8]]; g+=[[D-.15,.6],[D,.12]]
    json.dump(dict(v=v,moteur=g,vent=[[0,.35],[IN/60,.5],[D,.4]],neige=[[0,.7],[D,.5]],ev=ev),open('/root/w/t46/p46.json','w'))
    subprocess.run(['python3','son.py',f'{D:.4f}','/root/w/t46/a46.wav','/root/w/t46/p46.json'],check=True)
    out=f'/root/monteur/out/reel_{ID}_q.mp4'
    X_=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i','/root/w/t46/a46.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','18','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as X:
      for k in range(0,len(SEQ),24):
        for im in X.map(frame,SEQ[k:k+24]): X_.stdin.write(im.tobytes())
    X_.stdin.close(); X_.wait(); [subprocess.run(['cp',out,out.replace('_q.mp4',f'_{x}.mp4')]) for x in('jeu','yt')]; print(out,D)
