# 03.01 · 17h : « Il pleut des caddies » (situation étrange 3) · montage, chocs calés sur les instants calculés d'ep47
# python3 film47.py 0,75,… (essais) | tout      OUV=B : commence devant la voiture
import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from marges import verifier
W,H=1080,1920; R='/root/w/t47/f3/'; FN='/tmp/fnt/inter600.ttf'; ID=os.environ.get('ID','caddies_b1'); OUV=os.environ.get('OUV','A')
import random; t_=open('ep47.py').read(); t_=t_[t_.index('random.seed(47)'):]; i_=t_.index('# A :'); exec(t_[:i_]); exec('\n'.join(l for l in t_[i_:].split('\n') if l[:3] in('OA=','OB_','OC=','OD=','_r=','OD+')))  # mêmes chutes que le tournage
CH={'A':OA,'B':OB_,'C':OC,'D':OD}; W,H=1080,1920
PL=[('C',52,204),('A',0,210),('B',0,238),('D',0,343)] if OUV=='A' else [('B',0,238),('C',52,204),('A',0,210),('D',0,343)]
SEQ=[(c,i) for c,a,b in PL for i in range(a,b)]
WH=(255,255,255,255); C={}
def txt(L):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=im.copy(); a=ImageDraw.Draw(sh); b=ImageDraw.Draw(im)
  for t,f,y in L:
    x=(W-b.textlength(t,font=f))/2; s=max(2,f.size//40); a.text((x,y+3),t,font=f,fill=(0,0,0,255),stroke_width=s+4,stroke_fill=(0,0,0,255)); b.text((x,y),t,font=f,fill=WH,stroke_width=s,stroke_fill=(20,20,34,235))
  verifier(im,L[0][0]); sh=sh.resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(2.2)).resize((W,H)); return Image.alpha_composite(sh,im)
F=ImageFont.truetype(FN,int(os.environ.get('TT','68')))
def frame(q):
  c,i=q; im=Image.open(R+f'{c}_{i:03d}.png').convert('RGB'); k='Il pleut des caddies' if c!='D' or i<150 else 'Ils tombent de très haut'
  if k not in C: C[k]=txt([(k,F,300)] if c!='D' or i<150 else [('Ils tombent',F,300),('de très haut',F,380)])
  o=C[k]; im.paste(o,(0,0),o); return im
if __name__=='__main__':
  D=len(SEQ)/60; print(len(SEQ),D,'s')
  if sys.argv[1]!='tout':
    for w in sys.argv[1].split(','): frame(SEQ[int(w)]).resize((360,640)).save(f'/root/w/t47/k_{OUV}{int(w):04d}.jpg')
  else:
    v=[];g=[];ev=[];vent=[];t0=0
    for c,a,b in PL:
      sp={'A':32,'B':32,'C':14,'D':28}[c]; v+=[[t0+.002,sp]]; g+=[[t0+.002,{'A':.55,'B':.6,'C':.12,'D':.5}[c]]]; vent+=[[t0+.002,1.0 if c=='C' else .4]]
      if c=='D': v+=[[t0+.55,28],[t0+1.5,0]]; g+=[[t0+1.5,.25]]; ev+=[[t0+.6,'frein',.8]]
      if c=='C': vent+=[[t0+2.3,1.0],[t0+2.5,.4]]
      n=0
      for o in sorted(CH[c],key=lambda o:o[3]):
        u=o[3]-(a+1)/60
        if 0<=u<(b-a)/60-.05: pr=n==0 or abs(o[1]-58.5)<4.5 and n<5; ev+=[[t0+u,'accroc',1.0 if pr else .45]]+([[t0+u,'pouf',.8],[t0+u+.55,'accroc',.5]] if pr else []); n+=1
      t0+=(b-a)/60
    v+=[[D,0]]; g+=[[D,.1]]; ev.sort()
    json.dump(dict(v=v,moteur=g,vent=vent+[[D,.5]],neige=[[0,.7],[D,.6]],ev=ev),open('/root/w/t47/p47.json','w'))
    subprocess.run(['python3','son.py',f'{D:.4f}','/root/w/t47/a47.wav','/root/w/t47/p47.json'],check=True)
    out=f'/root/monteur/out/reel_{ID}_q.mp4'
    X_=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i','/root/w/t47/a47.wav','-t',f'{D:.4f}','-c:v','libx264','-preset','medium','-crf','19','-maxrate','11M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(3) as X:
      for k in range(0,len(SEQ),24):
        for im in X.map(frame,SEQ[k:k+24]): X_.stdin.write(im.tobytes())
    X_.stdin.close(); X_.wait(); [subprocess.run(['cp',out,out.replace('_q.mp4',f'_{x}.mp4')]) for x in('jeu','yt')]; print(out,D)
