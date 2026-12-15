import sys,math,json,os
_n=__name__; __name__="lib"
exec(open('/root/w/lsb.py').read())
__name__=_n
# jet-ski posé image par image sur une droite (x0,z0,cap h, vitesse v) + pilote assis, buste penché, mains sur le guidon (IK cineIKs du jeu) à chaque image après le mixer (window.__PRE)
JSETUP=open("/root/w/ik.js").read().replace("\n","")+"""{const W7=window.__W(),g=W7.G;g.mode='play';g.fpv=false;g.entering=null;if(!g.onFoot){try{W7.toggleCar();}catch(e){}g.onFoot=true;g.ride={kind:'none'};}
g.me.x=-3;g.me.z=0;g.me.v=0;window.__auto=(q)=>({fwd:0,side:0});try{W7.P.glowOverride=1;W7.applyMuscle(W7.meMesh);}catch(e){}
if(!window.__JK){const m=W7.makeRide('jetski');W7.scene.add(m);window.__JK=m;const b=W7.makeRide('bateau'),wk=b.userData.wake;b.remove(wk);m.add(wk);wk.visible=false;wk.scale.set(0.42,1,0.55);wk.position.set(0,0.10,1.6);window.__WK=wk;}delete window.__JK.visible;window.__JK.visible=true;
if(!window.__RD){const h=W7.meMesh;window.__RD=h;h.traverse(o=>{if(o.isMesh&&o.material&&o.material.transparent&&o.geometry&&o.geometry.type==='PlaneGeometry'){o.__bl=1;}});}
window.__PRE=function(){const W=window.__W(),J=window.__J;if(!J||!J.on)return;if(window.__WK)window.__WK.visible=false;if(window.__FO){const F=window.__FO;const sy=W.sea?W.sea.position.y:-0.6;F.position.set(J.x,sy+0.03,J.z);if(window.__OC){window.__OC.position.set(J.x,sy,J.z);window.__OC.rotation.set(0,J.h,0);}F.rotation.set(0,J.h,0);F.material.uniforms.s.value=J.s;F.material.uniforms.t.value=J.t;F.material.uniforms.rf.value=J.rf||0;F.material.uniforms.zc.value=J.zc||0;F.material.uniforms.k.value=J.fk==null?1:J.fk;}if(J.simax)W.sun.intensity=Math.min(W.sun.intensity,J.simax);const h=W.meMesh,m=window.__JK,r=h.userData.rig;const c=Math.cos(J.h),s=Math.sin(J.h);
 m.rotation.order='YXZ';m.position.set(J.x,J.y,J.z);m.rotation.set(J.pitch,J.h,J.roll);m.updateMatrixWorld(true);
 h.visible=true;h.rotation.order='YXZ';const sv=new THREE.Vector3(0,J.sy,J.sz).applyMatrix4(m.matrixWorld);h.position.copy(sv);h.rotation.set(J.pitch,J.h,J.roll);
 if(!window.__BQ){W.setClip(h,null);W.setClip(h,'Driving_Loop',1,0);h.userData.mixer.setTime(0.2);window.__BQ=h.userData.binds.map(([b])=>[b,b.quaternion.clone(),b.position.clone()]);}window.__BQ.forEach(([b,q,p])=>{b.quaternion.copy(q);b.position.copy(p);});
 h.children.forEach(o=>{if(o.isMesh)o.visible=false;});h.updateMatrixWorld(true);
 const ax=new THREE.Vector3(Math.cos(J.h),0,-Math.sin(J.h));const rot=(k,a)=>{const b=r[k]&&r[k].b;if(!b)return;const qw=new THREE.Quaternion(),qp=new THREE.Quaternion();b.getWorldQuaternion(qw);b.parent.getWorldQuaternion(qp);qw.premultiply(new THREE.Quaternion().setFromAxisAngle(ax,a));b.quaternion.copy(qp.invert().multiply(qw));b.updateMatrixWorld(true);};
 rot('spine',J.lean);rot('spine1',J.lean*0.6);rot('neck',-J.lean*0.9);
 const tg=(sd)=>new THREE.Vector3(sd*J.gx,J.gy,J.gz).applyMatrix4(m.matrixWorld);
 /* côté : la main la plus proche de chaque poignée */
 const a=new THREE.Vector3();r.upL.b.getWorldPosition(a);const L=tg(1),R=tg(-1);const sw=a.distanceTo(L)>a.distanceTo(R);const lat=(p)=>{const q=p.clone().sub(m.position);q.y=0;const k=q.dot(ax);return ax.clone().multiplyScalar(Math.sign(k)*0.8).add(new THREE.Vector3(0,-0.75,0));};
 const tL=sw?R:L,tR=sw?L:R;window.__IKE=[window.__IK2(h,'L',tL,lat(tL)),window.__IK2(h,'R',tR,lat(tR))];window.__LEG(h,m,J);h.updateMatrixWorld(true);
};}"""
JSETUP=JSETUP.replace("SEAY",os.environ.get("SEAY","(-0.62)"))+open("/root/w/js/foam.js").read().replace("\n","")+open("/root/w/js/leg.js").read().replace("\n","")
def JB(x0,z0,h,v,lean=0.50,sy=0.30,sz=-0.22,gx=0.47,gy=1.13,gz=0.10,bob=1.0,spray=8,rollA=0.03,simax=0):
  # corps commun : position du jet-ski à T + embruns bas sur les côtés (particules du jeu)
  return ("const Wj=window.__W();const jh=%f,jv=%f,fx=Math.sin(jh),fz=Math.cos(jh),rx=-fz,rz=fx;const cx=%f+fx*jv*T,cz=%f+fz*jv*T;const cy=(Wj.sea?Wj.sea.position.y:-0.6)+(CYJ)+%f*(0.025*Math.sin(T*5.1)+0.012*Math.sin(T*8.3+1));window.__J={on:1,x:cx,y:cy,z:cz,h:jh,pitch:-0.02+0.018*Math.sin(T*5.1+1.2),s:jv*T,t:T,roll:%f*Math.sin(T*2.3),lean:%f,sy:%f,sz:%f,gx:%f,gy:%f,gz:%f,simax:%f};"
          "if(%d&&window.__lsp!==T){window.__lsp=T;const FX=Wj.FX;for(let q=0;q<%d;q++){const sd=q%%2?1:-1,b=-0.1-Math.random()*1.2;FX.mat.uniforms.col.value.setHex(0xfff2ea);Wj.emitDust(cx+fx*b+rx*sd*0.75,cy+0.24+Math.random()*0.10,cz+fz*b+rz*sd*0.75,rx*sd*(2.2+Math.random()*2.6)+fx*jv*0.62,rz*sd*(2.2+Math.random()*2.6)+fz*jv*0.62,0.05+Math.random()*0.07);FX.v[FX.i*3+1]=1.0+Math.random()*1.9;FX.g[FX.i]=9;FX.life[FX.i]=0.30+Math.random()*0.22;}}").replace("CYJ",os.environ.get("CYJ","-0.22"))%(h,v,x0,z0,bob,rollA,lean,sy,sz,gx,gy,gz,simax,spray,spray)
