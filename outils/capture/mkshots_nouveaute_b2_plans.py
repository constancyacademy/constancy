from lib import *
# nouveaute_b2 : plan 2 où le camion AVANCE, plan 3 travelling arrière -> cabine, plan 4 rallongé
CARS=("{const W=window.__W();if(!window.__OC){window.__OC=[];for(const id of ['gt','citadine','suv','coupe']){const d=W.CARS.find(c=>c.id==id);if(!d)continue;const m=W.makeCar(d);W.scene.add(m);m.visible=false;window.__OC.push(m);}}}")
def ocars(specs):
  s=""
  for i,z0,v in specs:
    s+=("{const m=window.__OC[%d];if(m){const z=(%f)+(%f)*T;m.visible=true;m.position.set(-3.6,W.GH(-3.6,z)+0.02,z);m.rotation.y=0;if(window.__lt2!=null&&T>window.__lt2){try{W.spinWheels(m,%f,0,T-window.__lt2);}catch(e){}}}}")%(i,z0,v,v)
  return s+"window.__lt2=T;"
P={}
Z1=40.0
OC=ocars([(0,Z1-40,13),(1,Z1-75,12),(2,Z1-110,14)])
# Ba : drone derrière, plus bas, regard plongeant : le sol défile, le camion prend de l'avance
P['Ba']=truck(3.6,Z1,0,-18)+("const zt=(%f)-18*T;"%Z1)+OC+"return {p:[4.4,7.5-0.8*T,zt+11.5+5*T],t:[3.5,0.0,zt-14],fov:58};"
# Bb : drone de côté qui se fait doubler : le camion entre de 3/4 arrière et file vers les arches
P['Bb']=truck(3.6,Z1,0,-18)+("const zt=(%f)-18*T;const cz=(%f)+3-11*T;"%(Z1,Z1))+OC+"return {p:[-5.5,6.0,cz],t:[2.6,0.6,cz-22],fov:60};"
# Bc : drone bas derrière, travelling avant plus rapide que lui au début (on le rattrape)
P['Bc']=truck(3.6,Z1,0,-18)+("const zt=(%f)-18*T;"%Z1)+OC+"return {p:[3.0,5.0+1.5*T,zt+16-5*T],t:[3.6,1.2,zt-10],fov:58};"
# C : travelling le long du flanc, de l'arrière vers la cabine
Z2=-60.0
for k,(x,h,rel) in {'Ca':(-1.3,1.7,11.0),'Cb':(-1.8,2.3,11.5)}.items():
  P[k]=truck(3.6,Z2,0,-15)+("const zt=(%f)-15*T;const cz=zt+6.2-(%f)*T;"%(Z2,rel))+"return {p:[%f,%f,cz],t:[3.6,1.9,cz-3.2],fov:58};"%(x,h)

for k,(x,h,rel,ah,fov,st) in {'Cc':(-4.5,2.0,12.0,5.0,52,7.0),'Cd':(-6.0,2.6,12.0,6.0,50,7.0),'Ce':(-5.2,1.4,12.5,4.5,54,7.5)}.items():
  P[k]=truck(3.6,Z2,0,-15)+("const zt=(%f)-15*T;const cz=zt+(%f)-(%f)*T;"%(Z2,st,rel))+"return {p:[%f,%f,cz],t:[3.6,1.9,cz-(%f)],fov:%f};"%(x,h,ah,fov)

for k,(x,h,fov) in {'Cf':(-2.6,2.8,56),'Cg':(-3.6,3.6,52)}.items():
  P[k]=truck(3.6,Z2,0,-15)+("const zt=(%f)-15*T;"%Z2)+"return {p:[%f,%f,zt+10-14.4*T],t:[3.6,1.8,zt+4-10*T],fov:%f};"%(x,h,fov)

P['Ch']=truck(3.6,Z2,0,-15)+("const zt=(%f)-15*T;"%Z2)+"return {p:[-7.5,4.0,zt+16-15*T],t:[3.6,1.6,zt+3-10*T],fov:50};"
P['Ci']=truck(3.6,Z2,0,-15)+("const zt=(%f)-15*T;"%Z2)+"return {p:[-6.0,3.0,zt+13-13*T],t:[3.6,1.6,zt+3-10*T],fov:54};"

for k,(Z,x,h) in {'Cj':(-100.0,-7.0,4.0),'Ck':(-20.0,-7.0,4.0)}.items():
  P[k]=truck(3.6,Z,0,-15)+("const zt=(%f)-15*T;"%Z)+"return {p:[%f,%f,zt+16-12*T],t:[3.6,1.6,zt+2-6*T],fov:50};"%(x,h)
# D : fin identique au b1 (même caméra), filmée 0,25 s plus tôt
Z3=-150.0
P['D']=truck(3.6,Z3,0,-15)+("const zt=(%f)-15*T;"%Z3)+"return {p:[2.4-0.8*T,1.3+1.3*T,zt-16.5],t:[3.4,2.2+0.25*T,zt],fov:54};"
if __name__=="__main__":
  mode=sys.argv[1];TS=[float(x) for x in os.environ.get("TS","0,0.5,1.0").split(",")]; out=sys.argv[2]; which=sys.argv[3].split(',')
  sh=[]
  if mode=="scout":
    for k in which:
      for t in TS: sh.append(mk("%s_%02d"%(k,int(t*100)),P[k],o=t,extra=CARS))
    print(run(sh,out,w=1080,h=1920))
  else:
    ns=[int(x) for x in sys.argv[4].split(',')]
    offs=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [0]*len(which)
    for k,n,o in zip(which,ns,offs): sh.append(mk("P"+k,P[k],n=n,o=o,fps=60,pre=3,extra=CARS))
    print(run(sh,out,w=1080,h=1920,wait=False,name="fp2_final_"+"".join(which)))
