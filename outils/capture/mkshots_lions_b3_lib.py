import sys,math,json
exec(open('/root/w/li/b2.py').read())
def mkH(name,n,x0,z,dr,spd,yaw,D=18.0,ty=3.0,fov=48,camh=1.44,fwd=1.3,toff=0.0,pre=30,dist0=0.0):
  Pth={"x":x0,"z":z,"r":dr,"g":[["L",500]]}
  cam=("const Rx=-fz,Rz=fx;const cy0=Math.cos(%f),sy0=Math.sin(%f);const px=cx+fx*%f,pz=cz+fz*%f;const tx=px+(fx*cy0+Rx*sy0)*%f,tz=pz+(fz*cy0+Rz*sy0)*%f;"
       "return {p:[px,g.position.y+%f,pz],t:[tx,GH9(tx,tz)+%f,tz],fov:%f};")%(yaw,yaw,fwd,fwd,D,D,camh,ty,fov)
  body=CARP(Pth,"%f+%f*(T+%f)"%(dist0,spd,toff),"%f"%spd)+PITCH+cam
  s=SH2(name,body,n,cid="suv",dt=690,extra=NOHYPE+HIDEH,fps=60,wait=2500,pre=pre); return s
def mkB(name,n,cz=-1169.0,ch=10.0,tz=-1131.0,ty=0.5,fov=46,toff=0.0,pre=30,cx=733.0,tx=733.0):
  Pth=PL(712.0,-1142.0,math.pi/2)
  cam="return {p:[%f,GH9(%f,%f)+%f,%f],t:[%f,GH9(%f,%f)+%f,%f],fov:%f};"%(cx,cx,cz,ch,cz,tx,tx,tz,ty,tz,fov)
  body=CARP(Pth,"13+3.5*(T+%f)"%toff,"3.5")+PITCH+cam
  return SH2(name,body,n,cid="suv",dt=690,extra=NOHYPE+HIDEH,fps=60,wait=2500,pre=pre)
def mkH2(name,n,x0,z,dr,spd,yawx,D=18.0,ty=3.0,fov=48,camh=1.44,fwd=1.3,toff=0.0,pre=30):
  Pth={"x":x0,"z":z,"r":dr,"g":[["L",500]]}
  cam=("const Rx=-fz,Rz=fx;const YW=(%s);const cy0=Math.cos(YW),sy0=Math.sin(YW);const px=cx+fx*%f,pz=cz+fz*%f;const tx=px+(fx*cy0+Rx*sy0)*%f,tz=pz+(fz*cy0+Rz*sy0)*%f;"
       "return {p:[px,g.position.y+%f,pz],t:[tx,GH9(tx,tz)+%f,tz],fov:%f};")%(yawx,fwd,fwd,D,D,camh,ty,fov)
  body=CARP(Pth,"%f*(T+%f)"%(spd,toff),"%f"%spd)+PITCH+cam
  return SH2(name,body,n,cid="suv",dt=690,extra=NOHYPE+HIDEH,fps=60,wait=2500,pre=pre)
def mkD2(name,n,x0=1145.0,cx0=1112.5,cv=2.0,cz0=-521.0,h=1.05,tx=1114.0,tz=-531.0,ty=1.1,pan=0.5,fov=42,toff=0.0,pre=30):
  return mkD(name,n,x0=x0,cx0=cx0,cv=cv,cz0=cz0,h=h,tx=tx,tz=tz,ty=ty,pan=pan,fov=fov,toff=toff,pre=pre)
def mkH3(name,n,x0,z,dr,spd,y0,y1,D=18.0,ty=4.2,fov=50,camh=1.44,fwd=1.3,toff=0.0,pre=30):
  Pth={"x":x0,"z":z,"r":dr,"g":[["L",500]]}
  cam=("const TT=T+(%f);const Rx=-fz,Rz=fx;const YW=%f+%f*TT;const cy0=Math.cos(YW),sy0=Math.sin(YW);const px=cx+fx*%f,pz=cz+fz*%f;const tx=px+(fx*cy0+Rx*sy0)*%f,tz=pz+(fz*cy0+Rz*sy0)*%f;"
       "return {p:[px,g.position.y+%f,pz],t:[tx,GH9(tx,tz)+%f,tz],fov:%f};")%(toff,y0,y1,fwd,fwd,D,D,camh,ty,fov)
  body=CARP(Pth,"%f*(T+%f)"%(spd,toff),"%f"%spd)+PITCH+cam
  return SH2(name,body,n,cid="suv",dt=690,extra=NOHYPE+HIDEH,fps=60,wait=2500,pre=pre)
