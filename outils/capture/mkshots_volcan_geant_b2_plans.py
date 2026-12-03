import sys,os,json
src=open('/home/claude/rushes/outils/capture/mkshots_joueurs_b2_sc.py').read().split('S={}')[0]
_argv=sys.argv; sys.argv=['x','/tmp','v1']; exec(src); sys.argv=_argv
exec(open('/root/w/vg/fx.py').read())
JS="window.__VFXS=%s;"%json.dumps(VFXP)+VFX
def CAMF(body,o=0.0):
  # body = "return {...}" ; on appelle __VFU avant
  return "window.__VFU&&window.__VFU(T+(%f));"%o+body
import math
def LT(p,t,fov): return L(p,t,fov)
F30=FLOWS[1][0][-1]
S={}
S["A"]=(CAMF(VC(40,560,70,178,46,dr=14,dh=0)),(VX+380,VZ+330))
S["B"]=(CAMF(L(("%f+Math.cos(0.96)*(330-120*T)"%VX,"235-45*T","%f+Math.sin(0.96)*(330-120*T)"%VZ),(VX,"132+10*T",VZ),62),2.0),(VX+180,VZ+260))
ex,ey,ez=F30
Math_c,Math_s=math.cos(0.51),math.sin(0.51)
S["C"]=(CAMF(L(("%f+Math.cos(0.51)*(175-14*T)"%ex,"9+1.0*T","%f+Math.sin(0.51)*(175-14*T)"%ez),(ex-Math_c*45,"48",ez-Math_s*45),50),1.0),(ex+150,ez+80))
S["D"]=(CAMF(VC(-20,650,30,150,50,dr=10,da=-3),3.0),(VX+600,VZ-220))
S["E"]=(CAMF(VC(15,600,40,160,50,dr=10,da=3),3.0),(VX+580,VZ+150))
S["F"]=(CAMF(VC(-20,330,6,175,64,dr=8,da=-4),3.0),(VX+320,VZ-110))
S["G"]=(CAMF(VC(-20,430,5,95,64,dr=10,da=-4),3.0),(VX+400,VZ-150))
NN={"G":92,"A":102,"B":66,"C":72,"D":90,"E":90,"F":90}
if __name__=="__main__":
  sel=sys.argv[2].split(','); n=int(sys.argv[3]); w=int(sys.argv[4])
  sh=[]
  for k in sel:
    b,me=S[k]; s=MK(k,b,n=(NN[k] if n>1 else 1),js=JS,me=me,wait=(9000 if k==sel[0] else 3000)); s["pre"]=3; sh.append(s)
  print(run(sh,sys.argv[1],w=w,h=w*16//9,wait=True))
