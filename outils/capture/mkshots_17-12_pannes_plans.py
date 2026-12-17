exec(open('/root/w/po/po.py').read())
# panne_b1 : SUV rouge en panne warnings allumés sur l'avenue des arches (nuit), la Constancy City nacre ralentit et s'arrête à côté
SZ=float(os.environ.get("SZ","40")); SX=-5.7; LX=-2.9
PA={"x":LX,"z":SZ-48+0.6,"r":0,"g":[["L",400]]}
MK=("{const W9=window.__W();if(window.__P1){window.__P1.visible=false;window.__P2.visible=false;}if(window.__TXI){window.__TXI.position.set(0,-80,0);}"
 "if(!window.__FTX){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(0.18,'rgba(235,240,255,0.95)');g.addColorStop(0.45,'rgba(200,215,255,0.35)');g.addColorStop(1,'rgba(200,215,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);window.__FTX=new THREE.CanvasTexture(c);}"
 "if(!window.__SUV){const def=Object.assign({},W9.CARS.find(q=>q.id==='suv')||W9.CARS[0],{color:0xc23a2e});const m=W9.makeCar(def);W9.scene.add(m);window.__SUV=m;m.__hz=[];[[0.85,2.1],[-0.85,2.1],[0.85,-2.1],[-0.85,-2.1]].forEach(([x,z])=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:window.__FTX,color:0xffa21a,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));s.scale.set(2.1,2.1,1);s.position.set(x,0.85,z);m.add(s);m.__hz.push(s);});const L=new THREE.PointLight(0xffa21a,0,14,2);L.position.set(0,1.2,0);m.add(L);m.__L=L;"
 "const c2=document.createElement('canvas');c2.width=4;c2.height=256;const x2=c2.getContext('2d');const g2=x2.createLinearGradient(0,0,0,256);g2.addColorStop(0,'rgba(255,162,26,0)');g2.addColorStop(0.6,'rgba(255,162,26,0.25)');g2.addColorStop(1,'rgba(255,162,26,0.75)');x2.fillStyle=g2;x2.fillRect(0,0,4,256);"
 "const gg=new THREE.CylinderGeometry(2.6,1.6,60,24,1,true);gg.translate(0,30,0);const bm=new THREE.Mesh(gg,new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c2),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}));W9.scene.add(bm);window.__BEAM=bm;}"
 "if(window.__SUV&&!window.__SUV.__L){const L=new THREE.PointLight(0xffa21a,0,14,2);L.position.set(0,1.2,0);window.__SUV.add(L);window.__SUV.__L=L;window.__SUV.__hz.forEach(s=>s.scale.set(2.1,2.1,1));}const yy=window.__DKH(%f,%f,'');window.__SUV.position.set(%f,yy,%f);window.__SUV.rotation.set(0,0,0);window.__BEAM.position.set(%f,yy,%f);}")%(SX,SZ,SX,SZ,SX,SZ)
SIM=("const W7=window.__W();const PA=%s;const nm='';"
 "const put=(g,P,s,v,brk)=>{const q=window.__PATH(P,s);const a=window.__PATH(P,s+1.35),b=window.__PATH(P,s-1.35);const y=window.__DKH(q[0],q[1],nm),ya=window.__DKH(a[0],a[1],nm),yb=window.__DKH(b[0],b[1],nm);g.rotation.order='YXZ';g.position.set(q[0],Math.max(y,(ya+yb)/2),q[1]);g.rotation.set(-Math.atan2(ya-yb,2.7),q[2],0);if(window.__lt!=null&&T>window.__lt)W7.spinWheels(g,v,0,T-window.__lt);try{W7.brakeLights(g,brk);}catch(e){}return [q[0],g.position.y,q[1],q[2]];};"
 "const u=Math.min(Math.max(T-2.0,0),2.0);const sm=16*Math.min(T,2.0)+16*u-4*u*u;const v=T<2?16:Math.max(0,16-8*u);"
 "const me=put(window.__ME,PA,sm,v,T>1.95&&T<5.2);window.__lt=T;"
 "[window.__SUV,window.__BEAM].forEach(o=>{if(o){delete o.visible;o.visible=true;o.__hid=1;}});const bl=Math.floor(T*2.4)%%2===0;window.__SUV.__hz.forEach(q=>q.visible=bl);window.__BEAM.material.opacity=0.34+0.08*Math.sin(T*5);if(window.__SUV.__L)window.__SUV.__L.intensity=bl?5:0;"
 "const cx=me[0],cy=me[1],cz=me[2];const SZ=%f,SX=%f;")%(json.dumps(PA),SZ,SX)
CA="return {p:[-3.0,cy+1.15,SZ+14-0.3*T],t:[-4.7,cy+1.3,SZ-20],fov:56};"
CB="const k=T-2.2;return {p:[0.6-0.2*k,cy+1.5,SZ+8.2-0.35*k],t:[-4.3,cy+0.85,SZ-0.4],fov:56};"
CC="const k=T-4.4;return {p:[-0.4,cy+4.5+1.6*k,SZ-9+1.2*k],t:[-4.3,cy+0.6,SZ+1.5],fov:60};"
S_={"A":CA,"B":CB,"C":CC}
D={}
HIDEFX="{const g=window.__ME;if(g&&g.userData.nacre){const U=g.userData.nacre;U.em=[];['fx','pool','beams','halo','haloS','under','trail','tr'].forEach(k=>{const o=U[k];(Array.isArray(o)?o:[o]).forEach(q=>{if(q&&q.isObject3D&&!q.__h){q.__h=1;Object.defineProperty(q,'visible',{configurable:true,get:()=>false,set:()=>{}});}});});}}"
if __name__=="__main__":
  out=sys.argv[1]; Wd=int(sys.argv[2])
  sh=[PSHOT("w0",SIM+CA,D,2,pre=3,extra=MK,cid="nacre",wait=3000,dt=int(os.environ.get("DT","840")))]
  for a in sys.argv[3:]:
    q=a.split(':'); k=q[0]; t0=float(q[1]); n=int(q[2]); ev=int(q[3]) if len(q)>3 else 1
    sh.append(PSHOT(k+"_%03d"%int(round(t0*100)),SIM+S_[k],D,n,t0=t0,every=ev,extra=MK+HIDEFX,cid="nacre",pre=int(os.environ.get("PRE","14")),dt=int(os.environ.get("DT","840"))))
  print(run(sh,out,w=Wd,h=Wd*16//9))
