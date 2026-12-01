# Porter un carton : IK à 2 os, mains collées aux faces latérales du carton, recalculé à chaque image APRÈS le mixer
IKJS=("{const W6=window.__W();const m=W6.meMesh,u=m.userData;window.__ARM=null;"
 "if(!u.ik){const f=n=>{let b=null;m.traverse(o=>{if(!b&&o.isBone&&o.name.toLowerCase()===n)b=o;});return b;};u.ik={l:[f('upperarm_l'),f('lowerarm_l'),f('hand_l')],r:[f('upperarm_r'),f('lowerarm_r'),f('hand_r')]};}"
 "if(u.mixer&&!u.mixer.__p2){u.mixer.__p2=1;const o2=u.mixer.update.bind(u.mixer);u.mixer.update=dt=>{const r=o2(dt);try{window.__IKRUN&&window.__IKRUN(m);}catch(e){window.__IKERR=String(e);}return r;};}"
 "window.__IKRUN=(m)=>{const K=window.__CK;const cb=window.__CB;if(!K||!cb)return;const V=THREE.Vector3,Q=THREE.Quaternion;const W7=window.__W(),me=W7.G.me,h=me.h||0;"
 "const fx=Math.sin(h),fz=Math.cos(h),lx=Math.cos(h),lz=-Math.sin(h);const bx=m.position.x,bz=m.position.z,gh=W7.GH(bx,bz);"
 "cb.visible=true;cb.scale.setScalar(K.S);cb.position.set(bx+fx*K.F,gh+K.H,bz+fz*K.F);cb.rotation.set(0,h,0);"
 "m.updateMatrixWorld(true);const U=m.userData.ik;"
 "for(const sd of ['l','r']){const s=sd==='l'?1:-1;const [A,B,Hd]=U[sd];if(!A||!B||!Hd)continue;"
 "const T=new V(bx+fx*K.F+lx*K.L*s,gh+K.HH,bz+fz*K.F+lz*K.L*s);"
 "const pA=A.getWorldPosition(new V()),pB=B.getWorldPosition(new V()),pH=Hd.getWorldPosition(new V());const L1=pA.distanceTo(pB),L2=pB.distanceTo(pH);"
 "const dv=T.clone().sub(pA);const D=dv.length();const d=Math.min(D,(L1+L2)*0.999);dv.normalize();"
 "const a=(L1*L1-L2*L2+d*d)/(2*d),hh=Math.sqrt(Math.max(0,L1*L1-a*a));"
 "const pole=new V(lx*s*K.PO,-1,fx*0)  ;pole.x+=fx*K.PB;pole.z+=fz*K.PB;pole.x+=lx*s*0;pole.z+=lz*s*K.PO-lx*s*K.PO*0;"
 "const pl=new V(lx*s*K.PO+fx*K.PB,-1,lz*s*K.PO+fz*K.PB);pl.sub(dv.clone().multiplyScalar(pl.dot(dv))).normalize();"
 "const E=pA.clone().add(dv.clone().multiplyScalar(a)).add(pl.multiplyScalar(hh));"
 "const aim=(bn,child,tgt)=>{const ax=child.position.clone().normalize();const wq=bn.getWorldQuaternion(new Q());const cur=ax.applyQuaternion(wq).normalize();const des=tgt.clone().sub(bn.getWorldPosition(new V())).normalize();const dq=new Q().setFromUnitVectors(cur,des);const nq=dq.multiply(wq);const pq=bn.parent.getWorldQuaternion(new Q());bn.quaternion.copy(pq.invert().multiply(nq));bn.updateMatrixWorld(true);};"
 "aim(A,B,E);aim(B,Hd,T);}"
 "};}")
def CK(F=0.40,H=1.52,S=0.8,L=0.24,HH=1.56,PO=0.8,PB=-0.4):
  return "window.__CK={F:%f,H:%f,S:%f,L:%f,HH:%f,PO:%f,PB:%f};"%(F,H,S,L,HH,PO,PB)
