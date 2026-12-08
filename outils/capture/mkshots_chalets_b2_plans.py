from lib import *
import os
# chalets_b2 : allumage du sapin (comme le jeu à 18 h) au début du plan B, sapin entier sous l'accroche, plan C refait
ex,ez=125.15,19.72; dx,dz=0.873,0.488
def lerp3(a,b,e): return "[%s]"%",".join("(%f)+((%f)-(%f))*%s"%(a[i],b[i],a[i],e) for i in range(3))
def move(p0,p1,t0,t1,dur,fov,ease="k*k*(3-2*k)"):
  return ("const k=Math.min(1,Math.max(0,T/%f));const e=%s;return {p:%s,t:%s,fov:%f};")%(dur,ease,lerp3(p0,p1,'e'),lerp3(t0,t1,'e'),fov)
# LIT : guirlandes du sapin, arches et lueurs des chalets pilotées par window.__LIT (false = éteint)
LIT=("{const W=window.__W();const X=W.XM;const hook=o=>{if(!o||o.__lh)return;o.__lh=1;o.__v=o.visible;Object.defineProperty(o,'visible',{configurable:true,get(){return this.__v&&window.__LIT!==false;},set(v){this.__v=v;}});};"
     "if(X){(X.lights||[]).forEach(hook);if(X.arch)hook(X.arch);}"
     "const N=window.__SNW&&window.__SNW().SNW.night;if(N)N.forEach(it=>it.items.forEach(o=>{if(o!==it.who)hook(o);}));}")
def lit_at(ts):
  return "window.__LIT=(T>=(%f));"%ts if ts is not None else "window.__LIT=true;"
P={}
# A : travelling bien visible devant le comptoir du chocolat, passante entière (caméra plus large)
P['A']=lambda a: move([134.4+a.get('dx0',0),1.35,39.7],[137.4+a.get('dx1',0),1.35,39.5],[138.4,1.25,43.4],[139.9,1.25,43.4],1.4,a.get('fov',62),"k")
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
  tg=[ex+dx*1.6,1.2,ez+dz*1.6]
  return move(at(R0),at(R1),tg,tg,1.0,a.get('fov',52))
P['C']=PC
# D : fin, la caméra recule devant le chocolat et finit sur le cadrage de l'image 1
P['D']=lambda a: move([137.6,1.4,39.5],[134.4+a.get('dx0',0),1.35,39.7],[139.8,1.3,43.4],[138.4,1.25,43.4],a.get('dur',1.45),a.get('fov',62))
if __name__=="__main__":
  mode=sys.argv[1]; out=sys.argv[2]; which=sys.argv[3].split(','); args=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}
  sh=[]
  if mode=="scout":
    TS=[float(x) for x in os.environ.get("TS","0,0.5,1.0").split(",")]
    for k in which:
      a=args.get(k,{}); base=k[0]
      for f in TS: sh.append(mk("%s_%03d"%(k,int(f*100)),lit_at(a.get('lit'))+P[base](a),o=f,extra=LIT))
    print(run(sh,out,w=1080,h=1920))
  else:
    ns=[int(x) for x in sys.argv[5].split(',')]
    for k,n in zip(which,ns):
      a=args.get(k,{}); base=k[0]
      sh.append(mk("P"+k,lit_at(a.get('lit'))+P[base](a),n=n,fps=60,pre=20,extra=LIT))
    print(run(sh,out,w=1080,h=1920,wait=False,name="ch2_final_"+"".join(which)))
