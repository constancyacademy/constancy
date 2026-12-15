exec(open('/root/w/lsb.py').read().split('if __name__')[0])
# poursuite2 : taxi jaune + voiture du joueur, chacun sur son chemin (PATHJS), vitesse intégrée à 120 Hz
TX=("{const W9=window.__W();const mk=(k,f)=>{if(!window[k]){const g=f();W9.scene.add(g);window[k]=g;}delete window[k].visible;window[k].visible=true;if(!window[k].parent)W9.scene.add(window[k]);window[k].__hid=1;};"
 "mk('__TXI',()=>W9.makeCar({id:'trafic',color:0xffffff},{model:'%s',keepPaint:true}));const CI='%s';if(window.__ME&&window.__ME.__cid!==CI){W9.scene.remove(window.__ME);window.__ME=null;}mk('__ME',()=>W9.makeCar(W9.CARS.find(c=>c.id==CI)));window.__ME.__cid=CI;window.__lt=null;window.__SUVG=window.__ME;}")
DKH="window.__DKH=function(x,z,nm){const W=window.__W();const g=Math.max(0,W.GH(x,z));if(!nm)return g;const d=W.DK.decks.find(q=>q.name===nm);if(!d)return g;let b=1e9,bi=0;const S=d.S;for(let i=0;i<S.length-1;i++){const ax=S[i][0],az=S[i][1],bx=S[i+1][0],bz=S[i+1][1],dx=bx-ax,dz=bz-az,L=dx*dx+dz*dz;let t=((x-ax)*dx+(z-az)*dz)/L;if(t<0||t>1){if(!((i==0&&t<0)||(i==S.length-2&&t>1)))continue;return g;}const px=ax+dx*t-x,pz=az+dz*t-z,e=px*px+pz*pz;if(e<b){b=e;bi=S[i][2]+(S[i+1][2]-S[i][2])*t;}}return b<80?Math.max(g,bi+0.12):g;};"
def prof(v0,s0,segs,T=9.0):
  # segs : [(s_debut, vitesse cible, accel max)], renvoie S,V à 120 Hz
  S=[];V=[];s=s0;v=v0;dt=1/1200.
  for k in range(int(T*1200)):
    if k%10==0: S.append(round(s,4));V.append(round(v,3))
    tg=v0;ac=8
    for a,b,c in segs:
      if s>=a: tg,ac=b,c
    v+=max(-ac*dt,min(ac*dt,tg-v)); s+=v*dt
  return S,V
def TWO(PT,PM,ST,VT,SM,VM,deck="",stT="0",stM="0",brkT="false",brkM="false"):
  return ("const W7=window.__W();const SI=(A)=>{const i=Math.max(0,T)*120,k=Math.min(A.length-2,Math.floor(i)),f=Math.min(1,i-k);return A[k]*(1-f)+A[k+1]*f;};"
   "const PT=%s,PM=%s;const D=window.__D;const st=SI(D.ST),vt=SI(D.VT),sm=SI(D.SM),vm=SI(D.VM);const nm=%s;"
   "const put=(g,P,s,v,steer,brk)=>{const q=window.__PATH(P,s);const a=window.__PATH(P,s+1.35),b=window.__PATH(P,s-1.35);const y=window.__DKH(q[0],q[1],nm),ya=window.__DKH(a[0],a[1],nm),yb=window.__DKH(b[0],b[1],nm);g.rotation.order='YXZ';g.position.set(q[0],Math.max(y,(ya+yb)/2),q[1]);g.rotation.set(-Math.atan2(ya-yb,2.7),q[2],0);if(window.__lt!=null&&T>window.__lt)W7.spinWheels(g,v,steer,T-window.__lt);try{W7.brakeLights(g,brk);}catch(e){}return [q[0],g.position.y,q[1],q[2]];};"
   "const tx=put(window.__TXI,PT,st,vt,%s,%s),me=put(window.__ME,PM,sm,vm,%s,%s);window.__lt=T;const cx=me[0],cy=me[1],cz=me[2];")%(json.dumps(PT),json.dumps(PM),json.dumps(deck),stT,brkT,stM,brkM)
def CH(back,lat,h,ahead,ty,fov,tl="0",P="PM",s="sm"): # caméra sur le chemin
  return ("const qc=window.__PATH(%s,%s-(%s)),qa=window.__PATH(%s,%s+(%s));const nx=-Math.cos(qc[2]),nz=Math.sin(qc[2]);const ax=-Math.cos(qa[2]),az=Math.sin(qa[2]);"
    "return {p:[qc[0]+nx*(%s),cy+(%s),qc[1]+nz*(%s)],t:[qa[0]+ax*(%s),cy+(%s),qa[1]+az*(%s)],fov:%s};")%(P,s,back,P,s,ahead,lat,h,lat,tl,ty,tl,fov)
def PSHOT(name,body,D,n,t0=0.0,dt=840,pre=12,wait=2500,every=1,extra="",cid="coupe",taxi="car_taxi3"):
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSTAR+HP+SETME(0,-60)+PATHJS+DKH+NOCAR+NOSNOW+HL+HIDECM+BEAM+TX%(taxi,cid)+"window.__J=null;window.__Q=null;window.__PRE=function(){window.__W().meMesh.visible=false;};if(window.__JK)window.__JK.visible=false;if(window.__PL)window.__PL.visible=false;window.__W().G.dawn=0;window.__D=%s;"%json.dumps(D)+extra
  b="window.__W().G.dawn=0;window.__W().P.dayT=%s;"%dt+body
  s=shot(name,b,dayT=dt,n=n,toff=0,wait=wait,js=js); s["camjs"]=cam(b,t0-(pre+1)/60.0); s["toff"]=0; s["far"]=20000; s["fps"]=60; s["pre"]=pre
  if every>1: s["every"]=every
  return s
def TURN(X0,Z0,R,x0,off): # cap +x, voie décalée de off vers +z (droite), virage à droite vers +z dans la voie x = X0 - 3.6
  return {"x":x0,"z":Z0+off,"r":PI/2,"g":[["L",X0-off2-R-x0],["A",R,-1,PI/2],["L",400]]}
