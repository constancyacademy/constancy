from lib import *
import os
# chalets_b2 : allumage du sapin (comme le jeu à 18 h) au début du plan B, sapin entier sous l'accroche, plan C refait
ex,ez=125.15,19.72; dx,dz=0.873,0.488
def lerp3(a,b,e): return "[%s]"%",".join("(%f)+((%f)-(%f))*%s"%(a[i],b[i],a[i],e) for i in range(3))
def move(p0,p1,t0,t1,dur,fov,ease="k*k*(3-2*k)"):
  return ("const U=T-window.__SH;const k=Math.min(1,Math.max(0,U/%f));const e=%s;return {p:%s,t:%s,fov:%f};")%(dur,ease,lerp3(p0,p1,'e'),lerp3(t0,t1,'e'),fov)
# LIT : guirlandes du sapin, arches et lueurs des chalets pilotées par window.__LIT (false = éteint)
LIT=("{const W=window.__W();const X=W.XM;const hook=o=>{if(!o||o.__lh)return;o.__lh=1;o.__v=o.visible;Object.defineProperty(o,'visible',{configurable:true,get(){return this.__v&&window.__LIT!==false;},set(v){this.__v=v;}});};"
     "if(X){(X.lights||[]).forEach(hook);if(X.arch)hook(X.arch);}"
     "const N=window.__SNW&&window.__SNW().SNW.night;if(N)N.forEach(it=>it.items.forEach(o=>{if(o!==it.who)hook(o);}));}")
def lit_at(ts,sh):
  return ('window.__SH=%f;'%sh)+( "window.__LIT=(T-window.__SH>=(%f));"%ts if ts is not None else "window.__LIT=true;")
P={}
# A : travelling bien visible devant le comptoir du chocolat, passante entière (caméra plus large)
def aim(p0,p1,dur,fov,ease,off):
  return ("const U=T-window.__SH;const k=Math.min(1,Math.max(0,U/%f));const e=%s;const px=(%f)+((%f)-(%f))*e,py=(%f)+((%f)-(%f))*e,pz=(%f)+((%f)-(%f))*e;"
          "const a=Math.atan2(139.6-px,42-pz)-(%f);return {p:[px,py,pz],t:[px+Math.sin(a)*4.5,1.25,pz+Math.cos(a)*4.5],fov:%f};")%(dur,ease,p0[0],p1[0],p0[0],p0[1],p1[1],p0[1],p0[2],p1[2],p0[2],off,fov)
PA0=[135.0,1.45,39.8]; PA1=[137.4,1.4,39.5]
P['A']=lambda a: aim(PA0,PA1,1.34,a.get('fov',60),"k",a.get('off',0.16))
# B : sapin éteint puis allumé d'un coup, grue qui monte et recule, sapin entier
def PB(a):
  d0=a.get('d0',30); d1=a.get('d1',36); h0=a.get('h0',1.6); h1=a.get('h1',7); ang=math.radians(a.get('ang',27)); ty0=a.get('ty0',8); ty1=a.get('ty1',10)
  c,s=math.cos(ang),math.sin(ang)
  return move([140+c*d0,h0,28+s*d0],[140+c*d1,h1,28+s*d1],[140,ty0,28],[140,ty1,28],a.get('dur',1.95),a.get('fov',60))
P['B']=PB
# C : chalet du pain d'épices de 3/4, passant de profil, caméra haute (pas d'herbe devant)
def PC(a):
  ang=math.radians(a.get('ang',55)); sd=a.get('sd',1); R0=a.get('r0',6.2); R1=a.get('r1',5.4); h=a.get('h',2.0)
  px,pz=dz*sd,-dx*sd
  def at(R): return [ex+(dx*math.cos(ang)+px*math.sin(ang))*R,h,ez+(dz*math.cos(ang)+pz*math.sin(ang))*R]
  tg=[ex+dx*a.get('tf',1.6),a.get('ty',1.2),ez+dz*a.get('tf',1.6)]
  return move(at(R0),at(R1),tg,tg,1.0,a.get('fov',52))
P['C']=PC
# D : fin, la caméra recule devant le chocolat et finit sur le cadrage de l'image 1
P['D']=lambda a: aim([137.8,1.4,39.45],PA0,a.get('dur',1.45),a.get('fov',60),"k*(2-k)",a.get('off',0.16))
if __name__=="__main__":
  mode=sys.argv[1]; out=sys.argv[2]; which=sys.argv[3].split(','); args=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}
  sh=[]
  if mode=="scout":
    TS=[float(x) for x in os.environ.get("TS","0,0.5,1.0").split(",")]
    for k in which:
      a=args.get(k,{}); base=k[0]
      for f in TS: sh.append(mk("%s_%03d"%(k,int(f*100)),lit_at(a.get('lit'),21/30)+P[base](a),o=f,extra=LIT))
    print(run(sh,out,w=1080,h=1920,wait=False))
  else:
    ns=[int(x) for x in sys.argv[5].split(',')]
    for k,n in zip(which,ns):
      a=args.get(k,{}); base=k[0]
      sh.append(mk("P"+k,lit_at(a.get('lit'),21/60)+P[base](a),n=n,fps=60,pre=20,extra=LIT))
    print(run(sh,out,w=1080,h=1920,wait=False,name="ch2_final_"+"".join(which)))
