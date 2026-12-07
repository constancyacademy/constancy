TT="const T=window.__T0?(performance.now()-window.__T0)/1000:0;const U=T;"
MKPS="{const W=window.__W(),F=window.__F();if(!window.__PS){const g=new THREE.Group();const m=F.modelInstance('plane_small');m.position.z=-W.MODELS.plane_small.size.z/2;g.add(m);let pr=[];m.traverse(o=>{if(/propeller/i.test(o.name||''))pr.push(o);});window.__PSP=pr;W.scene.add(g);window.__PS=g;}const g=window.__PS;delete g.visible;g.visible=true;}"
def PSPOS(x,y,z,dx,dz,bank="0",pitch="0"):
  return ("{const g=window.__PS;g.position.set(%s,%s,%s);g.rotation.set(0,0,0,'YXZ');g.rotation.y=Math.atan2(%s,%s);g.rotation.x=%s;g.rotation.z=%s;(window.__PSP||[]).forEach(p=>{p.rotation.z=U*55;});}")%(x,y,z,dx,dz,pitch,bank)
HIDE="{const W6=window.__W();if(window.__FW&&window.__FW.pts)window.__FW.pts.visible=false;W6.scene.traverse(o=>{if(o.isSprite&&o.material&&o.material.map&&o.material.map.image&&o.material.map.image.width==512&&o.material.map.image.height==128)o.visible=false;});}"
def cam(body,p,t,fov=60):
  return "(G)=>{"+TT+body+"return {p:[%s],t:[%s],fov:%s};}"%(p,t,fov)


SM="(function(a,b,x){const s=Math.min(1,Math.max(0,(x-a)/(b-a)));return s*s*(3-2*s);})"
# A : le plan arrive de la grande roue droit sur la caméra posée sur le sable, passe au-dessus vers 1,9 s
def A(cx=-425,cz=-150,h=1.3,D0=58,v=30,a0=15,a1=8,fov=62,lead=0.0):
  b=("const cx=%f,cz=%f,cy=window.__W().GH(cx,cz)+%f;let dx=cx-(-575),dz=cz-(-56);const dl=Math.hypot(dx,dz);dx/=dl;dz/=dl;"%(cx,cz,h))
  b+=("const r=%f-%f*T;const px=cx-dx*r,pz=cz-dz*r,py=cy+%f+(%f-%f)*Math.min(1,T/1.9);"%(D0,v,a1,a0,a1))
  b+=PSPOS("px","py","pz","dx","dz","0","-0.05")
  b+=("const s=%s(0.0,1.9,T);const tx=-575+(px-(-575))*s*0.9,ty=20+(py-20)*s*0.95,tz=-56+(pz-(-56))*s*0.9;"%SM)
  return cam(b,"cx,cy,cz","tx,ty,tz",fov)
# B : derrière l'avion qui file vers la grande roue, léger virage
def B(x0=-440,z0=-120,alt=16,v=30,back=16,up=3.5,side=-3,fov=60,bank=0.18):
  b=("let hx=-575-(%f),hz=-56-(%f);const hl=Math.hypot(hx,hz);hx/=hl;hz/=hl;"%(x0,z0))
  b+=("const a=0.10*Math.sin(T*1.2);const qx=hx*Math.cos(a)-hz*Math.sin(a),qz=hx*Math.sin(a)+hz*Math.cos(a);const px=%f+hx*%f*T,pz=%f+hz*%f*T,py=window.__W().GH(%f,%f)*0+%f;"%(x0,v,z0,v,x0,z0,alt))
  b+=PSPOS("px","py","pz","hx","hz","(-%f*Math.cos(T*1.2))"%bank)
  b+=("const sx=-hz,sz=hx;const cx=px-hx*%f+sx*%f,cz=pz-hz*%f+sz*%f,cy=py+%f;"%(back,side,back,side,up))
  return cam(b,"cx,cy,cz","px+hx*60,py-2,pz+hz*60",fov)
