exec(open('/root/w/vj/plans2.py').read())
import sys
out=sys.argv[1]
S=[VS("TR",TR(),66,rain=True,pre=7),VS("C2",C2(),138,cid="nacre",rain=True,pre=7),VS("LG",LG(h=0.25,x0=40,z=-55,ty=7),66,rain=True,pre=7)]
print(run(S,out,1080,1920,name="fin2_%d"%int(time.time())))
