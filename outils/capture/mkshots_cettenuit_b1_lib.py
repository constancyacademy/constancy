import sys,os,json
sys.path.insert(0,'/root/cap'); from h import *
notraf="{const W8=window.__W();W8.traffic.forEach(a=>{if(a.mesh)a.mesh.visible=false;});}"
# voiture du joueur : Prototype Éclipse (volant 3D, tableau de bord à aiguilles), vue intérieure réelle du jeu
SETUP=("{const W=window.__W();if(!W.carMesh||W.P.car!=='%s'){if(W.G.parked){W.scene.remove(W.G.parked.mesh);W.G.parked=null;}if(W.carMesh){W.scene.remove(W.carMesh);}W.G.ride={kind:'none'};W.setCarW('%s');}W.G.onFoot=false;W.G.ride={kind:'own'};W.G.fpv=true;W.G.camView=3;W.G.lookYaw=0;W.G.lookPitch=0;W.G.lookId=null;"
       "window.__xs=0;const f=document.getElementById('xFrost');if(f){f.style.setProperty('visibility','visible','important');}}")
def setup(car): return SETUP%(car,car)
# camjs : place la voiture (ligne droite), garde la vue intérieure, givre piloté depuis la même horloge que le jeu
def drive(x0,z0,h,v,F0=0.0,frost=True,lat=0.0):
  return ("const W=window.__W();const c=W.G.car;const d=%f*T;c.x=%f+Math.sin(%f)*d+Math.cos(%f)*(%f);c.z=%f+Math.cos(%f)*d-Math.sin(%f)*(%f);c.h=%f;c.v=%f;c.s=0;c.acc=0;W.G.fpv=true;W.G.onFoot=false;W.G.lookYaw=0;W.G.lookPitch=0;"
          "const X=W.XWS;if(X&&X.fr){if(!X.fake){X.real=X.fr;X.fr={style:{}};X.fake=1;}if(!window.__xs){window.__xs=1;X.on=true;X.last=performance.now();X.f0=performance.now()-(%f)*1000;X.sw=2;X.ph=0;X.t=0;}"
          "const age=(performance.now()-X.f0)/1000;const o=%s;X.real.style.opacity=o.toFixed(3);X.real.style.setProperty('visibility','visible','important');}"
          "return null;")%(v,x0,h,h,lat,z0,h,h,lat,h,v,F0,("Math.max(0,0.9*Math.min(1,(4.5-age)/3))" if frost else "0"))
def mkshot(name,body,n=1,o=0,dayT=840,car='or',wait=3000,js="",fps=30):
  s=shot(name,body,dayT=dayT,n=n,toff=o,wait=wait,js=notraf+setup(car)+js); s["far"]=20000; s["fps"]=fps; return s
