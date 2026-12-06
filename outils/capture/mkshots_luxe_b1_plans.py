exec(open('/root/w/lx/lib.py').read())
FLOORFIX2="{const g=window.__APG;if(g&&g.__ff2!==window.__FLC){g.__ff2=window.__FLC;g.traverse(o=>{if(o.isMesh&&o.geometry&&o.geometry.type==='PlaneGeometry'&&Math.abs(o.rotation.x+Math.PI/2)<0.01&&o.material&&o.material.map){o.material.color.setHex(window.__FLC);o.material.emissiveIntensity=window.__FLE;}});}}"
def FL(c,e): return "window.__FLC=%s;window.__FLE=%s;"%(c,e)+FLOORFIX2
def CH(tx,z=3.6,back=12,h=2.2,fov=80,ty=90,x0=-130,v=16):
  x="(%s+%s*(%s))"%(x0,v,tx)
  return ("const W7=window.__W();const g=window.__SUVG;const cx=%s,cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=Math.PI/2;"%(x,z)
          +"if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;"%v
          +L(("cx-%s"%back,"%s"%h,"cz+1.0"),("28","%s"%ty,"-28"),fov))
def DR(tx): return L(("75+3*(%s)"%tx,"40+140*(%s)"%tx,"12+2*(%s)"%tx),("28","62+140*(%s)"%tx,"-28"),66)
