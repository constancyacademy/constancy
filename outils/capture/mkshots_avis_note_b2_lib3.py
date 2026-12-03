exec(open('/root/w/an/lib2.py').read())
def CARS3(spec):
  # spec: list of (cid, x, z0, vz)
  ids=",".join("'%s'"%c for c,_,_,_ in spec)
  mk=("{const W9=window.__W();(window.__AV||[]).forEach(g=>W9.scene.remove(g));window.__AV=[%s].map(id=>{const g=W9.makeCar(W9.CARS.find(c=>c.id==id));W9.scene.add(g);return g;});window.__AVT=null;}")%ids
  cam=["const W7=window.__W();const AV=window.__AV;"]
  for i,(c,x,z0,vz) in enumerate(spec):
    ry=0 if vz>0 else 3.14159265
    cam.append("{const g=AV[%d];const cx=%f,cz=%f+(%f)*T;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%f;if(window.__AVT!=null&&T>window.__AVT)W7.spinWheels(g,%f,0,T-window.__AVT);}"%(i,x,z0,vz,ry,abs(vz)))
  cam.append("window.__AVT=T;")
  return mk,"".join(cam)
CS=[("gt",7.6,-229,-15),("citadine",7.6,-262,-9),("hyper",0.4,-290,11),("nacre",0.4,-325,10)]
