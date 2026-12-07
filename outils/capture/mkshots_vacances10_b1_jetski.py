import os,sys,json
exec(open('/root/w/fe/ex.py').read())
DTJ=int(os.environ.get("DTJ","420"))
def JSET(side=0.0):
  return """{const W7=window.__W(),g=W7.G;g.mode='play';g.fpv=false;g.entering=null;
 if(!g.onFoot){try{W7.toggleCar();}catch(e){} g.onFoot=true; g.ride={kind:'none'};}
 try{W7.P.glowOverride=1;W7.applyMuscle(W7.meMesh);}catch(e){}
 if(g.ghost){g.ghost=null;} for(let i=W7.rentals.length-1;i>=0;i--){const q=W7.rentals[i];if(q.kind=='jetski'&&q.x<0){try{W7.scene.remove(q.mesh);}catch(e){} W7.rentals.splice(i,1);}}
 (window.__JM||[]).forEach(o=>{try{o.parent&&o.parent.remove(o);}catch(e){}});const m=W7.makeRide('jetski');window.__JM=[m];m.position.set(-460,-0.2,94);m.rotation.y=-Math.PI/2;W7.scene.add(m);const r={kind:'jetski',mesh:m,x:-460,z:94,h:-Math.PI/2};W7.rentals.push(r);
 g.me.x=r.x+1.5; g.me.z=r.z; g.me.h=0; g.doorClose=null; g.entering=null; W7.toggleCar(); if(g.entering){g.entering.phase=1;g.entering.t2=10;}
 window.__auto=(G)=>({fwd:1,side:(window.__JSIDE||0),brake:false});
 console.log('LOG jet '+[g.onFoot,g.ride&&g.ride.kind,r.x,r.z].join(' '));}"""
CAMH="const W=window.__W(),g=W.G,c=g.car;const cx=c.x,cz=c.z,ch=c.h;const fx=Math.sin(ch),fz=Math.cos(ch),sx=Math.cos(ch),sz=-Math.sin(ch);if(Math.round(T*60)%30==0)console.log('LOG jc '+[T.toFixed(2),g.onFoot,g.ride&&g.ride.kind,cx.toFixed(1),cz.toFixed(1),ch.toFixed(2),(c.v||0).toFixed(1)].join(' '));"
CAMM="const W=window.__W(),g=W.G,mm=window.__JM[0];const cx=mm.position.x,cz=mm.position.z,ch=g.car.h;const fx=Math.sin(ch),fz=Math.cos(ch),sx=Math.cos(ch),sz=-Math.sin(ch);"
def CM(fwd,side,up,tf,tside,tup,fov):
  return CAMM+"return {p:[cx+fx*(%s)+sx*(%s),%s,cz+fz*(%s)+sz*(%s)],t:[cx+fx*(%s)+sx*(%s),%s,cz+fz*(%s)+sz*(%s)],fov:%s};"%(fwd,side,up,fwd,side,tf,tside,tup,tf,tside,fov)
def CJ(fwd,side,up,tf,tside,tup,fov):
  return CAMH+"return {p:[cx+fx*(%s)+sx*(%s),%s,cz+fz*(%s)+sz*(%s)],t:[cx+fx*(%s)+sx*(%s),%s,cz+fz*(%s)+sz*(%s)],fov:%s};"%(fwd,side,up,fwd,side,tf,tside,tup,tf,tside,fov)
def JS(name,cam,n,pre=90,side=0.0,dt=None):
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSTAR+JSET()+("window.__JSIDE=%f;"%side)
  s=shot(name,cam,dayT=dt or DTJ,n=n,toff=0,wait=2500,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre
  return s
TCAP=os.environ.get("TCAP","5.0")
def CFIX(d0,side,h,fov):
  return ("const W=window.__W(),mm=window.__JM[0];const jx=mm.position.x,jz=mm.position.z;if(window.__JT!=null&&T<window.__JT){window.__J0=null;}window.__JT=T;if(window.__J0==null&&T>=(%s)){window.__J0={x:jx,z:jz};}const J0=window.__J0||{x:jx,z:jz};"
          "if(Math.round(T*60)%%15==0)console.log('LOG jf '+[T.toFixed(2),jx.toFixed(1),jz.toFixed(1)].join(' '));"
          "return {p:[J0.x-(%s),%s,J0.z+(%s)],t:[jx-3,0.9,jz],fov:%s};")%(TCAP,d0,h,side,fov)
CAMS={
 "FX":CFIX("46","3.2","1.25","52"),
 "M1":CM("-6","5.5","2.3","3","0","0.9","56"),
 "Z1":CJ("-5","8","2.4","1.5","0","0.9","54"),
 "Z2":CJ("7","6.5","1.9","0","0","1.0","50"),
 "K1":CJ("-2","6","1.7","0.5","0","1.0","55"),
 "K2":CJ("2.5","5","1.6","0","0","1.0","55"),
 "N1":CJ("-6","0","1.8","0","0","1.0","55"),
 "N2":CJ("6","0","1.8","0","0","1.0","55"),
 "N3":CJ("0","6","1.8","0","0","1.0","55"),
 "F2":CJ("5.5-0.8*T","1.8","1.7","0","0","1.0","55"),
 "Q":CJ("3.2","4.6","1.5","0.3","0","0.9","58"),
 "Q2":CJ("1.5","5.5","2.2","1.2","0","0.7","60"),
 "F":CJ("9-1.5*T","2.2","1.9","0","0","0.9","60"),    # devant, regarde le pilote, ville derrière
 "S":CJ("2","7","1.6","1.5","0","0.8","58"),           # de côté
 "B":CJ("-7","1.2","2.6","12","0","0.6","62"),          # derrière
}
sel=sys.argv[1].split(','); n=int(sys.argv[3]); fps=int(sys.argv[4]) if len(sys.argv)>4 else 60
sh=[JS("x",CAMS["F"],1,pre=10)]
for k in sel:
  s=JS(k,CAMS[k],n); s["fps"]=fps; s["pre"]=int(os.environ.get("PRE","90")); sh.append(s)
print(run(sh,sys.argv[2],w=int(os.environ.get("WW","540")),h=int(os.environ.get("HH","960")),name=os.path.basename(sys.argv[2])))
