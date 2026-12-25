# Série neige, 26.12 · 9 : « Caméra 07. 3 h 12. » (la soucoupe du jeu emporte la citadine) · 10 : « Je suis monté pour voir si elle était rentrée. » (grande roue)
exec(open('/root/w/n24/nlib.py').read())
E_=os.environ.get
T_=lambda p,t,f:"return {p:[%s],t:[%s],fov:%s};"%(p,t,f)
OFF="window.__EX=null;window.__gk=0;window.__lk=0;for(const k of ['__SUVR','__GIV','__REN','__CIT','__U2','__GLW','__HUM'])if(window[k])window[k].visible=false;if(window.__GL)window.__GL.intensity=0;{const W9=window.__W();if(W9.P.dmgs)W9.P.dmgs={};if(window.__DMG)window.__DMG.dirty=true;W9.FAIR.wheel.__fx=null;}"
# doublure de la soucoupe du jeu (mêmes pièces), son rayon, sa lueur au sol, une citadine garée et le livreur
MK=("{const W9=window.__W(),U=window.__UFO();const add=(k,f)=>{if(!window[k]){window[k]=f();W9.scene.add(window[k]);}const m=window[k];m.__hid=1;delete m.visible;m.visible=true;if(!m.parent)W9.scene.add(m);return m;};"
"add('__CIT',()=>{const m=W9.makeCar(W9.CARS.find(q=>q.id==='citadine'));m.rotation.order='YXZ';return m;});"
"add('__U2',()=>{const g=new THREE.Group();U.mesh.children.forEach(c=>{if(c===U.beam||(U.crew||[]).includes(c))return;const q=c.clone();if(c===U.dome)q.material=c.material.clone();g.add(q);});g.__b=new THREE.Mesh(new THREE.CylinderGeometry(1.6,4.6,1,32,1,true),new THREE.MeshBasicMaterial({color:0x9dffc8,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));g.add(g.__b);g.traverse(o=>{o.frustumCulled=false;});return g;});"
"add('__GLW',()=>{const cv=document.createElement('canvas');cv.width=cv.height=128;const q=cv.getContext('2d'),r=q.createRadialGradient(64,64,2,64,64,63);r.addColorStop(0,'rgba(170,255,205,1)');r.addColorStop(.45,'rgba(90,255,170,.55)');r.addColorStop(1,'rgba(40,200,120,0)');q.fillStyle=r;q.fillRect(0,0,128,128);const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(cv),transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));m.rotation.x=-Math.PI/2;return m;});"
"if(!window.__GL){window.__GL=new THREE.PointLight(0x8dffbf,0,60,1.6);W9.scene.add(window.__GL);}"
"window.__SM=k=>k<=0?0:k>=1?1:k*k*(3-2*k);"
# pose : soucoupe (x,y,z), rayon b (0..1) jusqu'au sol gy, voiture (x,y,z,h,tangage)
"window.__POSE=(T,u,b,gy,c)=>{const g=window.__U2,m=window.__CIT,G=window.__GLW,L=window.__GL;if(u)g.traverse(o=>{o.visible=true;});g.visible=!!u;if(u){g.position.set(u[0],u[1],u[2]);g.rotation.set(u[3]||0,T*1.6,u[4]||0);g.__b.visible=b>0.01;const H=u[1]-gy;g.__b.scale.set(1,H,1);g.__b.position.y=-H/2;g.__b.material.opacity=b*(0.17+0.035*Math.sin(T*8));}"
"const n=u?Math.max(0,1-(u[1]-gy)/60):0,pw=n*(0.35+0.65*b);G.visible=pw>0.01;if(u)G.position.set(u[0],gy+0.14,u[2]);G.scale.set(13+5*b,13+5*b,1);G.material.opacity=(window.__gk||0.36)*pw;L.intensity=(window.__lk||1.05)*pw;if(u)L.position.set(u[0],u[1]-3,u[2]);"
"if(c){m.visible=true;m.position.set(c[0],c[1],c[2]);m.rotation.set(c[4]||0,c[3]||0,c[5]||0);}else m.visible=false;};}")
EX=lambda b:"window.__EX=()=>{if(!window.__T0)return;const W=window.__W(),S=window.__SM,T=(performance.now()-window.__T0)/1000+%s;%s};"%(E_("T0","0"),b)
def D(k,start,camb,n,ev,extra,wait=9000,pre=6): # la voiture du joueur est à l'arrêt derrière la caméra
  return DSHOT(k,"citadine",start,0,[[start[0],start[1]+300]],camb,n,vt=0,wait=int(E_("WT",str(wait))),every=ev,extra=OFF+extra,keys="[[0,99,0,0,1]]",pre=pre)
