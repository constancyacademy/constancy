# image isolée : une zone qui diffère de la précédente ET de la suivante, alors que celles-ci se ressemblent
import sys,glob,numpy as np
from PIL import Image
F=sorted(glob.glob(sys.argv[1]+'/*.jpg')); A=[np.asarray(Image.open(f).convert('L').resize((135,240),Image.BOX),float) for f in F]; R=[]
for i in range(1,len(A)-1):
    a,b,c=A[i-1],A[i],A[i+1]; d=np.minimum(abs(b-a),abs(b-c))-abs(a-c); g=d[:240,:132].reshape(20,12,11,12).mean((1,3)); k=np.unravel_index(g.argmax(),g.shape); R.append((round(float(g.max()),1),i,int(k[1]*48+24),int(k[0]*48+24)))
print(len(F),'images · plus isolées (force, image, x, y) :',sorted(R,reverse=True)[:8]); print('médiane',np.median([r[0] for r in R]))
