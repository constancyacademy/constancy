# env.py sortie : écarts avec / sans l'envers de la tôle, hors pluie et fumée (taches compactes seulement)
import sys,numpy as np
from PIL import Image,ImageDraw
E=('frein','arret','accel','virage'); N=9; W=230; H=int(W*960/540); im=Image.new('RGB',(N*W,4*H))
for j,e in enumerate(E):
  for i in range(N):
    try: a,b=[np.asarray(Image.open(f'/tmp/env_{e}_{i}_{x}.jpg').convert('RGB'),int) for x in 'as']
    except Exception: continue
    d=np.abs(a-b).max(2)>24; print(e,i,int(d.sum()),end=' | ')
    c=a.copy(); c[d]=(0,255,0); q=Image.fromarray(c.astype('uint8')).resize((W,H)); im.paste(q,(i*W,j*H))
  print()
im.save(sys.argv[1])