# ---------- 9 · caméra de rue
CX,CZ=float(E_("CX","-5.4")),float(E_("CZ","-78"))
CAM9=T_(E_("P9","3.4,4.6,-57"),E_("T9","-4.3,6.4,-78"),E_("F9","66"))
UY=float(E_("UY","15.5"))
ACT9=EX("const a=S((T-0.7)/2.3),o=S((T-5.5)/0.9),y=%f+(1-a)*55+o*o*70+0.35*Math.sin(T*2.1);const u=T>0.7&&o<1?[%f+0.8+(1-a)*9+Math.sin(T*1.7)*0.4*(1-o)-o*14,y,%f-(1-a)*16-o*60,Math.cos(T*1.5)*0.05,Math.sin(T*1.9)*0.07+o*0.35]:null;"
 "const b=S((T-3.0)/0.35)*(1-S((T-5.35)/0.2)),l=S((T-3.45)/1.8);const c=l<1?[%f+0.8*l,l*l*%f+(T>3.2&&l<=0?0.03*Math.sin(T*60):0),%f,Math.PI+l*2.2,0.16*Math.sin(l*7),0.20*Math.sin(l*5)]:null;window.__POSE(T,u,b,0,c);"%(UY,CX,CZ,CX,UY-2.6,CZ))
