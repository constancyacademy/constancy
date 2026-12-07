exec(open('/root/w/vj/av.py').read())
def SM(a,b): return "((q)=>{q=Math.min(1,Math.max(0,q));return q*q*(3-2*q);})((U-(%s))/((%s)-(%s)))"%(a,b,a)
# A : brachiosaure au 1/4 bas, l'avion passe DERRIÈRE lui, entier, à plat, de gauche à droite, entrée vers U 0,7, panoramique doux
def A2(k=0,dist=30,h=1.6,behind=40,alt=36,v=30,tc=1.6,pan=0.4,fov=62,rot=0.0,ty=11):
  b=DREF("brachio_real",k)
  b+=("const ca=Math.cos(%f),sa=Math.sin(%f);{const ux2=ux*ca-uz*sa,uz2=ux*sa+uz*ca;ux=ux2;uz=uz2;}const vx2=-uz,vz2=ux;"%(rot,rot))
  b+=("const cx=P0.x-ux*%f,cz=P0.z-uz*%f,cy=W8.GH(cx,cz)+%f;"%(dist,dist,h))
  b+=("const lat=%f*(U-%f);const px=P0.x+ux*%f+vx2*lat,pz=P0.z+uz*%f+vz2*lat,py=cy+%f;"%(v,tc,behind,behind,alt))
  b+=PSPOS("px","py","pz","vx2","vz2","0")
  b+=("const s=%s;const dtx=P0.x,dty=gy+%f,dtz=P0.z;"%(SM(0.4,2.2),ty))
  b+=HL(("cx","cy","cz"),("dtx+(px-dtx)*%f*s"%pan,"dty+(py-dty)*0.12*s","dtz+(pz-dtz)*%f*s"%pan),fov)
  return b
# B : caméra au sol face aux enclos, l'avion arrive de face, décalé à droite, grossit et sort par la droite à mi-hauteur (jamais au-dessus de la caméra)
def B2(cx=330,cz=-2740,tx=-200,tz=-2860,h=1.4,v=40,d0=130,side=18,alt=13,fov=64,ty=18,pan=0.25,bank=-0.18):
  b=("const W8=window.__W();const cy=W8.GH(%f,%f)+%f;let dx=(%f)-(%f),dz=(%f)-(%f);const dl=Math.hypot(dx,dz);dx/=dl;dz/=dl;const rx=-dz,rz=dx;"%(cx,cz,h,tx,cx,tz,cz))
  b+=("const al=%f-%f*U;const px=%f+dx*al+rx*%f,pz=%f+dz*al+rz*%f,py=cy+%f;"%(d0,v,cx,side,cz,side,alt))
  b+=PSPOS("px","py","pz","-dx","-dz","%f"%bank)
  b+=("const s=%s;const ax=%f,ay=cy+%f,az=%f;"%(SM(0.3,2.2),tx,ty,tz))
  b+=HL(("%f"%cx,"cy","%f"%cz),("ax+(px-ax)*%f*s*0.02"%pan,"ay","az+(pz-az)*%f*s*0.02"%pan),fov)
  return b
# C : fin, l'avion plus gros et plus proche décrit une courbe derrière le dinosaure (inclinaison dans le virage), ciel en haut, parc en bas
def C2(k=1,dist=32,h=1.6,behind=14,alt=24,v=-26,tc=1.4,pan=0.5,fov=62,rot=0.5,ty=14,cv=0.012,bank=0.3):
  b=DREF("brachio_real",k)
  b+=("const ca=Math.cos(%f),sa=Math.sin(%f);{const ux2=ux*ca-uz*sa,uz2=ux*sa+uz*ca;ux=ux2;uz=uz2;}const vx2=-uz,vz2=ux;"%(rot,rot))
  b+=("const cx=P0.x-ux*%f,cz=P0.z-uz*%f,cy=W8.GH(cx,cz)+%f;"%(dist,dist,h))
  b+=("const lat=(%f)*(U-%f);const al=%f+%f*lat*lat;const px=P0.x+ux*al+vx2*lat,pz=P0.z+uz*al+vz2*lat,py=cy+%f;"%(v,tc,behind,cv,alt))
  b+=("const hx=vx2*(%f)+ux*2*%f*lat*(%f),hz=vz2*(%f)+uz*2*%f*lat*(%f);"%(v,cv,v,v,cv,v))
  b+=PSPOS("px","py","pz","hx","hz","%f"%bank)
  b+=("const s=%s;const dtx=P0.x,dty=gy+%f,dtz=P0.z;"%(SM(0.2,2.4),ty))
  b+=HL(("cx","cy","cz"),("dtx+(px-dtx)*%f*s"%pan,"dty+(py-dty)*0.15*s","dtz+(pz-dtz)*%f*s"%pan),fov)
  return b
LEAFOFF="{const W6=window.__W();W6.scene.traverse(o=>{if(o.isPoints&&!o.__lf&&o.geometry&&o.geometry.attributes.position&&o.geometry.attributes.position.count===160&&Math.abs(o.material.size-0.32)<1e-3){o.__lf=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
# cache les dinosaures (sauf celui de référence) qui passent à moins de R m de la caméra
def DHIDE(R=20):
  return ("{const W6=window.__W();W6.JUNGLE.dinos.forEach(d=>{if(!d.__dh){d.__dh=1;d.__near=false;const g=d.g;Object.defineProperty(g,'visible',{configurable:true,get:()=>!d.__near,set:()=>{}});}"
          "const x=d.cx+Math.cos(d.a)*d.r,z=d.cz+Math.sin(d.a)*d.r;d.__near=(d!==DD)&&Math.hypot(x-cx,z-cz)<%f;});}")%R
def UNDH(): return "{const W6=window.__W();W6.JUNGLE.dinos.forEach(d=>{d.__near=false;});}"
