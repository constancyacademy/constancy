# Lot du 27.12 : traces en rond (11), jacuzzi au 88e (12), sa panne à lui (13), saut avec un colis (14)
exec(open('/root/rushes/outils/serie/ep25.py').read().split('# ---------- 5 ·')[0])
exec("SUV=lambda"+open('/root/rushes/outils/serie/ep25.py').read().split("SUV=lambda")[1].split("PX,PZ=")[0])
CHASE=lambda b,l,h,a,al,ty,f:T_("c.x-vx*%s+rx*(%s),cy+%s,c.z-vz*%s+rz*(%s)"%(b,l,h,b,l),"c.x+vx*%s+rx*(%s),cy+%s,c.z+vz*%s+rz*(%s)"%(a,al,ty,a,al),f)
EX=lambda b:"window.__EX=()=>{if(!window.__T0)return;const W=window.__W(),T=(performance.now()-window.__T0)/1000;%s};"%b
def TOP(k,x,z,h,start=(-2.4,-40,PI),f=60): return D5(k,start,0,[[start[0],-400]],"return {p:[%s,%s,%s],t:[%s,0,%s],fov:%s};"%(x,h,z+0.5,x,z,f),1,1,keys="[[0,99,0,0,1]]",wait=3000)
DOUX=open('/root/rushes/outils/serie/ep26.py').read().split('DOUX="')[1].split('"\n')[0]
_e4=open('/root/rushes/outils/serie/ep4.py').read(); exec(_e4.split('def S4')[0].replace("exec(open('/root/w/n24/nlib.py').read())",'')); os.environ.pop('DT',None)
NOSM="window.__W().scene.traverse(o=>{if(o.isSprite&&o.scale.x>2.5&&o.material.color.getHex()===0xb8aa98)o.material.visible=false;});"
# ---------- 11 · des traces dans la neige vierge de l'esplanade, en rond autour de l'allée de palmiers
# une boucle fermée : deux droites (x = cx ± R) et deux demi-tours ; chaque tour est un peu décalé
CX,Z0,Z1,R0=0.0,507.3,552.7,28.0
def LOOP(off,ph=0,step=0.7):
  P=[];R=R0+off;L1=Z1-Z0;N=2*L1+2*math.pi*R;s=0
  while s<N:
    if s<L1: x,z=CX+R,Z1-s
    elif s<L1+math.pi*R: a=(s-L1)/R; x,z=CX+R*math.cos(a),Z0-R*math.sin(a)
    elif s<2*L1+math.pi*R: x,z=CX-R,Z0+(s-L1-math.pi*R)
    else: a=(s-2*L1-math.pi*R)/R; x,z=CX-R*math.cos(a),Z1+R*math.sin(a)
    u=s/N*2*math.pi; w=0.6*math.sin(3*u+ph)+0.3*math.sin(7*u+2*ph); x+=w*(x-CX)/R; z+=w*(max(0,z-Z1)-max(0,Z0-z))/R
    P.append([round(x,2),round(z,2)]); s+=step
  P.append(P[0]); return P
OFFS=[(0,0.3),(2.3,1.9),(-2.2,3.1),(4.4,4.4)]
def LAY(paths):
  return ("{const W9=window.__W(),K=W9.SKID;window.__LAY=()=>{if(!K.dirt)return;const D=K.dirt,m=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler(),v=new THREE.Vector3(),s=new THREE.Vector3(0,-99,0),o1=new THREE.Vector3(1,1,1);m.compose(s,q,o1);for(let i=0;i<K.n;i++)D.setMatrixAt(i,m);let k=0;"
   "for(const P of %s)for(let i=0;i<P.length-1&&k<K.n-420;i++){const [x0,z0]=P[i],[x1,z1]=P[i+1],dx=x1-x0,dz=z1-z0,L=Math.hypot(dx,dz),a=Math.atan2(dx,dz),gx=(x0+x1)/2,gz=(z0+z1)/2;e.set(0,a,0);q.setFromEuler(e);s.set(1,1,L+0.05);for(const o of [-0.78,0.78]){const X=gx+Math.cos(a)*o,Z=gz-Math.sin(a)*o;v.set(X,W9.GH(X,Z)+0.05,Z);m.compose(v,q,s);D.setMatrixAt(k++,m);}}"
   "K.di=k%%K.n;K.last=null;const A=D.instanceMatrix;if(A.updateRange){A.updateRange.offset=0;A.updateRange.count=-1;}A.needsUpdate=true;console.log('LOG traces '+k);};window.__LAY();}")%json.dumps(paths)
