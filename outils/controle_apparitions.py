# apparitions compensées en mouvement : flot optique k-1 -> k, résidu par bloc 12 px (image 540), pic temporel isolé
import sys,glob,numpy as np,cv2
F=sorted(glob.glob(sys.argv[1])); th=float(sys.argv[2]) if len(sys.argv)>2 else 16
A=[cv2.resize(cv2.imread(f),(540,960),interpolation=cv2.INTER_AREA) for f in F]; g=[cv2.cvtColor(a,cv2.COLOR_BGR2GRAY) for a in A]
yy,xx=np.mgrid[0:960,0:540].astype(np.float32); R=[]
for k in range(1,len(A)):
  fl=cv2.calcOpticalFlowFarneback(g[k],g[k-1],None,0.5,4,21,3,5,1.1,0)
  w=cv2.remap(A[k-1],xx+fl[...,0],yy+fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
  d=np.abs(A[k].astype(np.float32)-w).mean(2); R.append(d.reshape(80,12,45,12).mean((1,3)))
R=np.array(R); out=[]
for k in range(len(R)):
  lo,hi=max(0,k-5),min(len(R),k+6); o=np.delete(R[lo:hi],k-lo,0); mx=np.percentile(o,80,axis=0)
  m=(R[k]>th)&(R[k]>2.2*mx+3)
  for y,x in zip(*np.where(m)): out.append((k+1,int(x*24+12),int(y*24+12),round(float(R[k][y,x]))))
from collections import defaultdict
D=defaultdict(list)
for o in out: D[o[0]].append(o[1:])
for k in sorted(D): print(k,len(D[k]),D[k][:6])
