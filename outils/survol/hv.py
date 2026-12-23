# Vidéo de présentation du jeu (survol de la miniature) · 8 plans de jour dans la neige, Constancy City
import os
os.environ["CAR"]="nacre"
exec(open('/root/w/n24/ep4.py').read().split('if __name__')[0])
exec(open('/root/w/n24/cg.py').read().split('def S(k')[0])
import math
PI=math.pi
def F(f):
  if os.environ.get('PLEIN'): return f
  return 2*math.atan(1.5*math.tan(math.radians(f)/2))*180/math.pi   # rendu 1920x1620, centre 1080 = cadrage 16:9
def K(p,t,f): return "return {p:[%s,%s,%s],t:[%s,%s,%s],fov:%.3f};"%(*p,*t,F(f))
# voitures d'à côté (modèles du jeu), posées ou roulant tout droit : [id,x,z,cap,vitesse]
def SIDE(L): return ("{const W=window.__W();window.__SD=window.__SD||{};for(const k in window.__SD){window.__SD[k].visible=false;window.__SD[k].__on=0;}const L=%s;window.__SL=L;L.forEach((q,i)=>{const k=i+q[0];let g=window.__SD[k];if(!g){g=W.makeCar(W.CARS.find(c=>c.id==q[0]));g.__hid=1;W.scene.add(g);window.__SD[k]=g;}g.__hid=1;delete g.visible;g.visible=true;g.__on=1;});window.__SK=L.map((q,i)=>i+q[0]);window.__slt=null;}"
 "{const E0=window.__EX;window.__EX=()=>{E0&&E0();if(!window.__T0)return;const T=(performance.now()-window.__T0)/1000;const W=window.__W();window.__SL.forEach((q,i)=>{const g=window.__SD[window.__SK[i]];const x=q[1]+Math.sin(q[3])*q[4]*T,z=q[2]+Math.cos(q[3])*q[4]*T;g.visible=true;g.position.set(x,W.GH(x,z),z);g.rotation.order='YXZ';g.rotation.y=q[3];if(q[4]&&window.__slt!=null&&T>window.__slt)W.spinWheels(g,q[4],0,T-window.__slt);});window.__slt=T;};}")%json.dumps(L).replace(json.dumps(PI),"3.14159265")
SEAF="{const W=window.__W();if(!window.__seag){window.__seag=1;W.scene.traverse(m=>{if(m.isMesh&&m.geometry&&m.geometry.parameters&&m.geometry.parameters.width===26000){m.renderOrder=-1000;m.material.depthWrite=false;}});}}{const W=window.__W();W.scene.traverse(m=>{if(m.isSprite&&m.material&&m.material.color&&m.material.color.getHexString()==='b8aa98'&&!m.__hd){m.__hd=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
UI=UI+SEAF
UI+="{const E2=window.__EX;window.__EX=()=>{E2&&E2();const R=window.__W().REX;if(!window.__R7&&R&&R.d&&R.d.g)R.d.g.visible=false;};}"
# rien d'aléatoire pendant une prise (séisme, météore, action…), et la voiture reste visible quand son modèle arrive en cours de route
UI+="{const W=window.__W(),P=W.P;for(const k of ['sqE','metE','cyc','volE','ctD','rexE','fireE'])P[k]={d:'2026-12-24'};W.G.quiet=1e12;const E1=window.__EX;window.__EX=()=>{E1&&E1();const W=window.__W();try{W.QK.on=false;}catch(e){}try{W.MET.on=false;}catch(e){}const L=[window.__SUVG].concat(Object.values(window.__SD||{}).filter(g=>g.__on));for(const g of L){if(!g)continue;g.traverse(o=>{const d=Object.getOwnPropertyDescriptor(o,'visible');if(d&&d.get){delete o.visible;o.visible=true;}});g.visible=true;}};}"
NOSD="window.__SL=[];window.__SK=[];if(window.__SD)for(const k in window.__SD){window.__SD[k].visible=false;window.__SD[k].__on=0;}"
def D(name,start,v0,wps,cam_,n,ev=1,side=None,dt=240,**kw):
  dt=float(os.environ.get('DTX',840))
  return DSHOT(name,kw.pop("cid","nacre"),start,v0,wps,cam_,n,every=ev,extra=UI+(SIDE(side) if side else NOSD)+kw.pop('js',''),dt=dt,**kw)
