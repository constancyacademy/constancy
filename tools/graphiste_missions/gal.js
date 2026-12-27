// gal.js : les personnages de missions en rang, la nuit, en pleine rue, avec une vue de scène
module.exports = async ({ p, E, step, shot, log }) => { const T = process.env.T || '0', K = (process.env.KS || 'client_repartitrice,client_josette,client_chefcrew,client_responsable').split(',');
  await step(2); await E('(G.mission=null,G.j1Arm=0,J1S.off=1,destBeacon.visible=false,G.car.v=0,0)'); await step(1);
  log('heure', await E('({n:typeof nightK!=="undefined"?nightK:null,hemi:hemi.intensity,sun:sun.intensity,hc:hemi.color.toArray(),gc:hemi.groundColor.toArray(),sc:sun.color.toArray(),foot:G.onFoot,me:!!meMesh})'));
  await E(`(${JSON.stringify(K)}.forEach(k=>lcsWant(k)),0)`); for (let i = 0; i < 40; i++) { await p.waitForTimeout(500); if (await E(`${JSON.stringify(K)}.every(k=>LCS.src[k]&&LCS.src[k].sc)`)) break; }
  await E('(G.onFoot||toggleCar(),0)'); await step(3);
  await E(`(()=>{const c=G.me,h=c.h;window.__A=${JSON.stringify(K)}.map((k,i)=>{const q=cvsPt(c,h,4,(i-(${K.length}-1)/2)*0.95);const A=lcsActor(k,q[0],q[1],"talk");A.w.rotation.y=h+Math.PI;return A});return 0})()`);
  await E(`scnGo({n:"gal",plans:[{d:60,cam:(t,k)=>{const h=G.me.h,a=cvsPt(G.me,h,1.6,0.15),b=cvsPt(G.me,h,4,0),y=Math.max(0,GH(b[0],b[1]));return [a[0],y+1.62,a[1],b[0],y+1.35,b[1],58]},pas:dt=>window.__A.forEach(A=>A.mx.update(dt))}]})`);
  await step(3); await shot('gal_' + T); if (process.env.JOUR) { await E('(applySky=(f=>h=>f(13))(applySky),0)'); await step(1.5); await shot('gal_' + T + 'j'); } log('mat', await E('window.__A.map(A=>{let r=null;A.w.traverse(o=>{if(o.isMesh&&!r)r=[o.material.type,o.material.roughness,o.material.metalness,o.material.color.toArray(),!!o.material.emissiveMap]});return r})'));
};
