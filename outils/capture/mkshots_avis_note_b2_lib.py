exec(open('/root/w/an/plans.py').read().split("sel=sys.argv")[0])
STARJS="window.__STAR=(()=>{let b=null;W.scene.children.forEach(o=>{if(!b&&Math.abs(o.position.x-140)<0.3&&Math.abs(o.position.z+86.4)<0.3&&Math.abs(o.position.y-2.45)<0.25)b=o;});return b;})();"
def REL(off,w,d0,dd,h0,dh,ty,dty,f):
  return ("const S=window.__STAR;const a=S.rotation.y+(%f+(%f)*T)*Math.PI/180;const d=%f+(%f)*T;"%(off,w,d0,dd))+"return {p:[140+Math.sin(a)*d,%f+(%f)*T,-86.4+Math.cos(a)*d],t:[140,%f+(%f)*T,-86.4],fov:%f};"%(h0,dh,ty,dty,f)
def RELP(off,w,d,h,lt,f):
  # caméra autour du point local lt (x,y,z) de la voiture
  return ("const S=window.__STAR;const q=S.localToWorld(S.position.clone().set(%f,%f,%f));const a=S.rotation.y+(%f+(%f)*T)*Math.PI/180;"%(lt[0],lt[1],lt[2],off,w))+"return {p:[q.x+Math.sin(a)*%f,q.y+(%f),q.z+Math.cos(a)*%f],t:[q.x,q.y,q.z],fov:%f};"%(d,h,d,f)
EXS=NOSTAR+HP+STARJS
