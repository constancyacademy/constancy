import sys,os,json
sys.path.insert(0,'/home/claude/constancy/rushes/outils/capture')
CAPD='/home/claude/constancy/rushes/outils/capture/'
exec(open(CAPD+'mkshots_avionplage_b1.py').read())
exec(open(CAPD+'mkshots_avionplage_b2.py').read().split("if __name__")[0].split("from mkshots_avantapres_b1 import run")[1])
_s=open(CAPD+'mkshots_avionnuit_b1.py').read().split("if __name__")[0]
exec(_s.split("from mkshots_avantapres_b1 import run")[1])
from mkshots_avantapres_b1 import run
def FIX(p,t,fov=60): return "(G)=>{return {p:[%s],t:[%s],fov:%s};}"%(p,t,fov)
# AN : approche de nuit, généralisée : caméra (cx,cz,h), l'avion part de (sx,sz,a0) et passe au-dessus d'un point décalé de la caméra (lat m sur le côté, a1 m au-dessus) à T=Tp
def AN(cx,cz,h,sx,sz,a0,a1,Tp,lat=-4,fov=62,ty=30,tx0=-575,tz0=-56,kmax=0.85,s0=0.4,over=1.6,bank=0.0):
  b=("const cx=%f,cz=%f,cy=window.__W().GH(cx,cz)+%f;let dx=cx-(%f),dz=cz-(%f);const dl=Math.hypot(dx,dz);dx/=dl;dz/=dl;const ex=-dz,ez=dx;"%(cx,cz,h,sx,sz))
  b+=("const ox=cx+ex*(%f),oz=cz+ez*(%f);const u=T/%f;const px=%f+(ox-(%f))*u,pz=%f+(oz-(%f))*u,py=%f+(cy+%f-(%f))*Math.min(1,u);"%(lat,lat,Tp,sx,sx,sz,sz,a0,a1,a0))
  b+=PSPOS("px","py","pz","dx","dz","%f"%bank,"0.05")
  b+=("const s=%s(%f,%f,T)*%f;const tx=(%f)+(px-(%f))*s,ty=%f+(py-%f)*s,tz=(%f)+(pz-(%f))*s;"%(SM,s0,Tp*over,kmax,tx0,tx0,ty,ty,tz0,tz0))
  return cam(b,"cx,cy,cz","tx,ty,tz",fov)
# SV : vue de côté au-dessus de l'eau, caméra qui suit en panoramique, roue au fond
def SV(cx=-500,cz=-165,h=8,x0=-440,z=-125,alt=30,v=-24,fov=58,ty=26,pan=0.65,tx0=-560,tz0=-56,bank=0.06):
  b=("const cx=%f,cz=%f,cy=window.__W().GH(cx,cz)*0+%f;const px=%f+(%f)*T,pz=%f,py=%f+0.5*T;"%(cx,cz,h,x0,v,z,alt))
  b+=PSPOS("px","py","pz","%f"%(1 if v>0 else -1),"0","%f"%bank)
  b+=("const tx=(%f)+(px-(%f))*%f,ty=%f+(py-%f)*%f,tz=(%f)+(pz-(%f))*%f;"%(tx0,tx0,pan,ty,ty,pan*0.6,tz0,tz0,pan))
  return cam(b,"cx,cy,cz","tx,ty,tz",fov)
def job(name,out,fps,w,items,P):
  h=w*16//9
  sh=[dict(name=nm,n=n,fps=fps,dayT=dt,wait=5000,pre=(-1 if fps<30 else 3),toff=t,js=MKPS+HIDE+NOSN,camjs=P[p]) for nm,p,n,t,dt in items]
  return run('/root/jobs',{'out':out,'w':w,'h':h,'shots':sh},name,timeout=9000)
# FM : vol en formation au-dessus de l'eau au nord de la jetée, caméra à côté de l'avion (côté nord), la jetée et la roue illuminées derrière
def FM(x0=-460,z=-128,alt=88,v=-30,side=-20,back=6,up=-3,ahead=-2,dy=1.5,fov=58,orb=0.25,bank=0.08):
  b=("const px=%f+(%f)*T,pz=%f,py=%f+0.3*T;const sg=%f>0?1:-1;"%(x0,v,z,alt,v))
  b+=PSPOS("px","py","pz","sg","0","(%f*Math.sin(T*1.4))"%bank)
  b+=("const a=%f*T;const ox=-sg*%f,oz=%f;const cx=px+ox*Math.cos(a)-oz*Math.sin(a),cz=pz+ox*Math.sin(a)+oz*Math.cos(a),cy=py+%f;"%(orb,back,side,up))
  return cam(b,"cx,cy,cz","px+sg*(%f),py+%f,pz"%(ahead,dy),fov)
