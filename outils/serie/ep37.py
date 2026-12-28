# Lot du 29.12 : le colis oublié sur le toit (19), douze citadines identiques (20)
exec(open('/root/rushes/outils/serie/ep36.py').read().split('if __name__=="__main__"')[0])
for v in ['__K%d'%i for i in range(12)]+['__CC']: VARS.append(v)
HIDE=HIDE.replace('"__HN"',','.join('"%s"'%v for v in VARS[VARS.index('__HN'):]),1)
CIT_="W9.makeCar(W9.CARS.find(q=>q.id==='citadine'))"
# lueurs collées à une voiture : FL(nom, voiture, [[x,y,z]…], couleur, taille) puis ON(nom, condition)
FL=lambda n,m,P,col,s:"{const m=%s;if(m&&!m.%s){const cv=document.createElement('canvas');cv.width=cv.height=64;const q=cv.getContext('2d'),g=q.createRadialGradient(32,32,1,32,32,31);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.75)');g.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=g;q.fillRect(0,0,64,64);const tx=new THREE.CanvasTexture(cv);m.%s=%s.map(p=>{const o=new THREE.Sprite(new THREE.SpriteMaterial({map:tx,color:%s,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));o.scale.set(%s,%s,1);o.position.set(p[0],p[1],p[2]);m.add(o);return o;});}}"%(m,n,n,P,col,s,s)
ON=lambda n,m,c:"{const m=%s;if(m&&m.%s)m.%s.forEach((s,i)=>{s.visible=!!(%s);});}"%(m,n,n,c)
ME="window.__CARS.citadine"
TOIT=lambda m,s=0.6:"{const g=window.__BOX,m=%s;if(g&&m){m.updateMatrixWorld(true);g.position.set(0.05,1.85+0.36*%s,-0.42).applyMatrix4(m.matrixWorld);m.getWorldQuaternion(g.quaternion);g.rotateY(0.14);}}"%(m,s)
BX=BOX("0","-50","0",0.6)
AMB="{const m=%s;if(m)m.traverse(o=>{if(o.isSprite&&!o.__a){o.__a=1;}});}"
PH="[[0.62,0.89,1.80],[-0.62,0.89,1.80]]"
PHT="[[0.7,0.78,2.3],[-0.7,0.78,2.3]]"
C9="const c=W.G.car;"
def R(k,st,v,cam,n,ev,extra="",body="",vt=None,keys="[]"): return D5(k,st,v,[[st[0],-900]],cam,n,ev,vt=vt or v,keys=keys,wait=int(E_("WT","5000")),pre=6,extra=HIDE+BX+extra+EX(C9+COLG+TOIT(ME)+body))
TXD=TRAF("__TX","car_taxi3","0xffffff")+DX[0]
# la citadine : un morceau d'aile est collé à la roue arrière (défaut du modèle), la roue arrière ne tourne pas dans les plans de face
RW="{const m=%s;if(m)m.traverse(o=>{if(/^wheel/.test(o.name||'')&&o.name!=='wheelF')o.rotation.x=0;});}"%ME
S["19A"]=lambda n,ev:R("19A",(60,40,PI),7,T_("c.x-2.3,1.95,c.z-6.6-0.25*T","c.x-0.25,1.45,c.z+1","52"),n,ev,TXD+FL("__ph","window.__TX",PHT,"0xfff1d8","0.95"),RW+GO("__TX","c.x-0.1","c.z+9.5","7","Math.PI")+DX[1]+ON("__ph","window.__TX","(T%1.1)<.16||((T%1.1)>.3&&(T%1.1)<.46)"))
S["19B"]=lambda n,ev:R("19B",(58.6,-6,PI),7,T_("c.x-0.2,2.0,c.z+7.6","c.x-1.7,1.6,c.z-5","58"),n,ev,TXD,GO("__TX","54.6","c.z+4.5-4.6*T","12","Math.PI")+DX[1])
S["19C"]=lambda n,ev:R("19C",(60,70,PI),4,T_("c.x+2.3,1.5,c.z-6.0","c.x+1.0,1.4,c.z+2","58"),n,ev,HUMX("__HU2","{shirt:0xff5a3c,print:0xff5a3c,pants:0x20242e,shoes:0x101014,hair:0x2a1c12,skin:0xe0b08a,full:true}","Jog_Fwd_Loop","62.7","0.02","76","Math.PI"),RW+"window.__HU2.position.set(62.3,0.02,c.z+4.6-0.35*T);")
S["19D"]=lambda n,ev:R("19D",(60,20,PI),6,T_("c.x-2.9,1.7,c.z-6.2","c.x-0.5,1.8,c.z+3","60"),n,ev,TKM+FL("__ph","window.__TK",E_("TKP","[[1.0,1.25,4.0],[-1.0,1.25,4.0]]"),"0xfff1d8","1.0"),PO("__TK","c.x-0.1","0.02","c.z+9.5","Math.PI")+SHD%("c.x-0.1","0.06","c.z+9.5","5.2","9.6")+ON("__ph","window.__TK","(T%1.2)<.2||((T%1.2)>.36&&(T%1.2)<.56)"))
S["19E"]=lambda n,ev:D5("19E",(60.6,-20,PI),0,[[60.6,-400]],T_("c.x-0.95+0.1*T,1.2,c.z-6.5","c.x-0.1,1.35,c.z","48"),n,ev,keys="[[0,99,0,0,1]]",wait=5000,extra=HIDE+BX+EX(C9+COLG+TOIT(ME)+FL("__p4",ME,PH,"0xffe2b8","0.42")+ON("__p4",ME,"(T>.35&&T<.75)||(T>1.05&&T<1.45)||(T>1.75&&T<2.15)")))
S["19F"]=lambda n,ev:P("19F",n,ev,T_(E_("P","61.75-0.05*T,1.7,-88"),E_("T","62.4,2.0,-74"),E_("F","55")),FAR_,CARM("__CC",CIT_)+BX+HUMX("__LI2",LIV,"Idle_Loop","64.6","window.__W().GH(64.6,-77.3)+0.02","-77.3","-2.0")+HUMX("__FE2",FEM,"Idle_Loop","64.7","window.__W().GH(64.7,-72.2)+0.02","-72.2","-1.95"),PO("__CC","60.6","Math.max(0,W.GH(60.6,-76))","-76","Math.PI")+TOIT("window.__CC"))
# ---------- 20 · douze citadines identiques, garées des deux côtés de la rue x=56
KX=[(60.2,-PI/2)]*12; KZ=[13.6+2.62*i for i in range(12)]
CK="".join(CARM("__K%d"%i,CIT_)+FL("__c3","window.__K%d"%i,"[[0.62,0.69,1.80],[-0.62,0.69,1.80],[0.62,0.69,-1.9],[-0.62,0.69,-1.9]]","0xffa234",E_("CLS","0.62")) for i in range(12))
KP="".join("{const m=window.__K%d;m.position.set(%s,Math.max(0,W.GH(%s,%s)),%s);m.rotation.set(0,%s,0);}"%(i,KX[i][0],KX[i][0],KZ[i],KZ[i],KX[i][1]) for i in range(12))
KL=lambda c,cz="W.camera.position":"for(let j=0;j<12;j++){const m=window['__K'+j];if(m&&m.__c3)m.__c3.forEach((s,i)=>{const dz=(W.camera.position.z-m.position.z)*Math.cos(m.rotation.y)+(W.camera.position.x-m.position.x)*Math.sin(m.rotation.y);s.visible=!!(%s)&&(i<2?dz>1.5:dz<-1.5);});}"%c
WALK=lambda x,z,r,clip="Walk_Loop":HUMX("__LI2",LIV,clip,x,"0.02",z,r)
def Q(k,n,ev,cam,extra="",body="",bl="false"): return P(k,n,ev,cam,(56,200,PI),CK+extra,KP+KL(bl)+body,wait=E_("WT","5000"))
S["20A"]=lambda n,ev:Q("20A",n,ev,T_("54.4,1.85,46.6-1.0*T","59.0,1.15,31","56"),WALK("56.4","41","Math.PI"),"window.__LI2.position.z=41.2-1.35*T;")
S["20B"]=lambda n,ev:Q("20B",n,ev,T_("53.2-0.1*T,1.65,22.6","57.2,1.4,30","54"),WALK("56.0","28","-2.4","Idle_Loop"),"window.__LI2.rotation.y=-2.5+0.8*Math.sin(T*1.7);")
S["20C"]=lambda n,ev:Q("20C",n,ev,T_("51.0,2.0,24.2","59.4,1.1,30.6","56"),WALK("55.0","27.6","1.35","Idle_Loop"),"","T>1.25&&((T-1.25)%.5)<.27")
S["20D"]=lambda n,ev:Q("20D",n,ev,T_("50.2,5.2+0.35*T,46.5","59.4,0.6,25","56"),WALK("55.0","31","1.4","Idle_Loop"),"","(T%.62)<.34")
S["20E"]=lambda n,ev:Q("20E",n,ev,T_("55.0,1.2,43.5-6.0*T","60.2,0.95,37.5-6.0*T","56"),"","","(T%.62)<.34")
S["20F"]=lambda n,ev:Q("20F",n,ev,T_("52.6,2.0+0.15*T,47","57.2,1.9,26","56"),TXD,GO("__TX","55.2","37-6.0*T-0.8*T*T","8","Math.PI")+DX[1],"false")
if __name__=="__main__" and len(sys.argv)>2:
  run([S[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
