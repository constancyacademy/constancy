# Série « Jour de congé » (25.12) : bonshommes, panne, T-Rex au bonnet, Constancy City Givre
exec(open('/root/w/n24/nlib.py').read())
E_=os.environ.get
OFF="window.__EX=null;for(const k of ['__SUVR','__GIV','__REN'])if(window[k])window[k].visible=false;{const W9=window.__W();if(W9.P.dmgs)W9.P.dmgs.citadine=[];if(window.__DMG)window.__DMG.dirty=true;}window.__W().SNC.list.forEach(q=>{q.dead=0;});"
def D5(k,start,v0,wps,camb,n,ev,vt=11,extra="",keys="[]",wait=6000,pre=6,look=7):
  return DSHOT(k,"citadine",start,v0,wps,camb,n,vt=vt,wait=wait,every=ev,extra=OFF+extra,keys=keys,pre=pre,look=look)
T_=lambda p,t,f:"return {p:[%s],t:[%s],fov:%s};"%(p,t,f)
S={}
# ---------- 5 · bonshommes
CHASE=lambda b,l,h,a,al,ty,f:T_("c.x-vx*%s+rx*(%s),cy+%s,c.z-vz*%s+rz*(%s)"%(b,l,h,b,l),"c.x+vx*%s+rx*(%s),cy+%s,c.z+vz*%s+rz*(%s)"%(a,al,ty,a,al),f)
S["5A"]=lambda n,ev:D5("5A",(4.6,-328.5,PI),4,[[4.6,-500]],T_("c.x+1.25,1.25,c.z+6.6","c.x+2.9,1.45,c.z-16","43-1*T"),n,ev,vt=4.2)
S["5F"]=lambda n,ev:D5("5F",(5.6,-337.5,PI),2,[[5.6,-500]],T_("c.x+1.5,1.2+0.03*T,c.z+5.0","8.9,1.4,-345.7","40-1.5*T"),n,ev,vt=2)
S["5G"]=lambda n,ev:D5("5G",(34,5.6,PI/2),3,[[400,5.6]],T_("c.x-5.0,1.2+0.03*T,c.z+1.5","46.3,1.4,8.5-0.1*T","40-1.5*T"),n,ev,vt=3)
S["5B"]=lambda n,ev:D5("5B",(31,4.6,PI/2),4,[[400,4.6]],T_("c.x-6.2,1.2,c.z+1.25","c.x+15,1.45,c.z+2.8","43-1*T"),n,ev,vt=4.2)
S["5C"]=lambda n,ev:D5("5C",(58.4,-148,PI),9,[[58.6,-400]],T_("62.6-0.35*T,1.05,-173.2-0.25*T","65.7,1.45,-177.7","44"),n,ev)
S["5D"]=lambda n,ev:D5("5D",(-165.6,-41,PI),13,[[-164.5,-48],[-159.4,-61],[-158.8,-72],[-163,-90]],T_("-154.8,1.0,-56.2+0.3*T","-159.4,1.35,-66.5",54),n,ev,vt=14,look=5)
S["5E"]=lambda n,ev:D5("5E",(273,-320,PI),0,[[273,-400]],T_("284.6+0.5*T,1.0,-288.6","289.7,1.5,-289.7",46),n,ev,keys="[[0,99,0,0,1]]")
# ---------- 6 · panne (suv rouge du jeu, 4 feux orange)
SUV=lambda x,z,h:("{const W9=window.__W();if(!window.__SUVR){const m=W9.makeCar(Object.assign({},W9.CARS.find(q=>q.id==='suv'),{color:0xc23a2e}));W9.scene.add(m);const cv=document.createElement('canvas');cv.width=cv.height=64;const q=cv.getContext('2d'),g=q.createRadialGradient(32,32,1,32,32,31);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.3,'rgba(255,190,90,.9)');g.addColorStop(1,'rgba(255,120,0,0)');q.fillStyle=g;q.fillRect(0,0,64,64);const tx=new THREE.CanvasTexture(cv);m.__hz=[[0.9,2.35],[-0.9,2.35],[0.9,-2.35],[-0.9,-2.35]].map(([x,z])=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:tx,color:0xffa21a,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));s.scale.set(1.3,1.3,1);s.position.set(x,.85,z);m.add(s);return s;});window.__SUVR=m;}const m=window.__SUVR;m.__hid=1;delete m.visible;m.visible=true;if(!m.parent)W9.scene.add(m);m.position.set(%f,Math.max(0,W9.GH(%f,%f)),%f);m.rotation.set(0,%f,0);}"%(x,x,z,z,h))
HAZ="const m6=window.__SUVR;m6.__hz.forEach(s=>{s.visible=(T*1.35+0.15)%1<.5;});"
EX=lambda b:"window.__EX=()=>{if(!window.__T0)return;const W=window.__W(),T=(performance.now()-window.__T0)/1000;%s};"%b
PX,PZ=-6.2,30
S["6A"]=lambda n,ev:D5("6A",(-1.6,-4,0),14,[[-1.4,400]],T_("-4.2+0.08*T,0.75,41.6-0.35*T","-4.3,1.3,20","50"),n,ev,vt=15,extra=SUV(PX,PZ,0)+EX(HAZ))
S["6B"]=lambda n,ev:D5("6B",(-1.6,9,0),11,[[-1.4,400]],T_("-3.9,1.25,20.2","-3.4,1.0,40",56),n,ev,vt=11,extra=SUV(PX,PZ,0)+EX(HAZ),keys="[[%s,99,0,-1,0]]"%E_("KB","1.7"))
S["6C"]=lambda n,ev:D5("6C",(-1.6,32,0),0,[[-1.4,400]],T_("-3.7,1.2,42.5","-3.9,1.0,30","52"),n,ev,keys="[[0,99,0,0,1]]",
  extra=SUV(PX,PZ,0)+EX("m6=window.__SUVR;const u=Math.max(0,T-%s);m6.__hz.forEach(s=>{s.visible=T<%s-0.35&&(T*1.35+0.15)%%1<.5;});m6.position.z=30+2.6*u*u*(u<3?1:1);try{W.spinWheels(m6,5.2*u,0,1/60);}catch(e){}"%(E_("T6","0.9"),E_("T6","0.9"))).replace("m6=window.__SUVR;const u","const m6=window.__SUVR,u"))
