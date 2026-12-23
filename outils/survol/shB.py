import re
from PIL import Image
F='/root/w/n24/'
yo=eval(re.search(r'YO=(\{.*?\})',open(F+'hvm3.py').read()).group(1)); d=eval(open(F+'pl3.py').read())
import os,sys
for k,(w,h,n) in {'16x9':(480,270,5),'2x3':(240,360,10)}.items():
  L=[]
  for p,a,b in d[k]:
    for i in ([a,b-1] if 'feu' not in p else [a,(a+b)//2,b-1]):
      f=F+'%s_%03d.png'%(p,i)
      if not os.path.exists(f): continue
      im=Image.open(f).convert('RGB'); W,H=(1920,1080) if k=='16x9' else (1080,1620)
      if im.size!=(W,H): t=yo.get(p.split('/')[-1],270) if k=='16x9' else 0; im=im.crop(((im.width-W)//2,t,(im.width-W)//2+W,t+H))
      L.append(im.resize((w,h)))
  S=Image.new('RGB',(w*n,h*((len(L)+n-1)//n)))
  for i,im in enumerate(L): S.paste(im,(i%n*w,i//n*h))
  S.save('/tmp/s_%s.jpg'%k)
