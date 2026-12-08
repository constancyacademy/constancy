from lib import *
V=15.0
CARS=("{const W=window.__W();if(!window.__OC){window.__OC=[];for(const id of ['gt','citadine','suv','coupe']){const d=W.CARS.find(c=>c.id==id);if(!d)continue;const m=W.makeCar(d);W.scene.add(m);m.visible=false;window.__OC.push(m);}}}")
def ocars(specs):
  # specs: list of (idx, z0, v) cars at x=-3.6 heading +z
  s=""
  for i,z0,v in specs:
    s+=("{const m=window.__OC[%d];if(m){const z=(%f)+(%f)*T;m.visible=true;m.position.set(-3.6,W.GH(-3.6,z)+0.02,z);m.rotation.y=0;if(window.__lt2!=null&&T>window.__lt2){try{W.spinWheels(m,%f,0,T-window.__lt2);}catch(e){}}}}")%(i,z0,v,v)
  return s+"window.__lt2=T;"
P={}
# A : arrivée de face, passe tout près à ~1,5 s
Z0=118.0
P['A']=truck(3.6,Z0,0,-V)+("const zf=(%f)-15*T-5.25;const cz=(%f)-7*T;const k=Math.min(1,Math.max(0,(T-0.9)/0.9));"
  "return {p:[-0.9,1.05+0.25*T,cz],t:[3.6-0.6*k,2.3,Math.max(zf,cz+0.8)],fov:54};")%(Z0,Z0-17.25)
# B : drone derrière et au-dessus, voitures en face
Z1=40.0
P['B']=truck(3.6,Z1,0,-V)+("const zt=(%f)-15*T;"%Z1)+ocars([(0,Z1-38,13),(1,Z1-70,12),(2,Z1-102,14)])+"return {p:[4.6,13.5-1.6*T,zt+21-2*T],t:[2.4,1.2,zt-32],fov:56};"
# C : travelling de côté, 3/4 avant
Z2=-60.0
P['C']=truck(3.6,Z2,0,-V)+("const zt=(%f)-15*T;"%Z2)+"return {p:[-1.6,1.25,zt-8.5-1.2*T],t:[3.8,2.3,zt+1.5],fov:52};"
# D : fin, la caméra recule devant le camion et monte
Z3=-150.0
P['D']=truck(3.6,Z3,0,-V)+("const zt=(%f)-15*T;"%Z3)+"return {p:[2.4-0.8*T,1.3+1.3*T,zt-16.5],t:[3.4,2.2+0.25*T,zt],fov:54};"
if __name__=="__main__":
  mode=sys.argv[1]; out=sys.argv[2]; which=sys.argv[3]
  sh=[]
  if mode=="scout":
    for k in which:
      for t in [0,0.8,1.6]: sh.append(mk("%s_%02d"%(k,int(t*10)),P[k],o=t,extra=CARS))
    print(run(sh,out,w=540,h=960))
  else:
    ns=[int(x) for x in sys.argv[4].split(',')]
    for k,n in zip(which,ns): sh.append(mk("P"+k,P[k],n=n,fps=60,pre=3,extra=CARS))
    print(run(sh,out,w=1080,h=1920,wait=False,name="fp_final_"+which))
