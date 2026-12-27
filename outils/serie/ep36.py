# Lot du 28.12 : T-Rex au feu rouge (15), livraison en avion (16), véhicules de prêt (17), le yéti fait du stop (18)
exec(open('/root/rushes/outils/serie/ep35.py').read().split('if __name__==')[0].split('# ---------- 11 ·')[0])
_e35=open('/root/rushes/outils/serie/ep35.py').read()
exec("def HUMX"+_e35.split("def HUMX")[1].split("BAIN=")[0]); QX,QZ=-6.2,30
exec("def CARM"+_e35.split("def CARM")[1].split("DX=DRV")[0]); exec("COLG="+_e35.split("COLG=")[1].split("def P13")[0]); BOX=eval("lambda x"+_e35.split("BOX=lambda x")[1].split("\nFA=")[0]); FEM=_e35.split("FEM=\"")[1].split("\"\n")[0]
DX=eval("DRV"+_e35.split("\nDX=DRV")[1].split("\n")[0]); DG=eval("DRV"+_e35.split("\nDG=DRV")[1].split("\n")[0])
exec("SLIM="+_e35.split("SLIM=")[1].split("def S14")[0])
S={}
VARS=['__HUM','__LIV','__LI2','__FE2','__HU2','__BOX','__CIT','__SUVR','__TX','__GT','__TR','__DX','__DG','__DR','__YT','__AVI','__TK','__GO','__AM','__C1','__C2','__C3','__D1','__D2','__D3','__HB','__HN']
HIDE="for(const q of %s)if(window[q])window[q].visible=false;window.__LOC=0;{const W9=window.__W(),d=W9.REX&&W9.REX.d;window.__RX=0;if(d){d.esc=true;d.g.scale.setScalar(0.001);}}"%json.dumps(VARS)
# position d'attente du joueur : à l'arrêt, hors champ
NORX="if(!window.__RX){const d=W.REX&&W.REX.d;if(d){d.g.scale.setScalar(0.001);d.g.position.set(-23,-40,-2630);}if(W.REX&&W.REX.light)W.REX.light.intensity=0;}"
_EX=EX
EX=lambda b:_EX(NORX+b)
def P(k,n,ev,cam,st,extra="",body="",wait="5000",pre=6): return D5(k,st,0,[[st[0]+300*math.sin(st[2]),st[1]+300*math.cos(st[2])]],cam,n,ev,keys="[[0,99,0,0,1]]",wait=int(E_("WT",wait)),pre=pre,extra=HIDE+extra+EX(body))
# ---------- 15 · T-Rex au feu rouge, rue x=56 (rc(8)), carrefour z=-168, voie de droite x=60 en allant vers -z
RXX,RZZ=float(E_("RXX","57.4")),float(E_("RZZ","-157"))
FEU=lambda e:"window.__W().P.dayT=(%s)?858:846;"%e   # cycle de 18 s : 846 (0) rouge pour l axe z, 858 (12) vert pour l axe z
def REX(x,z,ry,roar="-99",sc="1"):
  return ("const d=W.REX.d;if(!d)return;const R=d.g;d.esc=true;R.visible=true;R.scale.setScalar(3.9*%s);if(!R.__fc){R.__fc=1;R.traverse(o=>{o.frustumCulled=false;});}if(!R.__em){R.__em=1;(R.userData.rexM||[]).forEach(m=>{m.emissive=new THREE.Color(0x8a7690);});}(R.userData.rexM||[]).forEach(m=>{m.emissiveIntensity=%s;});const z=%s,x=%s;R.position.set(x,W.GH(x,z)-0.15,z);R.rotation.y=%s;"
   "const L=W.REX.light;if(L){L.color.setHex(0xfff0d8);L.distance=95;L.position.set(%s);L.intensity=%s;}const rr=%s;d.roarU=rr>-9&&T>rr?window.__T0/1000+rr+4.6:0;if(window.__rl!=null&&T>window.__rl)W.rexStep(d,T-window.__rl);window.__rl=T;R.updateMatrixWorld(true);")%(sc,E_("EM","0.3"),z,x,ry,E_("LPO","x+4,16,z+16"),E_("LI","1.0"),roar)
