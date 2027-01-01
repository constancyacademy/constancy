import glob,numpy as np
from PIL import Image
L=lambda f:np.asarray(Image.open(f).convert('RGB')).astype(int)
A=[L(f) for f in sorted(glob.glob('dx/mv*_0.png'))];B=[L(f) for f in sorted(glob.glob('dx/mv*_1.png'))]
for i in range(len(A)):
    d=abs(A[i]-B[i]).max(2); s=''
    if i: s=' mouvement sans %.3f avec %.3f'%(abs(A[i]-A[i-1]).mean(),abs(B[i]-B[i-1]).mean())
    h,w=d.shape; k=d[:h//8*8,:w//8*8].reshape(h//8,8,w//8,8).mean((1,3)); print(i,'>8:',(d>8).sum(),'>32:',(d>32).sum(),'tache 8x8 max %.1f'%k.max(),s)