DMGJ="{const W9=window.__W();W9.P.dmgs=W9.P.dmgs||{};W9.P.dmgs.citadine=[[1,0,.5,1.1],[1,.55,.35,1.0]];window.__DMG.dirty=true;}"
S["6D"]=lambda n,ev:D5("6D",(-1.6,32,0),0,[[-1.4,400]],T_("-4.6+0.15*T,1.35,38.4-0.12*T","-1.5,1.05,32.6","46"),n,ev,keys="[[0,99,0,0,1]]",extra=DMGJ,pre=int(E_("P6","90")))
# ---------- 7 · T-Rex du parc
XR,ZC=float(E_("XR","-23")),float(E_("ZC","-2606"))
RX=lambda z,roar="-99":"window.__rl=null;"+EX("const d=W.REX.d;if(!d)return;const R=d.g;d.esc=true;R.visible=true;if(!R.__fc){R.__fc=1;R.traverse(o=>{o.frustumCulled=false;});}if(!R.__em){R.__em=1;(R.userData.rexM||[]).forEach(m=>{m.emissive=new THREE.Color(0x8a7690);});}(R.userData.rexM||[]).forEach(m=>{m.emissiveIntensity=%s;});const z=%s,x=%f;R.position.set(x,W.GH(x,z)-0.15,z);R.rotation.y=%s;const now=performance.now()/1000;const L=W.REX.light;if(L){L.color.setHex(0xfff0d8);L.distance=95;const LP=window.__LP;if(LP)L.position.set(LP[0],LP[1],LP[2]);else L.position.set(W.G.car.x+3,W.GH(W.G.car.x,W.G.car.z)+9,W.G.car.z-4);L.intensity=(window.__LP&&window.__LP[3])||%s;}const rr=%s;d.roarU=rr>-9&&T>rr?window.__T0/1000+rr+4.6:0;if(window.__rl!=null&&T>window.__rl)W.rexStep(d,T-window.__rl);window.__rl=T;R.updateMatrixWorld(true);"%(E_("EM","0.3"),z,XR,E_("RY","0"),E_("LI","1.2"),roar))
def D7(k,z,camb,n,ev,roar="-99",keys="[[0,99,0,0,1]]",pre=6,cx=0):
  return D5(k,(XR+cx,ZC,PI),0,[[XR+cx,ZC-300]],"const gy=window.__W().GH(c.x,c.z);"+camb,n,ev,keys=keys,extra="window.__R7=1;window.__LP=null;"+RX(z,roar),wait=int(E_("W7","14000")),pre=pre)
