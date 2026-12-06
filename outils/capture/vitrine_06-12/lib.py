exec(open('/root/w/fe/lib.py').read())
# voiture « nacre » (Constancy City) propre : pas de traînées, pas de flaque cyan ni de piliers de lumière
def CARN(cid="nacre",key="__CN"):
  return ("{const W9=window.__W();if(!window.%s){const g=W9.makeCar(W9.CARS.find(c=>c.id=='%s'));try{if(g.userData.nacre){g.userData.nacre.em=[];['pool','beams','halo','haloS','under'].forEach(k=>{const o=g.userData.nacre[k];if(o&&o.isObject3D)Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});});}}catch(e){}W9.scene.add(g);window.%s=g;}const g=window.%s;if(!g.parent)W9.scene.add(g);delete g.visible;g.visible=true;window.__SUVG=g;window.__lt=null;}")%(key,cid,key,key)
# chemin le long de la route de campagne NAT (s = distance depuis NAT[0] = (0,-640), vers le sud)
NATJS="window.__NATP=function(s,off){const N=window.__W().NAT;let a=0;for(let i=0;i<N.length-1;i++){const dx=N[i+1][0]-N[i][0],dz=N[i+1][1]-N[i][1],l=Math.hypot(dx,dz);if(a+l>=s||i==N.length-2){const t=Math.max(0,Math.min(1,(s-a)/l));const x=N[i][0]+dx*t,z=N[i][1]+dz*t;const r=Math.atan2(-dx,-dz);return [x-Math.cos(r)*off,z+Math.sin(r)*off,r];}a+=l;}};"
def CARNAT(sexpr,vexpr,off=2.8):
  # voiture qui roule vers la ville (s décroît), r = cap vers le nord
  return ("const W7=window.__W();const g=window.__SUVG;const s=(%s),vv=(%s);const q=window.__NATP(s,%f);const cx=q[0],cz=q[1],ry=q[2];const cy=W7.GH(cx,cz);g.position.set(cx,cy,cz);g.rotation.order='YXZ';g.rotation.y=ry;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,vv,0,T-window.__lt);}window.__lt=T;const fx=Math.sin(ry),fz=Math.cos(ry);")%(sexpr,vexpr,off)
