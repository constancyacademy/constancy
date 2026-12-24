import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
import time,json
P=9001;ev(INIT,P);heure(P,'N')
print('COUT',json.dumps(ev("""const T=__T(),W=__W(),G=W.G,X=__X(),I=T.renderer.info,out={};
for(const c of ['citadine','coupe','suv','gt','minuit','or','hyper','loc']){ if(c==='loc')window.__take('car_taxi3',0,false);else{W.P.car=c;W.setCarW(c);} G.fpv=true;G.camView=3;await window.__step(4);const H=T.HAB,h=H.hood;let b=0;H.cur.traverse(o=>{if(o.isMesh){for(const k in o.geometry.attributes)b+=o.geometry.attributes[k].array.byteLength;if(o.geometry.index)b+=o.geometry.index.array.byteLength;}});let hb=h&&h.visible&&h.geometry.index?h.geometry.index.array.byteLength:0;const u=H.cur.userData.s.material.uniforms,tx=[u.a.value,u.b.value].reduce((s,t)=>s+t.image.width*t.image.height*4,0);
I.autoReset=false;const n=()=>{I.reset();T.rf();return [I.render.calls,I.render.triangles]};H.cur.visible=true;const a=n();H.cur.visible=false;const hv=h&&h.visible;if(h)h.visible=false;const z=n();H.cur.visible=true;if(h)h.visible=hv;I.autoReset=true;const t0=performance.now();const q=X.habBuild(H.id,H.pt);const ms=performance.now()-t0;q.traverse(o=>{if(o.isMesh)o.geometry.dispose()});
let sc=null;if(c==='loc'){T.carMesh.userData.habScan=null;const t1=performance.now();X.habScan(T.carMesh);sc=+(performance.now()-t1).toFixed(1);}
out[c]={id:H.id,dessins:a[0]-z[0],tri:a[1]-z[1],geoMo:+(b/1048576).toFixed(2),capotKo:Math.round(hb/1024),ecransKo:Math.round(tx/1024),fabriqueMs:Math.round(ms),couleurMs:sc,mains:T.MNS.g&&T.MNS.g.visible};}
return out""",P),ensure_ascii=False).replace('}, ','},\n'))
print('FUITE',ev("""const T=__T(),W=__W(),G=W.G,I=T.renderer.info,L=['coupe','suv','gt','minuit','or','hyper','citadine','nacre'],r=[];for(let k=0;k<3;k++){for(const c of L){W.P.car=c;W.setCarW(c);G.fpv=true;G.camView=3;await window.__step(3);if(k===2)r.push([c,T.HAB.id,!!(T.MNS.g&&T.MNS.g.visible),!!(T.NCK&&T.NCK.visible)]);}r.push([I.memory.geometries,I.memory.textures,I.programs.length]);}return r""",P))
print('ERR',[l for l in errs(P).split('\n') if 'resized' not in l and 'flatShading' not in l][-12:])
