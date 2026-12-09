# vacances6_b2 : plan 2 (stade au ras du terrain) et plan 3 (tour + lettres CONSTANCY entières)
import sys,os,math,json,time; sys.path.insert(0,'/root/cap')
from h import *
exec(open('/root/w/j6/plans.py').read().replace('if __name__=="__main__":','if False:'))
a0=-math.pi*0.62; dx,dz=math.cos(a0),math.sin(a0); px,pz=-dz,dx
HX=-175-dx*36; HZ=985-dz*36
def at(d,p): return (HX+dx*d+px*p, HZ+dz*d+pz*p)
def E(dexp,pexp): return ("(%f+%f*(%s)+%f*(%s))"%(HX,dx,dexp,px,pexp), "(%f+%f*(%s)+%f*(%s))"%(HZ,dz,dexp,pz,pexp))
# phase du match : STADE.t forcé à PH+T (coup de batte quand (PH+T)%9 = 0,7), cible de la balle fixe
def ST(ph,tg="[80,-6]",nowhite=1):
  s="{const W8=window.__W();const S=W8.STADE;if(S){S.t=%s+T;S.tgt=%s;if((%s+T)%%9<0.7)S.cheer=0;"%(ph,tg,ph)
  if nowhite: s+="if(S.beams)S.beams.forEach((o,k)=>{if("+("true" if nowhite==2 else "k==2||k==5")+"){o.m.material.opacity=0;o.m.scale.set(0.0001,0.0001,0.0001);}});"
  return s+"}}"
def SL(c,t,fov,ph,tg="[80,-6]",nw=1):
  # c,t = (d,p,h) en expressions de T
  cx,cz=E(c[0],c[1]); tx,tz=E(t[0],t[1])
  return NOLIFE+"const y0=window.__W().GH(%f,%f);"%(HX,HZ)+ST(ph,tg,nw)+"return {p:[%s,y0+(%s),%s],t:[%s,y0+(%s),%s],fov:%s};"%(cx,c[2],cz,tx,t[2],tz,fov)
Q={}
# A : depuis le monticule, batteur grand, foule derrière le marbre
Q["A"]=SL(("13-0.8*T","-2.2","1.7"),("0","0.3","2.2+1.5*T"),45,"0.2")
# B : premier rang côté 1re base, batteur de profil, balle qui part
Q["B"]=SL(("6","-13.5+0.5*T","3.0"),("2","1","1.6+2*T"),50,"0.2")
# C : derrière le marbre bas, devant le filet, batteur de dos, lanceur et champ
Q["C"]=SL(("-7+0.8*T","-1.8","1.8"),("16","0.6","1.4+1.2*T"),50,"0.2")
# D : au ras du sol au bord du champ intérieur, contre-plongée sur le batteur et la tribune
Q["D"]=SL(("7","-6+0.6*T","0.6"),("-1","1.2","3.5+1.5*T"),55,"0.2")
Q["A2"]=SL(("8-0.6*T","-2.0","1.5"),("0","0.6","2.2+1.6*T"),42,"0.2")
Q["A3"]=SL(("9-0.6*T","4.5","1.6"),("-1","0.4","2.2+1.6*T"),42,"0.2")
Q["A4"]=SL(("9-0.6*T","-6","2.0"),("-1","1.0","2.2+1.6*T"),42,"0.2")
Q["C2"]=SL(("-4.5+0.5*T","-3.2","1.5"),("20","2.5","2.0+5*T"),46,"0.2","[85,10]")
Q["C3"]=SL(("-4.5+0.5*T","3.4","1.5"),("20","-3","2.0+5*T"),46,"0.2","[85,-12]")
Q["A5"]=SL(("7.6-0.4*T","-5","1.6"),("-1","1.0","2.3+0.9*Math.max(0,T-0.45)"),40,"0.2")
Q["A6"]=SL(("7.6-0.4*T","-5","1.6"),("-1","1.0","2.3+0.9*Math.max(0,T-0.75)"),40,"-0.05")
Q["A7"]=SL(("7.6-0.4*T","-5","1.6"),("-1","-1.5","2.3+0.9*Math.max(0,T-0.75)"),40,"-0.05","[80,-6]",2)
Q["A8"]=SL(("7.6-0.4*T","-5","1.6"),("-1","3.5","2.3+0.9*Math.max(0,T-0.75)"),40,"-0.05","[80,-6]",2)
Q["A9"]=SL(("3-0.3*T","-8","2.0"),("0.5","1.5","1.8"),38,"-0.05","[80,-6]",2)
# tour : lettres CONSTANCY à gauche de la tour
for i,(x0,vx,y0,vy,z0,vz,tx,ty,tz,f) in enumerate([
  (-170,25,170,-6,520,-60,-40,120,-700,50),
  (-120,20,140,-5,420,-55,-30,140,-900,46),
  (-60,15,180,-8,600,-70,-20,150,-1000,44),
  (-220,30,200,-8,700,-80,-60,120,-900,48)]):
  Q["T%d"%i]=NOLIFE+L(("%f+%f*T"%(x0,vx),"%f+%f*T"%(y0,vy),"%f+%f*T"%(z0,vz)),("%f"%tx,"%f"%ty,"%f"%tz),f)
Q["T0b"]=NOLIFE+L(("-170+15*T","170-3.6*T","520-36*T"),("-40","120","-700"),50)
Q["A6b"]=SL(("7.6-0.4*T","-5","1.6"),("-1","1.0","2.3+0.9*Math.max(0,T-0.75)"),40,"-0.05","[80,-6]",2)
if __name__=="__main__":
  sel=sys.argv[1].split(','); out=sys.argv[2]
  ts=[float(x) for x in (sys.argv[3] if len(sys.argv)>3 else "0.2,1.2").split(',')]
  n=int(sys.argv[4]) if len(sys.argv)>4 else 0
  for k in sel:
    if n:
      s=shot("j6_"+k,Q[k],dayT=840,n=n,wait=9000,js=notraf+NOPAN+SNOWFIX); s["fps"]=60; s["pre"]=20
      print(run([s],out,w=1080,h=1920,wait=False)); time.sleep(1.2)
    else:
      shots=[shot("%s_t%02d"%(k,int(t*10)),Q[k],dayT=840,toff=t,wait=3000,js=notraf+NOPAN+SNOWFIX) for t in ts]
      print(run(shots,out,w=1080,h=1920,wait=False)); time.sleep(1.2)
