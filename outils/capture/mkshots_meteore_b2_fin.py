import sys,os,json
exec(open('/root/w/me/lib.py').read())  # = outils/capture/mkshots_meteore_b2_lib.py
def look(C,L,fov,drift=(0,0,0)):
  return C("return {p:[%f+%f*T,%f+%f*T,%f+%f*T],t:[%f,%f,%f],fov:%f};"%(C_[0],drift[0],C_[1],drift[1],C_[2],drift[2],L[0],L[1],L[2],fov)) if False else None
def LK(Cp,Lp,fov,d=(0,0,0)):
  return C("return {p:[%f+%f*T,%f+%f*T,%f+%f*T],t:[%f,%f,%f],fov:%f};"%(Cp[0],d[0],Cp[1],d[1],Cp[2],d[2],Lp[0],Lp[1],Lp[2],fov))
P={}
PRE=90
def A(t0): return t0-(PRE+1)/60.0
P["A3"]=lambda n: MK("A3",LK((307.3,18,-2721.7),(940,100,-3192),64,(1.5,0,-1.0)),n,A(4.87),-84.8,[None,1.57,1.95],pre=PRE)
P["A4"]=lambda n: MK("A4",LK((250.3,18,-2750.8),(880,157,-3102),65,(1.5,0,-1.0)),n,A(4.92),-83.4,[None,2.88,3.25],pre=PRE)

P["A5"]=lambda n: MK("A5",LK((250.3,18,-2750.8),(880,157,-3102),65,(1.5,0,-1.0)),n,A(5.25),-83.4,[None,5.0,5.9],pre=PRE)
# 2 : l'impact vu de côté (même cadre que la b1, trajectoire de la b2)
P["B5"]=lambda n: MK("B5",C("const d=230-8*T,cx=I[0]+px*d-ux*60,cz=I[2]+pz*d-uz*60;return {p:[cx,I[1]+85,cz],t:[I[0],I[1]+25,I[2]],fov:60};"),n,6.0-31/60.0,-83.4,[None,5.0,5.9],pre=30)
# 3 : le cratère, drone plus bas et plus loin, volcan au fond
P["C5"]=lambda n: MK("C5",C("const a=0.42+0.13*T,cx=I[0]+Math.cos(a)*150,cz=I[2]+Math.sin(a)*150;return {p:[cx,I[1]+32-2*T,cz],t:[I[0],I[1]+9,I[2]],fov:50};"),n,6.9-2/60.0,-83.4,[None,5.0,5.9],pre=1)
# 4 : depuis l'enclos des dinos, la fumée et le feu au-dessus de la forêt, caméra qui glisse
P["D5"]=lambda n: MK("D5",C("return {p:[250+5*T,11+0.6*T,-2792+2.5*T],t:[I[0],I[1]+48,I[2]],fov:34};"),n,10.5-2/60.0,-83.4,[None,0.05,6.0],pre=1)

def ORB(th,r,h,tz,fov,dth=0.0,dr=0.0): return C("const a=%f+%f*T,R=%f+%f*T;return {p:[I[0]+Math.cos(a)*R,I[1]+%f,I[2]+Math.sin(a)*R],t:[I[0],I[1]+%f,I[2]],fov:%f};"%(th,dth,r,dr,h,tz,fov))
for th in [-0.3,0.5,1.3,2.2]:
  P["c%.1f"%th]=(lambda th: (lambda n: MK("c%.1f"%th,ORB(th,140,55,5,50),n,6.49,-83.4,[None,5.0,5.9],pre=3,t2=1.0)))(th)
for th in [0.55,1.0,-0.6,-1.4]:
  P["d%.1f"%th]=(lambda th: (lambda n: MK("d%.1f"%th,ORB(th,320,110,40,45),n,6.49,-83.4,[None,5.0,5.9],pre=3,t2=5.0)))(th)

P["A6"]=lambda n: MK("A6",LK((250.3,18,-2750.8),(880,157,-3102),65,(1.5,0,-1.0)),n,A(5.25),-83.4,[None,5.0,5.9],pre=PRE)
P["C6"]=lambda n: MK("C6",ORB(-0.3,140,55,5,50,0.12,-4),n,6.49,-83.4,[None,5.0,5.9],pre=3,t2=1.0)
P["D6"]=lambda n: MK("D6",ORB(1.0,320,110,40,45,0.03,-10),n,6.49,-83.4,[None,5.0,5.9],pre=3,t2=3.5)

P["C7"]=lambda n: MK("C7",ORB(-0.3,140,55,5,50,0.12,-4),n,6.49,-83.4,[None,5.0,5.9],pre=3,t2=1.0)
P["D7"]=lambda n: MK("D7",ORB(1.0,320,110,40,45,0.03,-10),n,6.49,-83.4,[None,5.0,5.9],pre=3,t2=3.5)

P["B6"]=lambda n: MK("B6",C("const d=230-8*T,cx=I[0]+px*d-ux*60,cz=I[2]+pz*d-uz*60;return {p:[cx,I[1]+85,cz],t:[I[0],I[1]+25,I[2]],fov:60};"),n,6.2-31/60.0,-83.4,[None,5.0,5.9],pre=30)

P["D8"]=lambda n: MK("D8",ORB(-1.4,320,110,40,45,0.03,-10),n,6.49,-83.4,[None,5.0,5.9],pre=3,t2=3.5)

P["B7"]=lambda n: MK("B7",C("const d=238-8*T,cx=I[0]+px*d-ux*60,cz=I[2]+pz*d-uz*60;return {p:[cx,I[1]+85,cz],t:[I[0],I[1]+25,I[2]],fov:60};"),n,6.1-31/60.0,-83.4,[None,5.0,5.9],pre=30)

P["A8"]=lambda n: MK("A8",LK((254.2,18,-2743.8),(880,157,-3102),65,(1.5,0,-1.0)),n,A(5.25),-83.4,[None,5.0,5.9],pre=PRE,extra="window.__TAIL=1;")
if __name__=="__main__":
  out=sys.argv[1]; sel=sys.argv[2].split(','); n=int(sys.argv[3])
  sh=[P[k](n) for k in sel]
  print(run(sh,out,w=1080,h=1920,wait=False,name=os.environ.get("JN")))
