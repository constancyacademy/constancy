exec(open('/root/w/po/po.py').read())
XI=float(os.environ.get("XI","0")); ZI=-56.0; X00=XI-70
def mkp(off,R,xo): return {"x":X00,"z":ZI+off,"r":PI/2,"g":[["L",XI-xo-R-X00],["A",R,-1,PI/2],["L",600]]}
PT=mkp(4.2,8.5,4.2); PM=mkp(1.2,11.0,0.6)
ET=PT["g"][0][1]+8.5*PI/2; EM=PM["g"][0][1]+11*PI/2
# taxi : T=0 à mi-virage
U0=-7.2
def vt(u,T): return 12.5 if u<-4 else None
S=[];V=[];u=U0;v=12.5;dt=1/1200.
for k in range(int(9.5*1200)):
  T=k*dt-1.0   # tables commencent à T=-1
  if k==0: u=U0-12.5
  if k%10==0: S.append(round(u,4));V.append(round(v,3))
  a=0
  if u>-4: a=9.0*max(0,1-v/21.5)+1.0 if v<21.5 else 0
  v+=a*dt; u+=v*dt
SS=("const ss=(a,b,x)=>{const q=Math.min(1,Math.max(0,(x-a)/(b-a)));return q*q*(3-2*q);};"
 "const GAP=(T)=>9.4-3.2*ss(-0.2,1.9,T)+1.5*ss(2.05,2.9,T)+1.6*ss(3.2,4.3,T)-8.0*ss(4.35,6.75,T);"
 "const LT=(T)=>2.9*ss(2.0,2.75,T)-2.9*ss(3.35,4.15,T);")
def SIM(nm=""):
  return ("const W7=window.__W();"+SS+"const D=window.__D;const SI=(A,t)=>{const i=Math.max(0,t+1)*120,k=Math.min(A.length-2,Math.floor(i)),f=Math.min(1,i-k);return A[k]*(1-f)+A[k+1]*f;};"
   "const PT=D.PT,PM=D.PM,ut=SI(D.S,T),um=ut-GAP(T),e=0.02,vt=(SI(D.S,T+e)-SI(D.S,T-e))/(2*e),vm=vt-(GAP(T+e)-GAP(T-e))/(2*e);"
   "const put=(g,P,s,v,o,dO,steer,brk)=>{const q=window.__PATH(P,s);const lx=Math.cos(q[2]),lz=-Math.sin(q[2]);const x=q[0]+lx*o,z=q[1]+lz*o;const yaw=q[2]+Math.atan2(dO,Math.max(4,v));const fx=Math.sin(yaw),fz=Math.cos(yaw);const ya=window.__DKH(x+fx*1.35,z+fz*1.35,''),yb=window.__DKH(x-fx*1.35,z-fz*1.35,'');g.rotation.order='YXZ';g.position.set(x,Math.max(window.__DKH(x,z,''),(ya+yb)/2),z);g.rotation.set(-Math.atan2(ya-yb,2.7),yaw,0);if(window.__lt!=null&&T>window.__lt)W7.spinWheels(g,v,steer,T-window.__lt);try{W7.brakeLights(g,brk);}catch(er){}return [x,g.position.y,z,yaw,s];};"
   "const lo=LT(T),dl=(LT(T+e)-LT(T-e))/(2*e);const trn=(u)=>u<0&&u>-16?-0.28*Math.min(1,-u/2,(u+16)/2):0;"
   "const tx=put(window.__TXI,PT,%f+ut,vt,lo,dl,trn(ut)+dl*0.05,T<0.15);const me=put(window.__ME,PM,%f+um,vm,0,0,trn(um),(T>2.15&&T<2.95));window.__lt=T;")%(ET,EM)
def REL(o,f,r,h): # point relatif à une voiture : avant f, droite r, haut h (repère du chemin, sans l'embardée)
  return "[%s[0]+Math.sin(0)*(%s)-(%s),%s[1]+(%s),%s[2]+(%s)]"%(o,f,r,o,h,o,f)
# A : caméra qui recule devant le taxi qui sort du virage
CA=("const uc=ut+8.1-0.45*T;const qc=window.__PATH(PT,%f+uc);const k=ss(0,0.9,T);return {p:[qc[0]+1.9+0.4*T,0.85+0.10*T,qc[1]],t:[tx[0]+0.25+KX*k,1.75,tx[2]],fov:58};").replace("KX",os.environ.get("KX","0.30"))%ET
# B : 3/4 avant, caméra du côté gauche de la route, qui recule ; ta voiture remonte, il se rabat
CB=("const zc=tx[2]+9.6-0.8*(T-1.6);return {p:[3.1-0.7*(T-1.6),0.95,zc],t:[-2.5+1.15*ss(2.0,2.9,T),2.1,tx[2]-2.0],fov:67};")
# P : vue du capot (caméra à la place de ta voiture), il repart à droite et accélère
CP=("window.__ME.position.y=-50;return {p:[me[0]+0.1-0.5*(T-3.2),1.25,me[2]-1.2],t:[0.3*me[0]+0.7*tx[0],2.3,tx[2]+2],fov:60};")
# C : drone bas derrière les deux
CC=("const k=(T-4.5);return {p:[-2.0,4.5-0.35*k,me[2]-10.4+0.9*k],t:[-2.35,1.5,me[2]+6.5],fov:58};")
S_={"A":CA,"B":CB,"P":CP,"C":CC}
D={"S":S,"PT":PT,"PM":PM}
HIDEFX="{const g=window.__ME;if(g&&g.userData.nacre){const U=g.userData.nacre;U.em=[];['fx','pool','beams','halo','haloS','under','trail','tr'].forEach(k=>{const o=U[k];(Array.isArray(o)?o:[o]).forEach(q=>{if(q&&q.isObject3D&&!q.__h){q.__h=1;Object.defineProperty(q,'visible',{configurable:true,get:()=>false,set:()=>{}});}});});}}"
if __name__=="__main__":
  out=sys.argv[1]; Wd=int(sys.argv[2]); CIDD=os.environ.get("CID","nacre")
  sh=[PSHOT("w0",SIM()+CA,D,2,pre=3,cid=CIDD,wait=int(os.environ.get("WAIT0","3000")))]
  for a in sys.argv[3:]:
    q=a.split(':'); k=q[0]; t0=float(q[1]); n=int(q[2]); ev=int(q[3]) if len(q)>3 else 1
    sh.append(PSHOT(k+"_%03d"%int(round(t0*100)),SIM()+S_[k],D,n,t0=t0,every=ev,extra=HIDEFX+open("/root/w/po/tx4.js").read().replace("\n",""),cid=CIDD,pre=int(os.environ.get("PRE","14"))))
  print(run(sh,out,w=Wd,h=Wd*16//9))
