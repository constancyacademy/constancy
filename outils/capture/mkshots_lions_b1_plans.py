import sys,math,json
sys.path.insert(0,'/root/cap'); from h import *
exec(open('/root/w/li/ex.py').read())
exec(open('/root/w/li/base.py').read().split("def mk(")[0].replace("from h import *",""))
PITCH="{const a=4.0*Math.sin(ry)*0+0;const hf=W7.GH(cx+fx*1.6,cz+fz*1.6),hb=W7.GH(cx-fx*1.6,cz-fz*1.6),hl=W7.GH(cx-fz*0.9,cz+fx*0.9),hr=W7.GH(cx+fz*0.9,cz-fx*0.9);g.position.y=(hf+hb+hl+hr)/4;g.rotation.x=-Math.atan2(hf-hb,3.2);g.rotation.z=Math.atan2(hl-hr,1.8)*0;}"
def PL(x,z,r): return {"x":x,"z":z,"r":r,"g":[["L",500]]}
D45=-0.75*math.pi
HOOD=PL(748.5,-1112.0,D45)
GD=math.atan2(-0.689,-0.724)
GIR=PL(1150.0,-475.0,GD)
GIR2=PL(1144.4,-481.5,GD)
def H_cam(ox=0,ty=1.0,fov=52,side=0.0):
  return "return {p:[cx+fx*1.0+fz*%f,g.position.y+1.55,cz+fz*1.0-fx*%f],t:[cx+fx*30-fz*%f,g.position.y+%f,cz+fz*30+fx*%f],fov:%f};"%(side,side,ox,ty,ox,fov)
PROF=PL(712.0,-1142.0,math.pi/2)
P={
 "H":(HOOD,"3.5*T","3.5","return {p:[cx+fx*0.6,g.position.y+1.7,cz+fz*0.6],t:[730.5,GH9(730.5,-1129.5)+1.1,-1129.5],fov:44};"),
 "H2":(HOOD,"2.5*T","2.5","return {p:[cx+fx*0.6,g.position.y+1.72,cz+fz*0.6],t:[729.7,GH9(729.7,-1129.35)+0.75,-1129.35],fov:34};"),
 "G2":(GIR2,"4*T","4","return {p:[cx-fx*9+fz*2.2,GH9(cx-fx*9,cz-fz*9)+2.4,cz-fz*9-fx*2.2],t:[1111.3,GH9(1111.3,-516.25)+3.2,-516.25],fov:50};"),
 "Hc":(HOOD,"3+3*T","3","return {p:[cx+fx*0.6,g.position.y+1.45,cz+fz*0.6],t:[730.5,GH9(730.5,-1129.5)+1.1,-1129.5],fov:48};"),
 "P":(PROF,"13+3.5*T","3.5","return {p:[733,GH9(733,-1155)+6.0,-1155],t:[733,GH9(733,-1128),-1128],fov:52};"),
 "G":(GIR,"2+4*T","4","return {p:[1150-(%f)*7,GH9(1150-(%f)*7,-475-(%f)*7)+1.8,-475-(%f)*7],t:[1111,GH9(1111,-516)+3,-516],fov:50};"%(math.sin(GD),math.sin(GD),math.cos(GD),math.cos(GD))),
}
def SH2(name,body,n,cid="suv",dt=690,pre=30,extra="",fps=60,wait=2500):
  js=UNFPV+CARJ(cid)+notraf+HYP+HP+SETME(0,-60)+PATHJS+extra
  s=shot(name,body,dayT=dt,n=n,toff=0,wait=wait,js=js,pre=GHJ); s["far"]=20000; s["fps"]=fps; s["pre"]=pre
  return s
def mkb(name,body,n=1,w=1500,dayT=690):
  s=shot(name,body,dayT=dayT,n=n,wait=w,js=notraf+NOHYPE+HYP+HP,pre=GHJ); s["far"]=20000; return s
def mkplan(k,n=1,fps=None,wait=2500,dt=690,cid="suv",extra=""):
  Pth,s,v,cam=P[k]
  body=CARP(Pth,s,v)+PITCH+cam
  sh=SH2(k,body,n,cid=cid,dt=dt,extra=NOHYPE+extra,fps=fps or 60,wait=wait)
  return sh
if __name__=="__main__":
  sel=sys.argv[1].split(','); out=sys.argv[2]; n=int(sys.argv[3]); W_=int(sys.argv[4])
  sh=[mkplan(k,n=n) for k in sel]
  run([mkplan(sel[0],n=1)]+sh,out,w=W_,h=W_*16//9)
