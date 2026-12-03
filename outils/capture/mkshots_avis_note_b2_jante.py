exec(open('/root/w/an/lib3.py').read())
def RELP2(off,w,d,h,lt,dy,f):
  return ("const S=window.__STAR;const q=S.localToWorld(S.position.clone().set(%f,%f,%f));const a=S.rotation.y+(%f+(%f)*T)*Math.PI/180;"%(lt[0],lt[1],lt[2],off,w))+"return {p:[q.x+Math.sin(a)*%f,q.y+(%f),q.z+Math.cos(a)*%f],t:[q.x,q.y+(%f),q.z],fov:%f};"%(d,h,d,dy,f)
E=RELP2(60,28,3.1,0.15,(0.95,0.4,1.4),-0.55,50)
shots=[shot("x2",E,n=1,wait=3000,js=EXS)]; shots[0]["fps"]=60
s=shot("E2",E,n=90,wait=3000,js=EXS); s["fps"]=60; shots.append(s)
print(run(shots,"/root/w/an/r2",w=1080,h=1920,wait=False))
