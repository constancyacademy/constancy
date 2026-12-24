import sys;sys.path.insert(0,'/home/user/t')
from in_ import *
R=ev("""const T=__T(),W=__W(),G=W.G,I=T.renderer.info;G.camView=3;G.fpv=true;G.lookYaw=0;G.lookPitch=0;T.HAB.on=true;await window.__step(3);const H=T.HAB,r=[];I.autoReset=false;
const c=()=>{I.reset();T.rf();return [I.render.calls,I.render.triangles]};
const set=(h,o)=>{H.cur.visible=h;H.hood.visible=h;T.cockpit.visible=o;};
for(let k=0;k<2;k++){set(false,false);const z=c();set(true,false);const a=c();set(false,true);T.cockpit.traverse(q=>{});const b=c();r.push([a[0]-z[0],a[1]-z[1],b[0]-z[0],b[1]-z[1]]);}
I.autoReset=true;T.HAB.on=false;await window.__step(3);{const q=T.cockpit.visible;I.autoReset=false;T.cockpit.visible=true;const b=c();T.cockpit.visible=false;const z=c();r.push(['ancien apres pas de jeu',b[0]-z[0],b[1]-z[1]]);T.cockpit.visible=q;I.autoReset=true;}
const tx=g=>{const s=new Set();let b=0;g.traverse(o=>{(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>{if(!m)return;const L=[m.map,m.alphaMap,m.envMap,m.emissiveMap];if(m.uniforms)for(const k in m.uniforms)L.push(m.uniforms[k].value);L.forEach(t=>{if(t&&t.isTexture&&t.image&&!s.has(t)){s.add(t);b+=(t.image.width||0)*(t.image.height||0)*4*(t.generateMipmaps?1.33:1);}})})});return Math.round(b/1024)};
T.HAB.on=true;await window.__step(2);return {r,txNeuf:tx(H.cur),txAncien:tx(T.cockpit)}""",9001)
print(R)
