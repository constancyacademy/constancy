// gros plans d'un objet en main : KS=cle:geste:objet:cote:hauteur:distance:t
module.exports = async ({ E, step, shot, log, p }) => { const K = process.env.KS.split(',').map(x => x.split(':')), T = process.env.T || 'p';
  await step(2); await E('(G.mission=null,G.j1Arm=0,J1S.off=1,destBeacon.visible=false,G.car.v=0,0)'); await step(1); await E(`(${JSON.stringify(K.map(k => k[0]))}.forEach(k=>prsVeut(k)),0)`); for (let i = 0; i < 40; i++) { await p.waitForTimeout(400); if (await E(`${JSON.stringify(K.map(k => k[0]))}.every(k=>prsPret(k))`)) break; }
  await E('(G.onFoot||toggleCar(),0)'); await step(3); let n = 0;
  for (const k of K) { await E(`(()=>{if(window.__A)prsOte(window.__A);const c=G.me,h=c.h,q=cvsPt(c,h,3.4,0),A=window.__A=prsActeur(${JSON.stringify(k[0])},q[0],q[1],"idle");A.w.rotation.y=h+Math.PI;prsTient(A,${JSON.stringify(k[2] || null)});return prsGeste(A,${JSON.stringify(k[1])},{une:1,fondu:0.3})})()`);
    if (!n) await E(`scnGo({n:"gal",plans:[{d:60,cam:()=>window.__C,pas:dt=>prsPas(window.__A,dt)}]})`).catch(() => 0);
    await E(`(()=>{const w=window.__A.w.position,h=G.me.h+Math.PI,a=${+k[3] || 0}*Math.PI/180,d=${+k[5] || 1},y=w.y+${+k[4] || 1.4};window.__C=[w.x+Math.sin(h+a)*d,y+0.05,w.z+Math.cos(h+a)*d,w.x+Math.sin(h)*0.12,y,w.z+Math.cos(h)*0.12,46];return 0})()`);
    await step(+(k[6] || 1.8)); await shot(T + n++); } };
