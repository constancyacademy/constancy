import os
os.environ.setdefault('DT','840')
exec(open('/root/w/ci/lib.py').read())
HP="{const W6=window.__W();const H=o=>{if(!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};W6.scene.traverse(o=>{const u=o.userData;if(!u||!(u.q||u.lL||u.headB))return;if(o===window.__MAM||o===W6.meMesh)return;H(o);});}"
EMP=setup(me="false")+NOPED+HIDETREE7+HP
C={
"c1":(cam(("4-1.0*T","0.7","8"),("-7","4","1"),56),EMP),
"c6":(cam(("-20+1.2*T","1.0","9"),("-7","4","1"),54),EMP),
"c2":(cam(("20-3*T","24","22"),("-7","2","1"),52),EMP),
"c3":(cam(("14","2.0","13"),("-7","5","1"),60,boom=0.5),EMP),
}
import sys
sel=sys.argv[1].split(','); n=int(sys.argv[3]) if len(sys.argv)>3 else 1; o=float(sys.argv[4]) if len(sys.argv)>4 else 0
sh=[MK("x",C["c1"][0],C["c1"][1])]+[MK(k,C[k][0],C[k][1],n=n,o=o,pre=int(os.environ.get("PRE","180"))) for k in sel]
print(run(sh,sys.argv[2],w=1080,h=1920,name=os.environ.get("JN"),wait=False))
