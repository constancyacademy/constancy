import sys,math,json,os
exec(open('/root/w/cr/ex.py').read())
PI=math.pi
CID=os.environ.get("CID","hyper")
R=9.0; ZA=3.6+R; L1=118.0-ZA
P={"x":3.6,"z":118.0,"r":PI,"g":[["L",L1],["A",R,-1,PI/2],["L",300]]}
S_TURN=L1; S_ARC=L1+R*PI/2
V0=18.0; VT=10.5; VC=19.0; AC=9.0; AB=16.0; S_BR=85.0
# profil de vitesse intégré
dt=1/1200.; s=0.; v=V0; t=0.; SA=[]; VA=[]; ph=0; TB=None; TSTOP=None
while t<14:
  if len(SA)<=t*120+1e-9 and abs(t*120-round(t*120))<1e-6: pass
  # phases
  if s<S_BR: a=0; v=V0
  elif s<S_TURN: a=-(V0*V0-VT*VT)/(2*(S_TURN-S_BR))
  elif s<S_ARC: a=0; v=VT
  elif ph==0:
    a=AC
    if v>=VC: ph=1
  if ph==1 and s>=S_ARC:
    a=-AB
    if TB is None: TB=t
  if TSTOP is None:
    v=max(0,v+a*dt); s+=v*dt
    if ph==1 and v<=0: TSTOP=t; SSTOP=s
  k=round(t*1200)
  if k%10==0: SA.append(round(s,4)); VA.append(round(v,3))
  t+=dt
XS=3.6+R+(SSTOP-S_ARC)
info={"TSTOP":TSTOP,"SSTOP":SSTOP,"XS":XS,"T_TURN":None,"TB":TB}
# temps d'entrée dans le virage
for i,x in enumerate(SA):
  if x>=S_TURN and info["T_TURN"] is None: info["T_TURN"]=i/120
  if x>=S_ARC and info.get("T_ARC") is None: info["T_ARC"]=i/120
PROF=("window.__SA=%s;window.__VA=%s;window.__SI=function(T,A){A=A||window.__SA;const i=Math.max(0,T)*120;const k=Math.min(A.length-2,Math.floor(i));const f=Math.min(1,i-k);return A[k]*(1-f)+A[k+1]*f;};")%(json.dumps(SA),json.dumps(VA))
SE="window.__SI(T)"; VE="window.__SI(T,window.__VA)"
BRK="try{W7.brakeLights(g,(T>%f&&T<%f)||T>%f);}catch(e){}"%(S_BR/V0,info["T_TURN"]+0.15,TB)
HIDECM="{const W=window.__W();if(W.carMesh&&!W.carMesh.__h){W.carMesh.__h=1;Object.defineProperty(W.carMesh,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
BEA=("{const W5b=window.__W();const b=W5b.destBeacon;if(b){b.position.set(%f,0,3.6);delete b.visible;b.visible=true;window.__BEA=b;const rg=b.userData.ring;b.children.forEach(c=>{let keep=false;c.traverse(o=>{if(o===rg)keep=true;});if(!keep&&!c.__h){c.__h=1;Object.defineProperty(c,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}}")%(XS+0.4)
CLX=XS-1.0
CLI=("{const W5c=window.__W();if(!window.__CLI){const h=W5c.makeHuman({shirt:0xff3fa4,pants:0x1d1d24,skin:0xc68a5e,hair:0x2a1a10,female:true});W5c.scene.add(h);window.__CLI=h;h.traverse(o=>{o.__keep=1;o.__h=1;});}window.__CLc=null;const h=window.__CLI;h.position.set(%f,0.25,9.6);h.rotation.y=Math.PI-0.16;delete h.visible;h.visible=true;}")%CLX
WK0=TSTOP-0.2; WK1=TSTOP+0.5
MIX=("{const h=window.__CLI;const W5e=window.__W();const want=(T>=%f&&T<%f)?'Walk_Loop':(T<%f?'Idle_Loop':'Idle_Talking_Loop');if(window.__CLc!==want){try{W5e.setClip(h,want,1,window.__CLc?0.22:0);}catch(e){}window.__CLc=want;}"
     "const u=Math.min(1,Math.max(0,(T-%f)/(%f-%f)));h.position.z=9.6-0.6*(u*u*(3-2*u));"
     "if(h.userData.mixer){if(window.__ml!=null&&T>window.__ml)h.userData.mixer.update(T-window.__ml);window.__ml=T;}}")%(WK0,WK1,WK0,WK0,WK1,WK0)
BOFF="if(window.__BEA)window.__BEA.visible=(T<%f);"%(TSTOP+0.05)
SNOWFIX="{const X=window.__SNW().XM;if(X&&X.snow){X.snow.material.sizeAttenuation=false;X.snow.material.size=4.5;X.snow.material.needsUpdate=true;}}"
HL=open('/root/cap/lib212.py').read().split('HIDELIGHTS=')[1].split('\n')[0]
HL=eval(HL)
EXTRA=PROF+HIDECM+NOCAR+SNOWFIX+HL
def SHG(name,body,n,t0,extra="",pre=6):
  # t0 = temps global de la 1re image capturée
  s=SH(name,body,n,cid=CID,pre=pre,extra=EXTRA+extra); tt=t0-(pre+1)/60.0
  s["camjs"]=cam(body,tt); s["toff"]=0; return s
