# 03.01 · 17h : « Il pleut des caddies. » (situation étrange, 3) · rue x=56/60, vrais modèles de débris de la tornade du jeu (caddie, poubelle, panneau), chute et rebonds calculés (mise en scène)
exec(open('/root/rushes/outils/serie/ep43.py').read().split('\nif __name__')[0])
import random
LOAD=("window.__CX=window.__CX||{};if(!window.__CX.p){window.__CX.p=1;window.__CX.s={};new THREE.GLTFLoader().load('assets/3d/deb1_tornade.glb',g=>{try{g.scene.updateMatrixWorld(true);g.scene.traverse(o=>{if(!o.isMesh)return;const q=o.geometry.clone();"
 "const a=q.attributes.position,nm=q.attributes.normal,P=new Float32Array(a.count*3),N=new Float32Array(a.count*3);const gn=(t,i,k)=>{const v=t.isInterleavedBufferAttribute?t.data.array[i*t.data.stride+t.offset+k]:t.array[i*t.itemSize+k];return t.normalized?(t.array instanceof Int8Array||(t.data&&t.data.array instanceof Int8Array)?v/127:v/32767):v;};"
 "for(let i=0;i<a.count;i++)for(let k=0;k<3;k++){P[i*3+k]=gn(a,i,k);N[i*3+k]=gn(nm,i,k);}q.setAttribute('position',new THREE.BufferAttribute(P,3));q.setAttribute('normal',new THREE.BufferAttribute(N,3));q.applyMatrix4(o.matrixWorld);q.computeBoundingBox();const c=new THREE.Vector3(),e=new THREE.Vector3();q.boundingBox.getCenter(c);q.translate(-c.x,-c.y,-c.z);q.boundingBox.getSize(e);"
 "window.__CX.s[o.name]={g:q,e:[e.x/2,e.y/2,e.z/2],m:new THREE.MeshLambertMaterial({map:o.material.map,side:THREE.DoubleSide,color:new THREE.Color(1.9,1.9,2.0),emissive:0x3e3a58})};});window.__CX.ok=1;}catch(e){window.__CX.err=''+e;}});"
 "const cv=document.createElement('canvas');cv.width=cv.height=64;const x=cv.getContext('2d'),gr=x.createRadialGradient(32,32,2,32,32,32);gr.addColorStop(0,'rgba(8,2,24,1)');gr.addColorStop(.5,'rgba(8,2,24,.55)');gr.addColorStop(1,'rgba(8,2,24,0)');x.fillStyle=gr;x.fillRect(0,0,64,64);window.__CX.sh=new THREE.CanvasTexture(cv);}")
VF=float(E_("VF","17")); SC=float(E_("SC","1.6"))
# objet : [modèle, x, z, instant du choc, tours, axe (0 x, 1 z), cap, glisse x, glisse z, rebond, repos (quarts de tour)]
def PLUIE(OB):
  j=json.dumps(OB)
  init=LOAD+"window.__OB=%s;window.__OF=null;"%j
  body=("{const X=window.__CX;if(X&&X.ok){const sc=W.scene;if(window.__OF!==window.__OB){window.__OF=window.__OB;(window.__OM||[]).forEach(q=>{sc.remove(q.m);sc.remove(q.s);});window.__OM=window.__OB.map(o=>{const S=X.s[o[0]],m=new THREE.Mesh(S.g,S.m),s=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:X.sh,transparent:true,depthWrite:false,opacity:0}));m.scale.setScalar(%g);s.rotation.x=-Math.PI/2;m.frustumCulled=s.frustumCulled=false;s.renderOrder=2;m.__k=1;sc.add(m);sc.add(s);return {m,s,e:S.e,hit:0};});}"
   "const Q=new THREE.Quaternion(),Q2=new THREE.Quaternion(),AX=[new THREE.Vector3(1,0,0),new THREE.Vector3(0,0,1)],UY=new THREE.Vector3(0,1,0),M=new THREE.Matrix4();"
   "window.__OB.forEach((o,i)=>{const q=window.__OM[i],u=T-o[3];let y,dx=0,dz=0,a;if(u<0){y=-u*%g;a=u*o[4]*6.283;}else{let t=u,v=o[9],g=15;y=0;for(let b=0;b<4;b++){const d=2*v/g;if(t<d){y=v*t-g*t*t/2;break;}t-=d;v*=0.42;if(v<0.5)break;}const k=1-Math.exp(-2.0*u);dx=o[7]*k;dz=o[8]*k;a=o[10]*1.5708*(1-Math.exp(-3.2*u));}"
   "Q.setFromAxisAngle(AX[o[5]],a);Q2.setFromAxisAngle(UY,o[6]+(u>0?(1-Math.exp(-2*u))*0.7:0));Q2.multiply(Q);M.makeRotationFromQuaternion(Q2);const E=M.elements,hy=(Math.abs(E[1])*q.e[0]+Math.abs(E[5])*q.e[1]+Math.abs(E[9])*q.e[2])*%g,x=o[1]+dx,z=o[2]+dz,gy=Math.max(0,W.GH(x,z));"
   "q.m.quaternion.copy(Q2);q.m.position.set(x,gy+hy+y-0.02,z);q.m.visible=q.m.position.y<60;q.s.position.set(x,gy+0.06,z);const r=Math.max(q.e[0],q.e[2])*%g*(2.5+y*0.10);q.s.scale.set(r,r,1);q.s.material.opacity=0.8*Math.max(0,1-y/9);"
   "if(u>=0&&u<0.085&&W.FX&&W.FX.pos){const F=W.FX;for(let b=0;b<3;b++){const an=Math.random()*6.28,k=F.i=(F.i+1)%%F.n;F.pos[k*3]=x+Math.cos(an)*0.5;F.pos[k*3+1]=gy+0.15;F.pos[k*3+2]=z+Math.sin(an)*0.5;F.v[k*3]=Math.cos(an)*3.2;F.v[k*3+1]=1.2+Math.random()*1.4;F.v[k*3+2]=Math.sin(an)*3.2;F.life[k]=0.7;F.sz[k]=0.28+Math.random()*0.25;if(F.g)F.g[k]=2;if(F.col){F.col[k*3]=0.78;F.col[k*3+1]=0.72;F.col[k*3+2]=0.95;}}}});}}")%(SC,VF,SC,SC)
  return init,body
