def CARU(x0,v,z,ry="Math.PI/2"):
  return ("const W7=window.__W();const g=window.__SUVG;const cx=(%s)+(%s)*UU,cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;")%(x0,v,z,ry,abs(v))
def UU(t0): return "const UU=U+%s;"%t0
# caméra qui suit à 14 m/s puis freine après UU 1.9 (jusqu'à 3 m/s)
CAMX="const _a=1.9,_d=1.6;let px;if(UU<_a){px=-52+14*UU+0.8;}else{const q=Math.min(UU-_a,_d);px=-52+14*_a+0.8+14*q-(11/(2*_d))*q*q+(UU-_a>_d?3*(UU-_a-_d):0);}"
def mont(d,out):
  from PIL import Image,ImageDraw
  import glob,os
  fs=sorted(f for f in glob.glob(d+'/*_000.png') if not os.path.basename(f).startswith('xs'))
  W=270;H=480; im=Image.new('RGB',(W*len(fs),H+20),'white'); dr=ImageDraw.Draw(im)
  for i,f in enumerate(fs):
    im.paste(Image.open(f).convert('RGB').resize((W,H)),(i*W,20)); dr.text((i*W+4,4),os.path.basename(f)[:-8],fill='black')
  im.save(out)
