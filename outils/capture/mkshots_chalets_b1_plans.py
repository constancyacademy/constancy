from lib import *
ex,ez=125.15,19.72; dx,dz=0.873,0.488
def lerp3(a,b,e): return "[%s]"%",".join("(%f)+((%f)-(%f))*%s"%(a[i],b[i],a[i],e) for i in range(3))
def move(p0,p1,t0,t1,dur,fov,ease="k*k*(3-2*k)"):
  return ("const k=Math.min(1,Math.max(0,T/%f));const e=%s;return {p:%s,t:%s,fov:%f};")%(dur,ease,lerp3(p0,p1,'e'),lerp3(t0,t1,'e'),fov)
P={}
P['A']=move([135.5,1.25,40.0],[137.0,1.3,39.7],[139.6,1.5,43.0],[139.7,1.5,43.4],1.5,52,"k")
P['B']=move([159.602144,1.0,37.987791],[167.621202,12.0,42.073705],[140,1.5,28],[140,11.5,28],1.95,58)
P['C']=move([ex+dx*7.5+dz*2.2,1.45,ez+dz*7.5-dx*2.2],[ex+dx*5.8+dz*1.7,1.4,ez+dz*5.8-dx*1.7],[ex+dx*1.5,1.5,ez+dz*1.5],[ex+dx*1.5,1.5,ez+dz*1.5],1.4,52)
P['D']=move([137.3,1.4,39.6],[134.8,2.2,38.7],[139.6,1.6,43.6],[139.6,1.9,43.8],1.5,52)
if __name__=="__main__":
  mode=sys.argv[1]; out=sys.argv[2]; which=sys.argv[3].split(',')
  sh=[]
  if mode=="scout":
    D={'A':1.5,'B':1.95,'C':1.5,'D':1.5}
    for k in which:
      for f in [0,0.5,1.0]: sh.append(mk("%s_%02d"%(k,int(f*10)),P[k],o=f*D[k]))
    print(run(sh,out,w=1080,h=1920))
  else:
    ns=[int(x) for x in sys.argv[4].split(',')]
    for k,n in zip(which,ns): sh.append(mk("P"+k,P[k],n=n,fps=60,pre=20))
    print(run(sh,out,w=1080,h=1920,wait=False,name="ch_final_"+"".join(which)))
