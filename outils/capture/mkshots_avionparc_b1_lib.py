exec(open('/root/w/vj/lib.py').read())
# avion à hélice (modèle plane_small du jeu), hélice qui tourne
MKPS="{const W=window.__W(),F=window.__F();if(!window.__PS){const g=new THREE.Group();const m=F.modelInstance('plane_small');m.position.z=-W.MODELS.plane_small.size.z/2;g.add(m);let pr=[];m.traverse(o=>{if(/propeller/i.test(o.name||''))pr.push(o);});window.__PSP=pr;W.scene.add(g);window.__PS=g;}const g=window.__PS;delete g.visible;g.visible=true;}"
NOPS="{const m=window.__PS;if(m)Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}"
# dinosaure de référence figé à la 1re image du plan (position P0, direction u depuis le centre de l'enclos)
def DREF(sp="brachio_real",k=0):
  return ("const W8=window.__W();const DD=W8.JUNGLE.dinos.filter(d=>d.sp=='%s')[%d];if(window.__DU===undefined||U<window.__DU){window.__D0={x:DD.cx+Math.cos(DD.a)*DD.r,z:DD.cz+Math.sin(DD.a)*DD.r,cx:DD.cx,cz:DD.cz,s:DD.s};}window.__DU=U;"
          "const P0=window.__D0;let ux=P0.x-P0.cx,uz=P0.z-P0.cz;const ul=Math.hypot(ux,uz)||1;ux/=ul;uz/=ul;const vx=-uz,vz=ux;const gy=W8.GH(P0.x,P0.z);")%(sp,k)
def PSPOS(x,y,z,dx,dz,bank="0"):
  return ("{const g=window.__PS;g.position.set(%s,%s,%s);g.rotation.set(0,0,0,'YXZ');g.rotation.y=Math.atan2(%s,%s);g.rotation.z=%s;(window.__PSP||[]).forEach(p=>{p.rotation.z=U*55;});}")%(x,y,z,dx,dz,bank)
def AS(name,body,n,dt=690,pre=7,extra=""):
  return VS(name,body,n,dt=dt,pre=pre,extra=MKPS+extra)
# S1 : caméra au sol dans l'enclos, brachiosaure au 1/4 bas, l'avion passe au-dessus à U = 1,8 de gauche à droite, panoramique
def S1(dist=30,h=1.6,alt=24,v=38,tp=1.8):
  b=DREF()+("const cx=P0.x-ux*%f,cz=P0.z-uz*%f,cy=W8.GH(cx,cz)+%f;"%(dist,dist,h))
  b+=("const px=P0.x+vx*%f*(U-%f)+ux*4,pz=P0.z+vz*%f*(U-%f)+uz*4,py=gy+%f;"%(v,tp,v,tp,alt))
  b+=PSPOS("px","py","pz","vx","vz","-0.08")
  b+=("const s0=Math.min(1,Math.max(0,(U-%f)/0.7)),s=s0*s0*(3-2*s0);const dtx=P0.x,dty=gy+11,dtz=P0.z;"%(tp-0.75))
  b+=L(("cx","cy","cz"),("dtx+(px+vx*6-dtx)*s","dty+(py-dty)*s","dtz+(pz+vz*6-dtz)*s"),62)
  return b
# S2 : vue de côté, la caméra vole à côté de l'avion au-dessus de l'enclos des herbivores
def S2(x0=-340,z0=-2860,alt=30,v=36,side=24,up=9,back=7,dirx=1,dirz=0):
  b=("const W8=window.__W();const px=%f+%f*%f*U,pz=%f+%f*%f*U;const gy=W8.GH(px,pz);const py=Math.max(gy,0)+%f;"%(x0,dirx,v,z0,dirz,v,alt))
  b+=PSPOS("px","py","pz","%f"%dirx,"%f"%dirz,"0")
  b+=L(("px-%f*%f+%f*%f"%(dirx,back,-dirz,side),"py+%f"%up,"pz-%f*%f+%f*%f"%(dirz,back,dirx,side)),("px+%f*5"%dirx,"py-3","pz+%f*5"%dirz),58)
  return b
# S3 : plan large au sol, l'avion s'éloigne au loin
def S3(cx=330,cz=-2740,tx=-200,tz=-2860,h=1.6,fov=66):
  b=("const W8=window.__W();const cy=W8.GH(%f,%f)+%f;"%(cx,cz,h))
  b+=("const px=-150-30*U,pz=-2860-34*U,py=W8.GH(-150,-2860)+45+3*U;")
  b+=PSPOS("px","py","pz","-30","-34","0.05")
  b+=L(("%f"%cx,"cy","%f"%cz),("%f"%tx,"cy+18","%f"%tz),fov)
  return b
# S4 : caméra au sol face au grand sauropode, l'avion arrive de face au-dessus de lui et passe au-dessus de la caméra (vue du ventre)
def S4(cx=330,cz=-2740,tx=-200,tz=-2860,h=1.4,v=45,d0=100,alt=26,fov=64):
  b=("const W8=window.__W();const cy=W8.GH(%f,%f)+%f;let dx=(%f)-(%f),dz=(%f)-(%f);const dl=Math.hypot(dx,dz);dx/=dl;dz/=dl;"%(cx,cz,h,cx,tx,cz,tz))
  b+=("const sd=%f-%f*U;const px=%f-dx*sd+dz*4,pz=%f-dz*sd-dx*4,py=cy+%f;"%(d0,v,cx,cz,alt))
  b+=PSPOS("px","py","pz","dx","dz","0.04")
  b+=("const s0=Math.min(1,Math.max(0,(U-1.0)/1.1)),s=s0*s0*(3-2*s0);const ax=%f,ay=cy+18,az=%f;"%(tx,tz))
  b+=L(("%f"%cx,"cy","%f"%cz),("ax+(px+dx*8-ax)*s","ay+(py+4-ay)*s","az+(pz+dz*8-az)*s"),fov)
  return b
