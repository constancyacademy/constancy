import os,sys,glob,numpy as np
from PIL import Image, ImageFilter
exec(open('/root/w/mi/night2.py').read().split('if __name__')[0].replace('def grade(im):','def grade(im,protect=None):').replace("k=1-float(","M=M*(1-protect) if protect is not None else M\n  k=1-float("))
src,plate,dst,pat=sys.argv[1:5]
os.makedirs(dst,exist_ok=True)
for f in sorted(glob.glob(src+'/'+pat)):
  b=os.path.basename(f); k,i=b.rsplit('_',1); pf=plate+'/'+k+'p_'+i if False else None
  pf=os.path.join(plate, b.replace(k+'_', k[:-1]+'p_' if k.endswith('b') else k+'p_',1))
  a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)/255
  p=np.asarray(Image.open(pf).convert('RGB')).astype(np.float32)/255
  d=np.abs(a-p).mean(2)
  cm=Image.fromarray((d>0.10).astype(np.uint8)*255)
  cm=cm.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9))
  sm=cm.resize((270,480),Image.BILINEAR).filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.MinFilter(11)).filter(ImageFilter.MaxFilter(3))
  cm=np.asarray(sm.resize((1080,1920),Image.BILINEAR).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)/255
  grade(Image.open(f),protect=cm).save(dst+'/'+b)
