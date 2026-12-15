exec(open('/root/w/lsb.py').read().split('if __name__')[0])
AVS="""{const W=window.__W();window.__J=null;window.__Q=null;window.__X=null;[window.__TXI,window.__ME,window.__JK,window.__PL].forEach(o=>{if(o)o.visible=false;});(window.__BTS||[]).forEach(o=>o.visible=false);[window.__FO,window.__OC].forEach(o=>{if(o)o.visible=false;});if(W.paraMesh)W.paraMesh.visible=false;W.G.dawn=0;
if(!window.__AV){const g=W.makeRide('avion');W.scene.add(g);window.__AV=g;window.__AVR=[];g.traverse(o=>{if(/prop|rotor|helic|blade/i.test(o.name||''))window.__AVR.push(o);});}window.__AV.visible=true;
window.__PRE=function(){const W=window.__W();W.meMesh.visible=false;};}"""
X0=float(os.environ.get("XP","-683")); VZ=40.0; TB=1.75; ZB=805.0
# trajectoire fermée : ras de l'eau, passe sous le tablier à TB, remonte et vire vers la ville
TRJ=("const PX=(t)=>{const u=Math.max(0,t-2.35);return %f+9.0*u*u;};const PZ=(t)=>%f+%f*(%f-t)+2.2*Math.max(0,t-2.35)*Math.max(0,t-2.35);const PY=(t)=>{const u=Math.max(0,t-2.15);return YB+0.10*Math.sin(t*3.1)+6.5*u*u/(1+0.35*u);};"
     "const e=0.02,px=PX(T),py=PY(T),pz=PZ(T);const vx=(PX(T+e)-PX(T-e))/(2*e),vy=(PY(T+e)-PY(T-e))/(2*e),vz=(PZ(T+e)-PZ(T-e))/(2*e);const hd=Math.atan2(vx,vz);const sp=Math.hypot(vx,vz);"
     "const ss=(a,b,x)=>{const q=Math.min(1,Math.max(0,(x-a)/(b-a)));return q*q*(3-2*q);};const bk=-0.50*ss(2.3,3.1,T)+0.03*Math.sin(T*2.2);"
     "{const g=window.__AV;g.rotation.order='YXZ';g.position.set(px,py,pz);g.rotation.set(-Math.atan2(vy,sp)*0.9,hd,-bk);window.__AVR.forEach(r=>{r.rotation.z=T*47;});}"
     "if(window.__lsq!==T){window.__lsq=T;const Wj=window.__W(),FX=Wj.FX;if(false)for(let q=0;q<5;q++){const sd=q%%2?1:-1;FX.mat.uniforms.col.value.setHex(0xdfe6ff);Wj.emitDust(px+sd*(0.6+Math.random()*1.6),-0.35,pz+2.5+Math.random()*2,sd*(1.5+Math.random()*2.5),vz*0.25,0.10+Math.random()*0.12);FX.v[FX.i*3+1]=1.2+Math.random()*1.8;FX.g[FX.i]=9;FX.life[FX.i]=0.5+Math.random()*0.2;}}")
def TR(yb=float(os.environ.get("YB","4.9"))): return ("const YB=%f;"%yb)+(TRJ%(X0,ZB,VZ,TB))
CA="const d=25-6*ss(0,1.25,T);return {p:[px-2.4+1.2*T,YB+0.15,pz-d],t:[px+0.3,YB+3.4,pz],fov:58};"
CB="const d=13.5-1.5*(T-1.2);return {p:[px+1.8-1.8*(T-1.2),YB+2.3,pz+d],t:[px-0.2,YB+3.6,pz-30],fov:66};"
CC="const a=0.50+0.10*(T-2.5),d=19+1.2*(T-2.5);const dx=Math.sin(a),dz=-Math.cos(a);return {p:[px-dx*d,Math.max(YB+0.8,py+0.6-0.9*(T-2.5)),pz-dz*d],t:[px+dx*26,py+2.6,pz+dz*26],fov:60};"
S={"A":CA,"B":CB,"C":CC}
def ASH(name,body,n,t0=0.0,dt=840,pre=14,wait=2500,every=1,extra=""):
  js=NO+UNFPV+notraf+HYP+NOSTAR+HP+SETME(0,-60)+NOCAR+NOSNOW+HL+HIDECM+AVS+extra
  b="window.__W().G.dawn=0;window.__W().P.dayT=%s;"%dt+body
  s=shot(name,b,dayT=dt,n=n,toff=0,wait=wait,js=js); s["camjs"]=cam(b,t0-(pre+1)/60.0); s["toff"]=0; s["far"]=20000; s["fps"]=60; s["pre"]=pre
  if every>1: s["every"]=every
  return s
if __name__=="__main__":
  out=sys.argv[1]; Wd=int(sys.argv[2]); sh=[ASH("w0",TR()+CA,2,pre=3,wait=int(os.environ.get("WAIT0","4000")))]
  for a in sys.argv[3:]:
    q=a.split(':'); k=q[0]; t0=float(q[1]); n=int(q[2]); ev=int(q[3]) if len(q)>3 else 1
    sh.append(ASH(k+"_%03d"%int(round(t0*100)),TR()+S[k],n,t0=t0,every=ev))
  print(run(sh,out,w=Wd,h=Wd*16//9))
