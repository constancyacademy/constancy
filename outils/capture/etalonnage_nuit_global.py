import os,sys,glob,numpy as np
from PIL import Image
H,W=1920,1080
y=np.linspace(0,1,H)[:,None]
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
RAMP=(1-0.42*ss(0.45,0.85,y))[...,None]
def grade(im):
  a=np.asarray(im.convert('RGB')).astype(np.float32)/255
  r,g,b=a[...,0],a[...,1],a[...,2]
  mag=np.clip((np.minimum(r,b)-g)/0.25,0,1)          # rose/lilas, poids continu
  lum=(0.3*r+0.59*g+0.11*b)[...,None]
  a=a+(lum-a)*(0.35*mag)[...,None]                     # désature le rose
  a=a*RAMP
  return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
if __name__=='__main__':
  src,dst,pat=sys.argv[1:4]; os.makedirs(dst,exist_ok=True)
  for f in sorted(glob.glob(src+'/'+pat)): grade(Image.open(f)).save(dst+'/'+os.path.basename(f))
