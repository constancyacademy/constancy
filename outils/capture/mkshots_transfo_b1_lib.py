import sys,os,json,time,math
sys.path.insert(0,'/root/cap'); exec(open('/root/cap/lib212.py').read())
DT=int(os.environ.get("DT","840"))
HYP="{const W9=window.__W();try{const H=W9.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}catch(e){}}"
HC=("{const W9=window.__W();W9.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}")
NOPED=("{const W6=window.__W();W6.scene.traverse(o=>{const u=o.userData;if(u&&(u.q||u.lL||u.headB)&&!o.__hp){o.__hp=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}")
def TFJ(X,Z,ry,t0):
  return ("{const W9=window.__W();W9.G.mode='play';if(W9.TF.on)W9.tfClean();W9.TF.done=true;W9.TF.q=false;"
   "W9.G.onFoot=true;W9.G.me.x=%f;W9.G.me.z=%f;W9.camera.position.set(%f,3,%f);"
   "const ok=W9.tfStart();window.__TFOK=ok;if(ok){const y0=W9.GH(%f,%f);W9.TF.g.position.set(%f,y0,%f);W9.TF.g.rotation.y=%f;W9.TF.c.set(%f,y0+8.2,%f);W9.TF.arc.position.copy(W9.TF.c);}"
   "window.__TFT0=%f;console.log('LOG tf '+ok);}")%(X-1,Z-40,X-1,Z-60,X,Z,X,Z,ry,X,Z,t0)
TFC="const W8=window.__W();W8.G.mode='play';if(W8.TF.on)W8.TF.t=window.__TFT0+T;"
def L(p,t,fov=60): return "return {p:[%s,%s,%s],t:[%s,%s,%s],fov:%s};"%(tuple(p)+tuple(t)+(fov,))
def MKT(name,body,X,Z,ry,t0,n=1,o=0,wait=3000,rain=0.8):
  s=shot(name,TFC+body,dayT=DT,n=n,toff=o,wait=wait,rain=rain,js=NO+NOPLANE+notraf+HC+HYP+NOPED+TFJ(X,Z,ry,t0)); s["far"]=20000; return s
