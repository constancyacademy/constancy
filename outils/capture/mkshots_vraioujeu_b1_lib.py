import math,json,sys
exec(open('/root/w/fe/lib.py').read())
RAIN="{const W6=window.__W();window.__wx=1;W6.WX.rain=1;W6.WX.wet=1;W6.WX.nextThunder=1e15;W6.WX.flash=0;}"
DRY="{const W6=window.__W();window.__wx=0;W6.WX.rain=0;W6.WX.wet=0;}"
NOBEAM="{const g=window.__SUVG;if(g&&g.userData&&g.userData.nacre){g.userData.nacre.em=[];(g.userData.nacre.beams||[]).forEach(b=>{if(b&&b.isObject3D&&!b.__h){b.__h=1;Object.defineProperty(b,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}}"
def CARXT(x0,v,z,ry="Math.PI/2",tv="T"):
  return ("const W7=window.__W();const g=window.__SUVG;const cx=(%s)+(%s)*"+tv+",cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;")%(x0,v,z,ry,abs(v))
# caméra tenue à la main : secousse douce (quelques px), jamais de flou
SHK="const sh=(a,b,c)=>0.6*Math.sin(T*a+b)+0.4*Math.sin(T*c+b*1.7);"
def HL(p,t,fov=60,ap=0.012,at=0.05):
  P=["(%s)+%f*sh(%f,%f,%f)"%(p[i],ap,[2.1,1.7,2.4][i],[0.3,1.1,2.0][i],[5.3,4.1,6.2][i]) for i in range(3)]
  Tg=["(%s)+%f*sh(%f,%f,%f)"%(t[i],at,[1.9,2.3,1.6][i],[0.7,1.9,2.6][i],[4.7,5.9,3.9][i]) for i in range(3)]
  return SHK+L(P,Tg,fov)
def VS(name,body,n,dt=840,cid=None,pre=30,extra="",rain=False,people=True,me=(60,200)):
  ex=(CARJ(cid)+NOBEAM if cid else "")+NOCAR+(RAIN if rain else DRY)+extra
  b=(RAIN if rain else "")+((NOBEAM) if cid else "")+body
  return SHF(name,b,n,pre=pre,dt=dt,me=me,people=people,extra=ex)
