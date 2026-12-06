import os,math,sys,json
exec(open('/root/w/fe/ex.py').read())
_DT=DT
exec(open('/home/claude/rushes/outils/capture/mkshots_appart25m_b1.py').read())
DT=_DT
NEARF="{const W6=window.__W();const c=W6.camera;if(!c.__nearP){Object.defineProperty(c,'near',{configurable:true,get:()=>window.__NEARV||0.5,set:v=>{}});c.__nearP=1;}c.updateProjectionMatrix();}"
NOME="{const W6=window.__W();const m=W6.meMesh;if(m&&!m.__nm){m.__nm=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}try{const r=W6.AURA&&W6.AURA.ring;if(r&&!r.__nm){r.__nm=1;Object.defineProperty(r,'visible',{configurable:true,get:()=>false,set:()=>{}});}}catch(e){}}"
NOCAR2="{const W5d=window.__W();W5d.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__SUVG&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});(W5d.traffic||[]).forEach(a=>{const m=a&&a.mesh;if(m&&m!==window.__SUVG&&!m.__hid){m.__hid=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
NOSUV="{const g=window.__SUVG;if(g){delete g.visible;g.visible=false;}}"
def CARX(x0,v,z,ry):
  return ("const W7=window.__W();const g=window.__SUVG;const cx=(%s)+(%s)*T,cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;")%(x0,v,z,ry,abs(v))
def CARZ(z0,v,x,ry):
  return ("const W7=window.__W();const g=window.__SUVG;const cz=(%s)+(%s)*T,cx=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;")%(z0,v,x,ry,abs(v))
# plan extérieur (voiture), le penthouse pris une fois (TAKE) et gardé
def SHX(name,body,n,pre=30,dt=840,extra="",people=True,cid="nacre",car=True,wait=2500):
  js=NO+NOPLANE+HB+UNFPV+(CARJ(cid) if car else "")+notraf+HYP+NOSTAR+("" if people else HP)+NOME+NOCAR2+TAKE+extra
  js+=";setTimeout(()=>{"+TAKE2+"},600);"
  b="const U=T-%f;"%((pre+1)/60.0)+NEARF+body
  s=shot(name,b,dayT=dt,n=n,toff=0,wait=wait,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre
  if not car: s["js"]+=NOSUV
  return s
FLOORFIX="{const g=window.__APG;if(g&&!g.__ff){g.__ff=1;g.traverse(o=>{if(o.isMesh&&o.geometry&&o.geometry.type==='PlaneGeometry'&&Math.abs(o.rotation.x+Math.PI/2)<0.01&&o.material&&o.material.map){o.material.color.setHex(window.__FLC||0x9a958e);o.material.emissiveIntensity=window.__FLE||0.12;}});}}"
