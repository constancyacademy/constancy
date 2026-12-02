exec(open('/root/w/tf/lib.py').read())
X,Z=84,-11.35; R=0
# étincelles en plus avant le boum (celles du jeu, tfSpark), gerbe vers la caméra au boum, fumée épaissie, flash court
PRE="{const W9=window.__W();if(W9.TF.on&&!W9.TF.boom&&Math.random()<0.55)W9.tfSpark(2,4.5,1.0);}"
def BOOM(cx,cz,clear=False):
  return ("{const W9=window.__W();const TF=W9.TF;if(TF.on&&TF.boom&&!window.__xb){window.__xb=1;"
   +("TF.sp.forEach(p=>{p.q.parent&&p.q.parent.remove(p.q);});TF.sp.length=0;" if clear else
     "const n0=TF.sp.length;W9.tfSpark(40,15,0.8);for(let i=n0;i<TF.sp.length;i++){const v=TF.sp[i].v;const dx=%f-TF.c.x,dz=%f-TF.c.z,L=Math.hypot(dx,dz);const s=6+Math.random()*7;v.x=v.x*0.45+dx/L*s;v.z=v.z*0.45+dz/L*s;}TF.sp.forEach(p=>{p.q.scale.multiplyScalar(0.5);});"%(cx,cz))+
   "for(let k=0;k<14;k++){const q=new THREE.Sprite(TF.km.clone());q.material.color.setHex(0x3a3a3e);q.frustumCulled=false;q.position.copy(TF.c);q.material.opacity=0;TF.g.parent.add(q);window.__XS=window.__XS||[];window.__XS.push({q,d:k*0.12,ox:(Math.random()-0.5)*2.4,oz:(Math.random()-0.5)*2.4});}}"
   "if(TF.flash){const u=TF.t-2.5;TF.flash.scale.set(16,16,1);TF.flash.visible=u<0.07;}"
   "if(window.__XS&&TF.c){window.__XS.forEach(p=>{const u=TF.t-2.5-p.d;if(u<0){p.q.material.opacity=0;return;}p.q.position.set(TF.c.x+p.ox*(1+u*0.35),TF.c.y-0.3+u*1.9,TF.c.z+p.oz*(1+u*0.35));const s0=2.4+u*1.6;p.q.scale.set(s0,s0,1);p.q.material.opacity=Math.max(0,Math.min(0.85,u*1.6)*(1-u/16));});}}")
def SHAKE(): return "const _u=window.__W().TF.t-2.5;const _k=(_u>0&&_u<0.3)?(1-_u/0.3)*0.18:0;const SX=_k*Math.sin(_u*97),SY=_k*Math.sin(_u*131+1.3);"
def LS(p,t,fov):  # caméra avec secousse
  return SHAKE()+"return {p:[%s+SX,%s+SY,%s],t:[%s,%s,%s],fov:%s};"%(tuple(p)+tuple(t)+(fov,))
S={}
# A : image 1 large et basse, poteau entier, étincelles, pluie, vitrines
S["A1"]=(PRE+L(("%f+(-10+0.8*T)"%X,1.0,"%f+9"%Z),(X,6.3,Z),62),1.0,100,60,"")
S["A2"]=(PRE+L(("%f+(-7+0.6*T)"%X,0.8,"%f+12"%Z),(X,6.0,Z),58),0.9,96,60,"")
# B : le boum au ralenti 0,5x (120 i/s), flash court, gerbe vers la caméra, secousse
S["B1"]=(PRE+BOOM(X-8,Z+7)+LS(("%f+(-8+0.5*T)"%X,1.4,"%f+7"%Z),(X,7.2,Z),56),2.2,170,120,"")
S["B2"]=(PRE+BOOM(X-11,Z+9)+LS(("%f+(-11+0.5*T)"%X,1.1,"%f+9"%Z),(X,6.8,Z),60),2.2,170,120,"")
# C : après, boîtier noirci qui fume, étincelles qui retombent
S["C1"]=(BOOM(X+6,Z+6.5,True)+L(("%f+(6-0.5*T)"%X,2.0,"%f+6.5"%Z),(X,7.6,Z),50),3.4,96,60,"")
# D : travelling bas sous la pluie vers le boîtier qui fume
S["D1"]=(BOOM(X,Z,True)+L(("%f+(-26+12*T)"%X,"0.7+0.2*T","%f+5"%Z),(X,6.4,Z),56),5.2,96,60,"")
names=sys.argv[2].split(',')
shots=[]
for k in names:
  b,t0,n,fps,_=S[k]; sh=MKT(k,b,X,Z,R,t0,rain=float(os.environ.get("RAIN","1.0"))); sh["js"]+=";window.__xb=0;(window.__XS||[]).forEach(p=>{p.q.parent&&p.q.parent.remove(p.q);});window.__XS=[];"; sh["fps"]=fps; sh["n"]=int(os.environ.get("NN",n)); shots.append(sh)
print(run(shots,sys.argv[1],w=int(os.environ.get("WW",1080)),h=int(os.environ.get("HH",1920)),wait=False,name=os.environ.get("JN")))