# bulles de dialogue des passants masquées (refus du • Marketeur, V1)
BUL="W.scene.traverse(o=>{if(o.isSprite&&o.userData&&o.userData.c&&o.material)o.material.visible=false;});"
def couche(OB):  # un panneau retombe toujours à plat
  for o in OB:
    if o[0]=='panneau': o[5]=0; o[10]=1
  return OB
def Z47(k,st,v,OB,cam,n,ev,vt=None,extra="",keys="[]",V=[],body=""):
  i,b=PLUIE(couche(OB)); i2,b2=FLOTTE(V)
  return D5(k,st,v,[[st[0],st[1]-900]],cam,n,ev,vt=vt or v,keys=keys,wait=int(E_("WT","6000")),pre=int(E_("PR","6")),extra=HIDE+i2+i+extra+EX(C9+COLG+SEC+RW+PHC+b2+b+BUL+body))
random.seed(47)
def semis(n,x0,x1,z0,z1,t0,t1,mod=('caddie','caddie','caddie','poubelle','caddie','panneau')):
  return [[mod[i%len(mod)],round(random.uniform(x0,x1),2),round(z0+(z1-z0)*(i+.5)/n+random.uniform(-2,2),2),round(t0+(t1-t0)*(i+.5)/n+random.uniform(-.2,.2),2),round(random.uniform(.35,.8)*random.choice([-1,1]),2),i%2,round(random.uniform(0,6.28),2),round(random.uniform(-1.6,1.6),2),round(random.uniform(-1.6,1.6),2),round(random.uniform(3.2,5),2),random.choice([1,-1,3,1])] for i in range(n)]
