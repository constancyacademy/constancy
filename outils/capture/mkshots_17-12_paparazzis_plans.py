exec(open('/root/w/po/po.py').read())
# paparazzis_b1 : la Constancy City (nacre) suivie par 2 voitures noires de paparazzis qui flashent, avenue des arches (cap +z)
LX=float(os.environ.get("LX","-0.6")); LX2=float(os.environ.get("LX2","-4.2")); Z0=float(os.environ.get("Z0","-90"))
PA={"x":LX,"z":Z0,"r":0,"g":[["L",600]]}; PB={"x":LX2,"z":Z0,"r":0,"g":[["L",600]]}
V=float(os.environ.get("V","17"))
MK=("{const W9=window.__W();const mk=(k,f)=>{if(!window[k]){const g=f();W9.scene.add(g);window[k]=g;}delete window[k].visible;window[k].visible=true;if(!window[k].parent)W9.scene.add(window[k]);};"
 "mk('__P1',()=>W9.makeCar({id:'trafic',color:0x1c1c22},{model:'car_sport',keepPaint:false}));mk('__P2',()=>W9.makeCar({id:'trafic',color:0x2a2a30},{model:'car_sport',keepPaint:false}));"
 "if(window.__TXI){window.__TXI.position.set(0,-80,0);}"
 "if(!window.__FTX){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(0.18,'rgba(235,240,255,0.95)');g.addColorStop(0.45,'rgba(200,215,255,0.35)');g.addColorStop(1,'rgba(200,215,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);window.__FTX=new THREE.CanvasTexture(c);}"
 "['__P1','__P2'].forEach(k=>{const m=window[k];if(m.__fl)return;m.__fl=[];for(let f=0;f<2;f++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:window.__FTX,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true}));s.scale.set(3.2,3.2,1);s.position.set(f?-0.75:0.75,1.45,0.4);s.visible=false;s.renderOrder=9;m.add(s);m.__fl.push(s);}const L=new THREE.PointLight(0xdfe6ff,0,18,2);L.position.set(0,1.6,0.6);m.add(L);m.__L=L;});}")
SIM=("const W7=window.__W();const PA=%s,PB=%s;const V=%f;const nm='';"
 "const put=(g,P,s,v,brk)=>{const q=window.__PATH(P,s);const a=window.__PATH(P,s+1.35),b=window.__PATH(P,s-1.35);const y=window.__DKH(q[0],q[1],nm),ya=window.__DKH(a[0],a[1],nm),yb=window.__DKH(b[0],b[1],nm);g.rotation.order='YXZ';g.position.set(q[0],Math.max(y,(ya+yb)/2),q[1]);g.rotation.set(-Math.atan2(ya-yb,2.7),q[2],0);if(window.__lt!=null&&T>window.__lt)W7.spinWheels(g,v,0,T-window.__lt);try{W7.brakeLights(g,brk);}catch(e){}return [q[0],g.position.y,q[1],q[2]];};"
 "const sm=V*T+40,s1=sm-7.5-1.6*Math.sin(0.9*T),s2=sm-14.5+1.2*Math.sin(0.7*T+1);"
 "const me=put(window.__ME,PA,sm,V,false),p1=put(window.__P1,PB,s1,V,false),p2=put(window.__P2,PA,s2,V,false);window.__lt=T;"
 "const FL=(m,ph,rt)=>{const u=((T*rt+ph)%%1+1)%%1;const on=u<0.07;const k=on?1-u/0.07:0;m.__fl.forEach((s,i)=>{const v=on&&((Math.floor(T*rt+ph)+i)%%2==0||k>0.5);s.visible=v;s.material.opacity=v?Math.min(1,0.35+k):0;});m.__L.intensity=on?6*k:0;};"
 "FL(window.__P1,0.13,2.3);FL(window.__P2,0.61,1.9);const cx=me[0],cy=me[1],cz=me[2];")%(json.dumps(PA),json.dumps(PB),V)
# A : caméra basse devant la Constancy City qui recule avec elle, les 2 paparazzis derrière qui flashent
CA="return {p:[cx-0.7,cy+1.4,cz+7.4+0.25*T],t:[cx-1.6,cy+1.35,cz-9],fov:%s};"%os.environ.get("FA","50")
# B : de côté, collé au paparazzi de gauche (flash plein cadre), la Constancy City devant
CB="const k=T-2.2;return {p:[p1[0]-4.6+0.3*k,cy+1.8,p1[2]+11.5-0.7*k],t:[p1[0]+0.7,cy+0.95,p1[2]-1.2],fov:58};"
# C : drone derrière les trois, l'avenue des arches devant
CC="const k=T-4.4;return {p:[-2.3,cy+6.5-0.35*k,p2[2]-7.5+0.6*k],t:[-2.3,cy+0.6,cz+6],fov:56};"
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
