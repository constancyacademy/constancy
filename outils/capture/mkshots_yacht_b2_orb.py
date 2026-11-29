exec(open('/root/w/ya/lib.py').read())
import math
BX,BZ=-UX,-UZ; SX,SZ=-UZ,UX
def ORB(R,phi0,w,h,th=5,fov=58,tgt_fwd=0,s=1,dR=0):
  # phi en degrés depuis la proue, w en deg/s
  ph="((%f)+(%f)*T)*Math.PI/180"%(phi0,w)
  rr="(%f+(%f)*T)"%(R,dR)
  px="(%f)+%s*(Math.cos(%s)*(%f)+(%d)*Math.sin(%s)*(%f))"%(YX,rr,ph,BX,s,ph,SX)
  pz="(%f)+%s*(Math.cos(%s)*(%f)+(%d)*Math.sin(%s)*(%f))"%(YZ,rr,ph,BZ,s,ph,SZ)
  tx="%f"%(YX+BX*tgt_fwd); tz="%f"%(YZ+BZ*tgt_fwd)
  return ring(90,0,0)+L((px,"%s"%h,pz),(tx,"%s"%th,tz),fov)
