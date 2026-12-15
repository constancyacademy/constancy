import sys,math,json,os
exec(open('/root/w/cr/ex.py').read())
PI=math.pi
DT=float(os.environ.get("DT","840"))
R=10.0; XT=-3.6+R; L1=24.0; S0=40.0
P={"x":XT+L1+S0,"z":-3.6,"r":-PI/2,"g":[["L",L1+S0],["A",R,1,PI/2],["L",400]]}
V0=19.0; VT=11.5; VC=20.0; AC=7.0; DEC=9.0; TACC=float(os.environ.get("TACC","3.4")); VMAX=27.0; AC2=4.0
S_TURN=L1+S0; S_ARC=S_TURN+R*PI/2
dt=1/1200.; s=S0; v=V0; t=0.; SA=[]; VA=[]
while t<12:
  sb=S_TURN-(v*v-VT*VT)/(2*DEC)
  if s<S_TURN and s>=sb and v>VT: v=max(VT,v-DEC*dt)
  elif s>=S_ARC and t<TACC and v<VC: v=min(VC,v+AC*dt)
  elif t>=TACC and v<VMAX: v=min(VMAX,v+AC2*dt)
  s+=v*dt; t+=dt; SA.append(s); VA.append(v)
def sat(T):
  i=min(len(SA)-1,max(0,int(T/dt))); return SA[i],VA[i]
