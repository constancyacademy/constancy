import sys
exec(open('/root/w/sa/plans.py').read())
def CARXU(x0,v,z,ry):
  return ("const W7=window.__W();const g=window.__SUVG;const cx=(%s)+(%s)*(U+%s),cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;")%(x0,v,OFF,z,ry,abs(v))
OFF=sys.argv[4] if len(sys.argv)>4 else "0"
Q={}
Q["A"]=lambda n: SHF("A",SAP+NOCAR2+CARXU(8,-24,164.25,"-Math.PI/2")+"const UU=U+%s;const kq=Math.max(0,Math.min(1,UU/1.2)),k2=kq*kq*(3-2*kq);"%OFF+L(("16-14.2*UU","4.0+0.8*UU","174-11*UU"),("(cx-10)*(1-k2)-28*k2","3*(1-k2)+9*k2","164.25*(1-k2)+140*k2"),62),n,me=(60,200),people=False,extra=SAP+CARJ("hyper")+NOME+NOCAR2)
Q["E"]=lambda n: SHF("E",SAP+NOCAR2+CARXU(-42,-14,164.25,"-Math.PI/2")+L(("-36","1.5","166.0"),("-80","2.5","163"),58),n,me=(60,200),people=False,extra=SAP+CARJ("hyper")+NOME+NOCAR2)
names=sys.argv[1].split(','); ns=[int(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]
S=[SHF("xs",L(("0","200","0"),("0","0","-100"),60),1,pre=2,me=(60,200),extra=SAP)]
for nm,n in zip(names,ns): S.append(Q[nm](n))
W,H=(540,960) if 'pv' in out else (1080,1920)
run(S,out,W,H,name="sa_"+out.split('/')[-1],wait=False)
print('queued')