def CR(back,side,up,tf,ts,tu,fov): # caméra relative (recul, côté droit, haut) et visée (avant, côté, haut)
  f=lambda a:"(%s)"%a
  return ("return {p:[cx-fx*%s+rx*%s,%s,cz-fz*%s+rz*%s],t:[cx+fx*%s+rx*%s,%s,cz+fz*%s+rz*%s],fov:%s};")%(f(back),f(side),f(up),f(back),f(side),f(tf),f(ts),f(tu),f(tf),f(ts),f(fov))
BOATOFF="W7BO"
def NOBOAT(x,z,r=130): return "{const Wb=window.__W();Wb.boats.forEach(b=>{const m=b.mesh;const bx=Math.cos(b.a)*b.r,bz=Math.sin(b.a)*b.r;const near=Math.hypot(bx-(%f),bz-(%f))<%f;if(near){Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});m.__bo=1;}else if(m.__bo){delete m.visible;m.visible=true;m.__bo=0;}});}"%(x,z,r)
def JSH(name,body,n,t0=0.0,dawn=(1.6,1.6,0,1),pre=40,wait=2500,extra="",every=1,dt=1):
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSTAR+NOCAR+NOSNOW+HL+HIDECM+BEAM+JSETUP+extra
  tt=t0-(pre+1)/60.0
  s=shot(name,DAWN(*dawn)+body,dayT=dt,n=n,toff=0,wait=wait,js=js); s["camjs"]=cam(DAWN(*dawn)+body,tt); s["toff"]=0; s["far"]=20000; s["fps"]=60; s["pre"]=pre
  if every>1: s["every"]=every
  return s