# écart du joueur (m derrière le taxi) et décalage latéral (m, + = à gauche du taxi)
G0=9.0; GT0=float(os.environ.get("GT0","3.1")); GT1=float(os.environ.get("GT1","4.7")); LA0=float(os.environ.get("LA0","2.8")); LA1=float(os.environ.get("LA1","3.6")); LAT=3.4
def sm(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def gap(T): return G0*(1-sm((T-GT0)/(GT1-GT0)))+0.3
def lat(T): return LAT*sm((T-LA0)/(LA1-LA0))
if len(sys.argv)>1 and sys.argv[1]=="info":
  for T in [1.9,2.5,3.1,3.4,4.0,4.7,5.2,6,7]: print(T,["%.1f"%x for x in sat(T)],"%.1f %.1f"%(gap(T),lat(T)))
  sys.exit()
TT=[x/60 for x in range(0,12*60)]
SJ=json.dumps([round(sat(x)[0],3) for x in TT]); VJ=json.dumps([round(sat(x)[1],3) for x in TT])
# joueur : abscisse = taxi - écart(T)
PJ=json.dumps([round(sat(x)[0]-gap(x),3) for x in TT]); LJ=json.dumps([round(lat(x),3) for x in TT])
PCID=os.environ.get("PCID","nacre")
VEH=("{const W9=window.__W();if(!window.__TX2){const g=W9.makeCar({id:'trafic',color:0xffffff},{model:'car_taxi',keepPaint:true});W9.scene.add(g);window.__TX2=g;}"
 "if(window.__PC&&window.__PC.__cid!=='%s'){W9.scene.remove(window.__PC);window.__PC=null;}if(!window.__PC){const g=W9.makeCar(W9.CARS.find(c=>c.id=='%s'));W9.scene.add(g);window.__PC=g;g.__cid='%s';}"
 "W9.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__PC&&o!==window.__TX2&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});"
 "delete window.__TX2.visible;window.__TX2.visible=true;delete window.__PC.visible;window.__PC.visible=true;window.__lt=null;"
 "if(window.__TX2.userData.nacre)window.__TX2.userData.nacre.em=[];if(window.__PC.userData.nacre)window.__PC.userData.nacre.em=[];}")%(PCID,PCID,PCID)
def SIM(pre,t0):
  return ("const W7=window.__W();const UU=T-(%f)+(%f);const U=UU;const SJ=%s,VJ=%s,PJ=%s,LJ=%s;const ix=Math.max(0,Math.min(SJ.length-2,Math.floor(U*60)));const fr=Math.max(0,Math.min(1,U*60-ix));"
          "const li=(A)=>A[ix]+(A[ix+1]-A[ix])*fr;const s=li(SJ),vv=VJ[ix],sp=li(PJ),la=li(LJ),la2=LJ[Math.min(LJ.length-1,ix+1)];const PP=%s;"
          "const q=window.__PATH(PP,s),qp=window.__PATH(PP,sp);const A=window.__TX2,B=window.__PC;"
          "const lx=Math.cos(qp[2]),lz=-Math.sin(qp[2]);const bx=qp[0]-lx*la,bz=qp[1]-lz*la;const dyaw=-Math.atan2((la2-la)*60,Math.max(1,vv));"
          "A.position.set(q[0],W7.GH(q[0],q[1]),q[1]);A.rotation.order='YXZ';A.rotation.y=q[2];B.position.set(bx,W7.GH(bx,bz),bz);B.rotation.order='YXZ';B.rotation.y=qp[2]+dyaw;"
          "if(window.__lt!=null&&U>window.__lt){W7.spinWheels(A,vv,0,U-window.__lt);W7.spinWheels(B,vv+(PJ[ix+1]-PJ[ix]-(SJ[ix+1]-SJ[ix]))*60,0,U-window.__lt);}window.__lt=U;"
          "const tx=q[0],tz=q[1],ty=A.position.y,ry=q[2],fx=Math.sin(ry),fz=Math.cos(ry),sx=Math.cos(ry),sz=-Math.sin(ry);")%((pre+1)/60.0,t0,SJ,VJ,PJ,LJ,json.dumps(P))
# caméra sur le chemin du taxi : ds = décalage le long du chemin, lt = latéral (+ gauche), h ; visée : point entre taxi (k=0) et joueur (k=1), + ty
def CP(ds,lt,h,k,tyy,fov,tds="0"):
  return ("const qc=window.__PATH(PP,s+(%s));const cxl=Math.cos(qc[2]),czl=-Math.sin(qc[2]);const px=qc[0]-cxl*(%s),pz=qc[1]-czl*(%s);"
          "const kk=(%s);const qt=window.__PATH(PP,s+(%s));const mx=qt[0]+(bx-q[0])*kk,mz=qt[1]+(bz-q[1])*kk;"
          "return {p:[px,ty+(%s),pz],t:[mx,ty+(%s),mz],fov:%s};")%(ds,lt,lt,k,tds,h,tyy,fov)
CAMS={
 "P1":CP("11-1.0*(U-1.9)","-1.3","1.15","0","0.8","50"),
 "P2":CP("8.5","4.6","1.3","0.5","0.7","56"),
 "P2b":CP("10","-3.5","1.4","0.5","0.7","56"),
 "P3":CP("-11","1.7","6.0","0.5","0","55","14"),
}
def MKP(name,body,n,pre,every=1):
  NOSNOW="{const X=window.__W().XM;if(X&&X.snow&&!X.snow.__h){X.snow.__h=1;Object.defineProperty(X.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+PATHJS+VEH+NOCAR+NOSNOW+SETME(60,-80)+"{const W8=window.__W();const m=W8.meMesh;if(m&&!m.__h){m.__h=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
  s=shot(name,body,dayT=DT,n=n,toff=0,wait=2500,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre; s["every"]=every
  return s
if __name__=="__main__":
  sel=sys.argv[1].split(','); n=int(sys.argv[3]); every=int(os.environ.get("EVERY","1")); pre=int(os.environ.get("PRE","60"))
  t0s=json.loads(os.environ.get("T0S","{}"))
  sh=[MKP("x",SIM(5,0)+CAMS["P3"],1,5)]
  for k in sel: sh.append(MKP(k,SIM(pre,t0s.get(k,0))+CAMS[k],n,pre,every))
  print(run(sh,sys.argv[2],w=int(os.environ.get("WW","540")),h=int(os.environ.get("HH","960")),name=os.path.basename(sys.argv[2])))
