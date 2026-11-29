exec(open('/root/w/ci/lib.py').read())
EMP=setup(me="false")+NOPED+HIDETREE7
U="(T-4.0167)"
C={
"P1n":(cam(("-8+1.6*T","0.8+0.5*T","6.5-0.6*T"),("0.6*T","10","-1.3"),68),EMP,132,3),
"P6n":(cam(("10-2.5*"+U,"2.0","16-0.8*"+U),("-8","3.5","2"),60,boom=0.05),EMP+"{const F=window.__W().FIRE;if(F.truck)F.truck.visible=true;}",165,240),
}
import sys
sel=sys.argv[1].split(',')
sh=[MK("x",C["P1n"][0],C["P1n"][1])]+[MK(k,C[k][0],C[k][1],n=C[k][2],pre=C[k][3]) for k in sel]
print(run(sh,'/root/w/ci/fin',w=1080,h=1920,name=sys.argv[2],wait=False))
