import sys
src=open('/root/w/av/fin_b1.py').read().split('import sys\nsel=')[0]
exec(src)
HH="{const W5=window.__W();if(!window.__HH){window.__HH=1;W5.scene.traverse(o=>{if(o.isMesh&&o.geometry&&o.geometry.type==='TorusGeometry'&&o.material&&o.material.color&&o.material.color.getHexString()==='ff6fb0'){Object.defineProperty(o.parent,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}}"
def MK(name,cam,n=1,toff=0.0):
  s=MKA(name,cam,n=n,toff=toff); s["js"]=s["js"]+";"+HH; return s
def P2(a,d,k,up,fov,tf="2.0",ty="0.2"):
  return POS.replace("%%","%")+("window.__shotN='P2N';const A2=(%s),D2=(%s),K2=(%s);"
   "return {p:[px-Math.sin(ph+A2)*D2+Math.sin(ph)*K2,py+(%s),pz-Math.cos(ph+A2)*D2+Math.cos(ph)*K2],t:[px+Math.sin(ph)*(%s),py+TY2,pz+Math.cos(ph)*(%s)],fov:%s};").replace("TY2","(%s)"%ty)%(a,d,k,up,tf,tf,fov)
def P3N(side,back,up,fov,lead,tau="0.10"):
  return POS.replace("%%","%")+("window.__shotN='P3N';"
   "const fx=Math.sin(ph),fz=Math.cos(ph);let ax,ay,az;if(g.para){ax=mx;ay=g.para.alt;az=mz;}else{ax=px-fx*6;ay=py-2;az=pz-fz*6;}"
   "let S=window.__C3;if(!S||window.__C3n!==window.__shotN||T<S.t){S=window.__C3={x:ax,y:ay,z:az,t:T,hx:fx,hz:fz};window.__C3n=window.__shotN;}"
   "const dt=Math.max(0,T-S.t);S.t=T;const k=1-Math.exp(-dt/%s);S.x+=(ax-S.x)*k;S.y+=(ay-S.y)*k;S.z+=(az-S.z)*k;"
   "const rx=S.hz,rz=-S.hx;"
   "return {p:[S.x+rx*(%s)-S.hx*(%s),S.y+(%s),S.z+rz*(%s)-S.hz*(%s)],t:[S.x+S.hx*(%s),S.y+0.3,S.z+S.hz*(%s)],fov:%s};")%(tau,side,back,up,side,back,lead,lead,fov)
