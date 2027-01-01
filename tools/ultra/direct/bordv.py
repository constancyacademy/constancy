import sys
import numpy as np
from PIL import Image
e=sys.argv[1]; im=Image.new('RGB',(8*250,2*300))
for a in range(8):
  A,S=[np.asarray(Image.open(f'/tmp/bord_{e}_{a}_{k}.jpg')).astype(int) for k in 'as']; h,w,_=A.shape; d=abs(A-S).max(2)>24; print(a,int(d.sum()),end=' | '); q=S.copy(); q[d]=(0,255,0); y=int(h*.30); H=int(w*1.2)
  for j,x in enumerate((A,q)): im.paste(Image.fromarray(x[y:y+H].astype('uint8')).resize((250,300)),(a*250,j*300))
im.save(sys.argv[2])