S["7Z"]=lambda n,ev:D7("7Z","-2860+4*T",T_("c.x+38,gy+9,c.z-10","c.x,gy+9,c.z-40",60),n,ev)
S["7A"]=lambda n,ev:D7("7A",E_("ZA","-2645+6.5*T"),T_(E_("PA","c.x+1.6,gy+0.9,c.z+4.8"),E_("TA","c.x-0.3,gy+2.0,c.z-16"),54),n,ev,pre=int(E_("P7","120")))
S["7B"]=lambda n,ev:D7("7B","-2630",T_("c.x+2.6,gy+1.0,c.z+5","c.x,gy+3+13*Math.min(1,T/2.8)*Math.min(1,T/2.8)*(3-2*Math.min(1,T/2.8)),c.z-20",56),n,ev)
S["7E"]=lambda n,ev:D7("7E","-2632","const Hd=window.__W().REX.d.mi.getObjectByName('Head').getWorldPosition(new THREE.Vector3());window.__LP=[Hd.x+6,Hd.y+7,Hd.z+24,0.8];"+T_("Hd.x+7,Hd.y+6,Hd.z+19-2.5*T","Hd.x,Hd.y+2.2,Hd.z+3",48),n,ev,roar="-1.6")
S["7C"]=lambda n,ev:D7("7C","-2630","const Hd=window.__W().REX.d.mi.getObjectByName('Head').getWorldPosition(new THREE.Vector3());window.__LP=[Hd.x+12,Hd.y+3,Hd.z+26,0.42];"+T_("Hd.x+12-1.2*T,Hd.y+2.5,Hd.z+25-1.0*T","Hd.x,Hd.y+1.2,Hd.z+3",44),n,ev)
S["7D"]=lambda n,ev:D7("7D","-2632",T_("c.x+2.4,gy+1.3,c.z+7","c.x,gy+13,c.z-22",64),n,ev,roar="-0.6",keys="[[0,0.6,0,0,1],[0.6,99,0,-1,0]]")
# ---------- 8 · Constancy City Givre devant les chalets du port
GX,GZ=float(E_("GX","399.0")),float(E_("GZ","-146"))
GIV=("{const W9=window.__W();if(!window.__GIV){const m=W9.makeCar(W9.CARS.find(q=>q.id==='givre'));W9.scene.add(m);window.__GIV=m;}const m=window.__GIV;m.__hid=1;delete m.visible;m.visible=true;if(!m.parent)W9.scene.add(m);m.position.set(%f,Math.max(0,W9.GH(%f,%f)),%f);m.rotation.set(0,PI_,0);}".replace("PI_","Math.PI")%(GX,GX,GZ,GZ))
S["8A"]=lambda n,ev:D5("8A",(394.4,-88,PI),9,[[394.4,-400]],T_("c.x-5.6,cy+1.35,c.z+6.2","c.x+7.5,cy+1.7,c.z-7",56),n,ev,vt=9,wait=14000)
S["8B"]=lambda n,ev:D5("8B",(394.4,-122,PI),7,[[394.4,-400]],T_("c.x+3.0,cy+1.7,c.z+7.6","397.4,1.2,-150",50),n,ev,vt=8,wait=8000,extra=GIV,keys="[[1.0,99,0,0,1]]")
S["8C"]=lambda n,ev:D5("8C",(394.4,-134,PI),0,[[394.4,-400]],T_("%f-3.6-0.2*T,1.0+0.05*T,%f-5.6+0.9*T"%(GX,GZ),"%f,0.75,%f-0.8+0.35*T"%(GX+0.6,GZ),44),n,ev,wait=8000,extra=GIV,keys="[[0,99,0,0,1]]")
S["8D"]=lambda n,ev:DSHOT("8D","givre",(GX-1.5,GZ,PI),0.5,[[394.4,GZ-22],[394.4,-400]],T_("%f-5.6,1.0,%f-7.5"%(GX,GZ),"c.x,0.9,c.z",50),n,vt=16,wait=8000,every=ev,extra=OFF,pre=6)
REN8="{const W9=window.__W();if(!window.__REN){window.__REN=W9.renneMesh();W9.scene.add(window.__REN);}const r=window.__REN;r.position.set(397.4,Math.max(0,W9.GH(397.4,-133.4)),-133.4);r.rotation.y=Math.PI+0.5;r.visible=true;}"+EX("const hd=window.__REN.children.find(o=>o.type==='Group'&&o.position.y>1.8);if(hd){hd.rotation.y=0.25*Math.sin(T*1.6);}")
S["8E"]=lambda n,ev:D5("8E",(394.4,-134,PI),0,[[394.4,-400]],T_("391.6-0.1*T,1.35,-141.4-0.15*T","396,1.15,-133.6",46),n,ev,wait=8000,extra=REN8,keys="[[0,99,0,0,1]]")
if __name__=="__main__":
  run([S[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
