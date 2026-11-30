import sys,os,json,math
sys.path.insert(0,'/root/cap')
exec(open('/root/cap/lib212.py').read())
DT=float(os.environ.get("DT","690"))
ZS=-169.6
X0=float(os.environ.get("X0","-215"))
PCAR=os.environ.get("PCAR","hyper")
# scooter du voleur = deux-roues du jeu (makeRide scooter, roues qui tournent) + pilote makeHuman (tenue du voleur de makeScooter) + sac vert
VEH=("{const W9=window.__W();if(!window.__TX2){const g=W9.makeCar({id:'trafic',color:0xffffff},{model:'car_taxi',keepPaint:true});W9.scene.add(g);window.__TX2=g;}"
 "if(!window.__PC){const g=W9.makeCar(W9.CARS.find(c=>c.id=='%s'));W9.scene.add(g);window.__PC=g;}"
 "W9.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__PC&&o!==window.__TX2&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});"
 "delete window.__TX2.visible;window.__TX2.visible=true;delete window.__PC.visible;window.__PC.visible=true;window.__lt=null;"
 "try{const H=W9.HYPE;H.on=false;H.done=true;if(H.im)Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}catch(e){}"
 "const G=W9.G;G.mode='play';G.fpv=false;if(G.onFoot){}W9.meMesh.visible=false;if(W9.G.car){} }")%PCAR
# R = temps de l'histoire · scooter à V0 puis freine à partir de TB · voiture derrière, écart GAP(R)
SIM=("const W7=window.__W();const R=T+(%%s);const V0=14,TB=%f,DEC=6.0,X0=%f,Z=%f;"
 "const s=Math.max(0,Math.min(R-TB,V0/DEC));const xs=X0-(V0*Math.min(R,TB)+V0*s-0.5*DEC*s*s);const vs=R<TB?V0:Math.max(0,V0-DEC*(R-TB));"
 "const gp=%s;const xp=xs+gp;const vp=Math.max(0,vs+(%s));"
 "const A=window.__TX2,B=window.__PC;A.position.set(xs,W7.GH(xs,Z),Z);A.rotation.order='YXZ';A.rotation.y=-Math.PI/2;"
 "B.position.set(xp,W7.GH(xp,Z),Z);B.rotation.order='YXZ';B.rotation.y=-Math.PI/2;"
 "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(A,vs,0,T-window.__lt);W7.spinWheels(B,vp,0,T-window.__lt);}window.__lt=T;"
 "const sx=xs,sy=A.position.y,px=xp,py=B.position.y;")
def sim(off,tb=99,gap="7",dgap="0"):
  return (SIM%(tb,X0,ZS,gap,dgap))%off
def L(p,t,fov=60): return "return {p:[%s,%s,%s],t:[%s,%s,%s],fov:%s};"%(tuple(p)+tuple(t)+(fov,))
def MKM(name,body,n=1,o=0,js="",wait=2500,pre=3,fps=30):
  s=shot(name,body,dayT=DT,n=n,toff=o,wait=wait,js=NO+NOPLANE+notraf+HIDELIGHTS+VEH+js); s["far"]=6000; s["pre"]=pre; s["fps"]=fps; return s
