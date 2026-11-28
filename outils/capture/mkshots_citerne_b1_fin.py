exec(open('/root/w/ci/lib.py').read())
PEO=setup(me="true",mam="true",mx="0.8",mz="9",mh="ho+0.45",ax="-0.5",az="7.4",ar="ho+0.2")+NOPED
EMP=setup(me="false")+NOPED
U="(T-2.0167)"
C={
"P1":(cam(("-18+6*T","1.8","15-3*T"),("-6+2.5*T","6.5","0"),64),EMP,141,3),
"P2":(cam(("-3+2.5*T","1.5+0.8*T","8-2*T"),("2.4","10.8","-0.5"),66,burst=0.35),EMP,90,3),
"P3":(cam(("-4+2.0*T","1.5","14.5-1.2*T"),("0.3","2.4","0"),64),PEO,78,3),
"P4":(cam(("22-4*T","2.0","10"),("-8","5.5","2.5"),58,boom=0.15),EMP,108,3),
"P6":(cam(("10-2.5*(T-4.0167)","2.0","16-0.8*(T-4.0167)"),("-8","3.5","2"),60,boom=0.05),EMP+"{const F=window.__W().FIRE;if(F.truck)F.truck.visible=true;}",138,240),
"P5":(cam(("6-1.2*"+U,"2.2","15-0.5*"+U),("-6","4","2"),62,boom=0.05),PEO+"{const F=window.__W().FIRE;if(F.truck)F.truck.visible=true;}",138,120),
}
import sys
sel=sys.argv[1].split(',')
sh=[MK("x",C["P1"][0],C["P1"][1])]+[MK(k,C[k][0],C[k][1],n=C[k][2],pre=C[k][3]) for k in sel]
print(run(sh,'/root/w/ci/fin',w=1080,h=1920,name=sys.argv[2],wait=False))
