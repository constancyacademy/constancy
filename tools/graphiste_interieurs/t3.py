import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
P=9001;ev(INIT,P);heure(P,'N')
print(ev("""const T=__T(),W=__W(),G=W.G,I=T.renderer.info;const M=[];for(const k of ['car_suv','car_sport','car_or','car_hyper']){window.__take(k,0x9b5cff,true);M.push(T.carMesh);G.fpv=true;G.camView=3;await window.__step(3);}
const r=[];for(let q=0;q<6;q++){T.HAB.on=q%2===0;await window.__step(2);const a=[I.memory.geometries,I.memory.textures];for(let k=0;k<12;k++){window.__set(M[k%4]);G.fpv=true;G.camView=3;await window.__step(1);}r.push([T.HAB.on,I.memory.geometries-a[0],I.memory.textures-a[1]]);}return r""",P))
