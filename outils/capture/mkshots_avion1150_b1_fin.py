exec(open('/root/w/av/lib.py').read())
JX,JZ,JY=-30.0,521.0,1148.0
SM=("let S=window.__CT;const sx=(g.para?mx:px),sy=(g.para?my-1.5:py),sz=(g.para?mz:pz);if(!S||window.__CTn!==window.__shotN){S=window.__CT={x:sx,y:sy,z:sz};window.__CTn=window.__shotN;}"
    "S.x+=(sx-S.x)*0.10;S.y+=(sy-S.y)*0.10;S.z+=(sz-S.z)*0.10;")
def P3(nm):
  return POS.replace("%%","%")+("window.__shotN='%s';"%nm)+("let S=window.__CT;const sx=(g.para?mx:px),sy=(g.para?g.para.alt+3:py),sz=(g.para?mz:pz),sh=(g.para?mh:ph);"
   "if(!S||window.__CTn!==window.__shotN){S=window.__CT={x:sx,y:sy,z:sz,h:sh,t:T,X:sx,Y:sy,Z:sz};window.__CTn=window.__shotN;}const dt=Math.max(0,T-S.t);S.t=T;const k=1-Math.exp(-dt/0.12),k2=1-Math.exp(-dt/0.05);"
   "S.x+=(sx-S.x)*k;S.y+=(sy-S.y)*k;S.z+=(sz-S.z)*k;S.h+=(sh-S.h)*k;S.X+=(sx-S.X)*k2;S.Y+=(sy-S.Y)*k2;S.Z+=(sz-S.Z)*k2;const a=0.95+0.35*(T-4),d=10;"
   "return {p:[S.x-Math.sin(S.h+a)*d,S.y+3.5,S.z-Math.cos(S.h+a)*d],t:[S.X,S.Y-0.5,S.Z],fov:62};")
C={
"P1":CR("P","0.7+0.36*T","15-1.2*T","7","-1.5",fov="58",nm="P1"),
"P2":CR("P","1.95-0.55*(T-2.45)","21-5*(T-2.45)","-2.5","-3.5",fov="52",nm="P2"),
"P3":P3("P3"),
"P4":CR("M","0.5+0.2*(T-5.3)","9.5","9","-1",fov="64",nm="P4"),
"P5":CR("M","0.3+0.18*(T-6.6)","15-1.5*(T-6.6)","30","-1",fov="64",nm="P5"),
}
SH={"P1":(0.25,135),"P2":(2.45,100),"P3":(3.95,90),"P4":(5.25,90),"P5":(6.65,110)}
import sys
sel=sys.argv[1].split(',')
sh=[MKA("x",C["P1"],toff=0.05)]+[MKA(k.replace('P3','P3b'),C[k],n=SH[k][1],toff=SH[k][0]) for k in sel]
print(run(sh,'/root/w/av/fin',w=1080,h=1920,name=sys.argv[2],wait=False))