def S11(k,n,ev,cam,laps,s0,off,vt=9,pre=30):
  # part à l'abscisse s0 du tour « off », suit la boucle
  P=LOOP(*off); i0=int(s0/0.7); W_=[P[(i0+j*8)%(len(P)-1)] for j in range(1,60)]; a=P[i0%(len(P)-1)]; b=P[(i0+3)%(len(P)-1)]
  return D5(k,(a[0],a[1],math.atan2(b[0]-a[0],b[1]-a[1])),vt,W_,cam,n,ev,vt=vt,look=6,pre=pre,extra=LAY([LOOP(*o,step=1.0) for o in laps])+DOUX.replace("const W=window.__W();","const W=window.__W();"+NOSM,1))
S["11A"]=lambda n,ev:S11("11A",n,ev,CHASE(6.2,1.5,2.1,14,-0.6,0.2,58),OFFS[:1],20,(0.35,0.3))
S["11B"]=lambda n,ev:S11("11B",n,ev,T_("c.x+fx*5.2+rx*2.2,cy+0.55,c.z+fz*5.2+rz*2.2","c.x-fx*3,cy+0.7,c.z-fz*3",56),OFFS[:1],60,(0.35,0.3))
S["11C"]=lambda n,ev:S11("11C",n,ev,CHASE(6.0,-1.6,2.4,13,0.8,0.0,58),OFFS[:2],150,(1.2,1.0))
S["11D"]=lambda n,ev:S11("11D",n,ev,CHASE(5.6,0.2,3.0,12,0.2,-0.4,60),OFFS[:4],3,(1.2,1.0))
S["11E"]=lambda n,ev:S11("11E",n,ev,"const u=Math.max(0,Math.min(1,(T-1.0)/2.4)),q=u*u*(3-2*u),px=c.x-vx*7-rx*1.2,pz=c.z-vz*7-rz*1.2;return {p:[px*(1-q)+0.5*q,3.2+101*q*q+6*q,pz*(1-q)+(543)*q],t:[(c.x+vx*6)*(1-q),0.6*(1-q),(c.z+vz*6)*(1-q)+530*q],fov:60};",OFFS[:4],float(E_("S11","138")),(1.1,1.0))
# ---------- 12 · villa sur l'archipel : la piscine de la visite, sous la neige
AP=("{const W9=window.__W();if(!window.__AW){const id='villa',S9=W9.APT_SPEC[id],AG=W9.AGENCE;const L=Array.isArray(AG)?AG:Object.values(AG).flat();const A=L.find(q=>q&&q.id===id)||{id,at:()=>({x:0,z:0})};const sp=W9.aptSpot(A),g=W9.buildApt(A);g.position.set(sp.x,sp.y,sp.z);g.rotation.y=sp.ry;"
 "g.traverse(o=>{if(!o.isMesh)return;const d=o.geometry.type==='PlaneGeometry'&&o.position.z>S9.D/2;(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>{m.userData.noSnow=true;});});"
 "window.__EAU={value:0};const pm=new THREE.MeshPhongMaterial({color:0x2fb9d6,shininess:120,specular:0xffffff,emissive:0x062a33});pm.userData.noSnow=true;pm.onBeforeCompile=sh=>{sh.uniforms.uSway=window.__EAU;sh.vertexShader='varying vec2 vWp;\\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\n vWp=(modelMatrix*vec4(transformed,1.0)).xz;');sh.fragmentShader='uniform float uSway; varying vec2 vWp;\\n'+sh.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\\n vec2 q=vWp*1.7; float c=sin(q.x+uSway*1.9+sin(q.y*1.3+uSway))+sin(q.y*1.2-uSway*1.5+sin(q.x*0.9-uSway*0.7))+sin((q.x+q.y)*0.8+uSway*2.3); gl_FragColor.rgb+=vec3(0.20,0.32,0.34)*pow(max(0.0,c/3.0),2.5)-vec3(0.05,0.10,0.08)*pow(max(0.0,-c/3.0),1.5);');};g.traverse(o=>{const q=o.geometry&&o.geometry.parameters;if(o.isMesh&&q&&q.width===S9.W-4&&q.height===4&&pm){o.material=pm;const uv=o.geometry.attributes.uv;for(let k=0;k<uv.count;k++)uv.setXY(k,uv.getX(k)*(S9.W-4)/3.5,uv.getY(k)*4/3.5);uv.needsUpdate=true;}});W9.scene.add(g);g.updateMatrixWorld(true);window.__AW=g;window.__SP=sp;const lp=new THREE.Vector3(0,S9.H-.6,0).applyMatrix4(g.matrixWorld);window.__HL=()=>{const h=W9.homeLight;h.position.copy(lp);h.distance=S9.W*1.5;h.intensity=%s;h.visible=true;};}window.__AW.visible=true;window.__HV=()=>{const e=W9.APTX.list.find(q=>q.a&&q.a.id==='villa');if(e){(e.hide||[]).forEach(m=>{m.visible=false;});if(e.g)e.g.visible=false;}};}")%E_("HI","0.5")
