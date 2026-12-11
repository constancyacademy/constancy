import sys,math,json,os
# réel « Il neige sur les palmiers. » (neige_b1) · allée dorée de La Palme (boulevard du tronc, z = 330, palmiers tous les 16 m à z = 330 ± 9,6)
# noms lus par mk_index_cap.py : W.XM W.ARCH W.PALM_SPOTS
exec(open('/root/w/cr/ex.py').read())
PI=math.pi
CID=os.environ.get("CID","nacre")
X0=float(os.environ.get("X0","-640")); ZL=327.0; V=float(os.environ.get("V","15"))
P={"x":X0,"z":ZL,"r":-PI/2,"g":[["L",1200]]}
SE="(%f*T)"%V; VE="(%f)"%V
SNA=os.environ.get("SNA","0")=="1"
SNOWFIX=("{const X=window.__W().XM;if(X&&X.snow){X.snow.material.sizeAttenuation=%s;X.snow.material.size=%s;X.snow.material.needsUpdate=true;}}")%("true" if SNA else "false",os.environ.get('SNS','4.5'))
HL=eval(open('/root/cap/lib212.py').read().split('HIDELIGHTS=')[1].split('\n')[0])
HIDECM="{const W=window.__W();if(W.carMesh&&!W.carMesh.__h){W.carMesh.__h=1;Object.defineProperty(W.carMesh,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
BEAM="{const W6=window.__W();if(!window.__BM){window.__BM=1;W6.scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.blending===2&&o.geometry){o.geometry.computeBoundingBox();const bb=o.geometry.boundingBox;if(o.scale.y*(bb.max.y-bb.min.y)>15){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}}});}}"
NOSH="{const W6=window.__W();if(!window.__NSH&&os.environ.get('NOSH','1')){window.__NSH=1;W6.scene.traverse(o=>{if(o.isDirectionalLight)o.castShadow=false;if(o.material){(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>m.needsUpdate=true);}});}}"
NOSH=NOSH.replace("&&os.environ.get('NOSH','1')","" if os.environ.get("NOSH","1")=="1" else "&&false")
NOTR="{const g=window.__SUVG;if(g&&g.userData.nacre){g.userData.nacre.em=[];}}"
EXTRA=PATHJS+NOCAR+SNOWFIX+HL+HIDECM+BEAM+NOSH+NOTR
def SHG(name,body,n,t0,extra="",pre=int(os.environ.get("PRE","40")),wait=2500):
  s=SH(name,body,n,cid=CID,pre=pre,extra=EXTRA+extra,wait=wait); tt=t0-(pre+1)/60.0
  s["camjs"]=cam(body,tt); s["toff"]=0; return s
CARB=CARP(P,SE,VE,"0")
# A : poursuite basse 3/4 arrière, caméra sur le côté gauche (vers les palmiers z+)
def cA(back=6.5,lat=2.2,h=1.3,ty=0.9,ahead=12.0,fov=56,drift=0.0):
  return ("const bk=(%f)+(%f)*T;const qc=window.__PATH(PP,s-bk);const qa=window.__PATH(PP,s+(%f));"
          "return {p:[qc[0],cy+(%f),qc[1]+(%f)],t:[qa[0],cy+(%f),qa[1]+(%f)*0.3],fov:%f};")%(back,drift,ahead,h,lat,ty,lat,fov)
# B : caméra fixe au pied d'un palmier, la voiture arrive de face et passe
def cB(px=-700,py=0.9,pz=332.0,tx=-660,ty=1.2,tz=327.5,fov=52,pan=0.0):
  return ("return {p:[%f,cy+(%f),%f],t:[%f+(%f)*T,cy+(%f),%f],fov:%f};")%(px,py,pz,tx,pan,ty,tz,fov)
# C : grue qui monte derrière la voiture et découvre les 2 rangées de palmiers
def cC(back=10,h0=2.0,h1=26.0,dur=2.0,ahead=60,ty0=1.2,ty1=4.0,fov=58,lat=0.0,tc=0.0):
  return ("const u=Math.min(1,Math.max(0,(T-(%f))/%f));const e=u*u*(3-2*u);const qc=window.__PATH(PP,s-(%f));const qa=window.__PATH(PP,s+(%f));"
          "return {p:[qc[0],cy+(%f)+((%f)-(%f))*e,qc[1]+(%f)],t:[qa[0],cy+(%f)+((%f)-(%f))*e,qa[1]],fov:%f};")%(tc,dur,back,ahead,h0,h1,h0,lat,ty0,ty1,ty0,fov)
def cF(p,t,fov=60): return L(p,t,fov)
# E : caméra devant la voiture, basse, qui se fait rattraper
def cE(d0=16,d1=5,tc=0.0,dur=2.0,lat=2.0,h=0.8,ty=1.8,fov=50,tlat=0.0):
  return ("const u=Math.min(1,Math.max(0,(T-(%f))/%f));const e=u*(2-u);const d=(%f)+((%f)-(%f))*e;const qc=window.__PATH(PP,s+d);"
          "return {p:[qc[0],cy+(%f),qc[1]+(%f)],t:[cx,cy+(%f),cz+(%f)],fov:%f};")%(tc,dur,d0,d1,d0,h,lat,ty,tlat,fov)
# D : travelling latéral derrière la rangée de palmiers côté z+, la voiture vue de profil
def cD(dx=2.0,h=1.3,pz=342.5,tdx=-1.5,ty=0.8,fov=44):
  return ("return {p:[cx+(%f),cy+(%f),%f],t:[cx+(%f),cy+(%f),cz],fov:%f};")%(dx,h,pz,tdx,ty,fov)
if __name__=="__main__":
  out=sys.argv[1]; jobs=json.loads(sys.argv[2]); Wd=int(sys.argv[3]) if len(sys.argv)>3 else 540
  sh=[SH("warm",L((X0,6,ZL),(X0-60,3,ZL),60),1,pre=3,wait=int(os.environ.get("WAIT0","2500")))]
  for j in jobs:
    nm,kind,kw,t0,n=j[:5]
    body={"A":lambda k:CARB+cA(**k),"B":lambda k:CARB+cB(**k),"C":lambda k:CARB+cC(**k),"F":lambda k:CARB+cF(**k),"D":lambda k:CARB+cD(**k),"E":lambda k:CARB+cE(**k)}[kind](kw)
    s=SHG(nm,body,n,t0)
    if len(j)>5: s["every"]=j[5]
    sh.append(s)
  print(run(sh,out,w=Wd,h=Wd*16//9))
