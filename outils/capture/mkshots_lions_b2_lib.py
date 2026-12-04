import sys,math,json
exec(open('/root/w/li/plans.py').read().split('if __name__')[0])
L1=(728.71,-1132.95); LS=[(728.71,-1132.95),(730.72,-1125.66),(746.65,-1125.61)]
def geomA(aim,dist0,lat):
  u=(math.sin(aim),math.cos(aim)); vx,vz=-u[0],-u[1]; R=(-vz,vx)
  return u,R,(L1[0]+u[0]*dist0+R[0]*lat, L1[1]+u[1]*dist0+R[1]*lat), math.atan2(vx,vz)
def mkA(name,n,aim,dist0,spd,lat,fwd=1.3,camh=1.47,ty=0.94,fov=27,toff=0.0,pre=30):
  u,R,(sx,sz),r=geomA(aim,dist0,lat)
  Pth={"x":sx,"z":sz,"r":r,"g":[["L",500]]}
  cam=("const hx=%f,hz=%f;const hy=GH9(hx,hz);return {p:[cx+fx*%f,g.position.y+%f,cz+fz*%f],t:[hx,hy+%f,hz],fov:%f};")%(L1[0],L1[1],fwd,camh,fwd,ty,fov)
  body=CARP(Pth,"%f*(T+%f)"%(spd,toff),"%f"%spd)+PITCH+cam
  return SH2(name,body,n,cid="suv",dt=690,extra=NOHYPE,fps=60,wait=2500,pre=pre)
def geomA2(fang,d1,rot,spd,ti=1.91,fwd=1.3):
  f=(math.sin(fang),math.cos(fang)); P1=(L1[0]+f[0]*d1,L1[1]+f[1]*d1)
  hang=math.atan2(-f[0],-f[1])+rot; h=(math.sin(hang),math.cos(hang))
  C1=(P1[0]-h[0]*fwd,P1[1]-h[1]*fwd); S=(C1[0]-h[0]*spd*ti,C1[1]-h[1]*spd*ti)
  return S,hang,h
def mkA2(name,n,fang,d1,rot,spd,camh=1.44,ty=0.86,fov=26,toff=0.0,pre=30,fwd=1.3,tdx=0.0):
  S,hang,h=geomA2(fang,d1,rot,spd,fwd=fwd)
  Pth={"x":S[0],"z":S[1],"r":hang,"g":[["L",500]]}
  cam=("const hx=%f,hz=%f;const hy=GH9(hx,hz);return {p:[cx+fx*%f,g.position.y+%f,cz+fz*%f],t:[hx+%f,hy+%f,hz],fov:%f};")%(L1[0],L1[1],fwd,camh,fwd,tdx,ty,fov)
  body=CARP(Pth,"%f*(T+%f)"%(spd,toff),"%f"%spd)+PITCH+cam
  return SH2(name,body,n,cid="suv",dt=690,extra=NOHYPE,fps=60,wait=2500,pre=pre)
ZC=-536.0
def mkC(name,n,x0=1112.0,spd=6.0,back=8.0,side=-5.5,h=2.6,ahead=6.0,tz=-533.0,ty=2.4,fov=50,toff=0.0,pre=30):
  Pth={"x":x0,"z":ZC,"r":math.pi/2,"g":[["L",500]]}
  cam=("return {p:[cx-%f,GH9(cx-%f,cz+%f)+%f,cz+%f],t:[cx+%f,GH9(cx+%f,%f)+%f,%f],fov:%f};")%(back,back,side,h,side,ahead,ahead,tz,ty,tz,fov)
  body=CARP(Pth,"%f*(T+%f)"%(spd,toff),"%f"%spd)+PITCH+cam
  return SH2(name,body,n,cid="suv",dt=690,extra=NOHYPE,fps=60,wait=2500,pre=pre)
def mkD(name,n,x0=1110.0,spd=6.0,cx0=1119.5,cz0=-520.5,cv=2.5,h=1.05,tx=1117.0,tz=-532.0,ty=1.1,pan=0.5,fov=42,toff=0.0,pre=30):
  Pth={"x":x0,"z":ZC,"r":math.pi/2,"g":[["L",500]]}
  cam=("const TT=T+%f;const px=%f+%f*TT;return {p:[px,GH9(px,%f)+%f,%f],t:[%f+%f*TT,GH9(%f,%f)+%f,%f],fov:%f};")%(toff,cx0,cv,cz0,h,cz0,tx,pan*cv,tx,tz,ty,tz,fov)
  body=CARP(Pth,"%f*(T+%f)"%(spd,toff),"%f"%spd)+PITCH+cam
  return SH2(name,body,n,cid="suv",dt=690,extra=NOHYPE,fps=60,wait=2500,pre=pre)
HIDEH_OLD="{try{const H=o=>{if(o&&!o.__hh){o.__hh=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};(HOLLY.grps||[]).forEach(H);(HOLLY.beams||[]).forEach(b=>H(b.parent));(HOLLY.sky||[]).forEach(H);}catch(e){}}"
def mkA3(name,n,toff=0.0,pre=30):
  s=mkA2(name,n,1.1,13,-0.6,5.2,toff=toff,pre=pre); s["js"]+=HIDEH; return s

HIDEH="{const W5h=window.__W();if(!window.__HH){window.__HH=1;const H=o=>{if(o&&!o.__hh){o.__hh=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};const C=[];W5h.scene.traverse(o=>{const p=o.geometry&&o.geometry.parameters;if(o.isMesh&&p&&p.width===19&&p.height===22&&o.parent&&o.parent!==W5h.scene){C.push(o.parent);}});if(C.length){let mx=0,mz=0;C.forEach(g=>{mx+=g.position.x;mz+=g.position.z;});mx/=C.length;mz/=C.length;window.__HHC=[mx,mz,C.length];W5h.scene.children.forEach(o=>{if(o.isMesh&&o.geometry&&o.geometry.parameters&&o.geometry.parameters.width>500)return;if(Math.hypot(o.position.x-mx,o.position.z-mz)<140&&o.position.y>20)H(o);});C.forEach(H);}}}"
def mkA3(name,n,toff=0.0,pre=30):
  s=mkA2(name,n,1.1,13,-0.6,5.2,toff=toff,pre=pre); s["js"]+=HIDEH; return s
def mkC2(name,n,x0=1108.0,spd=6.0,cx0=1111.0,cv=4.5,cz=-546.0,h=1.9,tz=-530.0,ty=2.3,lead=1.5,fov=62,toff=0.0,pre=30):
  Pth={"x":x0,"z":-537.0,"r":math.pi/2,"g":[["L",500]]}
  cam=("const TT=T+%f;const px=%f+%f*TT;return {p:[px,GH9(px,%f)+%f,%f],t:[px+%f,GH9(px,%f)+%f,%f],fov:%f};")%(toff,cx0,cv,cz,h,cz,lead,tz,ty,tz,fov)
  body=CARP({"x":x0,"z":-537.0,"r":math.pi/2,"g":[["L",500]]},"%f*(T+%f)"%(spd,toff),"%f"%spd)+PITCH+cam
  return SH2(name,body,n,cid="suv",dt=690,extra=NOHYPE,fps=60,wait=2500,pre=pre)
