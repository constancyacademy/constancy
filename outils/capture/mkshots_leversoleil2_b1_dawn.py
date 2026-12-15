import os,sys,json
sys.argv_saved=sys.argv; 
exec(open('/root/w/nj/plans.py').read().split('\nif __name__')[0])
NOSNOW="{const X=window.__W().XM;if(X&&X.snow&&!X.snow.__h){X.snow.__h=1;Object.defineProperty(X.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
BEAM="{const W6=window.__W();if(!window.__BM){window.__BM=1;W6.scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.blending===2&&o.geometry){o.geometry.computeBoundingBox();const bb=o.geometry.boundingBox;if(o.scale.y*(bb.max.y-bb.min.y)>15){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}}});}}"
NEONOFF=os.environ.get("NEON","0")=="0"
def DAWN(d0,d1,dur,pre):
  return ("{const Wd=window.__W();const U=T-(%f);const uu=Math.min(1,Math.max(0,U/%f));const ee=uu*uu*(3-2*uu);Wd.G.dawn=(%f)+((%f)-(%f))*ee;}")%((pre+1)/60.0,dur,d0,d1,d0)
def JD(name,cam,n,pre,dw,side=0.0):
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSTAR+NOSNOW+BEAM+JSET2()+("window.__JSIDE=%f;"%side)+("" if NEONOFF else NEON)
  s=shot(name,DAWN(dw[0],dw[1],dw[2],pre)+cam,dayT=1,n=n,toff=0,wait=2500,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre
  s["camjs"]=s["camjs"].replace("return {p:[cx","return {p:[cx",1)
  return s
# caméra fixe posée au départ (J0) : FIXC(dx,dy,dz,tx,ty,tz)
def FIXC(dx,dy,dz,tx,ty,tz,fov):
  return ("const W=window.__W(),mm=window.__JM[0];const jx=mm.position.x,jz=mm.position.z;if(window.__JT!=null&&T<window.__JT){window.__J0=null;}window.__JT=T;if(window.__J0==null){window.__J0={x:jx,z:jz};}const J0=window.__J0;"
          "return {p:[J0.x+(%s),%s,J0.z+(%s)],t:[J0.x+(%s),%s,J0.z+(%s)],fov:%s};")%(dx,dy,dz,tx,ty,tz,fov)
CAMS.update({
 "C1":CJ("-7","1.2","1.7","25","0","2.2","58"),
 "C2":CJ("-5","-2.5","1.1","25","0","2.5","60"),
 "S1":CJ("1","9","1.2","1","0","2.0","56"),
 "C3":CJ("-6","-1.6","1.3","30","0","3.0","62"),
 "S2":FIXC("-60*Math.sin(%s)+9*Math.cos(%s)","1.0","-60*Math.cos(%s)-9*Math.sin(%s)","-60*Math.sin(%s)-30*Math.cos(%s)","1.5","-60*Math.cos(%s)+30*Math.sin(%s)","50"),
 "D1":CJ("-14","-6","9","40","0","0","64"),
 "WIDE":FIXC("40","25","60","-300","0","-40","70"),
})
for k in ("S2",):
  CAMS[k]=CAMS[k].replace("%s",str(H0))
if __name__=="__main__":
  sel=sys.argv[1].split(','); n=int(sys.argv[3]); every=int(os.environ.get("EVERY","1")); pre=int(os.environ.get("PRE","150"))
  dw=[float(x) for x in os.environ.get("DW","2.6,1.0,3.5").split(',')]
  sh=[JD("x",CAMS["F"],1,10,dw)]
  for k in sel:
    sh.append(JD("x",CAMS["F"],1,10,dw))
    s=JD(k,CAMS[k],n,pre,dw); s["every"]=every; sh.append(s)
  print(run(sh,sys.argv[2],w=int(os.environ.get("WW","540")),h=int(os.environ.get("HH","960")),name=os.path.basename(sys.argv[2])))
