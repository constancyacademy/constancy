import sys,os,json,time,math
sys.path.insert(0,'/root/cap'); exec(open('/root/cap/lib212.py').read())
from h import shot,run,notraf
DT=int(os.environ.get("DT","840"))
VX,VZ=-346.746,-3526.714
HX,HZ=130.0,-2705.0
ERU=("{const W9=window.__W();if(!W9.VOL.on){W9.volStart(true);window.__ERU=0;}if(!window.__ERU){window.__ERU=1;for(let i=0;i<%d;i++)W9.updateVolcano(0.05);}W9.VOL.t=12;W9.VOL.fin=null;W9.scene.traverse(o=>{if(o.isPoints&&o.material&&Math.abs(o.material.size-0.32)<1e-6&&!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});"
     "W9.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}")%int(os.environ.get("PREV","300"))
HYP="{const W9=window.__W();try{const H=W9.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}catch(e){}}"
NOSTAR="{const W=window.__W();try{Object.defineProperty(W.NSKY,'next',{configurable:true,get:()=>1e9,set:()=>{}});(W.NSKY.pool||[]).forEach(o=>{o.on=false;for(const k in o){if(o[k]&&o[k].isObject3D)o[k].visible=false;}});}catch(e){}}"
PLACE="{const W6=window.__W(),G=W6.G;G.mode='play';if(!G.onFoot){G.car.v=0;W6.toggleCar();}G.me.x=%f;G.me.z=%f;G.me.v=0;W6.meMesh.visible=false;window.__auto=(g)=>({fwd:0,side:0});}"
def L(p,t,fov=60): return "return {p:[%s,%s,%s],t:[%s,%s,%s],fov:%s};"%(tuple(p)+tuple(t)+(fov,))
def MK(name,body,n=1,o=0,js="",wait=3000,me=(0,0)):
  s=shot(name,"const W7=window.__W();"+body,dayT=DT,n=n,toff=o,wait=wait,js=NO+NOPLANE+notraf+HYP+NOSTAR+ERU+(PLACE%me)+js); s["far"]=20000; s["fps"]=60; return s
def VC(a,r,h,ty,fov,dr=0,dh=0,da=0,sh=0):
  # caméra autour du volcan : angle a (deg, 90 = côté parc), rayon r (−dr par s), hauteur h, visée ty
  return L(("%f+Math.cos((%f+%f*T)*Math.PI/180)*(%f-%f*T)"%(VX,a,da,r,dr),"%f-%f*T"%(h,dh),"%f+Math.sin((%f+%f*T)*Math.PI/180)*(%f-%f*T)"%(VZ,a,da,r,dr)),(VX,ty,VZ),fov)
S={}
S["v1"]=(VC(90,650,40,170,55,dr=20),(VX,VZ+600))
S["v2"]=(VC(60,420,40,220,60,dr=15),(VX+200,VZ+360))
S["v3"]=(VC(120,320,140,240,62,da=3),(VX-160,VZ+280))
S["v4"]=(VC(-90,700,30,170,50,dr=20),(VX,VZ-650))
S["p1"]=(L(("%f+40-4*T"%HX,"26-2*T","%f+40"%HZ),(HX,2,HZ),58),(HX+30,HZ+50))
S["p2"]=(L(("%f-60+6*T"%HX,"9","%f+18"%HZ),(HX,4,HZ),55),(HX-50,HZ+30))
S["p3"]=(L(("%f"%HX,"60","%f+140"%HZ),(VX,150,VZ),60),(HX,HZ+150))
S["A"]=(VC(120,330,140,240,62,dr=14,da=3),(VX-160,VZ+280))
S["B"]=(L(("%f+2*T"%HX,"62-3*T","%f+146-9*T"%HZ),(VX,150,VZ),60),(HX,HZ+150))
names=sys.argv[2].split(','); n=int(sys.argv[3]) if len(sys.argv)>3 else 1; o=float(sys.argv[4]) if len(sys.argv)>4 else 0
shots=[MK(k,S[k][0],n=n,o=o,me=S[k][1]) for k in names]
print(run(shots,sys.argv[1],w=1080,h=1920,wait=False,name=os.environ.get("JN")))
