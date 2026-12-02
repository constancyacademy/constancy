exec(open('/root/w/vi/b3fin.py').read().split('\nnames=')[0])
import math
def AQ2(a0,da,d0,dd,h0,dh,ty,fov,cz=6):
  return ("const a=(%f+(%f)*T)*Math.PI/180;const d=%f-(%f)*T;"%(a0,da,d0,dd))+L(V("Math.cos(a)*d","%f+(%f)*T"%(h0,dh),"Math.sin(a)*d+%f"%cz),V(0,ty,cz),fov)
# image 1 : au ras de l'eau vers la villa
S["A1"]=AQ2(100,-6,74,26,-1.3,0.5,2.6,50)
S["A2"]=AQ2(118,6,70,24,-1.1,0.4,2.4,50)
S["A3"]=AQ2(80,6,70,24,-1.2,0.4,2.6,48)
# salon vers la baie au coucher
S["I1"]=L(V("-6.5+1.6*T",1.6,"-6.0+0.6*T"),V("-2.5+1.2*T",1.2,8),70); HL["I1"]=0.22
S["I2"]=L(V("6.5-1.6*T",1.6,"-6.0+0.6*T"),V("2.5-1.2*T",1.2,8),70); HL["I2"]=0.22
# piscine vers la mer
S["P1"]=L(V("-7+1.4*T",0.9,8.0),V("10-1*T",0.0,30),62); HL["P1"]=0.25
S["P2"]=L(V("7-1.4*T",1.1,8.5),V("-8+1*T",0.0,30),62); HL["P2"]=0.25
# ponton vers la porte
S["K1"]=L(V("0.6",1.7,"-46+5*T"),V(0,2.6,0),58); HL["K1"]=0.3
S["K2"]=L(V("3.5",0.6,"-40+5*T"),V(-1,2.8,0),56); HL["K2"]=0.3
# recul haut sur la villa et la mer
S["R1"]=L(V("-%f*(14+12*T)"%0.3,"8+10*T","(14+12*T)+6"),V(0,0,6),58); HL["R1"]=0.3
S["A4"]=AQ2(118,6,60,20,-1.0,0.3,3.2,42)
S["A5"]=AQ2(126,4,58,18,-0.8,0.3,3.0,44)
a_=math.atan2(-VZ,-VX); c_,s_=math.cos(a_),math.sin(a_)
S["U1"]=L(V("-(%f)*(6+8*T)"%c_,"3+16*T","-(%f)*(6+8*T)+9"%s_),V("%f"%(c_*1700),"30+8*T","%f"%(s_*1700)),58); HL["U1"]=0.3
S["O1"]=ORB2(60,12,40,10,2,55)
S["O2"]=ORB2(150,-12,36,12,2,55)
S["A6"]=AQ2(126,4,54,16,-0.8,0.3,3.0,44)
a_=math.atan2(-VZ,-VX); c_,s_=math.cos(a_),math.sin(a_)
S["U2"]=L(V("-(%f)*(6+8*(T+0.35))"%c_,"3+16*(T+0.35)","-(%f)*(6+8*(T+0.35))+9"%s_),V("%f"%(c_*1700),"30+8*(T+0.35)","%f"%(s_*1700)),58); HL["U2"]=0.3
S["O3"]=ORB2(150,-14,38,17,-7,58)
S["O4"]=ORB2(150,-14,34,15,-5,60)
F={"O3":180,"O4":180,"U2":90,"A6":100,"I1":80,"P2":80,"U1":90,"O2":104}
names=sys.argv[2].split(',')
shots=[MKI("x",S["W1"],hl=0.3)]; shots[0]["fps"]=60; shots[0]["n"]=1
for k in names:
  sh=MKI(k,S[k],hl=HL.get(k,0.3),ext=EXT.get(k,0)); sh["fps"]=60; sh["n"]=F[k]; shots.append(sh)
print(run(shots,sys.argv[1],w=1080,h=1920,wait=False))