LC=lambda p,t,f:"if(window.__HL)window.__HL();if(window.__HV)window.__HV();if(window.__EAU)window.__EAU.value=T;const A_=q=>new THREE.Vector3(q[0],q[1],q[2]).applyMatrix4(window.__AW.matrixWorld);const P=A_([%s]),Q=A_([%s]);return {p:[P.x,P.y,P.z],t:[Q.x,Q.y,Q.z],fov:%s};"%(p,t,f)
def HUMX(v,look,clip,x,y,z,ry,sc=1): # personnage v posé dans le repère de la villa
  return ("{const W9=window.__W();if(!window.%(v)s){const h=W9.makeHuman(%(l)s);W9.scene.add(h);h.userData.manual=true;window.%(v)s=h;h.traverse(q=>{const u=q.material&&q.material.userData&&q.material.userData.u;if(u&&u.cCut&&'%(v)s'!=='__FE2')u.cCut.value.w=1;});}const h=window.%(v)s;W9.setClip(h,'%(c)s',1);h.__hid=1;delete h.visible;h.visible=true;h.scale.setScalar(%(s)s);const p=new THREE.Vector3(%(x)s,%(y)s,%(z)s);if(window.__LOC)p.applyMatrix4(window.__AW.matrixWorld);h.position.copy(p);h.rotation.y=%(r)s;}")%dict(v=v,l=look,c=clip,x=x,y=y,z=z,r=ry,s=sc)
