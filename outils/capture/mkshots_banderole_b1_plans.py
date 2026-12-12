import sys,math,json,os
# réel « Lis ce qu'il traîne. » (banderole_b1) · avion à banderole VRAI du jeu (BANNER, V310.236, texte « CONSTANCY ») · noms lus : W.BANNER W.XM
exec(open('/root/w/cr/ex.py').read())
DTN=int(os.environ.get("DTN","840"))
NOFX="{const W6=window.__W();if(W6.FXR){W6.FXR.on=false;}}"
UNB="{const W6=window.__W();const B=W6.BANNER;[B.g,B.plane,B.cloth].forEach(o=>{if(o&&Object.getOwnPropertyDescriptor(o,'visible')&&Object.getOwnPropertyDescriptor(o,'visible').get){delete o.visible;o.visible=true;}});}"
NOSNOW="{const X=window.__W().XM;if(X&&X.snow&&!X.snow.__h){X.snow.__h=1;Object.defineProperty(X.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
HIDECM="{const W=window.__W();if(W.carMesh&&!W.carMesh.__h){W.carMesh.__h=1;Object.defineProperty(W.carMesh,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
# position de l'avion sur son ellipse (même formule que updateBanner)
PJS=("const W7=window.__W();const BB=W7.BANNER;const PT=(a)=>[Math.cos(a)*736,92+Math.sin(a*3)*6,Math.sin(a)*576-40];"
     "const NR=(a)=>{const dx=-Math.sin(a)*1.15,dz=Math.cos(a)*0.9,l=Math.hypot(dx,dz);return [dz/l,-dx/l];};")
def SHB(name,body,n,a0,wait=2500,pre=6):
  setA="const aa=(%f)+0.055*T;BB.a=aa;"%a0
  js=(NOFX if os.environ.get("NOFX","1")=="1" else "")+NO+NOPLANE+UNFPV+CARJ("coupe")+notraf+HYP+NOSTAR+HP+SETME(0,-60)+UNB+NOSNOW+HIDECM+"{const g=window.__SUVG;if(g)g.position.set(0,-500,0);}"
  s=shot(name,PJS+setA+body,dayT=DTN,n=n,toff=0,wait=wait,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre
  s["camjs"]=cam((NOFX if os.environ.get("NOFX","1")=="1" else "")+PJS+setA+body,-(pre+1)/60.0); return s
# F : caméra fixe près de la trajectoire, à l'angle AC, décalée de OFF vers l'extérieur (n) et DH en hauteur, visée vers l'angle AC+DA
def cF(ac,off=14,dh=0,da=0.0,ty=0,toff=0.0,fov=55,dp=(0,0,0)):
  return ("const pc=PT(%f),nn=NR(%f),pt=PT(%f+(%f));"
          "return {p:[pc[0]+nn[0]*(%f)+(%f)*T,pc[1]+(%f)+(%f)*T,pc[2]+nn[1]*(%f)+(%f)*T],t:[pt[0]+nn[0]*(%f),pt[1]+(%f),pt[2]+nn[1]*(%f)],fov:%f};")%(ac,ac,ac,da,off,dp[0],dh,dp[1],off,dp[2],toff,ty,toff,fov)
# C : caméra qui suit l'avion (côté, derrière), en coordonnées de l'avion
def cC(back=10,side=-20,up=-6,tb=12,ty=-2,fov=55):
  return ("const pp=PT(aa),nn=NR(aa),fx=-nn[1],fz=nn[0];"
          "return {p:[pp[0]-fx*(%f)+nn[0]*(%f),pp[1]+(%f),pp[2]-fz*(%f)+nn[1]*(%f)],t:[pp[0]-fx*(%f),pp[1]+(%f),pp[2]-fz*(%f)],fov:%f};")%(back,side,up,back,side,tb,ty,tb,fov)
# T : caméra fixe (angle AC, décalage OFF, hauteur DH) qui suit du regard un point de l'avion : k passe de K0 (avion) à K1 (milieu de la banderole) entre TA et TB
def cT(ac,off=45,dh=-6,k0=0.0,k1=0.05,ta=0.5,tb=1.3,ty=0.0,fov=55,dp=(0,0,0)):
  return ("const pc=PT(%f),nn=NR(%f);const uu=Math.min(1,Math.max(0,(T-(%f))/((%f)-(%f))));const ee=uu*uu*(3-2*uu);const kk=(%f)+((%f)-(%f))*ee;const pt=PT(aa-kk);"
          "return {p:[pc[0]+nn[0]*(%f)+(%f)*T,pc[1]+(%f)+(%f)*T,pc[2]+nn[1]*(%f)+(%f)*T],t:[pt[0],pt[1]-1.2+(%f),pt[2]],fov:%f};")%(ac,ac,ta,tb,ta,k0,k1,k0,off,dp[0],dh,dp[1],off,dp[2],ty,fov)
def cW(p,t,fov=55,dp=(0,0,0),dt=(0,0,0)):
  return "return {p:[%f+(%f)*T,%f+(%f)*T,%f+(%f)*T],t:[%f+(%f)*T,%f+(%f)*T,%f+(%f)*T],fov:%f};"%(p[0],dp[0],p[1],dp[1],p[2],dp[2],t[0],dt[0],t[1],dt[1],t[2],dt[2],fov)
if __name__=="__main__":
  out=sys.argv[1]; jobs=json.loads(sys.argv[2]); Wd=int(sys.argv[3]) if len(sys.argv)>3 else 540
  sh=[]
  for j in jobs:
    nm,kind,kw,a0,n=j[:5]
    body={"F":cF,"C":cC,"W":cW,"T":cT}[kind](**kw)
    s=SHB(nm,body,n,a0,wait=(int(os.environ.get("WAIT0","2500")) if not sh else 2500))
    if len(j)>5: s["every"]=j[5]
    sh.append(s)
  print(run(sh,out,w=Wd,h=Wd*16//9))
