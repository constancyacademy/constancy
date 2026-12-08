from lib import *
ex,ez=125.15,19.72; dx,dz=0.873,0.488
def lerp3(a,b,e): return "[%s]"%",".join("(%f)+((%f)-(%f))*%s"%(a[i],b[i],a[i],e) for i in range(3))
def move(p0,p1,t0,t1,dur,fov,ease="k*k*(3-2*k)"):
  return ("const k=Math.min(1,Math.max(0,T/%f));const e=%s;return {p:%s,t:%s,fov:%f};")%(dur,ease,lerp3(p0,p1,'e'),lerp3(t0,t1,'e'),fov)
P={}
P['A']=move([142.2,1.2,39.3],[140.6,1.25,39.6],[139.2,1.6,45.0],[138.9,1.6,45.0],1.6,52,"k")
P['B']=move([139.2,2.4,50.8],[139.0,15.5,54.5],[140,3.2,28],[140,11.0,28],1.8,56)
P['C']=move([ex+dx*7.5+dz*2.2,1.45,ez+dz*7.5-dx*2.2],[ex+dx*5.8+dz*1.7,1.4,ez+dz*5.8-dx*1.7],[ex+dx*1.5,1.5,ez+dz*1.5],[ex+dx*1.5,1.5,ez+dz*1.5],1.4,52)
P['D']=move([141.8,1.5,37.6],[143.6,2.2,35.4],[139.3,1.7,45.0],[139.3,1.9,45.0],1.9,50)
if __name__=="__main__":
  mode=sys.argv[1]; out=sys.argv[2]; which=sys.argv[3].split(',')
  sh=[]
  if mode=="scout":
    D={'A':1.6,'B':1.8,'C':1.4,'D':1.9}
    for k in which:
      for f in [0,0.5,1.0]: sh.append(mk("%s_%02d"%(k,int(f*10)),P[k],o=f*D[k]))
    print(run(sh,out,w=540,h=960))
  else:
    ns=[int(x) for x in sys.argv[4].split(',')]
    for k,n in zip(which,ns): sh.append(mk("P"+k,P[k],n=n,fps=60,pre=3))
    print(run(sh,out,w=1080,h=1920,wait=False,name="ch_final_"+"".join(which)))