LIV="{shirt:0xffffff,print:0xffffff,pants:0x2b4a8c,shoes:0x101014,hair:0x1a1a1a,skin:0xc68a5e,collar:true,full:true}"
BAIN="{shirt:0xffffff,print:0xffffff,pants:0x2459a8,shoes:0x101014,hair:0x1a1a1a,skin:0xc68a5e,collar:true,full:true}"
HIDE12="for(const q of ['__HUM','__LIV','__FEM','__HU2','__LI2','__FE2','__BOX','__BAI','__AP','__AV','__AW','__CIT','__SUVR','__TX','__CO','__C3','__GT','__TR','__DX','__DG','__DR'])if(window[q])window[q].visible=false;"
FEM="{female:true,shirt:0x19c8d8,print:0x19c8d8,pants:0xf2f2f6,shoes:0x101014,hair:0x3a2015,skin:0xf2cfb3,collar:true,full:true}"
def V12(k,n,ev,cam,ex=""): return D5(k,(-2.4,-40,PI),0,[[-2.4,-400]],cam,n,ev,keys="[[0,99,0,0,1]]",wait=int(E_("WT","9000")),extra="window.__LOC=1;"+HIDE12+AP+ex)
BOX=lambda x,y,z,s=0.62,ry=0.4:"{const W9=window.__W();if(!window.__BOX){window.__BOX=new THREE.Group();const g=window.__BOX,b=new THREE.Mesh(new THREE.BoxGeometry(1,.72,.8),new THREE.MeshLambertMaterial({color:0xb9854f})),t=new THREE.Mesh(new THREE.BoxGeometry(.16,.73,.81),new THREE.MeshLambertMaterial({color:0xe8d2a8}));b.material.userData.noSnow=t.material.userData.noSnow=true;g.add(b,t);W9.scene.add(g);}const g=window.__BOX;g.visible=true;g.scale.setScalar(%s);const p=new THREE.Vector3(%s,%s,%s);if(window.__LOC)p.applyMatrix4(window.__AW.matrixWorld);g.position.copy(p);g.rotation.y=%s;}"%(s,x,y,z,ry)
FA=(-1564,413,-1787,702)
def FR(u):
  h=math.atan2(FA[2]-FA[0],FA[3]-FA[1]); x=FA[0]+(FA[2]-FA[0])*u; z=FA[1]+(FA[3]-FA[1])*u; return (x-math.cos(h)*1.8,z+math.sin(h)*1.8,h)
S["12A"]=lambda n,ev:D5("12A",FR(.18),12,[[FA[2],FA[3]]],CHASE(6.6,1.4,2.0,16,-0.8,1.1,60),n,ev,vt=12,wait=9000,extra=HIDE12)
S["12B"]=lambda n,ev:V12("12B",n,ev,LC("-8.6+0.25*T,1.75,14.2","-1.2,0.95,8.4",56),HUMX("__LI2",LIV,"Idle_Loop","-2.6","0.02","8.7",0.4)+BOX("-1.7",0.24,"8.5"))
S["12C"]=lambda n,ev:V12("12C",n,ev,LC("0.2-0.1*T,1.55,11.6","-2.5,1.45,8.2",46),HUMX("__LI2",LIV,"Idle_Loop","-2.6","0.02","8.7",0.4)+BOX("-1.7",0.24,"8.5")+EX("const h=window.__LI2;h.rotation.y=0.6+0.9*Math.sin(T*2.1);"))
S["12D"]=lambda n,ev:V12("12D",n,ev,LC("-4.6,1.15,14.9-0.15*T","0.6,0.75,9.2",50),HUMX("__BAI",BAIN,"Sitting_Idle_Loop","0","-1.02","10.4",0.0)+BOX("1.5",0.24,"8.45"))
S["12E"]=lambda n,ev:V12("12E",n,ev,LC("-5.2+0.2*T,1.0,12.6","4,1.35,10.2",52),HUMX("__BAI",BAIN,"Sitting_Idle_Loop","0","-1.02","10.4",0.0))
S["12F"]=lambda n,ev:V12("12F",n,ev,LC("0.6,0.9,15.7","0.0,1.75,8",52),HUMX("__BAI",BAIN,"Sitting_Idle_Loop","0","-1.10","10.4",0.0)+HUMX("__FE2",FEM,"Idle_Loop","-1.15","0.02","7.9",0.0)+BOX("1.5",0.24,"8.45")+EX("window.__AW.traverse(o=>{const m=o.material;if(m&&m.shininess===120&&m.specular)m.specular.setHex(0x2a2a2a);});"))
# ---------- 13 · sa panne à lui : personne ne s'arrête, puis la conductrice du 25.12
QX,QZ=-6.2,30
def CARM(v,mk): return "{const W9=window.__W();if(!window.%s){const m=%s;W9.scene.add(m);window.%s=m;}const m=window.%s;m.__hid=1;delete m.visible;m.visible=true;if(!m.parent)W9.scene.add(m);}"%(v,mk,v,v)
CIT=SUV(QX,QZ,0).replace("'suv'","'citadine'").replace(",{color:0xc23a2e}","").replace("__SUVR","__CIT")
TRAF=lambda v,mod,col:CARM(v,"W9.makeCar({id:'trafic',color:%s},{model:'%s',keepPaint:true})"%(col,mod))
# warnings de la citadine : collés à ses clignotants avant, les arrière masqués (vue de face)
HZ="const m6=window.__CIT;m6.__hz.forEach((s,i)=>{s.position.set(i%2?-0.74:0.74,0.58,i<2?1.9:-1.9);s.scale.set(0.8,0.8,1);s.visible=i<2&&(T*1.35+0.15)%1<.5;});"
# conducteur v assis dans la voiture c (repère de la voiture), à remettre à chaque image
def DRV(v,look,c,dx,dy,dz): return ("{const W9=window.__W();if(!window.%(v)s){const h=W9.makeHuman(%(l)s);W9.scene.add(h);h.userData.manual=true;window.%(v)s=h;}const h=window.%(v)s;W9.setClip(h,'Driving_Loop',1);h.__hid=1;delete h.visible;h.visible=true;}"%dict(v=v,l=look),
  "{const h=window.%s,q=window.%s;h.position.set(q.position.x+%s,q.position.y+%s,q.position.z+(%s));h.rotation.set(0,0,0);}"%(v,c,dx,dy,dz))
