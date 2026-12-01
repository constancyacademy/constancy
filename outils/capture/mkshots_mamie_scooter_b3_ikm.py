# Mamie tient son sac à deux mains contre elle (même IK que le carton validé de demenagement_b3)
IKM=("{const W6=window.__W();const m=W6.mamieMesh,u=m.userData;"
 "if(!u.ik){const f=n=>{let b=null;m.traverse(o=>{if(!b&&o.isBone&&o.name.toLowerCase()===n)b=o;});return b;};u.ik={l:[f('upperarm_l'),f('lowerarm_l'),f('hand_l')],r:[f('upperarm_r'),f('lowerarm_r'),f('hand_r')]};}"
 "if(u.mixer&&!u.mixer.__pm){u.mixer.__pm=1;const o2=u.mixer.update.bind(u.mixer);u.mixer.update=dt=>{const r=o2(dt);try{window.__IKMR&&window.__IKMR(m);}catch(e){window.__IKMERR=String(e);}return r;};}"
 "window.__IKMR=(m)=>{const K=window.__MK,b=window.__BAG;if(!K||!b)return;const V=THREE.Vector3,Q=THREE.Quaternion;const h=m.rotation.y;"
 "const fx=Math.sin(h),fz=Math.cos(h),lx=Math.cos(h),lz=-Math.sin(h);const bx=m.position.x,bz=m.position.z,gy=m.position.y;"
 "m.updateMatrixWorld(true);const U=m.userData.ik;const sA=U.l[0].getWorldPosition(new V()),sB=U.r[0].getWorldPosition(new V());const sh=(sA.y+sB.y)/2;"
 "b.visible=true;b.scale.setScalar(K.S);b.position.set(bx+fx*K.F,sh-K.D,bz+fz*K.F);b.rotation.set(0,h,0);"
 "for(const sd of ['l','r']){const s=sd==='l'?1:-1;const [A,B,Hd]=U[sd];if(!A||!B||!Hd)continue;"
 "const T=new V(bx+fx*K.F+lx*K.L*s,sh-K.D+K.HU,bz+fz*K.F+lz*K.L*s);"
 "const pA=A.getWorldPosition(new V()),pB=B.getWorldPosition(new V()),pH=Hd.getWorldPosition(new V());const L1=pA.distanceTo(pB),L2=pB.distanceTo(pH);"
 "const dv=T.clone().sub(pA);const D=dv.length();const d=Math.min(D,(L1+L2)*0.999);dv.normalize();"
 "const a=(L1*L1-L2*L2+d*d)/(2*d),hh=Math.sqrt(Math.max(0,L1*L1-a*a));"
 "const pl=new V(lx*s*K.PO+fx*K.PB,-1,lz*s*K.PO+fz*K.PB);pl.sub(dv.clone().multiplyScalar(pl.dot(dv))).normalize();"
 "const E=pA.clone().add(dv.clone().multiplyScalar(a)).add(pl.multiplyScalar(hh));"
 "const aim=(bn,child,tgt)=>{const ax=child.position.clone().normalize();const wq=bn.getWorldQuaternion(new Q());const cur=ax.applyQuaternion(wq).normalize();const des=tgt.clone().sub(bn.getWorldPosition(new V())).normalize();const dq=new Q().setFromUnitVectors(cur,des);const nq=dq.multiply(wq);const pq=bn.parent.getWorldQuaternion(new Q());bn.quaternion.copy(pq.invert().multiply(nq));bn.updateMatrixWorld(true);};"
 "aim(A,B,E);aim(B,Hd,T);}};}")
def MKP(F=0.36,D=0.42,S=0.8,L=0.19,HU=0.03,PO=0.8,PB=-0.4):
  return "window.__MK={F:%f,D:%f,S:%f,L:%f,HU:%f,PO:%f,PB:%f};"%(F,D,S,L,HU,PO,PB)
