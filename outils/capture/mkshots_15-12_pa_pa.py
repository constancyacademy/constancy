exec(open('/root/w/js/jk.py').read())
# parachute posé image par image (closed form) : perso + voile du jeu, mains sur les suspentes (cineIKs), ombre de sol cachée
PSETUP=open("/root/w/ik.js").read().replace("\n","")+"""{const W7=window.__W(),g=W7.G;g.mode='play';g.fpv=false;g.entering=null;g.para=null;g.ghost=null;if(!g.onFoot){try{W7.toggleCar();}catch(e){}g.onFoot=true;g.ride={kind:'none'};}
g.me.x=-3;g.me.z=0;g.me.v=0;window.__auto=(q)=>({fwd:0,side:0});try{W7.P.glowOverride=1;W7.applyMuscle(W7.meMesh);}catch(e){}window.__J=null;if(window.__JK)window.__JK.visible=false;
if(!W7.paraMesh){const m=W7.makeRide('avion');W7.scene.add(m);const c=g.car,ox=c.x,oz=c.z;window.__PL=m;window.__PC0=W7.carMesh;window.__SETCM(m);g.ride={kind:'avion'};c.alt=200;try{W7.startParachute();}catch(e){console.log('LOG para '+e.message);}g.para=null;g.ghost=null;window.__SETCM(window.__PC0);c.alt=0;c.x=ox;c.z=oz;g.ride={kind:'none'};g.onFoot=true;g.me.x=-3;g.me.z=0;}
if(window.__PL)window.__PL.visible=false;W7.paraMesh.visible=true;
window.__PRE=function(){const W=window.__W(),Q=window.__Q;if(!Q||!Q.on)return;const h=W.meMesh,pm=W.paraMesh,r=h.userData.rig;
 h.visible=true;h.rotation.order='YXZ';h.position.set(Q.x,Q.y,Q.z);h.rotation.set(Q.lean,Q.h,Q.bank);
 if(!window.__BP){W.setClip(h,null);W.setClip(h,'Idle_Loop',1,0);h.userData.mixer.setTime(0.2);window.__BP=h.userData.binds.map(([b])=>[b,b.quaternion.clone(),b.position.clone()]);}window.__BP.forEach(([b,q,p])=>{b.quaternion.copy(q);b.position.copy(p);});
 h.children.forEach(o=>{if(o.isMesh)o.visible=false;});h.updateMatrixWorld(true);
 const ax=new THREE.Vector3(Math.cos(Q.h),0,-Math.sin(Q.h));const rot=(k,a)=>{const b=r[k]&&r[k].b;if(!b)return;const qw=new THREE.Quaternion(),qp=new THREE.Quaternion();b.getWorldQuaternion(qw);b.parent.getWorldQuaternion(qp);qw.premultiply(new THREE.Quaternion().setFromAxisAngle(ax,a));b.quaternion.copy(qp.invert().multiply(qw));b.updateMatrixWorld(true);};
 rot('thighL',-0.55+0.10*Math.sin(Q.t*3.1));rot('thighR',-0.38+0.10*Math.sin(Q.t*3.1+1.7));rot('calfL',0.62);rot('calfR',0.5);
 pm.visible=Q.op>0;const sc=0.2+Q.op*0.8;pm.scale.setScalar(sc);pm.rotation.order='YXZ';pm.rotation.set(Math.sin(Q.t*1.3)*0.05+Q.dive*0.32,Q.h,Q.bank*1.6+Math.sin(Q.t*0.9)*0.06);pm.position.set(Q.x,Q.y+2.05+4.15*sc,Q.z);
 (pm.userData.cells||[]).forEach((c,i)=>{c.scale.y=1+Math.sin(Q.t*(9+Q.dive*8)+i*0.9)*(0.05+Q.dive*0.1);});pm.updateMatrixWorld(true);
 const R=pm.userData.riser,v=new THREE.Vector3(),u=new THREE.Vector3(),a=new THREE.Vector3();R.L.getWorldPosition(v);R.R.getWorldPosition(u);{const m0=v.clone().add(u).multiplyScalar(0.5);const tg0=new THREE.Vector3(0,2.36,0.04).applyQuaternion(h.quaternion).add(h.position);pm.position.add(tg0.sub(m0));pm.updateMatrixWorld(true);R.L.getWorldPosition(v);R.R.getWorldPosition(u);}r.upL.b.getWorldPosition(a);const mid=v.clone().add(u).multiplyScalar(0.5);const b2=new THREE.Vector3();r.upR.b.getWorldPosition(b2);const sA=a.clone().sub(b2).setY(0),sB=v.clone().sub(u).setY(0);const sw=sA.dot(sB)<0;const tL=sw?u:v,tR=sw?v:u;window.__SW=sw;tL.y-=0.06;tR.y-=0.06;const pol=(t)=>t.clone().sub(mid).setY(0).normalize().multiplyScalar(1.0).add(new THREE.Vector3(0,-0.35,0));window.__IKE=[window.__IK2(h,'L',tL,pol(tL)),window.__IK2(h,'R',tR,pol(tR))];(window.__HL=window.__HL||[]).push([+Q.t.toFixed(3),window.__SW?1:0,+window.__IKE[0].toFixed(3),+window.__IKE[1].toFixed(3)]);h.updateMatrixWorld(true);
 const P=window.__PL;if(P){P.visible=!!Q.pl;if(Q.pl){P.rotation.order='YXZ';P.position.set(Q.pl[0],Q.pl[1],Q.pl[2]);P.rotation.set(Q.pl[4]||0,Q.pl[3],Q.pl[5]||0);P.traverse(o=>{if(o.userData&&o.userData.prop||/prop|helice/i.test(o.name||''))o.rotation.z=Q.t*40;});}}
};}"""
def PB(x0,z0,y0,h,vf,vd,op="1",dive=0.0,bank="0.06*Math.sin(T*1.7)",lean="0.0",plane="null",ad=0.0):
  return ("const h0=%f,fx=Math.sin(h0),fz=Math.cos(h0),rx=-fz,rz=fx;const cx=%f+fx*%f*T,cz=%f+fz*%f*T,cy=%f-(%f)*T-(%f)*T*T;"
          "window.__Q={on:1,x:cx,y:cy,z:cz,h:h0,t:T+3,op:Math.min(1,Math.max(0,%s)),dive:%f,bank:%s,lean:%s,pl:%s};")%(h,x0,vf,z0,vf,y0,vd,ad,op,dive,bank,lean,plane)
def CQ(back,side,up,tf,ts,tu,fov): # relatif au perso (hauteurs relatives à ses pieds)
  f=lambda a:"(%s)"%a
  return ("return {p:[cx-fx*%s+rx*%s,cy+%s,cz-fz*%s+rz*%s],t:[cx+fx*%s+rx*%s,cy+%s,cz+fz*%s+rz*%s],fov:%s};")%(f(back),f(side),f(up),f(back),f(side),f(tf),f(ts),f(tu),f(tf),f(ts),f(fov))
def PSH(name,body,n,t0=0.0,dt=400,pre=25,wait=2500,every=1,extra=""):
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSTAR+NOCAR+NOSNOW+HIDECM+PSETUP+"window.__W().G.dawn=0;"+extra
  b="window.__W().G.dawn=0;window.__W().P.dayT=%s;"%dt+body
  s=shot(name,b,dayT=dt,n=n,toff=0,wait=wait,js=js); s["camjs"]=cam(b,t0-(pre+1)/60.0); s["toff"]=0; s["far"]=20000; s["fps"]=60; s["pre"]=pre
  if every>1: s["every"]=every
  return s
