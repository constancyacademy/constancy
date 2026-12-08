import sys,math,json; sys.path.insert(0,'/root/w/bn'); sys.path.insert(0,'/root/cap')
from lib import *
S=(140,28); P={'H':(151.08,34.79),'B':(128.54,34.14),'O':(138.54,15.08)}
K={'H':dict(th0=0.95,th1=1.38,d0=4.4,d1=3.6,h0=1.45,h1=1.05,ty=0.95,so=0.35,fov=52,dur=1.42),
   'B':dict(th0=1.38,th1=0.98,d0=4.6,d1=4.0,h0=0.75,h1=1.35,ty=0.85,so=0.45,fov=52,dur=1.42),
   'O':dict(th0=1.0,th1=1.4,d0=3.4,d1=4.2,h0=1.6,h1=1.0,ty=0.8,so=0.3,fov=52,dur=1.42)}
def orb(k,Kk):
  Q=P[k]; ux,uz=(Q[0]-S[0]),(Q[1]-S[1]); l=math.hypot(ux,uz); ux/=l; uz/=l
  return ("const W=window.__W();const g=W.carMesh;if(g)g.visible=false;const k=Math.min(1.3,Math.max(0,T/%f));const e=k<1?(k*(2-k)*0.35+k*0.65):(1+(k-1)*0.35);"
   "const th=(%f)+((%f)-(%f))*e,dd=(%f)+((%f)-(%f))*e,hh=(%f)+((%f)-(%f))*e;const ux=%f,uz=%f;const vx=ux*Math.cos(th)-uz*Math.sin(th),vz=ux*Math.sin(th)+uz*Math.cos(th);"
   "const cx=%f+dd*vx,cz=%f+dd*vz;const fx=-vx,fz=-vz;const rx=-fz,rz=fx;"
   "return {p:[cx,hh,cz],t:[%f+(%f)*rx,%f,%f+(%f)*rz],fov:%f};")%(Kk['dur'],Kk['th0'],Kk['th1'],Kk['th0'],Kk['d0'],Kk['d1'],Kk['d0'],Kk['h0'],Kk['h1'],Kk['h0'],ux,uz,Q[0],Q[1],Q[0],Kk['so'],Kk['ty'],Q[1],Kk['so'],Kk['fov'])
if __name__=="__main__":
  mode=sys.argv[1]; out=sys.argv[2]
  if len(sys.argv)>3:
    for k,v in json.loads(sys.argv[3]).items(): K[k].update(v)
  sh=[]
  if mode=="scout":
    for k in sys.argv[4]:
      for t in [0,0.7,1.42]: sh.append(mk("%s_%02d"%(k,int(t*10)),orb(k,K[k]),o=t))
    print(run(sh,out,w=540,h=960))
  else:
    which=sys.argv[4]; n=int(sys.argv[5])
    for k in which: sh.append(mk("P"+k,orb(k,K[k]),n=n,fps=60,pre=3))
    print(run(sh,out,w=1080,h=1920,wait=False,name="bn3_final_"+which))
