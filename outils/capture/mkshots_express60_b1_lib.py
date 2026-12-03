import os,math,sys,json
exec(open('/root/cap/lib212.py').read())
DT=int(os.environ.get("DT","840"))
HB="{const W6=window.__W();if(!window.__HB){window.__HB=1;const H=o=>{if(o&&o.isObject3D)Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});};const B=W6.BANNER;if(B){H(B.g);H(B.plane);H(B.cloth);}W6.scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.blending===2&&o.geometry){o.geometry.computeBoundingBox();const bb=o.geometry.boundingBox;if(o.scale.y*(bb.max.y-bb.min.y)>100)H(o);}});(W6.JW&&W6.JW.beams||[]).forEach(b=>H(b.isObject3D?b:(b.m||b.mesh)));}}"
UNFPV="{const W6=window.__W();W6.G.fpv=false;W6.G.mode='play';}"
def CARJ(cid): return ("{const W9=window.__W();if(window.__SUVG&&window.__SUVG.__cid!=='%s'){W9.scene.remove(window.__SUVG);window.__SUVG=null;}if(!window.__SUVG){const g=W9.makeCar(W9.CARS.find(c=>c.id=='%s'));W9.scene.add(g);window.__SUVG=g;g.__cid='%s';}const g=window.__SUVG;delete g.visible;g.visible=true;window.__lt=null;}")%(cid,cid,cid)
HYP="{const W9=window.__W();try{const H=W9.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}catch(e){}}"
NOSTAR="{const W=window.__W();try{Object.defineProperty(W.NSKY,'next',{configurable:true,get:()=>1e9,set:()=>{}});(W.NSKY.pool||[]).forEach(o=>{o.on=false;for(const k in o){if(o[k]&&o[k].isObject3D)o[k].visible=false;}});}catch(e){}}"
HP="{const W6=window.__W();const H=o=>{if(!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};W6.scene.traverse(o=>{const u=o.userData;if(!u||!(u.q||u.lL||u.headB))return;if(o===W6.meMesh)return;if(o.__keep)return;H(o);});(W6.WALKERS||[]).forEach(w=>{if(w&&w.h)H(w.h);});(W6.peds||[]).forEach(p=>{const m=p&&(p.mesh||p.m||p.g||(p.isObject3D?p:null));if(m&&m!==W6.meMesh)H(m);});}"
def SETME(x,z): return "{const W6=window.__W(),G=W6.G;G.mode='play';if(!G.onFoot){G.car.v=0;W6.toggleCar();}G.me.x=%f;G.me.z=%f;G.me.v=0;W6.meMesh.visible=false;window.__auto=(g)=>({fwd:0,side:0});}"%(x,z)
NOCAR="{const W5d=window.__W();W5d.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__SUVG&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});(W5d.rentals||[]).forEach(r=>{const m=r&&(r.mesh||r.g||r.m);if(m&&m!==window.__SUVG&&!m.__hid){m.__hid=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
# chemin : P={x,z,r,g:[['L',len],['A',R,sg(-1 droite,+1 gauche),angle]]}
PATHJS="window.__PATH=function(P,s){let x=P.x,z=P.z,r=P.r;for(const g of P.g){if(s<=0)break;if(g[0]=='L'){const d=Math.min(s,g[1]);x+=Math.sin(r)*d;z+=Math.cos(r)*d;s-=d;}else{const R=g[1],sg=g[2],A=g[3];const d=Math.min(s,R*A),a=d/R;const sd=(q)=>sg<0?[-Math.cos(q),Math.sin(q)]:[Math.cos(q),-Math.sin(q)];const s1=sd(r);const cx=x+R*s1[0],cz=z+R*s1[1];const r2=r+sg*a;const s2=sd(r2);x=cx-R*s2[0];z=cz-R*s2[1];r=r2;s-=d;}}if(s>0){x+=Math.sin(r)*s;z+=Math.cos(r)*s;}return [x,z,r];};"
def CARP(P,sexpr,vexpr,steer="0"):
  # pose la voiture sur le chemin à l'abscisse s(T)
  return ("const W7=window.__W();const g=window.__SUVG;const PP=%s;const s=(%s),vv=(%s);const q=window.__PATH(PP,s);const cx=q[0],cz=q[1],ry=q[2];const cy=W7.GH(cx,cz);g.position.set(cx,cy,cz);g.rotation.order='YXZ';g.rotation.y=ry;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,vv,(%s),T-window.__lt);}window.__lt=T;const fx=Math.sin(ry),fz=Math.cos(ry);")%(json.dumps(P),sexpr,vexpr,steer)
def CHASE(P,sexpr,back,h,ahead,ty,fov):
  # caméra posée sur le chemin derrière la voiture
  return ("const qc=window.__PATH(PP,(%s)-(%s));const qa=window.__PATH(PP,(%s)+(%s));return {p:[qc[0],cy+(%s),qc[1]],t:[qa[0],cy+(%s),qa[1]],fov:%s};")%(sexpr,back,sexpr,ahead,h,ty,fov)
def L(p,t,fov=60): return "return {p:[%s,%s,%s],t:[%s,%s,%s],fov:%s};"%(tuple(p)+tuple(t)+(fov,))
def SH(name,body,n,cid="coupe",dt=None,pre=6,extra="",fps=60,wait=2500,traf=True):
  js=NO+NOPLANE+HB+UNFPV+CARJ(cid)+(notraf if traf else "")+HYP+NOSTAR+HP+SETME(0,-60)+PATHJS+extra
  s=shot(name,body,dayT=dt or DT,n=n,toff=0,wait=wait,js=js); s["far"]=20000; s["fps"]=fps; s["pre"]=pre
  return s
REFS="W.brakeLights W.makeHuman W.destBeacon W.spinWheels W.GH W.makeCar W.CARS"