DX=DRV("__DX","{shirt:0x2f6a4a,print:0x2f6a4a,pants:0x20242e,shoes:0x101014,hair:0x1a1a1a,skin:0xc68a5e,full:true}","__TX",E_("DXX","0.4"),E_("DXY","-0.18"),E_("DXZ","0.1"))
DG=DRV("__DG","{female:true,shirt:0xf2f2f6,print:0xf2f2f6,pants:0x20242e,shoes:0x101014,hair:0xc9a24a,skin:0xf2cfb3,full:true}","__GT",E_("DGX","0.4"),E_("DGY","-0.34"),E_("DGZ","0.15"))
DR=DRV("__DR","{shirt:0xd8a21a,print:0xd8a21a,pants:0x2b4a8c,shoes:0x101014,hair:0x3a2015,skin:0xe0b08a,full:true}","__TR",E_("DRX","0"),E_("DRY","1.35"),E_("DRZ","0.0"))
COLG="window.__W().meMesh.traverse(q=>{const a=q.material&&q.material.userData&&q.material.userData.u;if(a&&a.cCut)a.cCut.value.w=1;});"
GO=lambda v,x,z,sp,h:"{const m=window.%s;m.position.set(%s,Math.max(0,W.GH(%s,%s)),%s);m.rotation.set(0,%s,0);try{W.spinWheels(m,%s,0,1/60);}catch(e){}}"%(v,x,x,z,z,h,sp)
def P13(k,n,ev,cam,ex="",body="",hum=(-4.3,32.2,1.2,"Idle_Loop"),st=(2.2,-70,0)):
  return D5(k,st,0,[[st[0],400]],cam,n,ev,keys="[[0,99,0,0,1]]",wait=int(E_("WT","5000")),extra="window.__LOC=0;"+HIDE12+CIT+(HUMX("__LI2",LIV,hum[3],hum[0],"0.02",hum[1],hum[2]) if hum else "")+ex+EX(HZ+body))
