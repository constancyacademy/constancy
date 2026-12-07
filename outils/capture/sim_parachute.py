import math,sys
def sim(alt0,ts,fwdf,dt=1/60,G=0.0,T=8):
  # returns list of (tau, x_off(along), z_along, alt, vd, open)
  open_=0; vd=None; alt=alt0-2; s=0; wind=0; xd=0; out=[]; tau=0
  while tau<T:
    fw=fwdf(tau); dive=max(0,fw); brake=max(0,-fw)
    open_=min(1,open_+dt*1.6)
    vd=16 if vd is None else vd
    vdT=18 if open_<1 else 6+dive*dive*34-brake*3.6
    vd+=(vdT-vd)*min(1,dt*2.4)
    v=9+dive*16-brake*5; wind+=dt
    s+=v*dt; xd+=math.sin(wind*0.4)*1.2*dt
    alt-=vd*dt; tau+=dt
    out.append((tau,s,xd,alt,vd,open_,v))
    if alt<=G: break
  return out
if __name__=="__main__":
  a0=float(sys.argv[1]); t1=float(sys.argv[2]); t2=float(sys.argv[3])
  f=lambda t: 0 if t<t1 else (1 if t<t2 else -1)
  o=sim(a0,0,f)
  for r in o[::6]: print("%.2f s=%.1f xd=%.2f alt=%.1f vd=%.1f open=%.2f v=%.0f"%r)
  print("LAND",["%.2f"%x for x in o[-1]])
