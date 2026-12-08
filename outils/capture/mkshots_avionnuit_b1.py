import sys,os,json
sys.path.insert(0,'/home/claude/constancy/rushes/outils/capture')
exec(open('/home/claude/constancy/rushes/outils/capture/mkshots_avionplage_b1.py').read())
from mkshots_avantapres_b1 import run
NOSN="{const W6=window.__W();W6.scene.traverse(o=>{if(o.isPoints&&o.parent===W6.scene&&o.geometry.attributes.position.count==1400&&Math.abs(o.material.size-0.42)<1e-3&&!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
# P1 : caméra sur la jetée face à la grande roue illuminée, l'avion traverse le ciel AU-DESSUS de la roue, devant elle (entre la caméra et la roue)
def P1(cx=-470,cy=6,dist=55,alt=58,lat0=40,v=16,ty=59,fov=60,pan=0.25):
  b=("const cx=%f,cz=-56,cy=%f;const px=cx-%f,pz=-56+(%f)-(%f)*T,py=%f+0.4*T;"%(cx,cy,dist,lat0,v,alt))
  b+=PSPOS("px","py","pz","0","-1","0.08")
  b+=("const tx=-575,ty=%f,tz=-56+(pz+56)*%f;"%(ty,pan))
  return cam(b,"cx,cy,cz","tx,ty,tz",fov)
# P2 : caméra au sol sur l'esplanade, regard vers le haut, l'avion passe juste au-dessus, le haut de la roue dans le cadre
def P2(cx=-540,cy=4,cz=-100,x=-548,alt=42,z0=-160,v=30,ty=60,fov=66):
  b=("const cx=%f,cy=%f,cz=%f;const px=%f,pz=%f+%f*T,py=%f;"%(cx,cy,cz,x,z0,v,alt))
  b+=PSPOS("px","py","pz","0","1","0.06")
  b+=("const k=Math.min(1,Math.max(0,(pz-(%f))/70));const tx=-575*(1-k*0.6)+px*k*0.6,ty=%f,tz=-56*(1-k*0.6)+pz*k*0.6;"%(z0,ty))
  return cam(b,"cx,cy,cz","tx,ty,tz",fov)
# P3 : fin, caméra au nord-est de la roue, l'avion s'éloigne vers la mer à l'ouest
def P3(cx=-500,cy=6,cz=-112,x0=-560,z0=-20,alt=64,vx=-22,vz=5,fov=60,ty=44):
  b=("const cx=%f,cy=%f,cz=%f;const px=%f+%f*T,pz=%f+%f*T,py=%f+0.6*T;"%(cx,cy,cz,x0,vx,z0,vz,alt))
  b+=PSPOS("px","py","pz","%f"%vx,"%f"%vz,"0.1")
  b+=("const tx=-575+(px+575)*0.3,ty=%f,tz=-56+(pz+56)*0.3;"%ty)
  return cam(b,"cx,cy,cz","tx,ty,tz",fov)
# P4 : derrière et au-dessus de l'avion qui passe au sud de la roue (z 0), alt 80, roue illuminée devant à droite
def P4(x0=-440,z=0,alt=80,v=28,back=22,up=8,side=6,fov=62,ahead=60,down=22,bank=0.12,tzo=-12):
  b=("const px=%f-%f*T,pz=%f,py=%f;"%(x0,v,z,alt))
  b+=PSPOS("px","py","pz","-1","0","(%f*Math.sin(T*1.3))"%bank)
  b+=("const cx=px+%f,cz=pz+%f,cy=py+%f;"%(back,side,up))
  return cam(b,"cx,cy,cz","px-%f,py-%f,pz+(%f)"%(ahead,down,tzo),fov)
P={'p1':P1(),'p1b':P1(dist=42,alt=54,lat0=22,v=14),'p2':P2(),'p3':P3(),'p4':P4(),'p1r':P1(dist=42,alt=54,lat0=-30,v=-14),'fa':P1(dist=42,alt=54,lat0=16,v=14),'fd':P4(z=15,side=10,back=26),'fr':P1(dist=42,alt=54,lat0=-33,v=-14),'ga':P1(cx=-430,dist=60,alt=50,lat0=22,v=16,ty=59),'gd':P4(z=15,side=17,back=26),'hd':P4(x0=-445,z=-118,alt=60,side=6,back=24,up=7,down=16,tzo=16),'kd':P4(x0=-445,z=-118,alt=60,side=-7,back=24,up=7,down=16,tzo=3),'gr':P1(cx=-430,dist=60,alt=50,lat0=-34,v=-16,ty=59)}
if __name__=='__main__':
  job=sys.argv[1]; out=sys.argv[2]; fps=int(sys.argv[3]); w=int(sys.argv[4]); h=w*16//9
  items=json.loads(sys.argv[5])   # [[nom, plan, n, toff, dayT]]
  sh=[dict(name=nm,n=n,fps=fps,dayT=dt,wait=5000,pre=(-1 if fps<30 else 3),toff=t,js=MKPS+HIDE+NOSN,camjs=P[p]) for nm,p,n,t,dt in items]
  r=run('/root/jobs',{'out':out,'w':w,'h':h,'shots':sh},job,timeout=5000)
  print('fini')
