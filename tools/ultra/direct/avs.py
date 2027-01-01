# avs.py sortie [états] : écart avec / sans les passages de roue, zones changées en vert sur l'image sans la pièce, nombre de points
import sys, glob
import numpy as np
from PIL import Image
E=sys.argv[2].split(',') if len(sys.argv)>2 else ['arret','accel','virage','frein']; N=len(glob.glob(f'/tmp/avs_{E[0]}_*_a.jpg')); w,h=Image.open(f'/tmp/avs_{E[0]}_0_a.jpg').size; c=int(h*.27),int(h*.75); H=c[1]-c[0]
for e in E:
  im=Image.new('RGB',(w*N//2*1,H*2//2*2)) if 0 else Image.new('RGB',(N*w//2,H))
  for i in range(N):
    a,s=[np.asarray(Image.open(f'/tmp/avs_{e}_{i}_{k}.jpg')).astype(int) for k in 'as']; d=abs(a-s).max(2)>24; print(e,i,int(d.sum()),end=' | ')
    im.paste(Image.fromarray(a[c[0]:c[1]].astype('uint8')).resize((w//2,H//2)),(i*w//2,0)); q=s.copy(); q[d]=(0,255,0); im.paste(Image.fromarray(q[c[0]:c[1]].astype('uint8')).resize((w//2,H//2)),(i*w//2,H//2))
  print(); im.save(sys.argv[1].replace('.','_'+e+'.'))
