import sys,os,json,math
sys.path.insert(0,'/root/cap')
exec(open('/root/cap/lib212.py').read())
AX,AZ=-353.94,-212.65
DX,DZ=1.0,0.0          # le long de la rue
LX,LZ=-DZ,DX           # vers la chaussée (+)
HME=math.atan2(DX,DZ)  # cap du joueur qui marche vers B
DT=float(os.environ.get("DT","690"))
def W(s,l): return (AX+DX*s+LX*l, AZ+DZ*s+LZ*l)
SB=6.0  # la porte du voisin
ARM="window.__ARMQ=null;window.__ARM=window.__ARMSET||[-1.3,0.35,-0.7,0];window.__BH=1.16;window.__BD=0.42;"
def SETUP(carry=1,pile=1,placed=2,ms=-2.0,ml=-1.9,mh=None,fwd=0.25,moto=0,stop=99,vs=SB+1.0,vl=-1.0):
  mh=HME if mh is None else mh
  mx,mz=W(ms,ml)
  js=("{const W6=window.__W(),G=W6.G,V=W6.VOIS;G.mode='play';G.fpv=false;if(!G.onFoot){G.car.v=0;G.entering=null;G.wantExit=false;W6.toggleCar();}G.doorClose=null;G.entering=null;W6.voisInit();"
   "const AX=%f,AZ=%f,DX=%f,DZ=%f,LX=%f,LZ=%f;const Wp=(s,l)=>[AX+DX*s+LX*l,AZ+DZ*s+LZ*l];"
   "const vp=Wp(%f,%f);V.man.visible=true;V.man.position.set(vp[0],W6.GH(vp[0],vp[1])+0.25,vp[1]);V.man.rotation.y=Math.atan2(-DX,-DZ)+0.5;W6.setClip(V.man,'Idle_Talking_Loop');"
   "V.boxes.forEach(b=>{b.visible=false;b.scale.setScalar(1);});let bi=0;"
   "const stack=(s0,l0,n)=>{for(let k=0;k<n;k++){const b=V.boxes[bi++];const p=Wp(s0+(k%%2)*0.62,l0);b.visible=true;b.position.set(p[0],W6.GH(p[0],p[1])+0.46+Math.floor(k/2)*0.42,p[1]);b.rotation.y=Math.atan2(DX,DZ)+(k*0.07-0.1);}};"
   "stack(-0.3,-0.75,%d);const row=(s0,l0,n)=>{for(let k=0;k<n;k++){const b=V.boxes[bi++];const p=Wp(s0+k*0.62,l0);b.visible=true;b.position.set(p[0],W6.GH(p[0],p[1])+0.46,p[1]);b.rotation.y=Math.atan2(DX,DZ)+(k*0.07-0.1);}};row(%f-0.9,-0.75,%d);"
   "window.__CB=null;if(%d){window.__CB=V.boxes[bi++];window.__CB.visible=true;}"
   "if(%d){if(!window.__MOTO){const m=W6.makeRide('moto');W6.scene.add(m);window.__MOTO=m;}const m=window.__MOTO;m.visible=true;const q=Wp(%f+2.2,-4.4);m.position.set(q[0],W6.GH(q[0],q[1])+0.25,q[1]);m.rotation.y=Math.atan2(-DX,-DZ);}else if(window.__MOTO){window.__MOTO.visible=false;}"
   "G.me.x=%f;G.me.z=%f;G.me.h=%f;G.me.v=0;W6.meMesh.visible=true;if(W6.P){W6.P.glowOverride=0.85;W6.applyMuscle(W6.meMesh);}"
   "try{const H=W6.HYPE;H.on=false;H.done=true;if(H.im)Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});(H.booms||[]).forEach(b=>{b.grp.visible=false;});}catch(e){}"
   +ARM+"window.__STOP=%f;"
   "window.__auto=(g)=>{if(window.__T0==null)return {fwd:0,side:0};const t=(performance.now()-window.__T0)/1000;return {fwd:(t<(window.__STOP||99)?%f:0),side:0};};}"
   )%(AX,AZ,DX,DZ,LX,LZ,vs,vl,pile,SB,placed,carry,moto,SB,mx,mz,mh,stop,fwd)
  return js
CARRYJS=("{const W6=window.__W(),me=W6.G.me;const u=W6.meMesh.userData;if(!u.jb){const f=n=>{let b=null;W6.meMesh.traverse(o=>{if(!b&&o.isBone&&o.name.toLowerCase()===n)b=o;});return b;};u.jb={aL:f('upperarm_l'),aR:f('upperarm_r'),fL:f('lowerarm_l'),fR:f('lowerarm_r')};}"
 "if(u.mixer&&!u.mixer.__p){u.mixer.__p=1;const o=u.mixer.update.bind(u.mixer);u.mixer.update=dt=>{const r=o(dt);try{const J=u.jb,P=window.__ARM;if(P&&window.__CB&&J.aL){const B=[J.aL,J.aR,J.fL,J.fR];if(window.__T0==null||!window.__ARMQ){J.aL.rotation.x+=P[0];J.aR.rotation.x+=P[0];J.aL.rotation.z+=P[1];J.aR.rotation.z-=P[1];J.fL.rotation.x+=P[2];J.fR.rotation.x+=P[2];J.aL.rotation.y+=(P[3]||0);J.aR.rotation.y-=(P[3]||0);if(window.__T0==null)window.__ARMQ=B.map(b=>b.quaternion.clone());}else{B.forEach((b,i)=>b.quaternion.copy(window.__ARMQ[i]));}}}catch(e){}return r;};}"
 "if(window.__CB){const h=me.h||0;window.__CB.position.set(me.x+Math.sin(h)*window.__BD,W6.GH(me.x,me.z)+window.__BH,me.z+Math.cos(h)*window.__BD);window.__CB.rotation.y=h;}}")
PRE="const W6=window.__W(),me=W6.G.me,my=W6.GH(me.x,me.z);const DX=%f,DZ=%f,LX=%f,LZ=%f;"%(DX,DZ,LX,LZ)
def R(a,l,h): # point relatif au joueur : a le long de la rue, l vers la chaussée, h hauteur
  return ("me.x+DX*(%s)+LX*(%s)"%(a,l),"my+(%s)"%h,"me.z+DZ*(%s)+LZ*(%s)"%(a,l))
def Wd(s,l,h):
  x,z=W(0,0); return ("%f+DX*(%s)+LX*(%s)"%(AX,s,l),"my+(%s)"%h,"%f+DZ*(%s)+LZ*(%s)"%(AZ,s,l))
def C(p,t,fov=60): return CARRYJS+PRE+lk(p,t,fov)
def MKD(name,body,setup,n=1,o=0,wait=2500,pre=3,fps=30):
  s=shot(name,body,dayT=DT,n=n,toff=o,wait=wait,js=NO+NOPLANE+notraf+HIDELIGHTS+setup)
  s["far"]=6000; s["pre"]=pre; s["fps"]=fps; return s
