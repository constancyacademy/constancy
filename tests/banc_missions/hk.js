module.exports={run:async({p,ev,W,shot,T,PH})=>{ await ev('window.__rr=renderer.render.bind(renderer);window.__off=1;renderer.render=(a,b)=>{if(!__off)__rr(a,b)};0');
 for(let i=0;i<40&&await ev('GST.ok')!==2;i++) await W(300); await ev('G.mission=null;window.__auto=()=>({fwd:0,side:0,brake:true});0');
 // garé près de passants
 const near='(()=>{let b=null,bd=1e9;for(const q of peds){if(!q.mesh.visible||q.lead||q.kid||q.baby)continue;let n=0;for(const r of peds)if(r.mesh.visible&&Math.hypot(r.mesh.position.x-q.mesh.position.x,r.mesh.position.z-q.mesh.position.z)<22)n++;if(-n<bd){bd=-n;b=q}}return b})()';
 await ev(`window.__q=${near};window.__c0=[__q.mesh.position.x,__q.mesh.position.z,__q.mesh.rotation.y];0`);
 await ev('traffic.forEach(a=>{a.x=9999});const Q=pedPos(__q);const cx=bC(__q.i),cz=bC(__q.j),n=Math.hypot(Q.x-cx,Q.z-cz);G.car.x=Q.x+(Q.x-cx)/n*4;G.car.z=Q.z+(Q.z-cz)/n*4;G.car.v=0;G.car.h=G.car.vh=Q.h;0');
 await W(500); const n0=await ev('GST.L.length');
 PH ? await ev('hkPeds();0') : await p.keyboard.press('KeyH'); await W(60); console.log('avant',n0,'réagissent',await ev('HKP.W.length'),'bonds',await ev('HKP.W.filter(w=>w.jump).length'));
 for(let i=0;i<80&&!(await ev('HKP.W.some(w=>w.h.userData.hkW>0.95)'));i++) await W(25);
 await ev('RAL.k=1e-6;RAL.v=1e-6;RAL.t=99;window.__cam=updateCamera;0');
 await ev('window.__off=0;0'); await W(1500); await shot('hk'+(PH?'-tel':''));
 // gros plan
 await ev('window.__w1=HKP.W.find(w=>w.h.userData.hkW>0.9)||HKP.W[0];renderer.render=(a,b)=>{if(__off)return;if(b===camera&&__w1){const h=__w1.h,q=h.rotation.y;b.position.set(h.position.x+Math.sin(q)*4,h.position.y+1.7,h.position.z+Math.cos(q)*4);b.lookAt(h.position.x,h.position.y+1.2,h.position.z);b.updateMatrixWorld(true)}__rr(a,b)};0'); await W(1500); await shot('hk-pres'+(PH?'-tel':''));
 await ev('window.__off=1;RAL.t=0;RAL.k=1;0'); await W(3500); console.log('fin : restent',await ev('JSON.stringify([HKP.W.length,GST.L.length,peds.filter(q=>q.mesh.userData.hkW>0||q.mesh.userData.gst).length,peds.filter(q=>q.mesh.position.y>0.3).length])')); 
 for(let i=0;i<10;i++){ PH ? await ev('hkPeds();0') : await p.keyboard.press('KeyH'); await W(300);} await W(3500); console.log('10 coups',await ev('JSON.stringify([HKP.W.length,GST.L.length,G.car.v,G.mode])')); }};
