import glob,sys
from PIL import Image; import numpy as np
for f in sorted(glob.glob('dx/v*_0.png')):
    a,b=[np.asarray(Image.open(x).convert('RGB')).astype(int) for x in (f,f.replace('_0','_1'))]; d=abs(a-b); print(f,'écart max',d.max(),'moyen %.5f'%d.mean(),'pixels touchés %.5f%%'%(100*(d.max(2)>0).mean()))
    if d.max(): ys,xs=np.where(d.max(2)>2); print('  zone',(xs.min(),xs.max(),ys.min(),ys.max()) if len(xs) else '')