R0="window.__rl=null;window.__RX=1;"
RCAR=(60.0,-128.5,PI)
HDP="const D9=window.__W().REX.d,Hd=D9?D9.mi.getObjectByName('Head').getWorldPosition(new THREE.Vector3()):new THREE.Vector3(59,14,-150);"
# RXW : amorce du T-Rex sur un démon neuf (caméra près du parc, une image), à relancer 60 s plus tard jusqu'à W.REX.d présent
S["RXW"]=lambda n,ev:P("RXW",n,ev,T_("-23,6,-2560","-23,6,-2630","60"),(-23,-2540,PI))
S["15A"]=lambda n,ev:P("15A",n,ev,FEU("0")+T_("c.x-2.6,3.0,c.z+15.5","c.x-0.6,8.2,c.z-26","60-0.8*T"),RCAR,R0,REX("59.0","-159.5","Math.PI+0.02+0.05*Math.sin(T*1.3)"))
S["15B"]=lambda n,ev:P("15B",n,ev,FEU("0")+T_("53.0,1.3,-198+0.5*T","56.8,10.2,-157","60"),RCAR,R0,REX(RXX,RZZ,"Math.PI-0.28+0.05*Math.sin(T*1.3+1)"))
S["15C"]=lambda n,ev:P("15C",n,ev,FEU("T>0.9")+T_(E_("P","59.8,2.3,-131.5"),E_("T","63.2,5.4,-159"),E_("F","37")),RCAR,R0,REX(RXX,RZZ,"Math.PI-0.32+0.05*Math.sin(T*1.3+2)"))
S["15D"]=lambda n,ev:P("15D",n,ev,FEU("1")+T_("c.x+2.6,1.45,c.z-5.4","c.x-0.1,1.05,c.z","42"),RCAR,R0,COLG+REX(RXX,RZZ,"Math.PI").replace("L.intensity=1.0","L.intensity="+E_("DL","0.15")))
S["15E"]=lambda n,ev:P("15E",n,ev,FEU("1")+T_("c.x-2.8,2.6,c.z+15.5","c.x-0.6,9.4,c.z-26","64"),RCAR,R0,"const t9=Math.max(0,Math.min(1,(T-0.3)/1.9)),q9=t9*t9*(3-2*t9);"+REX("59.0","-159.5","Math.PI-q9*3.03"))
S["15F"]=lambda n,ev:P("15F",n,ev,FEU("1")+HDP+T_("c.x-1.2,1.7,c.z-3.2","Hd.x*0.6+c.x*0.4,Hd.y-1.5,Hd.z","62"),RCAR,R0,REX(RXX,"-157+1.0*T","0.05","0.1").replace("x+4,16,z+16","x+4,19,z+20").replace("L.intensity=1.0","L.intensity=2.8"))
# dernier plan : la lampe du T-Rex brûlait les passages piétons, elle est presque éteinte et le corps éclairé par lui-même
S["15G"]=lambda n,ev:D5("15G",RCAR,-2,[[60,-400]],FEU("1")+T_("c.x+3.0,1.2,c.z+10.5","c.x-1,9.8,c.z-14","72"),n,ev,vt=11,keys="[[0,99,0,-1,0]]",wait=5000,extra=HIDE+R0+EX(REX(RXX,"-150+7.0*T","0.04","-1.6").replace("L.intensity=1.0","L.intensity=0.15").replace("emissiveIntensity=0.3","emissiveIntensity=0.42")))
# ---------- 16 · l'avion de tourisme sur l'avenue
def RIDEM(v,kind): return "{const W9=window.__W();if(!window.%s){const m=W9.makeRide('%s');W9.scene.add(m);window.%s=m;m.traverse(o=>{o.frustumCulled=false;});}const m=window.%s;m.__hid=1;delete m.visible;m.visible=true;if(!m.parent)W9.scene.add(m);}"%(v,kind,v,v)
AVI=RIDEM("__AVI","avion")
PROP="{let r=window.__AVI.__pr;if(!r){window.__AVI.traverse(o=>{if(o.children&&o.children.length===3&&o.children.some(c=>c.geometry&&c.geometry.type==='CircleGeometry'))r=o;});if(r){window.__AVI.__pr=r;r.children.forEach(c=>{if(c.geometry.type!=='CircleGeometry'){c.material=c.material.clone();c.material.transparent=true;c.material.opacity=0.42;}});}}if(r)r.rotation.z=T*33;}"  # hélice qui tourne, pales à demi effacées
PO=lambda v,x,y,z,ry,rx="0",rz="0":"{const m=window.%s;m.rotation.order='YXZ';m.position.set(%s,%s,%s);m.rotation.set(%s,%s,%s);}"%(v,x,y,z,rx,ry,rz)
FAR_=(56,120,PI)
S["16Z"]=lambda n,ev:P("16Z",n,ev,T_(E_("P","62,2.4,-60"),E_("T","56,1.5,-72"),E_("F","50")),FAR_,AVI,PO("__AVI","56","0.1","-72",E_("RY","0")))
# ---------- 17 · véhicules de prêt
S["17Z"]=lambda n,ev:P("17Z",n,ev,T_(E_("P","62,2.4,-60"),E_("T","56,1.5,-72"),E_("F","50")),FAR_,RIDEM("__TK","tank")+RIDEM("__GO","golfette"),PO("__TK","54","0.1","-76",E_("RY","0"))+PO("__GO","59","0.1","-68",E_("RY","0")))

