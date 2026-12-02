import os
import numpy as np, sys, glob, os
from PIL import Image, ImageFilter
def grade(im):
  a=np.asarray(im.convert('RGB')).astype(np.float32)/255
  mx=a.max(2); mn=a.min(2); s=(mx-mn)/(mx+1e-6)
  r,g,b=a[...,0],a[...,1],a[...,2]
  pink=(b>g*1.18)&(r>=b*0.95)
  m=(pink&(s<0.48)).astype(np.float32)*np.clip((mx-0.6)/0.15,0,1)*np.clip((0.48-s)/0.06,0,1)
  M=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(int(os.environ.get("GB","3"))))).astype(np.float32)/255
  k=1-float(os.environ.get("GK","0.60"))*M
  out=a*k[...,None]
  # ton plus froid dans le sombre
  out[...,2]=np.minimum(1,out[...,2]*(1+0.10*M))
  return Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8))
if __name__=='__main__':
  src,dst,pat=sys.argv[1],sys.argv[2],sys.argv[3]
  os.makedirs(dst,exist_ok=True)
  for f in sorted(glob.glob(src+'/'+pat)): grade(Image.open(f)).save(dst+'/'+os.path.basename(f))
