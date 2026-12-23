# repère les à-coups : différence image à image, pics anormaux
import glob,sys
import numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as P
def one(s):
  f=sorted(glob.glob(f'/root/w/n24/F3/{s}_*.png')); a=[np.asarray(Image.open(p).convert('L').reduce(8),dtype=np.int16) for p in f]
  d=[float(np.abs(a[i]-a[i-1]).mean()) for i in range(1,len(a))]; m=float(np.median(d)); return s,len(f),round(m,2),[(i+1,round(x,2)) for i,x in enumerate(d) if x>1.8*m]
if __name__=='__main__':
  with P(2) as p:
    for r in p.map(one,sys.argv[1:]): print(*r)
