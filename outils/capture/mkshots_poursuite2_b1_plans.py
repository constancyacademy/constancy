import sys,math,json,os
exec(open('/root/w/cr/ex.py').read())
PI=math.pi
DT=float(os.environ.get("DT","840"))
R=10.0; XT=-3.6+R; L1=float(os.environ.get("L1","24"))
# taxi : rue z=-3.6 vers -x, virage à gauche (R 10) dans l'avenue x=-3.6 vers +z, puis tout droit vers le canal
S0=40.0
P={"x":XT+L1+S0,"z":-3.6,"r":-PI/2,"g":[["L",L1+S0],["A",R,1,PI/2],["L",400]]}
V0=19.0; VT=11.5; VC=20.0; AC=7.0; DEC=9.0
S_TURN=L1; S_ARC=L1+R*PI/2
# profil de vitesse (taxi), intégré finement · temps T depuis l'image 0 (taxi déjà lancé)
dt=1/1200.; s=0.; v=V0; t=0.; SA=[]; VA=[]
while t<12:
  sb=S_TURN-(v*v-VT*VT)/(2*DEC)
  if s<S_TURN and s>=sb and v>VT: v=max(VT,v-DEC*dt)
  elif s>=S_ARC and v<VC: v=min(VC,v+AC*dt)
  s+=v*dt; t+=dt; SA.append(s); VA.append(v)
def sat(T):
  i=min(len(SA)-1,max(0,int(T/dt))); return SA[i],VA[i]
if len(sys.argv)>1 and sys.argv[1]=="info":
  for T in [0,0.5,1,1.2,1.5,2,2.5,3,4,5,6,7]: print(T,["%.1f"%x for x in sat(T)])
  sys.exit()
# tables JS
TT=[round(x*1/60,4) for x in range(0,12*60)]
SJ=json.dumps([round(sat(x)[0]+S0,3) for x in TT]); VJ=json.dumps([round(sat(x)[1],3) for x in TT])
GAP=float(os.environ.get("GAP","9"))
VEH=("{const W9=window.__W();if(!window.__TX2){const g=W9.makeCar({id:'trafic',color:0xffffff},{model:'car_taxi',keepPaint:true});W9.scene.add(g);window.__TX2=g;}"
 "if(window.__PC&&window.__PC.__cid!==(window.__PCID||'coupe')){W9.scene.remove(window.__PC);window.__PC=null;}if(!window.__PC){const g=W9.makeCar(W9.CARS.find(c=>c.id==(window.__PCID||'coupe')));W9.scene.add(g);window.__PC=g;g.__cid=(window.__PCID||'coupe');}"
 "W9.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__PC&&o!==window.__TX2&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});"
 "delete window.__TX2.visible;window.__TX2.visible=true;delete window.__PC.visible;window.__PC.visible=true;window.__lt=null;"
 "if(window.__SUVG){window.__SUVG.position.set(0,-500,0);}"
 "if(window.__TX2.userData.nacre)window.__TX2.userData.nacre.em=[];if(window.__PC.userData.nacre)window.__PC.userData.nacre.em=[];}")
def SIM(pre):
  return ("const W7=window.__W();const U=T-(%f);const SJ=%s,VJ=%s;const ix=Math.max(0,Math.min(SJ.length-2,Math.floor(U*60)));const fr=Math.max(0,Math.min(1,U*60-ix));"
          "const s=(U<0?SJ[0]+VJ[0]*U:SJ[ix]+(SJ[ix+1]-SJ[ix])*fr),vv=(U<0?VJ[0]:VJ[ix]);const PP=%s;"
          "const q=window.__PATH(PP,s),qp=window.__PATH(PP,s-%f);const A=window.__TX2,B=window.__PC;"
          "A.position.set(q[0],W7.GH(q[0],q[1]),q[1]);A.rotation.order='YXZ';A.rotation.y=q[2];B.position.set(qp[0],W7.GH(qp[0],qp[1]),qp[1]);B.rotation.order='YXZ';B.rotation.y=qp[2];"
          "if(window.__lt!=null&&U>window.__lt){W7.spinWheels(A,vv,0,U-window.__lt);W7.spinWheels(B,vv,0,U-window.__lt);}window.__lt=U;"
          "const cx=qp[0],cz=qp[1],cy=B.position.y,ry=qp[2],fx=Math.sin(ry),fz=Math.cos(ry),sx=Math.cos(ry),sz=-Math.sin(ry);")%((pre+1)/60.0,SJ,VJ,json.dumps(P),GAP)
