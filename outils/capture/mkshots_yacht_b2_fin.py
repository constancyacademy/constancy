exec(open('/root/w/ya/orb.py').read())
import sys
def ORBU(R,phi0,w,h,dh,th,fov,tgt_fwd,s,dR):
  b=ORB(R,phi0,w,"(%f+(%f)*U)"%(h,dh),th,fov,tgt_fwd,s,dR)
  b=b.replace("*T)","*U)")
  return "const U=Math.max(0,T-151/60);"+b
V={
"A1":ORBU(33.5,13,7.4,11.5,-0.8,7,54,4,1,-3.4),
"A2":ORBU(34,10,-6,11,-0.5,7,54,4,1,-3.6),
"A3":ORBU(30,13,7.4,10.5,-0.4,6.5,54,4,1,-2.8),
}
sel=sys.argv[1].split(',')
sh=[SH("x",ring(90,0,0)+L(YP("48","1.0","-4"),YT("0","5","0"),58))]
for k in sel:
  s=SH(k,V[k],n=int(sys.argv[3])); s["pre"]=150; sh.append(s)
print(run(sh,'/root/w/ya/fin',w=1080,h=1920,name=sys.argv[2],wait=True))