# A : derrière la voiture, le premier s'écrase devant le capot et passe au-dessus du toit
OA=[['caddie',58.5,-0.6,0.30,.5,0,.5,-1.0,3.4,6.4,-3],['caddie',62.4,-7,0.75,-.5,1,2.0,.8,-1,4.5,1],['caddie',55.2,-10,1.05,.6,0,1.0,.6,1.0,4.6,1],['poubelle',58.0,-15,1.45,.5,0,4.0,-1.2,1,5,1],['caddie',62.0,-17,1.75,-.6,1,.3,.9,1.3,5,-1],['caddie',56.4,-22,2.1,.7,0,3.0,.9,1.3,5.6,1],['caddie',62.2,-25,2.5,.4,1,.3,.9,1.3,4.6,1],['caddie',57.0,-31,2.9,.5,0,1.3,-.9,1.8,5.6,3]]+semis(14,51,66,-20,-75,.4,4.2)
S={}
S["A"]=lambda n,ev:Z47("A",(60,8,PI),9,OA,T_(E_("P","c.x-1.35,2.0,c.z+7.4"),E_("T","c.x-1.2,2.3,c.z-10"),E_("F","64")),n,ev)
# B : devant la voiture, on recule avec elle, ils s'écrasent derrière et à côté
OB_=[['caddie',57.7,13.5,0.28,.5,0,.5,-.6,2.0,5.2,1],['caddie',62.9,13,0.8,-.5,1,2.0,.5,-1,4.5,1],['caddie',57.6,4.2,1.15,.6,0,1.0,-.5,2.0,5.0,3],['poubelle',62.8,3,1.7,.5,0,4.0,.8,1,4.4,1],['caddie',57.9,-4.5,2.05,-.6,1,.3,-.7,2.0,5,-1],['caddie',60.2,9,2.2,.5,0,2.6,.3,-.8,4.6,1],['caddie',57.5,-12.5,2.95,.5,0,4.3,-.5,2.2,5.2,1]]+semis(14,51,66,20,70,-.6,3.4)+semis(4,51,55.5,20,-4,.4,3.0)
S["B"]=lambda n,ev:Z47("B",(60,18,PI),9,OB_,T_(E_("P","c.x-2.5,1.35,c.z-6.6"),E_("T","c.x-1.2,2.0,c.z+6"),E_("F","62")),n,ev)
# C : la caméra tombe avec un caddie, du ciel jusqu'à la rue
OC=[['caddie',57.2,-8,2.35,.28,0,.5,-.8,-1.2,5.0,1],['caddie',60.9,-13.5,2.75,-.35,1,2.0,.5,-1,4.5,1],['caddie',53.6,-12,2.55,.4,0,1.0,.6,1.0,5.2,3],['poubelle',55.4,-18,2.05,.5,0,4.0,.8,1,4.4,1],['caddie',62.6,-22,2.2,-.4,1,.3,.9,1.3,5,-1],['panneau',58.5,-27,2.6,-.3,1,.3,.9,1.3,5,-1],['caddie',52.5,-30,2.3,.3,0,.9,.9,1.3,5,1]]+semis(10,50,66,-34,-90,1.0,3.4)
S["C"]=lambda n,ev:Z47("C",(60,float(E_("CZ0","9")),PI),9,OC,"const yy=Math.max(0,(2.35-T)*%g);"%VF+T_(E_("P","57.2+1.5,yy+3.4,-8+3.6"),E_("T","57.2-0.1,yy+0.4,-8-1.0"),E_("F","66")),n,ev)
# D : la voiture freine, les passants courent, la caméra monte vers le ciel
OD=[['caddie',57.0,-5.0,0.6,.6,0,.5,-.6,1.0,5.4,1],['caddie',62.6,-11,1.1,-.5,1,2.0,.5,-1,4.5,1],['caddie',54.0,-15,1.6,.5,0,1.0,.6,1.0,5.2,3]]+semis(8,52,65,-16,-60,1.2,4.0)+semis(9,54.6,57.6,8,0,3.0,6.6,("caddie",))+semis(6,62.6,64.4,8,-2,3.1,6.6,("caddie","poubelle"))+semis(8,55,64,-4,-16,2.8,6.6)+semis(10,50,67,-14,-40,2.6,6.4)
# déjà tombés quand le plan commence : la rue en est couverte, comme à la fin du plan d'avant
_r=random.Random(5)
OD+=[[('caddie','caddie','caddie','poubelle')[i%4],x+_r.uniform(-.3,.3),z,-4-_r.random(),.5,i%2,_r.uniform(0,6.28),_r.uniform(-.8,.8),_r.uniform(-.8,.8),4.0,_r.choice([1,-1,3,1])] for i,(x,z) in enumerate([(57.0,7.5),(50.6,5.5),(63.0,4.5),(56.9,1.0),(51.0,-1),(63.3,-4.5),(60.2,-7),(57.4,-10.5),(50.5,-9),(60.6,-15),(63.2,-18),(57.2,-20),(50.8,-22),(60.4,-26),(56.8,-30),(62.8,-33),(59.5,-40),(51.5,-38),(53.6,7.8),(48.8,1.5),(64.7,8.5),(62.7,-1.0)])]
S["D"]=lambda n,ev:Z47("D",(60,14,PI),8,OD,"const s_=(u=>u*u*(3-2*u))(Math.max(0,Math.min(1,(T-2.4)/1.3)));"+T_(E_("P","c.x-1.35,2.0,c.z+7.4"),E_("T","c.x-1.15,1.8+13*s_,c.z-10"),E_("F","63+6*s_")),n,ev,keys="[[%s,99,0,-1,0]]"%E_("KB","0.55"),
  extra=RUN("__HU2",LOOKS[0],"56.4","-8")+RUN("__LI2",LOOKS[2],"57.6","-14")+RUN("__HUM",LOOKS[3],"54.4","-11"),body="window.__HU2.position.set(54.6,0.02,-16+5.4*T);window.__LI2.position.set(65.5,0.02,-22+5.6*T);window.__HUM.position.set(52.9,0.02,-20+5.2*T);if(c.v<0)c.v=0;")
if __name__=="__main__" and len(sys.argv)>2:
  run([S[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
