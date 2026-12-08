import sys,math,json; sys.path.insert(0,'/root/cap'); from h import *
NOTRAF="{const W8=window.__W();W8.traffic.forEach(a=>{if(a.mesh)a.mesh.visible=false;});}"
NOHYPE="{const W=window.__W();const H=W.HYPE;if(H){H.on=false;H.done=true;}}"
PAP=open('/root/w/nopap.js').read()
HIDE_N="{const W=window.__W();W.scene.traverse(o=>{if((o.name=='hypeBillets'||/^noel_bonhomme/.test(o.name))&&!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
NOCAR="{const W=window.__W();if(W.carMesh&&!W.carMesh.__h){W.carMesh.__h=1;Object.defineProperty(W.carMesh,'visible',{configurable:true,get:()=>false,set:()=>{}});}W.G.onFoot=false;}"
JS=PAP+NOTRAF+NOHYPE+HIDE_N+NOCAR
def mk(name,body,n=1,o=0,dayT=840,wait=8000,fps=30,pre=20,extra=""):
  s=shot(name,body,dayT=dayT,n=n,toff=o,wait=wait,js=JS+extra); s["far"]=20000; s["fps"]=fps; s["pre"]=pre; return s