CL2=HUMX("__LI2",LIV,"Idle_Loop","%s","0.12","%s","%s")
LT="{const L=W.REX.light;if(L){L.color.setHex(0xfff0d8);L.distance=60;L.position.set(%s,%s,%s);L.intensity=%s;}}"
HELI0="window.__AVI.traverse(o=>{if(o.children&&o.children.length===3&&o.children.some(c=>c.geometry&&c.geometry.type==='CircleGeometry'))o.visible=false;});"  # à l'arrêt, l'hélice ajoutée (croix sombre) est cachée, celle du modèle suffit
S["16A"]=lambda n,ev:P("16A",n,ev,T_("59.0,1.25,-52","56.4,2.2,-78+6*T","48"),FAR_,AVI,LT%("60","6","-56+6*T","0.5")+PO("__AVI","56","0.1","-79+6.5*T","0")+PROP)
S["16B"]=lambda n,ev:P("16B",n,ev,"const u=Math.max(0,T-0.8),py=2.0*u*u+0.5*u,pz=-120+24*T;"+T_("60.5,1.9+0.08*py,pz-16","56,3.2+py*0.75,pz","58"),FAR_,AVI,"const u=Math.max(0,T-0.8);"+PO("__AVI","56","0.1+2.0*u*u+0.5*u","-120+24*T","0","-Math.min(0.24,u*0.22)","0.02*Math.sin(T*3)")+PROP)
S["16C"]=lambda n,ev:P("16C",n,ev,"const px=-60+10*T,pz=-330+40*T;"+T_("px-9+1.5*T,96,pz-19","px+3,87,pz+14","62"),FAR_,AVI,PO("__AVI","-60+10*T","90+0.8*Math.sin(T*1.7)","-330+40*T","0.22","0","-0.12+0.06*Math.sin(T*1.5)")+PROP,wait="9000")
S["16D"]=lambda n,ev:P("16D",n,ev,T_("50.6,1.3,34","56,2.6+Math.max(0,4.5-3.6*T),8+10*T","54"),FAR_,AVI,"const y=Math.max(0.1,7.5-5.2*T);"+LT%("53","9","22+8*T","0.7")+PO("__AVI","56","y","-2+18*T-2.6*T*T","0","y>0.2?-0.07:0","0.05*Math.sin(T*2.6)*Math.min(1,y/6)")+PROP)
S["16E"]=lambda n,ev:P("16E",n,ev,T_("46.3,1.7,-67.4+0.1*T","49.2,1.75,-78","62"),FAR_,AVI+HUMX("__LI2",LIV,"Idle_Loop","47.6","window.__W().GH(47.6,-72.3)+0.02","-72.3","-2.24")+HUMX("__FE2",FEM,"Idle_Loop","46.7","window.__W().GH(46.7,-73.6)+0.02","-73.6","0.9")+BOX("47.15","window.__W().GH(47.15,-73.3)+0.2","-73.3",0.5),PO("__AVI","54.6","0.1","-80.5","-0.15"))
S["16F"]=lambda n,ev:P("16F",n,ev,T_("49.6,3.0+0.3*T,52","54.9,1.7,30","58"),FAR_,AVI+TRAF("__TX","car_taxi3","0xffffff")+DX[0]+CARM("__GT","window.__W().makeCar(window.__W().CARS.find(q=>q.id==='gt'))")+DG[0],PO("__AVI","57.0","0.1","37","-0.45")+HELI0+PO("__TX","52.4","0","27.5","0")+DX[1]+PO("__GT","52.4","0","20.5","0")+DG[1])
# 17
DL=DRV("__DR",LIV,"__TR","0","1.35","0.0")
TRM=CARM("__TR","window.__W().MODELS.tractor3.proto.clone()")+DL[0]
S["17A"]=lambda n,ev:P("17A",n,ev,"const z=2+4.5*T;"+T_("51.4+0.2*T,1.5,z+8.2","56.6,1.55,z","50"),FAR_,TRM,GO("__TR","56","2+4.5*T","4.5","0")+DL[1])
S["17B"]=lambda n,ev:P("17B",n,ev,"const z=-20+4.5*T;"+T_("54.6,2.1,z-10.5","57.1,1.5,z+6","56"),FAR_,TRM+CARM("__GT","window.__W().makeCar(window.__W().CARS.find(q=>q.id==='gt'))")+DG[0],GO("__TR","58","-20+4.5*T","4.5","0")+DL[1]+GO("__GT","53.4","-36+19*T","19","0")+DG[1])
S["17C"]=lambda n,ev:P("17C",n,ev,"const z=60+4*T;"+T_("50.2,1.35,z+6.4","57.4,1.35,z+0.6","50"),FAR_,TRM+HUMX("__HU2","{shirt:0xff5a3c,print:0xff5a3c,pants:0x20242e,shoes:0x101014,hair:0x2a1c12,skin:0xe0b08a,full:true}",E_("JG","Jog_Fwd_Loop"),"54.6","0.02","56","0"),GO("__TR","58","60+4*T","4","0")+DL[1]+"window.__HU2.position.z=57.6+6.6*T;")
S["17D"]=lambda n,ev:P("17D",n,ev,T_("48.4-0.1*T,1.65,-66","47.45,1.65,-75","58"),FAR_,TRM+HUMX("__LI2",LIV,"Idle_Loop","47.6","window.__W().GH(47.6,-72.3)+0.02","-72.3","-2.24")+HUMX("__FE2",FEM,"Idle_Loop","46.2","window.__W().GH(46.2,-73.4)+0.02","-73.4","0.9")+BOX("47.15","window.__W().GH(47.15,-73.3)+0.05","-73.3",0.62)+"window.__BOX.scale.set(0.62,0.12,0.72);",GO("__TR","50.6","-80","0","0"))
TKM=RIDEM("__TK","tank")
S["17E"]=lambda n,ev:P("17E",n,ev,"const z=28+7*T;"+T_("61.6-0.2*T,1.2,z+12.5","56.4,1.9,z","54"),FAR_,TKM,PO("__TK","56","0.02","28+7*T","0"))
S["17F"]=lambda n,ev:P("17F",n,ev,"const z=10+7*T;"+T_("58.4,5.0,z-23","56,1.8,z+8","56"),FAR_,TKM+TRAF("__TX","car_taxi3","0xffffff")+DX[0],PO("__TK","56","0.02","10+7*T","0")+GO("__TX","56.4","-2+7*T","7","0")+DX[1])
# ---------- 18 · yéti
YET=("{const W9=window.__W();if(!window.__YT&&W9.MODELS.w_yeti){const M=W9.MODELS.w_yeti,g=new THREE.Group(),q=THREE.SkeletonUtils.clone(M.proto);g.add(q);W9.scene.add(g);g.__mx=new THREE.AnimationMixer(q);g.__M=M;g.traverse(o=>{o.frustumCulled=false;});window.__YT=g;}const g=window.__YT;if(g){g.__hid=1;delete g.visible;g.visible=true;g.traverse(o=>{o.visible=true;});}}")
YA=lambda clip,t:"{const g=window.__YT;if(g){const cl=g.__M.anims.find(c=>c.name.endsWith('%s'));if(g.__cl!==cl.name){g.__mx.stopAllAction();g.__mx.clipAction(cl).reset().play();g.__cl=cl.name;}g.__mx.setTime((%s)%%Math.max(.01,1e6));}}"%(clip,t)
LYT="{const g=window.__YT;if(g)g.traverse(o=>{if(o.isMesh&&o.material&&!o.__c){o.__c=1;o.material=o.material.clone();if(o.material.emissive){o.material.emissive.copy(o.material.color||new THREE.Color(1,1,1));if(o.material.map)o.material.emissiveMap=o.material.map;o.material.emissiveIntensity=%s;}}});}"%E_("YEM","1.3")
S["18A"]=lambda n,ev:D5("18A",(59.0,-95,PI),5,[[59,-400]],T_("c.x+1.9,1.7,c.z+3.4","c.x+2.7,1.75,c.z-14","42"),n,ev,vt=5,extra=HIDE+YET+LYT+EX(LT%("59","2.2","W.G.car.z-7","0.6")+YA("Wave","T+0.5")+PO("__YT","62.9","-0.06","-112","0.25")))
S["18C"]=lambda n,ev:P("18C",n,ev,T_("62.6,1.7,-108.6","64.1,1.75,-112","40"),(60,-104,PI),YET+LYT,LT%("61.5","3.0","-107.5","0.8")+YA("Idle","T+0.5")+PO("__YT","64.2","W.GH(64.2,-112)","-112","-0.4"))
S["18D"]=lambda n,ev:D5("18D",(60.0,-62,PI),13,[[60,-400]],T_("c.x-2.6,1.3,c.z-9.5","c.x-1.7,1.55,c.z+3","60"),n,ev,vt=13,extra=HIDE+YET+LYT+EX(YA("Run","T*1.35")+"const c=W.G.car;"+LT%("c.x-1.5","4","c.z-7","0.7")+PO("__YT","c.x-3.6","-0.06","c.z-1.2","Math.PI")))
S["18Z"]=lambda n,ev:P("18Z",n,ev,T_(E_("P","62,2.4,-60"),E_("T","56,1.5,-72"),E_("F","50")),FAR_,YET,YA(E_("CL","Wave"),"T+0.5")+PO("__YT","56","W.GH(56,-72)","-72",E_("RY","0")))
S["18B"]=lambda n,ev:P("18B",n,ev,T_("65.5,2.3,-119","60.6,1.4,-106","56"),(59.4,-104,PI),YET+LYT,LT%("60.5","2.2","-108.5","0.7")+YA("Wave","T+0.9")+PO("__YT","63.9","-0.06","-112","-0.5"))
S["18E"]=lambda n,ev:D5("18E",(60.0,-60,PI),13,[[60,-400]],T_("c.x-1.7,2.1,c.z+7.5","c.x-0.6,1.4,c.z-14","56"),n,ev,vt=13,extra=HIDE+YET+LYT+EX(YA("Run","T*1.6")+"const c=W.G.car;"+LT%("c.x-1","4","c.z+6-5*T","0.7")+PO("__YT","c.x-2.6","-0.06","c.z+1-6.5*T","Math.PI")))
# dernier plan : le yéti au milieu de l'esplanade blanche, la ville derrière, ombre douce sous les pieds (aucune surface plate au sommet : vérifié au rayon)
SHD='{let q=window.__SHY;if(!q){q=window.__SHY=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,uniforms:{uA:{value:0.85}},vertexShader:"varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }",fragmentShader:"uniform float uA; varying vec2 vUv; void main(){ float d=length(vUv-0.5)*2.0; gl_FragColor=vec4(0.0,0.0,0.0,uA*(1.0-smoothstep(0.15,1.0,d))); }"}));window.__W().scene.add(q);}q.__hid=1;delete q.visible;q.visible=true;q.rotation.set(-Math.PI/2,0,0);q.position.set(%s,%s,%s);q.scale.set(%s,%s,1);}'
VARS.append('__SHY'); HIDE=HIDE.replace("'__HN'","'__HN','__SHY'").replace('"__HN"','"__HN", "__SHY"')
YX,YZ,YY=E_("YX","0"),E_("YZ","530"),E_("YY","window.__W().GH(0,530)")
S["18F"]=lambda n,ev:P("18F",n,ev,T_(E_("P","1.6,1.5,540.2"),E_("T","0.5,3.0,530"),E_("F","52")),(float(E_("CX","300")),float(E_("CZ","-900")),PI),YET+LYT,LT%(YX+"+2",E_("LY","5"),YZ+"+5",E_("LI","0.12"))+YA("Wave","T+0.5")+PO("__YT",YX,YY,YZ,E_("RYY","0.12"))+SHD%(YX,"("+YY+")+.05",YZ,"2.4","2.1"),wait="9000")
if __name__=="__main__" and len(sys.argv)>2:
  run([S[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