# C : plan fixe sur le sable, l'avion passe devant la grande roue de droite à gauche
def C(cx=-425,cz=40,h=1.6,tx=-560,ty=16,tz=-40,p0=(-470,20,-10),dirv=(-0.55,-0.835),v=26,fov=60,pan=0.25):
  b=("const cx=%f,cz=%f,cy=window.__W().GH(cx,cz)+%f;const px=%f+%f*%f*T,pz=%f+%f*%f*T,py=%f+0.6*T;"%(cx,cz,h,p0[0],dirv[0],v,p0[2],dirv[1],v,p0[1]))
  b+=PSPOS("px","py","pz","%f"%dirv[0],"%f"%dirv[1],"0.12")
  b+=("const tx=(%f)+(px-(%f))*%f,ty=%f,tz=(%f)+(pz-(%f))*%f;"%(tx,tx,pan,ty,tz,tz,pan))
  return cam(b,"cx,cy,cz","tx,ty,tz",fov)
# B2 : derrière l'avion qui s'éloigne (même sens que A), il vire à gauche vers la mer
def B2(x0=-425,z0=-150,alt=10,v=30,back=26,up=5,side=0,ahead=60,down=6,fov=60,wmax=0.55,tt=0.4,ramp=0.6,sg=1,bk=0.9):
  b=("let dx=(%f)-(-575),dz=(%f)-(-56);const dl=Math.hypot(dx,dz);dx/=dl;dz/=dl;const ux=-dz,uz=dx;"%(x0,z0))
  b+=("let ps=0,qx=%f,qz=%f;const NS=Math.max(1,Math.ceil(T/0.01)),du=T/NS;for(let i=0;i<NS;i++){const uu=(i+0.5)*du;const r=Math.min(1,Math.max(0,(uu-%f)/%f));const w=%f*%d*r*r*(3-2*r);ps+=w*du;qx+=(dx*Math.cos(ps)+ux*Math.sin(ps))*%f*du;qz+=(dz*Math.cos(ps)+uz*Math.sin(ps))*%f*du;}"%(x0,z0,tt,ramp,wmax,sg,v,v))
  b+=("const r1=Math.min(1,Math.max(0,(T-%f)/%f));const wn=%f*%d*r1*r1*(3-2*r1);const hx=dx*Math.cos(ps)+ux*Math.sin(ps),hz=dz*Math.cos(ps)+uz*Math.sin(ps);const px=qx,pz=qz,py=window.__W().GH(%f,%f)+%f+2*T;"%(tt,ramp,wmax,sg,x0,z0,alt))
  b+=PSPOS("px","py","pz","hx","hz","(-%f*wn)"%bk)
  b+=("const sx=-hz,sz=hx;const cx=px-hx*%f+sx*%f,cz=pz-hz*%f+sz*%f,cy=py+%f;"%(back,side,back,side,up))
  return cam(b,"cx,cy,cz","px+hx*%f,py-%f,pz+hz*%f"%(ahead,down,ahead),fov)
def C2(cx=-425,cz=40,h=1.6,tx=-560,ty=16,tz=-40,dist=45,lat0=15,v=15,alt=17,fov=60,pan=0.3):
  b=("const cx=%f,cz=%f,cy=window.__W().GH(cx,cz)+%f;let fx=(%f)-cx,fz=(%f)-cz;const fl=Math.hypot(fx,fz);fx/=fl;fz/=fl;const rx=-fz,rz=fx;"%(cx,cz,h,tx,tz))
  b+=("const lat=%f-%f*T;const px=cx+fx*%f+rx*lat,pz=cz+fz*%f+rz*lat,py=%f+0.5*T;"%(lat0,v,dist,dist,alt))
  b+=PSPOS("px","py","pz","-rx","-rz","0.10")
  b+=("const tx=(%f)+(px-(%f))*%f,ty=%f,tz=(%f)+(pz-(%f))*%f;"%(tx,tx,pan,ty,tz,tz,pan))
  return cam(b,"cx,cy,cz","tx,ty,tz",fov)