G0=math.atan2(6.1,-17)  # cap sortie de ville au portique
def S(k,n,ev=1):
  if k=="1a": # portique, la voiture sort de la ville vers la caméra
    return D(k,(10.2,-671,G0),11,[[16.5,-689],[30,-722]],K((15.9,0.75,-690.5),("12.6","1.75","-676"),46),n,ev,dt=180,vt=24,wait=14000,side=[["hyper",6.2,-669.5,G0,0],["or",13.6,-667.2,G0,0]])
  if k=="1b": # pose de la miniature, avenue de la grande roue, la voiture bondit vers la caméra
    return D(k,(-22.5,-55.9,PI/2),4,[[60,-55.9]],"const w=Math.min(1,Math.max(0,(T-1.3)/0.9)),zz=1.7*w*w*(3-2*w);"+K(("-14+5*T+3.8*T*T",0.9,"-55.1+zz"),("-34+5*T+3.8*T*T",2.3,"-56+zz*0.3"),42),n,ev,dt=492,vt=26,wait=14000,side=[["hyper",-29.5,-52.5,PI/2,0],["or",-29.5,-59.4,PI/2,0]])
  if k=="H": return D(k,(-27,-55.9,PI/2),0.5,[[60,-55.9]],K((-14,0.95,-54.9),(-34,2.6,-56),40),n,ev,vt=1,wait=6000,side=[["hyper",-37.5,-52.7,PI/2,0],["or",-37.5,-59.2,PI/2,0]])
  if k[0]=="P": # départ : la voiture arrive de trois quarts, en pleine glisse, et passe au ras de la caméra · k = P + voiture + sens (e est, o ouest, n vers +z, s vers -z)
    cid=dict(n="nacre",g="gt",h="hyper")[k[1]]; sens=k[2] if len(k)>2 else "n"
    sd=[c for c in ["hyper","or","gt"] if c!=cid][:2]
    H=dict(e=PI/2,o=-PI/2,n=0.0,s=PI)[sens]; dx,dz=round(math.sin(H)),round(math.cos(H)); nx,nz=-dz,dx
    X0,Z0=[float(v) for v in os.environ.get("PXZ","-2.4,-120").split(",")]
    W2=lambda A,B:(X0+dx*A+nx*B,Z0+dz*A+nz*B)
    s1,s2=W2(-7.2,3.5),W2(-5.6,-3.8)
    A,Y,FV,TY=[float(v) for v in os.environ.get("PCAM","7.2,0.48,38,1.25").split(",")]
    pos=lambda a,b:("c.x+(%d)*(%s)+(%d)*(%s)"%(dx,a,nx,b),"c.z+(%d)*(%s)+(%d)*(%s)"%(dz,a,nz,b))
    p=pos("%s-0.4*Math.min(1,T)-%s*e"%(A,float(os.environ.get("PA",A+0.4))), os.environ.get("PLC","0.8+1.7*e")); t=pos("-11",os.environ.get("PLB","-0.35")+"+0.5*e")
    return D(k,(X0,Z0,H+float(os.environ.get("PH","0.42"))),float(os.environ.get("PV","17")),[W2(12,0),W2(110,0)],"const w=Math.min(1,Math.max(0,(T-%s)/%s)),e=w*w*(3-2*w);"%tuple(os.environ.get("PE","1.1,1.1").split(","))+K((p[0],"%s+0.2*e"%Y,p[1]),(t[0],"%s-0.1*e"%TY,t[1]),FV),n,ev,dt=float(os.environ.get("DTP","240")),vt=22,wait=9000,cid=cid,side=[[sd[0],s1[0],s1[1],H,float(os.environ.get("SV","9"))],[sd[1],s2[0],s2[1],H,float(os.environ.get("SV","9"))]],keys=os.environ.get("PK","[[0,0.3,-0.3,0,1]]"),js="{const I0=window.__INIT;window.__INIT=()=>{I0();window.__W().G.car.vh=%r;};}"%H)
  if k=="2": # grande glisse au carrefour, caméra au ras de la neige à l'extérieur du virage
    return D(k,(-2.6,float(os.environ.get("Z2","88")),0),19,[[-2.6,97],[8,110.5],[90,114]],"const nx=-vz,nz=vx;"+K(("c.x+vx*3.6+nx*4.6","0.55","c.z+vz*3.6+nz*4.6"),("c.x-vx*0.9","cy+0.85","c.z-vz*0.9"),54),n,ev,dt=512,cid="hyper",vt=20,look=7,wait=14000,keys="[[0.75,1.0,-1,0,1],[1.0,1.25,-1,1,0],[1.25,1.9,0.7,1,0]]")
  if k=="3": # avenue des arches, à fond, on double
    return D(k,(-4.2,-170,0),30,[[-4.2,-150],[-1.7,-125],[-1.7,-60],[-3.2,-30],[-3.2,400]],K(("c.x-vx*6.2-vz*1.1","cy+1.35","c.z-vz*6.2+vx*1.1"),("c.x+vx*9","cy+1.5","c.z+vz*9"),68),n,ev,dt=512,vt=34,wait=14000,cid="hyper",side=[["suv",-6.0,-141,0,17],["coupe",-6.0,-106,0,17],["gt",-6.0,-74,0,17],["minuit",3.4,-60,PI,14],["suv",3.4,0,PI,14]])
  if k=="4": # marché du port, travelling latéral
    return D(k,(398.5,-140,0),17,[[398.5,400]],K(("c.x-15","cy+1.15","c.z-3+2.2*T"),("c.x+3","cy+1.5","c.z+0.3"),30),n,ev,dt=512,cid="hyper",vt=18,wait=14000)
  if k=="5": # la voiture passe devant le sapin, la caméra s'envole jusqu'à l'étoile
    return D(k,(128,2.4,PI/2),9,[[400,2.4]],"const e=Math.min(1,Math.max(0,(T-0.1)/1.6));const u=e*e*(3-2*e);"+K(("130.5+2.2*T","0.9+18*u","9.5+1.5*u"),("140","3.4+17.6*u","28"),62),n,ev,dt=490,vt=11,wait=14000)
  if k=="6":
    h=math.atan2(150,200)-0.24
    s=P4("6",BEH("0.42-0.10*T","9.6","3.2+0.5*T","X.x+Math.sin(X.h)*5","al-0.9","X.z+Math.cos(X.h)*5",F(66)),n,setup=SETUP(-165,-235,h,230,0.35)+NOSD,ev=ev,pre=24)
    s['dayT']=840;s['name']="6";return s
  if k=="C": # le bonhomme de neige éclate en poudre
    return D(k,(52.6,-21,0),15,[[52.0,-9],[46.4,9.7],[52.5,30],[53,200]],K(("49.6","0.75","17.6"),("46.9+0.2*T","1.0","9.0"),52),n,ev,dt=512,cid="hyper",vt=16,look=5,wait=9000)
  if k=="8":
    return D(k,(-50,-55.9,PI/2),20,[[-40,-55.9],[-29,-55.9],[60,-55.9]],K((-14,0.9,-55.1),(-34,2.3,-56),42),n,ev,dt=512,cid="hyper",vt=21,wait=9000,keys="[[0.9,1.15,1,0,1],[1.15,1.6,-1,0,1],[1.6,4,0,0,1]]")
  if k=="9": # final : elle arrive de l'avenue aux palmiers, se met en travers et s'arrête, faisceaux et enseignes derrière
    dz=float(os.environ.get("DZ","0"))
    return D(k,(-2.4,-176+dz,0),20,[[-2.4,-166+dz],[-2.4,-155+dz],[-2.4,-60+dz]],"const w=Math.min(1,T/2.4);"+K((os.environ.get("X9","-3.2"),"0.42","%g-0.9*w"%(-133.4+dz)),(os.environ.get("TX9","-2.2"),"1.9","%g"%(-158+dz)),36),n,ev,dt=840,cid="hyper",vt=21,wait=9000,js=FWB,keys="[[0.9,1.15,1,0,1],[1.15,1.6,-1,0,1],[1.6,4,0,0,1]]")
  if k=="V": # final au vrai spectacle du jeu : feu d'artifice de la plage (P.day=3), à sa place et à son rythme, voiture qui se met en travers sur le front de mer
    X,Z=[float(v) for v in os.environ.get("VXZ","394.4,-187").split(",")]; C=os.environ.get("VC","393,0.42,44").split(","); TG=os.environ.get("VT","399,2.6,22").split(","); FV=float(os.environ.get("VF","36"))
    return D(k,(X,Z,PI),20,[[X,Z-10],[X,Z-21],[X,Z-116]],"const w=Math.min(1,T/2.4);"+K((C[0],C[1],"%g+0.9*w"%(Z-float(C[2]))),(TG[0],TG[1],"%g"%(Z-float(TG[2]))),FV),n,ev,dt=float(os.environ.get("VDT","840")),vt=21,cid="hyper",wait=int(os.environ.get("VW","14000")),js=FWON+"{const W=window.__W();W.P.day=%s;if(W.FW)W.FW.party=0;const E3=window.__EX;const CP=()=>{const F=window.__W().FW;if(F&&F.next>0.8)F.next=0.8;};setInterval(CP,60);window.__EX=()=>{E3&&E3();CP();const F=window.__W().FW;if(F&&F.pts)F.pts.visible=true;};}"%os.environ.get("VD","3"),keys=os.environ.get("VK","[[0.9,1.15,1,0,1],[1.15,1.6,-1,0,1],[1.6,4,0,0,1]]"))
  if k=="Y": # Y8 : un seul plan continu de 20 s, vraie conduite, aucune coupe · la caméra tourne autour de la voiture
    KF=eval(os.environ.get("YC","[[0,-20,7.4,0.45,40,1.9],[1.5,-32,6.6,0.45,40,1.7],[3.4,-100,5.2,0.8,48,1.4],[5.0,-172,6.4,1.35,58,1.4],[9.5,-176,6.4,1.25,60,1.4],[12.4,-110,5.9,0.7,50,1.2],[14.3,-70,6.2,0.55,48,1.2],[15.6,-28,6.8,0.5,44,1.4],[20.5,-14,6.6,0.42,40,1.6]]"))
    t0=float(os.environ.get("YT","13.4"))
    ks="[[0,0.7,-0.45,0.5,1],[%g,%g,-1,0,1],[%g,%g,-1,1,0],[%g,%g,0.7,1,0]]"%(t0+0.75,t0+1.0,t0+1.0,t0+1.25,t0+1.25,t0+1.9)
    cam_=("const KF=%s;let i=0;while(i<KF.length-2&&T>KF[i+1][0])i++;const A=KF[i],B=KF[i+1];let w=Math.min(1,Math.max(0,(T-A[0])/(B[0]-A[0])));w=w*w*(3-2*w);const L=j=>A[j]+(B[j]-A[j])*w;"
      "const a=L(1)*Math.PI/180,d=L(2);const ux=vx*Math.cos(a)+vz*Math.sin(a),uz=vz*Math.cos(a)-vx*Math.sin(a);"
      "return {p:[c.x+ux*d,cy+L(3),c.z+uz*d],t:[c.x-ux*9,cy+L(5),c.z-uz*9],fov:L(4)};"%json.dumps(KF))
    return D(k,(-2.4,-172,float(os.environ.get("PH","0.45"))),17,[[-2.4,-150],[-2.4,97],[8,110.5],[90,114],[400,114]],cam_,n,ev,dt=840,cid="hyper",vt=20,look=7,wait=9000,keys=ks,side=[] if os.environ.get("NOSIDE") else [["or",-5.8,-181,0,6],["gt",1.2,-179,0,6]],js="{const I0=window.__INIT;window.__INIT=()=>{I0();window.__W().G.car.vh=0;};}")
