import sys,math,json,os
# réel « Il est 7 h. Regarde le ciel. » (leversoleil_b1) · lever du soleil VRAI du jeu (G.dawn, V310.245) · noms lus : W.XM W.G W.P W.BANNER W.hourNow
exec(open('/root/w/vp/ex.py').read())
PI=math.pi
CID=os.environ.get("CID","gt")
X0=float(os.environ.get("X0","-120")); ZL=float(os.environ.get("ZL","-52.4")); V=float(os.environ.get("V","14"))
R=float(os.environ.get("R",str(PI/2)))
P={"x":X0,"z":ZL,"r":R,"g":[["L",1500]]}
SE="(%f*T)"%V; VE="(%f)"%V
NOSNOW="{const X=window.__W().XM;if(X&&X.snow&&!X.snow.__h){X.snow.__h=1;Object.defineProperty(X.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
HL=eval(open('/root/cap2/lib212.py').read().split('HIDELIGHTS=')[1].split('\n')[0])
HIDECM="{const W=window.__W();if(W.carMesh&&!W.carMesh.__h){W.carMesh.__h=1;Object.defineProperty(W.carMesh,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
BEAM="{const W6=window.__W();if(!window.__BM){window.__BM=1;W6.scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.blending===2&&o.geometry){o.geometry.computeBoundingBox();const bb=o.geometry.boundingBox;if(o.scale.y*(bb.max.y-bb.min.y)>15){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}}});}}"
NOSH="{const W6=window.__W();if(!window.__NSH){window.__NSH=1;W6.scene.traverse(o=>{if(o.isDirectionalLight)o.castShadow=false;if(o.material){(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>m.needsUpdate=true);}});}}"
if os.environ.get("SHADOW","0")=="1": NOSH=""
NOTR="{const g=window.__SUVG;if(g&&g.userData.nacre){g.userData.nacre.em=[];}}"
EXTRA=PATHJS+NOCAR+NOSNOW+HL+HIDECM+BEAM+NOSH+NOTR
# aube : G.dawn de D0 à D1 entre T=TA et T=TA+DUR (courbe douce), heure = 8 - dawn (dayT 1)
HPUNDO="{const W6=window.__W();W6.scene.traverse(o=>{const u=o.userData;if(!u||!(u.q||u.lL||u.headB))return;if(o===W6.meMesh)return;if(o.__h){delete o.visible;o.visible=true;o.__h=0;}});(W6.WALKERS||[]).forEach(w=>{if(w&&w.h&&w.h.__h){delete w.h.visible;w.h.visible=true;w.h.__h=0;}});}"
def DAWN(d0,d1,ta,dur): return ("{const Wd=window.__W();const uu=Math.min(1,Math.max(0,(T-(%f))/%f));const ee=uu*uu*(3-2*uu);Wd.G.dawn=(%f)+((%f)-(%f))*ee;}")%(ta,dur,d0,d1,d0)
def SHG(name,body,n,t0,extra="",pre=int(os.environ.get("PRE","40")),wait=2500,dt=None):
  s=SH(name,body,n,cid=CID,pre=pre,extra=EXTRA+extra,wait=wait,dt=(dt or 1)); tt=t0-(pre+1)/60.0
  s["camjs"]=cam(body,tt); s["toff"]=0; return s
CARB=CARP(P,SE,VE,"0")
# E : caméra devant la voiture, basse, qui recule (la voiture arrive de face), regard vers l'arrière (soleil derrière la voiture)
def cE(d0=16,d1=9,tc=0.0,dur=3.0,lat=1.5,h=1.0,ty=2.5,fov=60,tlat=0.0,tb=0.0):
  return ("const u=Math.min(1,Math.max(0,(T-(%f))/%f));const e=u*(2-u);const d=(%f)+((%f)-(%f))*e;const qc=window.__PATH(PP,s+d);const qb=window.__PATH(PP,s-(%f));"
          "return {p:[qc[0],cy+(%f),qc[1]+(%f)],t:[(%f)?qb[0]:cx,cy+(%f),((%f)?qb[1]:cz)+(%f)],fov:%f};")%(tc,dur,d0,d1,d0,tb,h,lat,tb,ty,tb,tlat,fov)
def cF(p,t,fov=60,ppl=None,dp=(0,0,0),dt=(0,0,0)):
  return "return {p:[%f+(%f)*T,%f+(%f)*T,%f+(%f)*T],t:[%f+(%f)*T,%f+(%f)*T,%f+(%f)*T],fov:%f};"%(p[0],dp[0],p[1],dp[1],p[2],dp[2],t[0],dt[0],t[1],dt[1],t[2],dt[2],fov)
def cA(back=6.5,lat=0.0,h=1.3,ty=0.9,ahead=12.0,fov=56,tl=None):
  tl=lat*0.3 if tl is None else tl
  return ("const qc=window.__PATH(PP,s-(%f));const qa=window.__PATH(PP,s+(%f));"
          "return {p:[qc[0],cy+(%f),qc[1]+(%f)],t:[qa[0],cy+(%f),qa[1]+(%f)],fov:%f};")%(back,ahead,h,lat,ty,tl,fov)
if __name__=="__main__":
  # job : [nom, type, kw, t0, n, dayT, every, X0, ZL, R, V]
  out=sys.argv[1]; jobs=json.loads(sys.argv[2]); Wd=int(sys.argv[3]) if len(sys.argv)>3 else 540
  sh=[SH("warm",L((X0,6,ZL),(X0-60,3,ZL),60),1,pre=3,wait=int(os.environ.get("WAIT0","2500")),extra=EXTRA,dt=840)]
  for j in jobs:
    nm,kind,kw,t0,n,dtv=j[:6]; ev=j[6] if len(j)>6 else 1
    x0,zl,rr,vv=(j[7:11] if len(j)>10 else (X0,ZL,R,V))
    PPj={"x":x0,"z":zl,"r":rr,"g":[["L",3000]]}
    CB=CARP(PPj,"(%f*T)"%vv,"(%f)"%vv,"0")
    if kind=="F": body=CB+cF(**kw)
    elif kind=="X": body=CB+kw["cam"]
    elif kind=="Y": body="{const g=window.__SUVG;if(g){g.position.set(0,-500,0);}}"+kw["cam"]
    elif kind=="G": body="{const g=window.__SUVG;if(g){g.position.set(0,-500,0);}}"+cF(**kw)
    else: body=CB+{"E":cE,"A":cA}[kind](**kw)
    body="window.__W().G.dawn=0;"+body
    s=SHG(nm,body,n,t0,dt=dtv)
    if kind in("G","Y") or kw.get("ppl") is not None: s["js"]=s["js"].replace(HP,"")+HPUNDO
    if ev>1: s["every"]=ev
    sh.append(s)
  print(run(sh,out,w=Wd,h=Wd*16//9))
