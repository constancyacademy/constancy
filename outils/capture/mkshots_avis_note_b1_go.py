exec(open('/root/w/an/plans.py').read().split("sel=sys.argv")[0])
def ORB(a0,da,d0,dd,h0,dh,ty,fov):
  return ("const a=(%f+(%f)*T)*Math.PI/180;const d=%f+(%f)*T;"%(a0,da,d0,dd))+"return {p:[140+Math.sin(a)*d,%f+(%f)*T,-86.4+Math.cos(a)*d],t:[140,%f,-86.4],fov:%f};"%(h0,dh,ty,fov)
Q={"O":ORB(205,12,8.2,-0.4,3.0,-0.1,2.6,50),
"Y":LV(("4","9+1.5*T","-220-6*T"),("6","10+1.2*T","-260-6*T"),58),
"C":LV(("22-6*T","3.6+1.5*T","-50.5"),("-28-6*T","4.2+1.0*T","-54"),55),
"S":ORB(100,7,10,-0.2,3.4,0,2.4,52)}
shots=[shot("x",Q["O"],n=1,wait=4000,js=EX)]; shots[0]["fps"]=60
for k,n in (("O",124),("Y",114),("C",114),("S",162)):
  sh=shot(k,Q[k],n=n,wait=3000,js=EX); sh["fps"]=60; shots.append(sh)
print(run(shots,"/root/w/an/r2",w=1080,h=1920,wait=False))