def ST(k,n,ev): # devant le grand sapin de la place, tours allumées derrière
    c=[float(v) for v in os.environ.get("TC","152,0.5,-7.5,128,8,26,50").split(",")]
    return D(k,(114,2.4,PI/2),21,[[128,2.4],[400,2.4]],K((c[0],c[1],c[2]),("%g+0.25*(c.x-130)"%c[3],c[4],c[5]),c[6]),n,ev,dt=840,cid="hyper",vt=22,wait=9000,keys=os.environ.get("TK","[]"))
B=[[0.2,-48,52],[0.55,40,48],[0.8,-28,56],[0.95,-14,90],[1.15,8,60],[1.5,58,50],[1.7,20,92],[1.8,-58,49],[2.1,24,54],[2.4,-18,60],[2.6,46,56]]
# feu d'artifice du jeu (fwBurst), au fond du plan
FWB=FWON+"{const B=%s,E3=window.__EX;window.__EX=()=>{E3&&E3();const W=window.__W(),F=W.FW;if(F&&F.pts)F.pts.visible=true;if(!window.__T0)return;if(window.__fbT!==window.__T0){window.__fbT=window.__T0;window.__fb=0;}const T=(performance.now()-window.__T0)/1000;while(window.__fb<B.length&&T>=B[window.__fb][0]){const q=B[window.__fb++];W.fwBurst(q[1]*XFW-2,q[2],ZFW);}};}"%json.dumps(B)
FWB=FWB.replace("XFW",os.environ.get("XFW","1")).replace("ZFW","%g"%(-288+float(os.environ.get("DZ","0"))))
def REX(name,n,ev,x0,z0,h,vr,gap,vc,cam_,dt=360):
  # le Rex évadé court derrière la voiture, tout droit, cap h
  sx,cx=math.sin(h),math.cos(h)
  ex=UI+NOSD+"{const E0=window.__EX;window.__rl=null;window.__EX=()=>{E0&&E0();const W=window.__W();const d=W.REX.d,R=d.g;d.esc=true;R.visible=true;R.traverse(o=>{o.frustumCulled=false;});const T=window.__T0?(performance.now()-window.__T0)/1000:0;const x=%f+%f*%f*T,z=%f+%f*%f*T;R.position.set(x,W.GH(x,z)-0.15,z);R.rotation.y=%f;if(d.pw&&window.__rl!=null&&T>window.__rl)W.rexStep(d,(%f/6.5)/2.4*(T-window.__rl));window.__rl=T;try{W.REXE.on=false;if(W.REXE.truck){W.scene.remove(W.REXE.truck);W.REXE.truck=null;}}catch(e){}R.updateMatrixWorld(true);};}"%(x0,sx,vr,z0,cx,vr,h,vr)
  return DSHOT(name,"nacre",(x0+sx*gap,z0+cx*gap,h),vc,[[x0+sx*400,z0+cx*400]],cam_,n,every=ev,extra=ex,dt=dt,vt=vc,wait=14000)
def S7(k,n,ev):
  S0=float(os.environ.get("S0","112"));H7=math.atan2(-0.044,-0.999)
  return REX(k,n,ev,-20+0.044*S0,-2680+0.999*S0,H7,13.5,32,12,K(("c.x+fx*7.5+rx*2.2","cy+1.0","c.z+fz*7.5+rz*2.2"),("c.x-fx*22","cy+5.2","c.z-fz*22"),60))
if __name__=="__main__":
  out=sys.argv[1]
  run([(S7 if a[0]=='7' else ST if a[0]=='T' else S)(a.split(':')[0],int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],out,w=int(os.environ.get("W",1920)),h=int(os.environ.get("H",1620)))
