exec(open('/root/w/vj/lib.py').read())
W7="const W7=window.__W();"
PRE=7
AF=CARXT("-55+15*(U-2)",15,"-52.4",tv="0")+HL(("-30","1.25","-49.2"),("-90","5.5","-55.5"),52).replace("T*","U*")
D=HL(("-430-2.0*U","4.35","-51.5"),("-560","20","-58"),56)
C=(CARXT("-80",24,"-52.4",tv="U")+"const k=Math.min(1,U/1.2),e=k*k*(3-2*k);"
   +L(("-30+4*e","1.25+42*e","-49.2-6.5*e"),("-60+14*e","5.5-5.5*e","-55.5"),"52+10*e"))
M=W7+"const gy=W7.GH(-1450,300);"+HL(("-1450-1.0*U","gy+1.1","300+0.6*U"),("-1520","gy+7","338"),54).replace("T*","U*")
V=W7+HL(("0+0.8*U","2.6","540"),("-200","30","700"),58).replace("T*","U*")
import sys
which=sys.argv[1].split(','); out=sys.argv[2]; w=int(sys.argv[3]); fps=int(sys.argv[4]) if len(sys.argv)>4 else 60
SPEC={"AF":(AF,180,"coupe",True,840),"D":(D,54,None,True,840),"C":(C,78,"nacre",True,840),"M":(M,66,None,False,840),"V":(V,66,None,False,690)}
S=[]
for nm in which:
  b,n,cid,rain,dt=SPEC[nm]
  s=VS(nm,b,n if fps==60 else max(2,n*fps//60),cid=cid,rain=rain,dt=dt,pre=PRE); s["fps"]=fps; S.append(s)
print(run(S,out,w,w*16//9,name="fin_"+"_".join(which)+"_%d"%w))
