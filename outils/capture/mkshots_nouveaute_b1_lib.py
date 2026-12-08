import sys,math,json; sys.path.insert(0,'/root/cap'); from h import *
NOTRAF="{const W8=window.__W();W8.traffic.forEach(a=>{if(a.mesh)a.mesh.visible=false;});}"
NOHYPE="{const W=window.__W();const H=W.HYPE;if(H){H.on=false;H.done=true;}}"
PAP=open('/root/w/nopap.js').read()
MKT=("{const W=window.__W();if(!window.__FT){const m=W.makeCar({id:'trafic',color:0xd8202a},{model:'firetruck',keepPaint:true});W.scene.add(m);window.__FT=m;}"
     "if(W.carMesh)Object.defineProperty(W.carMesh,'visible',{configurable:true,get:()=>false,set:()=>{}});W.G.onFoot=false;}")
HB="{const W=window.__W();W.scene.traverse(o=>{if(o.name=='hypeBillets'&&!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
JS=PAP+NOTRAF+NOHYPE+HB+MKT+"window.__lt=null;"
def truck(x0,z0,hd,v,tc=0,acc=0):
  # position along heading hd (rad, atan2 convention), distance d = v*(T-tc)+0.5*acc*(T-tc)^2
  return ("const W=window.__W();const m=window.__FT;const u=T-(%f);const d=(%f)*u+0.5*(%f)*u*u;const x=(%f)+Math.sin(%f)*d,z=(%f)+Math.cos(%f)*d;"
          "m.visible=true;m.position.set(x,W.GH(x,z)+0.02,z);m.rotation.y=%f;if(window.__lt!=null&&T>window.__lt){try{W.spinWheels(m,%f,0,T-window.__lt);}catch(e){}}window.__lt=T;")%(tc,v,acc,x0,hd,z0,hd,hd,v)
def mk(name,body,n=1,o=0,dayT=840,wait=3000,fps=30,pre=3,extra=""):
  s=shot(name,body,dayT=dayT,n=n,toff=o,wait=wait,js=JS+extra); s["far"]=20000; s["fps"]=fps; s["pre"]=pre; return s
