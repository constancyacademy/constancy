import os
os.environ.setdefault("DT","660")
exec(open('/root/w/av/b2.py').read())
# caméras libres (expressions JS : px,py,pz,ph = avion ; mx,my,mz,mh = perso ; T)
def CAM(nm,p,t,fov="60"):
  return CF(p,t,fov,nm)
