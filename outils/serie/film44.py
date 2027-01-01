# 02.01 · 7h : montage « Voilà pourquoi ils reculaient. » · python3 film44.py 0,75,… (essais) | tout · OUV=A2 : autre ouverture · SANSADR=1
import json,subprocess,sys,os
import numpy as np
from PIL import Image
sys.argv,_a=['x','0'],sys.argv
exec(open('/root/rushes/outils/serie/film42.py').read().split("LX=dict")[0].split("KS=[")[0]); exec("F_={}"+open('/root/rushes/outils/serie/film42.py').read().split("F_={}")[1].split("def cache")[0].rsplit("\ndef ",0)[0].split("\nC_")[0])
sys.argv=_a
R='/root/w/t44/f/'; ID=os.environ.get('ID','retourrex_b2'); OUV=os.environ.get('OUV','A')
PL=[(OUV,2,158,"Voilà pourquoi\nils reculaient."),('B',4,135,"J’ai reculé."),('C',2,158,"Il m’a vu."),('D',6,181,"Il m’a enjambé."),('E',4,289,"Maintenant,\non le suit tous.")]
SEQ=[(k,i,t,j) for j,(k,a,b,t) in enumerate(PL) for i in range(a,b)]; D=len(SEQ)/60
DEB=[next(n for n,q in enumerate(SEQ) if q[3]==j)/60 for j in range(len(PL))]+[D]
CC={}
def over(t,adr):
  if (t,adr) not in CC:
    l=t.split('\n'); y=(420 if 'enjamb' in t else 1060 if len(l)==1 else 1020 if t[0]=='V' else 940); L=[(x,F(66),None,y+80*n,WH) for n,x in enumerate(l)]
    if adr: L+=[('constancy.fr',F(66),None,1120,OK)]
    CC[(t,adr)]=txt(L)
  return CC[(t,adr)]
def frame(q):
  k,i,t,j=q; im=Image.open(R+f'{k}_{i:03d}.png').convert('RGB'); a=dict((z[0],z[1]) for z in PL)[k]
  if k=='D': im=im.crop((100,110,1080,1852)).resize((1080,1920),Image.LANCZOS)   # bord gauche coupé : bout de patte seul, illisible
  if k=='C': # reflets dorés de la tour : hautes lumières adoucies, teinte gardée
    A=np.asarray(im).astype(np.float32); Y=A@np.array([.299,.587,.114],np.float32); f=np.where(Y>185,(185+(Y-185)*.5)/np.maximum(Y,1),1.)[...,None]; im=Image.fromarray((A*f).clip(0,255).astype(np.uint8))
  if j and i-a<5: return im
  o=over(t,j==len(PL)-1 and i-a>=100 and not os.environ.get('SANSADR')); im.paste(o,(0,0),o); return im
if __name__=='__main__':
  print(DEB)
  if sys.argv[1]!='tout':
    for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(f'/root/w/t44/k_{int(w):04d}.jpg')
  else:
    a,b,c,d,e,z=DEB; pas=lambda t0,t1,g: [[t0+.15+k*.72,'geant',min(1.2,g+.06*k)] for k in range(int((t1-t0-.1)/.72)+1) if t0+.15+k*.72<t1-.05]
    ev=pas(a,b,.75)+pas(b,c,.85)+pas(c,c+1,.9)+[[d+.75,'geant',1.2],[d+.83,'pouf',.6],[e-.12,'geant',1.0]]+pas(e,z,.55)+[[a+.3,'klaxon',.7,-.3],[a+.9,'pouf',.7,-.3],[a+1.5,'klaxon',.5,.2],[c+1.7,'rex',.9],[e+1.2,'klaxon',.35,-.3]]
    json.dump(dict(v=[[0,0],[b-.02,0],[b,5],[c-.02,8],[c,0],[e-.02,0],[e,7],[z,7]],moteur=[[0,.35],[b-.02,.35],[b,.9],[c-.02,1.0],[c,.3],[e-.02,.3],[e,.75],[z,.75]],vent=[[0,.35],[c,.5],[e,.35],[z,.35]],neige=[[0,0],[b-.02,0],[b,.9],[c-.02,.9],[c,0],[e-.02,0],[e,.8],[z,.8]],ev=ev),open('/root/w/t44/p44.json','w'))
    subprocess.run(['python3','/root/rushes/outils/serie/son.py',f'{D:.4f}','/root/w/t44/a44.wav','/root/w/t44/p44.json'],check=True)
    out=f'/root/monteur/out/reel_{ID}_q.mp4'
    P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-i','/root/w/t44/a44.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','18','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as X:
      for k in range(0,len(SEQ),24):
        for im in X.map(frame,SEQ[k:k+24]): P.stdin.write(im.tobytes())
    P.stdin.close(); P.wait()
    for x in('jeu','yt'): subprocess.run(['cp',out,out.replace('_q.mp4',f'_{x}.mp4')])
    print(out,D)
