import os
os.environ.setdefault("DT","840")
exec(open('/root/w/av/b2.py').read())
import sys
V={
"P3A":CR("M","0.15","8","5","-1.5",fov="64",nm="P3A"),
"P3B":CR("M","0.45","9","6","-1.2",fov="62",nm="P3B"),
}
sel=sys.argv[1].split(',')
sh=[MK("x",C["P1"],toff=0.05)]+[MK(k,V[k],n=int(sys.argv[3]),toff=float(sys.argv[4])) for k in sel]
print(run(sh,'/root/w/av/b3o',w=1080,h=1920,name=sys.argv[2],wait=False))