S={}
S["9A"]=lambda n,ev:D("9A"+E_("SFX",""),(2.2,-20,0),CAM9,n,ev,MK+ACT9)
HUM="{const W9=window.__W();if(!window.__HUM){const h=W9.makeHuman({shirt:0xd8632a,pants:0x26324a,hair:0x2a1c12});W9.scene.add(h);W9.setClip(h,'Idle_Loop',1);h.userData.manual=true;window.__HUM=h;}const h=window.__HUM;h.__hid=1;delete h.visible;h.visible=true;h.position.set(%s);h.rotation.y=%s;}"
S["9C"]=lambda n,ev:D("9C",(2.2,-20,0),CAM9,n,ev,MK+HUM%("%f,0,%f"%(CX+0.7,CZ+0.6),E_("RH","2.6"))+EX("window.__POSE(T,null,0,0,null);const h=window.__HUM;h.rotation.y=%s+0.9*Math.sin(T*1.5);"%E_("RH","2.6")))
# toit : elle s'éloigne au-dessus de la ville avec la voiture dessous
S["9B"]=lambda n,ev:D("9B",(2.2,-20,0),T_(E_("P9B","7,31,-34"),E_("T9B","-2+1*T,34+1.5*T,-110"),E_("F9B","60")),n,ev,MK+EX("const e=T/3,x=9-7*e,y=37+16*e+0.5*Math.sin(T*2),z=-52-26*T-10*T*T;window.__POSE(T,[x,y,z,-0.16,Math.sin(T*1.9)*0.1],0,0,[x,y-3.4,z,1.2+T*1.3,0.18*Math.sin(T*2.2),0.2*Math.sin(T*1.7)]);window.__U2.__b.visible=true;window.__U2.__b.scale.set(.8,5,.8);window.__U2.__b.position.y=-2.5;window.__U2.__b.material.opacity=0.3;"))
# ---------- 10 · grande roue (x -575, y 39,6, z -56, rayon 32), la ville est vers +x
WX,WY,WZ=-575.0,39.6,-56.0
PX_,PZ_=float(E_("PX","-541")),float(E_("PZ","-50"))
PV=(-600,-20,0) # derrière la roue, jamais dans le champ
GOND="const F=W.FAIR,g0=F.gond[0];F.wheel.rotation.x=(%s)-g0.a;"  # la nacelle 0 est à l'angle voulu (0 = côté +z, PI/2 = sommet)
SEAT=lambda ang:"const an=%s,gx=-575,gy_=39.6+Math.sin(an)*32.4,gz=-56+Math.cos(an)*32.4;"%ang
A1="(0.35+0.17*T)"
S["10A"]=lambda n,ev:D("10A",PV,SEAT(A1)+T_("gx+2.5,gy_-1.9,gz","gx+30,gy_-13.5+2.6*T,gz-9+2.0*T",E_("F10","66")),n,ev,MK+EX(GOND%A1.replace('T','(T+0.0167)')+"window.__POSE(T,null,0,0,null);"))
SIT="{const W9=window.__W();if(!window.__HUM){const h=W9.makeHuman({shirt:0xd8632a,pants:0x26324a,hair:0x2a1c12});W9.scene.add(h);h.userData.manual=true;window.__HUM=h;}const h=window.__HUM;W9.setClip(h,'Sitting_Idle_Loop',1);h.__hid=1;delete h.visible;h.visible=true;h.scale.setScalar(0.95);}"
GM="const h=window.__HUM,gp=F.gond[0].g.position;(F.gond[0].ppl||[]).forEach(p=>{p.visible=false;});h.position.set(gp.x-0.5,gp.y-3.72,gp.z);h.rotation.y=Math.PI/2;"
S["10E"]=lambda n,ev:D("10E"+E_("SFX",""),PV,SEAT(E_("AE","(0.45+0.16*T)"))+T_(E_("PE","gx-4.2,gy_-1.2,gz+4.6-0.25*T"),E_("TE","gx+6,gy_-3.4,gz-3.6"),E_("FE","62")),n,ev,MK+SIT+EX(GOND%E_("AE","(0.45+0.16*T)")+"window.__POSE(T,null,0,0,null);"+GM))
S["10B"]=lambda n,ev:D("10B",PV,SEAT("(1.35+0.05*T)")+T_("gx+2.5,gy_-2.0,gz","gx+100,gy_-26,gz+48-36*T","48"),n,ev,MK+EX(GOND%"1.35+0.05*T"+"window.__POSE(T,null,0,0,null);"))
CAR10="[%f,Math.max(2.6,uy-4.2-%s),%f,%s,0.10*Math.sin(T*2.2),0.12*Math.sin(T*1.7)]"
S["10C"]=lambda n,ev:D("10C",PV,SEAT("(1.45+0.04*T)")+T_("gx+2.5,gy_-1.6,gz","-556,72.5-4.6*T-3.2*T*T,-56+0.5*T","62"),n,ev,MK+EX(GOND%"1.45+0.04*T"+"const uy=84-6*T-4.2*T*T,x=-553,z=-57+Math.sin(T*1.4)*1.2;window.__POSE(T,[x,uy,z,0.05,Math.sin(T*1.9)*0.08],0,2.6,[x,uy-3.6,z,0.9+T*0.9,0.14*Math.sin(T*2.2),0.16*Math.sin(T*1.7)]);window.__U2.__b.visible=true;window.__U2.__b.scale.set(.8,5,.8);window.__U2.__b.position.y=-2.5;window.__U2.__b.material.opacity=0.3;"))
S["10D"]=lambda n,ev:D("10D",PV,T_(E_("P10D","-530.5,3.9,-43.5"),E_("T10D","-542,9.2-1.2*Math.min(1,T/2),-50.5"),E_("F10D","70")),n,ev,MK+EX("window.__gk=0.15;window.__lk=0.45;"+GOND%"1.6+0.045*T"+"const l=S(T/1.75),o=S((T-2.5)/0.9),uy=19+0.3*Math.sin(T*2)+o*o*70;window.__POSE(T,o<1?[%f-o*20,uy,%f-o*30,0.04,Math.sin(T*1.9)*0.06+o*0.3]:null,1-S((T-2.2)/0.25),2.6,[%f,2.6+10*(1-l),%f,-0.7-(1-l)*1.8,0.13*Math.sin((1-l)*6),0.16*Math.sin((1-l)*5)]);"%(PX_,PZ_,PX_,PZ_)))
if __name__=="__main__":
  run([S[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