# A3 : la caméra est sur le sable, l'avion vient de passer au-dessus, gros en haut de l'image, il file bas vers la grande roue
def A3(cx=-425,cz=-150,h=1.3,r0=10,v=30,a0=10,a1=6,fov=62,ty0=22,ty1=12):
  b=("const cx=%f,cz=%f,cy=window.__W().GH(cx,cz)+%f;let dx=-575-cx,dz=-56-cz;const dl=Math.hypot(dx,dz);dx/=dl;dz/=dl;"%(cx,cz,h))
  b+=("const r=%f+%f*T;const px=cx+dx*r,pz=cz+dz*r,py=cy+%f+(%f-%f)*Math.min(1,T/1.8);"%(r0,v,a0,a1,a0))
  b+=PSPOS("px","py","pz","dx","dz","0","0.04")
  b+=("const s=%s(0.0,1.8,T);const ty=%f+(%f-%f)*s;"%(SM,ty0,ty1,ty0))
  return cam(b,"cx,cy,cz","-575,ty,-56",fov)

def A4(cx=-425,cz=-150,h=1.3,r0=22,v=30,a0=10,a1=6,fov=62,ty0=45,ty1=14,aimz=-21):
  b=("const cx=%f,cz=%f,cy=window.__W().GH(cx,cz)+%f;let dx=-575-cx,dz=(%f)-cz;const dl=Math.hypot(dx,dz);dx/=dl;dz/=dl;"%(cx,cz,h,aimz))
  b+=("const r=%f+%f*T;const px=cx+dx*r,pz=cz+dz*r,py=cy+%f+(%f-%f)*Math.min(1,T/1.8);"%(r0,v,a0,a1,a0))
  b+=PSPOS("px","py","pz","dx","dz","0","0.04")
  b+=("const s=%s(0.0,1.8,T);const ty=%f+(%f-%f)*s;"%(SM,ty0,ty1,ty0))
  return cam(b,"cx,cy,cz","-575,ty,-56",fov)
def B3(x0=-430,z0=-140,alt=8,v=30,back=30,up=5,side=0,fov=60,bank=0.12,aimz=-21):
  b=("let hx=-575-(%f),hz=(%f)-(%f);const hl=Math.hypot(hx,hz);hx/=hl;hz/=hl;"%(x0,aimz,z0))
  b+=("const px=%f+hx*%f*T,pz=%f+hz*%f*T,py=%f;"%(x0,v,z0,v,alt))
  b+=PSPOS("px","py","pz","hx","hz","(-%f*Math.cos(T*1.2))"%bank)
  b+=("const sx=-hz,sz=hx;const cx=px-hx*%f+sx*%f,cz=pz-hz*%f+sz*%f,cy=py+%f;"%(back,side,back,side,up))
  return cam(b,"cx,cy,cz","px+hx*60,py-2,pz+hz*60",fov)

# ---- avionplage_b1 (A2, monteur 7/12 21h45) · démon : capx.js <jobs> cur (voir mkshots_avantapres_b1.py), puis :
# from job import run   (fonction run de mkshots_avantapres_b1.py)
# SH=[('a',A4(),0,114),('b',B3(),0.3,114),('c',C2(dist=35,lat0=12,v=12,alt=14),0,126)]
# sh=[dict(name=n,n=k,fps=60,dayT=650,wait=5000,toff=t,js=MKPS+HIDE,camjs=c) for n,c,t,k in SH]
# run('<jobs>',{'out':'<dossier>','w':1080,'h':1920,'shots':sh},'a2full',timeout=3000)
# montage : a 0-1,9 · b 0,3-1,9 (feuilles de palmier avant) · c 0-2,0 · son : python3 son_avionplage_b1.py <dossier>
