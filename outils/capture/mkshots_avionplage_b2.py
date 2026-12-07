import sys,os
sys.path.insert(0,'/home/claude/constancy/rushes/outils/capture')
exec(open('/home/claude/constancy/rushes/outils/capture/mkshots_avionplage_b1.py').read())
from mkshots_avantapres_b1 import run
# AP : l'avion part de la grande roue (petit) et fonce sur la caméra posée sur le sable, passe juste au-dessus (décalé de lat m)
def AP(cx=-425,cz=-150,h=3.0,D0=80,v=50,a0=16,a1=7,lat=-5,fov=62,ty=24,kmax=0.8,s0=0.5,lat0=None):
  lat0=lat if lat0 is None else lat0
  Tp=D0/v
  b=("const cx=%f,cz=%f,cy=window.__W().GH(cx,cz)+%f;let dx=cx-(-575),dz=cz-(-56);const dl=Math.hypot(dx,dz);dx/=dl;dz/=dl;const sx=-dz,sz=dx;"%(cx,cz,h))
  b+=("const r=%f-%f*T;const q=Math.min(1,Math.max(0,r/%f));const LT=(%f)+((%f)-(%f))*q;const px=cx-dx*r+sx*LT,pz=cz-dz*r+sz*LT,py=cy+%f+(%f-%f)*q;"%(D0,v,D0,lat,lat0,lat,a1,a0,a1))
  b+=PSPOS("px","py","pz","dx","dz","0","0.05")
  b+=("const s=%s(%f,%f,T)*%f;const tx=-575+(px-(-575))*s,ty=%f+(py-%f)*s,tz=-56+(pz-(-56))*s;"%(SM,s0,Tp,kmax,ty,ty))
  return cam(b,"cx,cy,cz","tx,ty,tz",fov)
# CT : travelling de côté sur le sable, l'avion passe devant la grande roue, décor qui défile
def CT(xc=-425,z0=-20,vc=10,h=3.0,xp=-470,zp0=-10,vp=22,alt=14,fov=60,ty=26,lead=8):
  b=("const cz=%f-%f*T,cx=%f,cy=window.__W().GH(cx,cz)+%f;const px=%f,pz=%f-%f*T,py=%f;"%(z0,vc,xc,h,xp,zp0,vp,alt))
  b+=PSPOS("px","py","pz","0","-1","0.10")
  return cam(b,"cx,cy,cz","-575,%f,cz-%f"%(ty,lead),fov)
NOSN="{const W6=window.__W();W6.scene.traverse(o=>{if(o.isPoints&&o.parent===W6.scene&&o.geometry.attributes.position.count==1400&&Math.abs(o.material.size-0.42)<1e-3&&!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
def FIN(**k): return A4(**k)
if __name__=='__main__':
  mode=sys.argv[1]; out=sys.argv[2]; fps=int(sys.argv[3]); w=int(sys.argv[4]); h=w*16//9
  plans=sys.argv[5].split(','); ns=[int(x) for x in sys.argv[6].split(',')]
  P={
   'ap':AP(),
   'ap3':AP(ty=58,h=2.5),
   'ap4':AP(ty=50,h=2.5,a0=22,a1=8),
   'ct':CT(),
   'ct5':CT(xc=-415,z0=0,vc=8,zp0=3,xp=-452,vp=18,alt=14,ty=45,lead=30),
   'ct6':CT(xc=-430,z0=6,vc=8,zp0=9,xp=-460,vp=18,alt=14,ty=40,lead=34),
   'ap5':AP(ty=58,h=2.5,lat0=14),
   'ap6':AP(ty=58,h=2.5,lat0=-14),
   'ct4':CT(z0=0,vc=8,zp0=3,xp=-455,vp=18,alt=14,ty=45,lead=30),
   'ct3':CT(z0=10,vc=8,zp0=18,xp=-462,vp=20,alt=15,ty=50,lead=4),
   'fin':FIN(h=3.0,r0=28,ty0=26,ty1=20),
   'fin3':FIN(h=2.5,r0=18,v=24,a0=14,a1=14,ty0=60,ty1=48),
  }
  sh=[dict(name=p,n=n,fps=fps,dayT=650,wait=5000,pre=(-1 if fps<30 else 3),js=MKPS+HIDE+NOSN,camjs=P[p]) for p,n in zip(plans,ns)]
  r=run('/root/jobs',{'out':out,'w':w,'h':h,'shots':sh},mode,timeout=5000)
  print('fini',mode)