S["13A"]=lambda n,ev:P13("13A",n,ev,T_("-2.0-0.12*T,1.15,38.2-0.25*T","-5.0,1.05,30","50"),hum=(-4.2,33.0,0.9,"Idle_Loop"))
S["13B"]=lambda n,ev:P13("13B",n,ev,T_("-7.4,1.5,38.2","-2.5,1.05,25","56"),TRAF("__TX","car_taxi3","0xffffff")+DX[0],GO("__TX","-1.4","4+22*T","22","0")+DX[1],hum=(-3.9,32.6,2.6,"Wave"))
S["13C"]=lambda n,ev:P13("13C",n,ev,T_("3.6,1.15,35.2","-5.0,1.25,31.8","54"),CARM("__GT","window.__W().makeCar(window.__W().CARS.find(q=>q.id==='gt'))")+DG[0],GO("__GT","-1.2",E_("Z13C","15")+"+15*T","15","0")+DG[1],hum=(-3.9,33.0,2.6,"Wave"))
S["13D"]=lambda n,ev:P13("13D",n,ev,T_("-8.4,1.5,37.5","-1.5,1.15,28","58"),CARM("__TR","window.__W().MODELS.tractor3.proto.clone()")+DR[0],GO("__TR","-1.2",E_("Z13D","21")+"+5.2*T","5","0")+DR[1],hum=(-3.9,32.6,1.6,"Idle_Loop"))
SUVW=SUV(-1.7,0,0)+"{const m=window.__SUVR;if(!m.__ph){m.__ph=[0.72,-0.72].map(x=>{const s=new THREE.Sprite(m.__hz[0].material.clone());s.material.color.setHex(0xfff1d8);s.scale.set(1.5,1.5,1);s.position.set(x,.86,2.42);m.add(s);return s;});}m.__ph.forEach(s=>{s.visible=true;});}"
S["13E"]=lambda n,ev:P13("13E",n,ev,T_("-4.2,1.7,36.6","-3.1,1.15,20","50"),SUVW,"window.__SUVR.__hz.forEach(s=>{s.visible=false;});const u=Math.min(1,T/2.2);"+GO("__SUVR","-1.9","(-22+46*(1-(1-u)*(1-u)))","20*(1-u)","0"),hum=(-4.5,32.2,2.9,"Idle_Loop"))
S["13F"]=lambda n,ev:P13("13F",n,ev,T_("-4.1+0.08*T,1.6,34.6","-3.6,1.2,27","46"),SUVW+HUMX("__FE2",FEM,"Wave","-3.15","0.02","27.6","-0.3"),"window.__SUVR.__hz.forEach(s=>{s.visible=false;});"+GO("__SUVR","-1.9","24.5","0","0"),hum=(-4.45,31.3,2.7,"Idle_Loop"))
S["13G"]=lambda n,ev:D5("13G",(-1.7,24,0),6,[[-1.6,400]],CHASE(6.4,-1.7,1.9,16,0.7,0.9,58),n,ev,vt=11,extra=HIDE12+SUVW+EX("window.__SUVR.__hz.forEach(s=>{s.visible=(T*1.35+0.15)%1<.5;});"+COLG+GO("__SUVR","-1.6","36+7*T+1.6*T*T","10","0")))
# ---------- 14 · saut avec un colis, du haut de la tour jusqu'à la plage enneigée
S["14A"]=lambda n,ev:D5("14A",(-2.4,-40,PI),0,[[-2.4,-400]],"window.__W().camera.near=0.6;"+T_("38.3+0.22*T,321.35,-26.0+0.08*T","60,308.6,-33.4",60),n,ev,keys="[[0,99,0,0,1]]",wait=6000,extra="window.__LOC=0;"+HIDE12+HUMX("__LI2",LIV,"Idle_Loop","42.9","318.62","-28",1.57)+BOX("43.0","318.85","-29.3")+"window.__W().scene.traverse(o=>{if(o.isSprite&&o.scale.x>1.5)o.material.visible=false;if(o.isPoints&&o.geometry.attributes.position){const a=o.geometry.attributes.position;for(let i=0;i<a.count;i++)if(Math.hypot(a.getX(i)-43,a.getY(i)-318,a.getZ(i)+28)<60){o.visible=false;break;}}});")
SHOWP="{const p=window.__W().paraMesh;if(p){delete p.visible;p.visible=true;}}"
CARRY="window.__EX=()=>{const W=window.__W(),g=W.G,b=window.__BOX;if(window.__HAB)window.__HAB();b.visible=true;if(!b)return;if(g.para){b.position.set(g.me.x+Math.sin(g.me.h)*0.34,g.para.alt+1.24,g.me.z+Math.cos(g.me.h)*0.34);b.rotation.y=g.me.h;}};"
FRONT=lambda d,lat,hg,ty,fov:"const W=window.__W(),g=W.G;const X=g.me,al=g.para?g.para.alt:W.GH(X.x,X.z)+.2,H=X.h,sx=Math.sin(H),sz=Math.cos(H);return {p:[X.x+sx*%s+sz*%s,al+%s,X.z+sz*%s-sx*%s],t:[X.x-sx*4,al+%s,X.z-sz*4],fov:%s};"%(d,lat,hg,d,lat,ty,fov)
SLIM="{const W=window.__W(),m=W.meMesh,u=m.userData;W.P.glowOverride=1;W.applyMuscle(m);(u.fatParts||[]).forEach(q=>{q.visible=false;});window.__HAB=()=>{m.traverse(q=>{if(!q.isMesh)return;const a=q.material&&q.material.userData&&q.material.userData.u;if(a&&a.cCut)a.cCut.value.w=1;if(a)for(const [k,h] of [['cShirt',0xffffff],['cPrint',0xffffff],['cPants',0x4274d6],['cShoes',0x101014]])if(a[k]&&a[k].value.setHex){a[k].value.setHex(h);a[k].value.convertSRGBToLinear();}if(q.geometry.type==='PlaneGeometry'){q.scale.setScalar(0.001);}});};window.__HAB();}"
def S14(k,n,ev,cam,init,setup=""): return P4(k,cam,n,setup=HIDE12+"window.__LOC=0;"+BOX(0,-50,0,0.42)+CARRY+setup,init=SHOWP+SLIM+init,ev=ev,pre=1)
S["140"]=lambda n,ev: P4("140",BEH("0.5","12","3","X.x","al","X.z",70),n,setup=SETUP(-60,-150,1.0,270,0.35),pre=66)
S["14B"]=lambda n,ev:S14("14B",n,ev,BEH("0.35-0.05*T","14.5","6.4","X.x+Math.sin(X.h)*9","al-7","X.z+Math.cos(X.h)*9",70),PARA(64,-24,1.5,282,0.5,12))
S["14C"]=lambda n,ev:S14("14C",n,ev,FRONT("9.5","2.6-0.5*T","-0.6","3.6",66),PARA(190,-20,1.55,120,0.5,10))
S["14D"]=lambda n,ev:S14("14D",n,ev,BEH("-0.30+0.05*T","11.5","3.6","X.x+Math.sin(X.h)*14","al-5","X.z+Math.cos(X.h)*14",70),PARA(345,-20,1.6,44,0.5,8))
S["14E"]=lambda n,ev:S14("14E",n,ev,"const W=window.__W(),g=W.G;const al=g.para?g.para.alt:W.GH(g.me.x,g.me.z);return {p:[444,W.GH(444,-14)+1.5,-13],t:[g.me.x*0.6+425*0.4,al*0.75+1.6,g.me.z*0.7-20*0.3],fov:62};",PARA(409,-20,1.57,17,0.4,6.5))
S["14F"]=lambda n,ev:V12("14F",n,ev,T_("431.2-0.25*T,1.75,-66.5","420,2.3,-71.5",54),"window.__LOC=0;"+HIDE12+HUMX("__LI2",LIV,"Idle_Loop","424.2","window.__W().GH(424.2,-70)+0.02","-70",1.2)+BOX("425.2","window.__W().GH(425.2,-68.9)+0.24","-68.9")+EX("const h=window.__LI2;h.rotation.y=1.0+1.1*Math.sin(T*1.5);"))
if __name__=="__main__" and len(sys.argv)>2:
  run([S[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
