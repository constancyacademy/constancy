import sys,time
exec(open('/root/w/vj/av2.py').read())
def ins(b,extra): i=b.rfind('const sh='); return b[:i]+extra+b[i:]
PA=ins(A2(behind=25,alt=30,ty=14,v=28,tc=1.25,pan=0.4),DHIDE(22))
PB=UNDH()+B2(alt=10,ty=117)
PC=ins(C2(k=1,tc=1.6),DHIDE(22))
out=sys.argv[1]; fps=int(sys.argv[2]); W=int(sys.argv[3]); ns=[int(x) for x in sys.argv[4].split(',')]; which=sys.argv[5].split(',')
D={"A":PA,"B":PB,"C":PC}
S=[]
for k,n in zip(which,ns):
  s=AS(k+"2",D[k],n,pre=7,extra=LEAFOFF); s["fps"]=fps; S.append(s)
print(run(S,out,W,W*16//9,name="f2_%d"%int(time.time()*1000)))