STEER="(-0.3*Math.max(0,Math.min(1,(T-(%f))/0.2,((%f)-T)/0.2)))"%(info["T_TURN"]-0.2,info["T_ARC"]+0.2)
CARB=CARP(P,SE,VE,STEER)+BRK
# A : poursuite basse 3/4 arrière sur l'avenue des arches, caméra qui se laisse distancer
def cA(back0=6.2,back1=7.6,lat=-1.3,h=1.55,ty=0.95,ahead=9.0,fov=58,dur=4.0):
  return ("const bk=(%f)+((%f)-(%f))*Math.min(1,Math.max(0,T/%f));const qc=window.__PATH(PP,s-bk);const qa=window.__PATH(PP,s+(%f));"
          "const nx=Math.cos(qc[2]),nz=-Math.sin(qc[2]);return {p:[qc[0]+nx*(%f),cy+(%f),qc[1]+nz*(%f)],t:[qa[0],cy+(%f),qa[1]],fov:%f};")%(back0,back1,back0,dur,ahead,lat,h,lat,ty,fov)
# B : drone fixe au-dessus du coin extérieur du virage, qui pivote pour suivre la voiture
def cB(px=-13,py=15,pz=-11,fov=50,lag=0.0):
  return ("return {p:[%f,%f,%f],t:[cx,cy+0.5,cz],fov:%f};")%(px,py,pz,fov)
def cC(dx=10.0,h=1.45,dz=-2.2,tx=-2.0,ty=1.1,tz=5.8,fov=46,push=0.6):
  return ("const u=Math.max(0,T-%f);return {p:[%f-%f*Math.min(u,2.5),%f,%f],t:[%f,%f,%f],fov:%f};")%(TSTOP-1.0,XS+dx,push,h,dz,XS+tx,ty,tz,fov)
def cC2(z=-8.5,h=1.6,ty=1.3,fov=46,w=0.55,off=1.5,push=0.8):
  return ("const tx=(%f)*cx+(1-(%f))*(%f);const u=Math.max(0,T-%f);return {p:[tx,%f,%f+%f*Math.min(1,u/2.0)],t:[tx,%f,6.0],fov:%f};")%(w,w,XS+off,TSTOP,h,z,push,ty,fov)
def cB4(back=9.0,h=4.2,ahead=6.0,ty=0.8,fov=55):
  return ("const qc=window.__PATH(PP,s-(%f));const qa=window.__PATH(PP,s+(%f));return {p:[qc[0],cy+(%f),qc[1]],t:[qa[0],cy+(%f),qa[1]],fov:%f};")%(back,ahead,h,ty,fov)
def cB3(px=-6,py=7,pz=-7,fov=36,lead=2.0):
  return ("return {p:[%f,%f,%f],t:[cx+fx*(%f),cy+0.4,cz+fz*(%f)],fov:%f};")%(px,py,pz,lead,lead,fov)
def cC3(dx=8.5,h=1.7,dz=0.2,tx=-1.5,ty=1.0,tz=6.0,fov=58,push=0.35):
  return ("const u=Math.max(0,T-%f);return {p:[%f-%f*Math.min(u,2.0),%f,%f],t:[%f,%f,%f],fov:%f};")%(TSTOP,XS+dx,push,h,dz,XS+tx,ty,tz,fov)
def cB5(px=-8,py=8,pz=-9,fov=40,lead=1.5,up=2.5):
  return ("return {p:[%f,%f,%f],t:[cx+fx*(%f),cy+(%f),cz+fz*(%f)],fov:%f};")%(px,py,pz,lead,up,lead,fov)
def cC4(px=9.0,h=1.2,pz=-0.5,tx=-2.05,ty=1.0,tz=4.19,fov=50,push=0.3):
  return ("const u=Math.max(0,T-%f);return {p:[%f-%f*Math.min(u,1.5),%f,%f],t:[%f,%f,%f],fov:%f};")%(TSTOP,XS+px,push,h,pz,XS+tx,ty,tz,fov)
def cB6(ox=-6,oy=6,oz=-6,fov=46,ty=0.3):
  return ("return {p:[cx+(%f),cy+(%f),cz+(%f)],t:[cx,cy+(%f),cz],fov:%f};")%(ox,oy,oz,ty,fov)
if __name__=="__main__":
  if sys.argv[1]=="info": print(json.dumps(info)); sys.exit()
  out=sys.argv[1]; jobs=json.loads(sys.argv[2]); Wd=int(sys.argv[3]) if len(sys.argv)>3 else 1080
  sh=[SH("warm",L((0,3,-60),(50,3,-60),60),1,pre=3)]
  for j in jobs:
    nm,kind,kw,t0,n=j[:5]
    body={"A":lambda k:CARB+cA(**k),"B":lambda k:CARB+cB(**k),"B3":lambda k:CARB+cB3(**k),"B4":lambda k:CARB+cB4(**k),"B5":lambda k:CARB+cB5(**k),"B6":lambda k:CARB+cB6(**k),"BC":lambda k:CARB+cA(**k),"C4":lambda k:CARB+BOFF+cC4(**k),"C3":lambda k:"window.__ml=(T<0.02?null:window.__ml);"+CARB+BOFF+MIX+cC3(**k),"C":lambda k:"window.__ml=(T<0.02?null:window.__ml);"+CARB+BOFF+MIX+cC(**k),"C2":lambda k:"window.__ml=(T<0.02?null:window.__ml);"+CARB+BOFF+MIX+cC2(**k)}[kind](kw)
    ex=(BEA+CLI) if kind in ("C","C2","C3") else (BEA if kind=="C4" else "")
    s=SHG(nm,body,n,t0,extra=ex); 
    if len(j)>5: s["every"]=j[5]
    sh.append(s)
  print(run(sh,out,w=Wd,h=Wd*16//9))
