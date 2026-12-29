# « Le même test, en série » épisode 1 (31.12 · 17h) : montage « Le même demi-tour. À fond. » · mètres = largeur du virage lue dans le jeu, image par image
# python3 film41.py 0,75,… (essais 360×640) | tout
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from marges import verifier
W,H=1080,1920; R='/root/w/t41/f2/'; FN='/tmp/fnt/inter600.ttf'; ID='demitour_b3'; Z1=1545
CAR=[('citadine','0 $'),('coupe','12 000 $'),('gt','45 000 $'),('hyper','180 000 $'),('nacre','1 000 000 $')]; N=151; NF=180; FIN=('Demain : La même','livraison, au chrono.')
if __import__('os').environ.get('SANS'): ID,FIN='demitoursans_b3',('La plus chère tourne','le plus large.')  # repli si l'épisode 2 n'est pas prêt
LG={c:json.load(open(R+f'lg_{c}_F.json')) for c,_ in CAR}; TOT={c:round(max(abs(q[2]-Z1) for q in L)) for c,L in LG.items()}
def m_at(c,i):
  L=LG[c]; j=len(L)-153+i; j=max(0,j); return round(max(abs(q[2]-Z1) for q in L[:j+1]))
F=lambda s:ImageFont.truetype(FN,s); WH,OK,RO=(255,255,255,255),(61,224,255,255),(255,140,205,255)
def txt(L,panel=None):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im); pn=im.copy()
  if panel: ImageDraw.Draw(pn).rounded_rectangle(panel,28,fill=(12,8,34,190))
  for t,f,x,y,col in L:
    if x is None: x=(W-b.textlength(t,font=f))/2
    elif x<0: x=-x-b.textlength(t,font=f)
    s=max(2,f.size//40); a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=s+4,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=col,stroke_width=s,stroke_fill=(20,20,34,235))
  verifier(im,L[0][0]); sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(2.2)).resize((W,H)); return Image.alpha_composite(pn,Image.alpha_composite(sh,im))
PX=2.45; X0,Y0=380,1036; COL={'citadine':(61,224,255),'coupe':(255,214,120),'gt':(255,140,60),'hyper':(255,90,120),'nacre':(255,120,220)}
def trace(im,c,i):
  """Trajectoire réelle vue du dessus, lue dans le jeu : celles d'avant restent, celle du moment avance."""
  S=3; box=(180,715,900,1070); la=Image.new('RGBA',((box[2]-box[0])*S,(box[3]-box[1])*S),(0,0,0,0)); d=ImageDraw.Draw(la); order=[q for q,_ in CAR]
  for q in order[:order.index(c)+1]:
    L=LG[q]; j=len(L)-153+(i if q==c else 153); z=[(abs(p[2]-Z1),p[1]+60) for p in L[:max(2,j+1)]]
    if q!=c: k=next(u for u,(a,_) in enumerate(z) if round(a)>=TOT[q]); z=z[:k+1]
    pts=[((X0+a*PX-box[0])*S,(Y0-max(0,b)*PX-box[1])*S) for a,b in z if b>=0 or a<5]; col=COL[q]+((255,) if q==c else (200,))
    for w,cc in ((20 if q==c else 13,(14,10,34,215)),(12 if q==c else 7,col)): d.line(pts,fill=cc,width=w*S,joint='curve')
    if q==c: x,y=pts[-1]; r=13*S; d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,255),outline=(14,10,34,255),width=3*S)
  la=la.resize((box[2]-box[0],box[3]-box[1]),Image.LANCZOS); im.paste(la,box[:2],la)
C={}
def over(k):
  if k not in C:
    c,n=k
    if c=='fin':
      L=[]
      for u,(q,p) in enumerate(CAR): col=OK if u==0 else WH; L+=[(p,F(60),232,322+u*84,col),(f'{TOT[q]} m',F(60),-848,322+u*84,col)]
      L+=[(t,F(60),None,786+u*72,WH) for u,t in enumerate(FIN)]; C[k]=txt(L,(200,300,880,752))
    else: C[k]=txt([('Demi-tour à fond.',F(72),None,292,WH),(dict(CAR)[c],F(104),None,384,WH),(f'{n} m',F(190),None,510,OK if n>=TOT[c] else WH)])
  return C[k]
SEQ=[(c,i) for c,_ in CAR for i in range(N)]+[('fin',i) for i in range(NF)]
def frame(q):
  c,i=q; im=Image.open(R+(f'8Z_citadine_{i:03d}.png' if c=='fin' else f'8F_{c}_{i:03d}.png')).convert('RGB'); o=over((c,0 if c=='fin' else m_at(c,i))); im.paste(o,(0,0),o)
  if c!='fin' and m_at(c,i)>1: trace(im,c,i)
  return im
if __name__=='__main__':
  print(TOT); 
  if sys.argv[1]!='tout':
    for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(R+f'k_{int(w):04d}.jpg')
  else:
    v=[];ev=[];g=[]
    for j,(c,i) in enumerate(SEQ):
      cut=j==0 or SEQ[j-1][0]!=c; t0=j/60
      if c=='fin':
        if cut: v+=[[t0,0]]; g+=[[t0,.35]]; ev+=[[t0+.1,'clic',.6]]
        continue
      if cut: v.append([max(0,t0-.001),v[-1][1] if v else 0]) if v else None; v.append([t0+.001,LG[c][-1][3]*.5]); g.append([t0,1.0]); ev.append([t0+.12,'frein',.8])
      if n0:=(m_at(c,i)==TOT[c] and i and m_at(c,i-1)<TOT[c]): ev.append([t0,'clic',.9])
    v.append([len(SEQ)/60,0]); json.dump(dict(v=v,moteur=g,vent=[[0,.35]],neige=[[0,1.0],[len(CAR)*N/60,1.0],[len(CAR)*N/60+.02,0]],ev=ev),open('/root/w/n40/p41.json','w')); D=len(SEQ)/60; print('duree',D)
    subprocess.run(['python3','son.py',f'{D:.4f}','/root/w/n40/m/a41.wav','/root/w/n40/p41.json'],check=True)
    out=f'/root/monteur/out/reel_{ID}_q.mp4'
    P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i','/root/w/n40/m/a41.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','18','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for q in SEQ: P.stdin.write(frame(q).tobytes())
    P.stdin.close(); P.wait()
    for x in('jeu','yt'): subprocess.run(['cp',out,out.replace('_q.mp4',f'_{x}.mp4')])
    print(out)
