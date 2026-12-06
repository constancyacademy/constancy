exec(open('/root/w/vt/lib.py').read())
CARS3=("{const W9=window.__W();if(!window.__C3){window.__C3=[];const H=o=>{if(o&&o.isObject3D)Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});};"
 "[['nacre',-29,-55.9],['hyper',-37.5,-52.7],['or',-37.5,-59.2]].forEach(([id,x,z])=>{const g=W9.makeCar(W9.CARS.find(c=>c.id==id));W9.scene.add(g);g.position.set(x,W9.GH(x,z),z);g.rotation.order='YXZ';g.rotation.y=Math.PI/2;const n=g.userData.nacre;if(n){n.em=[];['pool','beams','halo','haloS','under'].forEach(k=>{const o=n[k];if(Array.isArray(o))o.forEach(H);else H(o);});}window.__C3.push(g);});}}")
def ST(name,p,t,fov):
  s=SHV(name,L(p,t,fov),1,me=(-80,-40),extra=NOSUV+NOME+NOCAR2+CARS3); s["pre"]=30; return s
S=[ST("W",("-14","1.25","-54.8"),("-34","2.6","-56"),40),
   ST("T",("-17","1.1","-55.2"),("-33","3.6","-56"),52),
   ST("Q",("-15.5","1.2","-55"),("-34","3.0","-56"),46)]
import sys
run(S[:1],'/root/w/vt/st',2400,1350,wait=False,name='jst1')
run(S[1:2],'/root/w/vt/st',1350,2400,wait=False,name='jst2')
run(S[2:3],'/root/w/vt/st',1800,1800,wait=False,name='jst3')
print('ok')
