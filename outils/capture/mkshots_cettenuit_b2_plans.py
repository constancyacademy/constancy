from lib import *
import math,sys,json
S=(140,28); H=(151.08,34.79); B=(128.54,34.14); O=(138.54,15.08)
def unit(a,b):
  dx,dz=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dz); return (dx/l,dz/l)
def rot(u,th): return (u[0]*math.cos(th)-u[1]*math.sin(th),u[0]*math.sin(th)+u[1]*math.cos(th))
def view(P,th,dist,hcam,side_off,ahead=5,ty=1.0):
  u=unit(S,P); vc=rot(u,th); cam=(P[0]+dist*vc[0],hcam,P[1]+dist*vc[1]); dv=(-vc[0],-vc[1]); sd=(dv[1],-dv[0])
  tg=(P[0]+ahead*dv[0]+side_off*sd[0],ty,P[1]+ahead*dv[1]+side_off*sd[1]); return cam,tg,dv,sd
# PLAN 1 : haut-de-forme, voiture qui passe derrière lui
def p1(K):
  c0,t0,dv,sd=view(H,K['th'],K['d0'],K['h'],K['so'],ty=K['ty'])
  c1,t1,_,_=view(H,K['th'],K['d1'],K['h'],K['so'],ty=K['ty'])
  M=(H[0]+K['back']*dv[0],H[1]+K['back']*dv[1]); p=(K['dir']*sd[0],K['dir']*sd[1])
  # interpolation sur la durée du plan (lib : k = T/6) -> on étire
  sc=6.0/K['dur']; c1=tuple(c0[i]+(c1[i]-c0[i])*sc for i in range(3)); t1=tuple(t0[i]+(t1[i]-t0[i])*sc for i in range(3))
  return cross(c0,c1,t0,t1,M,p,K['v'],K['tc'],fov=K['fov'])
def orbit(P,K):
  # orbite th0->th1 sur dur, distance d0->d1
  u=unit(S,P)
  return ("const W=window.__W();const g=W.carMesh;if(g)g.visible=%s;const k=Math.min(1,Math.max(0,T/%f));const e=k;"
   "const th=(%f)+((%f)-(%f))*e,dd=(%f)+((%f)-(%f))*e;const ux=%f,uz=%f;const vx=ux*Math.cos(th)-uz*Math.sin(th),vz=ux*Math.sin(th)+uz*Math.cos(th);"
   "const cx=%f+dd*vx,cz=%f+dd*vz;const dx=-vx,dz=-vz;const sx=dz,sz=-dx;"
   "return {p:[cx,%f,cz],t:[%f+(%f)*dx+(%f)*sx,%f,%f+(%f)*dz+(%f)*sz],fov:%f};")%(K.get('car','false'),K['dur'],K['th0'],K['th1'],K['th0'],K['d0'],K['d1'],K['d0'],u[0],u[1],P[0],P[1],K['h'],P[0],K['ahead'],K['so'],K['ty'],P[1],K['ahead'],K['so'],K['fov'])
def parkcar(P,K):
  # voiture garée (immobile) près d'un bonhomme, sinon cachée
  return ""
K1=dict(th=0.85,d0=3.4,d1=2.9,h=0.95,so=-1.2,ty=1.05,back=4.0,dir=1,v=5.0,tc=0.5,fov=52,dur=2.9)
K2=dict(th0=1.0,th1=1.25,d0=3.6,d1=3.3,h=0.6,so=0.0,ty=1.1,ahead=5,fov=52,dur=1.5)
K3=dict(th0=-1.0,th1=-1.25,d0=3.4,d1=2.95,h=1.1,so=-0.9,ty=1.35,ahead=5,fov=52,dur=1.9)
if __name__=="__main__":
  mode=sys.argv[1]
  if len(sys.argv)>3: 
    upd=json.loads(sys.argv[3]); K1.update(upd.get('1',{})); K2.update(upd.get('2',{})); K3.update(upd.get('3',{}))
  if mode=="scout":
    sh=[]
    for t in [0,0.25,0.5,0.75,1.0,2.8]: sh.append(mk("P1_%02d"%int(t*10),p1(K1),o=t))
    if len(sys.argv)<5:
      for t in [0,1.4]: sh.append(mk("P2_%02d"%int(t*10),orbit(B,K2),o=t))
      for t in [0,1.8]: sh.append(mk("P3_%02d"%int(t*10),orbit(O,K3),o=t))
    print(run(sh,sys.argv[2],w=1080,h=1920))
  else:
    out=sys.argv[2]; which=sys.argv[4]; ns=[int(x) for x in sys.argv[5].split(',')]
    sh=[]; d={'1':lambda:p1(K1),'2':lambda:orbit(B,K2),'3':lambda:orbit(O,K3)}
    for w_,n in zip(which.split(','),ns): sh.append(mk("P"+w_,d[w_](),n=n,fps=60,pre=3))
    print(run(sh,out,w=1080,h=1920,wait=False,name="bn_final_"+which.replace(',','')))
