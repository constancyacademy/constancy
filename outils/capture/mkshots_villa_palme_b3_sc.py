import sys,math
exec(open('/root/w/vi/lib.py').read())
exec(open('/home/claude/rushes/outils/capture/mkshots_villa_reperage_lib2.py').read())
def AQ2(a0,da,d0,dd,h0,dh,ty,fov,cz=6):
  return ("const a=(%f+(%f)*T)*Math.PI/180;const d=%f-(%f)*T;"%(a0,da,d0,dd))+L(V("Math.cos(a)*d","%f+(%f)*T"%(h0,dh),"Math.sin(a)*d+%f"%cz),V(0,ty,cz),fov)
P={}
for a in range(0,360,45):
  P["s%03d"%a]=AQ2(a,0,48,0,5,0,3,52)
P["N1"]=AQ2(148,7,48,5.5,1.1,1.9,5.4,50)
P["N2"]=AQ2(172,-9,50,6,1.4,1.8,5.6,50)
P["K1"]=AQ2(270,0,44,9,1.7,0,2.8,52)
P["K2"]=AQ2(268,4,44,9,2.2,0.4,3.2,50)
P["W1"]=AQ2(0,0,48,0,5,0,3,52)
if __name__=="__main__":
  sel=sys.argv[2].split(','); n=int(sys.argv[3]); w=int(sys.argv[4])
  shots=[MKI("x",P["W1"],hl=0.3)]; shots[0]["fps"]=60; shots[0]["n"]=1
  for k in sel:
    sh=MKI(k,P[k],hl=0.3); sh["fps"]=60; sh["n"]=n; shots.append(sh)
  print(run(shots,sys.argv[1],w=w,h=w*16//9,wait=True))