# caméra derrière la voiture du joueur, sur le chemin
def CH(back,h,ahead,ty,lat,fov):
  return ("const qc=window.__PATH(PP,s-%f-(%s));const qa=window.__PATH(PP,s+(%s));return {p:[qc[0]+Math.cos(qc[2])*(%s),cy+(%s),qc[1]-Math.sin(qc[2])*(%s)],t:[qa[0],cy+(%s),qa[1]],fov:%s};")%(GAP,back,ahead,lat,h,lat,ty,fov)
def FX(p,t,fov,dp=(0,0,0),dt=(0,0,0)):
  return "return {p:[%s+(%s)*U,%s+(%s)*U,%s+(%s)*U],t:[%s+(%s)*U,%s+(%s)*U,%s+(%s)*U],fov:%s};"%(p[0],dp[0],p[1],dp[1],p[2],dp[2],t[0],dt[0],t[1],dt[1],t[2],dt[2],fov)
# caméra derrière la voiture du joueur, visée entre le joueur et le taxi
def CH2(back,h,ty,lat,fov,k="0.55"):
  return ("const qc=window.__PATH(PP,s-%f-(%s));const qm=window.__PATH(PP,s-%f*(1-(%s)));return {p:[qc[0]+Math.cos(qc[2])*(%s),cy+(%s),qc[1]-Math.sin(qc[2])*(%s)],t:[qm[0],cy+(%s),qm[1]],fov:%s};")%(GAP,back,GAP,k,lat,h,lat,ty,fov)
CAMS={
 "A":CH("6.5","1.7","4","1.2","-0.6","60"),
 "B":FX((-14,1.4,-14),(4,1.2,-2),"58"),
 "B2":FX((-13,4.5,-12),(2,1.0,0),"60"),
 "A2":CH2("6.0","1.8","1.0","-0.5","60"),
 "A3":CH2("6.5","2.4","1.2","-1.0","60","0.85"),
 "B5":FX((-8.5,1.2,19),(-1.5,1.0,2),"58"),
 "B3":FX((-9.5,1.3,34),(-1.5,1.1,2),"56"),
 "B4":FX((-10.5,2.2,30),(0,0.9,0),"58"),
 "C5":FX((-1.5,13,-75.4),(-3,1.0,-5.4),"58",dp=(0,0,18),dt=(0,0,18)),
 "C3":FX((-1.2,8,-65.4),(-2.5,1.5,-0.4),"58",dp=(0,0,18),dt=(0,0,18)),
 "C4":FX((-1.2,5,-62.4),(-3,2.0,2.6),"60",dp=(0,0,18),dt=(0,0,18)),
 "C":CH("12+3*U","7+1.2*U","40","0","0","62"),
 "C2":CH("10","4.5","30","1.5","0","60"),
}
def MKP(name,body,n,pre,every=1):
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+PATHJS+VEH+NOCAR
  s=shot(name,SIM(pre)+body,dayT=DT,n=n,toff=0,wait=2500,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre; s["every"]=every
  return s
if __name__=="__main__":
  sel=sys.argv[1].split(','); n=int(sys.argv[3]); every=int(os.environ.get("EVERY","1")); pre=int(os.environ.get("PRE","30"))
  t0s=json.loads(os.environ.get("T0S","{}"))
  sh=[MKP("x",CAMS["A"],1,5)]
  for k in sel:
    s=MKP(k,CAMS[k],n,pre,every)
    if k in t0s: s["camjs"]=s["camjs"].replace("const U=T-(%f);"%((pre+1)/60.0),"const U=T-(%f)+(%f);"%((pre+1)/60.0,t0s[k]))
    sh.append(s)
  print(run(sh,sys.argv[2],w=int(os.environ.get("WW","540")),h=int(os.environ.get("HH","960")),name=os.path.basename(sys.argv[2])))
