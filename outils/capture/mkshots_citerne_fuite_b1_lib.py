# citerne_fuite : citerne du jeu (ctBody recopié tel quel), flaques et étincelles déterministes, posée sur une ligne droite
CTB=("{const W5c=window.__W(),X5=window.__X();if(!window.__CTG){const g=new THREE.Group();const add=(geo,col,x,y,z,rx)=>{const m=new THREE.Mesh(geo,new THREE.MeshLambertMaterial({color:col}));m.position.set(x,y,z);if(rx)m.rotation.x=rx;g.add(m);return m;};"
 "add(new THREE.BoxGeometry(2.3,0.5,8.6),0x26262b,0,0.95,0);add(new THREE.CylinderGeometry(1.1,1.1,6,18),0xd9dde2,0,2.3,-1.1,Math.PI/2);add(new THREE.CylinderGeometry(1.13,1.13,0.8,18),0xff2d95,0,2.3,-1.1,Math.PI/2);"
 "add(new THREE.BoxGeometry(2.3,2.2,2.2),0xc8202a,0,2.05,3.1);add(new THREE.BoxGeometry(1.9,0.85,0.08),0x1b2a3a,0,2.55,4.22);"
 "const wg=new THREE.CylinderGeometry(0.52,0.52,0.38,12),wm=new THREE.MeshLambertMaterial({color:0x111114});[[1.2,3.1],[-1.2,3.1],[1.2,-0.5],[-1.2,-0.5],[1.2,-2.6],[-1.2,-2.6]].forEach(([x,z])=>{const w=new THREE.Mesh(wg,wm);w.rotation.z=Math.PI/2;w.position.set(x,0.52,z);g.add(w);});"
 "X5.scene.add(g);window.__CTG=g;"
 "const pg=new THREE.CircleGeometry(1,14),pm=new THREE.MeshBasicMaterial({color:0x3e3324,transparent:true,opacity:0.45,depthWrite:false});window.__PUD=[];for(let k=0;k<28;k++){const m=new THREE.Mesh(pg,pm);m.rotation.x=-Math.PI/2;m.renderOrder=1;X5.scene.add(m);window.__PUD.push(m);}"
 "const c=document.createElement('canvas');c.width=c.height=64;const x2=c.getContext('2d');const gr=x2.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,255,230,1)');gr.addColorStop(0.25,'rgba(255,200,90,0.9)');gr.addColorStop(0.6,'rgba(255,120,30,0.35)');gr.addColorStop(1,'rgba(255,80,0,0)');x2.fillStyle=gr;x2.fillRect(0,0,64,64);"
 "const sm=new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,color:0xffd080});window.__SPK=[];for(let k=0;k<6;k++){const s=new THREE.Sprite(sm.clone());s.frustumCulled=false;X5.scene.add(s);window.__SPK.push(s);}}"
 "const g=window.__CTG;delete g.visible;g.visible=true;window.__PUD.forEach(m=>{delete m.visible;m.visible=true;});}")
NOCT="{if(window.__CTG){const H=o=>Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});H(window.__CTG);window.__PUD.forEach(H);window.__SPK.forEach(H);}}"
# pose : citerne sur la droite z=Z, x(t)=X0+V*t (avec freinage à partir de TS sur DB secondes), cap RY
# CTPOS définit tx (position de la citerne) pour le reste du camjs
def CTPOS(X0,V,Z,RY,TS=99,DB=0.8,DIR=1,TE="T"):
  return ("const Tc=(%s);const W8c=window.__W();const _h=(n)=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s);};"
   "const _V=%f,_TS=%f,_DB=%f,_D=%d;const _xs=(u)=>u<=_TS?_V*u:_V*_TS+_V*Math.min(u-_TS,_DB)-0.5*_V/_DB*Math.pow(Math.min(u-_TS,_DB),2);"
   "const tx=%f+_D*_xs(Tc),tz=%f;const gC=window.__CTG;gC.position.set(tx,W8c.GH(tx,tz),tz);gC.rotation.order='YXZ';gC.rotation.y=%s;"
   "{const P=window.__PUD;const kmax=Math.floor(Math.min(Tc,_TS+_DB)/0.22);let j=0;for(let k=kmax;k>kmax-28;k--){const m=P[j++];const tk=k*0.22;if(tk<0){m.position.set(0,-999,0);continue;}const bx=%f+_D*_xs(tk)-_D*4.5;m.position.set(bx,W8c.GH(bx,tz)+0.04,tz+(_h(k)-0.5)*0.6);m.scale.setScalar(0.45+_h(k+0.5)*0.45);}}"
   "{const S=window.__SPK;const run=Tc<_TS+_DB*0.6;S.forEach((s,i)=>{const per=0.42+0.13*i,ph=_h(i)*per;const u=(Tc+ph)%%per;const cyc=Math.floor((Tc+ph)/per);const life=0.35-u;if(!run||life<=0){delete s.visible;s.visible=false;return;}delete s.visible;s.visible=true;const bx=tx-_D*4.2+(_h(cyc*7+i)-0.5)*1.4,bz=tz+(_h(cyc*13+i)-0.5)*1.4;s.position.set(bx,W8c.GH(bx,bz)+0.4,bz);s.scale.setScalar(0.9+_h(cyc*3+i+Math.floor(Tc*60))*0.8);s.material.opacity=Math.min(1,life*3);});}"
   )%(TE,V,TS,DB,DIR,X0,Z,RY,X0)
# voiture du joueur (window.__SUVG) avec le même profil de freinage
def GTPOS(X0,V,Z,TS=99,DB=0.8,TE="T"):
  return ("const Tg=(%s);const _xg=(u)=>u<=%f?%f*u:%f*%f+%f*Math.min(u-%f,%f)-0.5*%f/%f*Math.pow(Math.min(u-%f,%f),2);"
   "const _vg=(u)=>u<=%f?%f:Math.max(0,%f*(1-(u-%f)/%f));"
   "const g=window.__SUVG;const cx=%f+_xg(Tg),cz=%f;g.position.set(cx,W8c.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=Math.PI/2;"
   "if(window.__lt!=null&&Tg>window.__lt){W8c.spinWheels(g,_vg(Tg),0,Tg-window.__lt);}window.__lt=Tg;")%(TE,TS,V,V,TS,V,TS,DB,V,DB,TS,DB,TS,V,V,TS,DB,X0,Z)
