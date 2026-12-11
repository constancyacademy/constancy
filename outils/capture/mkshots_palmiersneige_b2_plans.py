import sys,math,json,os
exec(open('/root/w/sn/plans.py').read().split('if __name__=="__main__":')[0])
# b2 : néons de la Constancy City coupés en entier (fx, traînées, faisceaux), roues du modèle Tripo seules
HIDEFX="{const g=window.__SUVG;const U=g&&g.userData.nacre;if(U){U.em=[];const H=o=>{if(o&&!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};H(U.fx);if(U.trail)H(U.trail.mesh);}}"
EXTRA2=EXTRA+HIDEFX
def SHG2(name,body,n,t0,extra="",pre=int(os.environ.get("PRE","40")),wait=2500):
  s=SH(name,body,n,cid=CID,pre=pre,extra=EXTRA2+extra,wait=wait); tt=t0-(pre+1)/60.0
  s["camjs"]=cam(HIDEFX+body,tt); s["toff"]=0; return s
# S : caméra fixe basse au bord de l'allée, regard vers le ciel à travers les palmes, la voiture passe et entre dans le cadre
def cS(px=-660,py=0.7,pz=334.5,tx=-700,ty=9.0,tz=329.0,fov=70,dx=0.0,dy=0.0):
  return ("return {p:[%f+(%f)*T,cy0+(%f)+(%f)*T,%f],t:[%f+(%f)*T,cy0+(%f),%f],fov:%f};")%(px,dx,py,dy,pz,tx,dx,ty,tz,fov)
GH0="const cy0=W7.GH(%f,%f);"
if __name__=="__main__":
  out=sys.argv[1]; jobs=json.loads(sys.argv[2]); Wd=int(sys.argv[3]) if len(sys.argv)>3 else 540
  sh=[SH("warm",L((X0,6,ZL),(X0-60,3,ZL),60),1,pre=3,wait=int(os.environ.get("WAIT0","2500")),extra=EXTRA2)]
  for j in jobs:
    nm,kind,kw,t0,n=j[:5]
    if kind=="S": body=CARB+(GH0%(kw.get("px",-660),kw.get("pz",334.5)))+cS(**kw)
    else: body={"A":lambda k:CARB+cA(**k),"B":lambda k:CARB+cB(**k),"C":lambda k:CARB+cC(**k),"F":lambda k:CARB+cF(**k),"D":lambda k:CARB+cD(**k),"E":lambda k:CARB+cE(**k)}[kind](kw)
    s=SHG2(nm,body,n,t0)
    if len(j)>5: s["every"]=j[5]
    sh.append(s)
  print(run(sh,out,w=Wd,h=Wd*16//9))
