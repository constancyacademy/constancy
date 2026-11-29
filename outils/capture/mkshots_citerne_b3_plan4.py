exec(open('/root/w/ci/lib.py').read())
HP="{const W6=window.__W();const H=o=>{if(!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};let n=0;W6.scene.traverse(o=>{const u=o.userData;if(!u||!(u.q||u.lL||u.headB))return;if(o===window.__MAM||o===W6.meMesh)return;if(!o.__h)n++;H(o);});if(n)console.log('LOG HP '+n);}"
EMP=setup(me="false")+NOPED+HIDETREE7+HP
C={
"P4h":(cam(("22-4*T","2.0","10"),("-8","5.5","2.5"),58,boom=0.15).replace("const W6=window.__W(),sp=window.__SP;","const W6=window.__W(),sp=window.__SP;"+HP),EMP,108,3),
}
import sys
sel=sys.argv[1].split(',')
sh=[MK("x",C["P4h"][0],C["P4h"][1])]+[MK(k,C[k][0],C[k][1],n=C[k][2],pre=C[k][3]) for k in sel]
print(run(sh,'/root/w/ci/fin',w=int(sys.argv[3]) if len(sys.argv)>3 else 1080,h=int(sys.argv[4]) if len(sys.argv)>4 else 1920,name=sys.argv[2],wait=False))
