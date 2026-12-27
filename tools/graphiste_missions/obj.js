// les objets en main et les gestes neufs, de nuit, vue de scène · KS=cle:geste:objet:t,...
module.exports = async ({ p, E, step, shot, log }) => { const T = process.env.T || 'o', K = process.env.KS.split(',').map(x => x.split(':')), D = +(process.env.DI || 2.6);
  await step(2); await E('(G.mission=null,G.j1Arm=0,J1S.off=1,destBeacon.visible=false,G.car.v=0,0)'); await step(1);
  const pr0 = await E('({pr:renderer.info.programs.length,t:renderer.info.memory.textures,c:renderer.info.render.calls})');
  await E(`(${JSON.stringify(K.map(k => k[0]))}.forEach(k=>prsVeut(k)),0)`); for (let i = 0; i < 40; i++) { await p.waitForTimeout(400); if (await E(`${JSON.stringify(K.map(k => k[0]))}.every(k=>prsPret(k))`)) break; }
  await E('(G.onFoot||toggleCar(),0)'); await step(3);
  log(await E(`(()=>{const c=G.me,h=c.h,K=${JSON.stringify(K)};window.__A=K.map((k,i)=>{const q=cvsPt(c,h,3.4,(i-(K.length-1)/2)*${process.env.EC || 1.1});const A=prsActeur(k[0],q[0],q[1],"idle");if(!A)return null;A.w.rotation.y=h+Math.PI;prsTient(A,k[2]||null);const ok=prsGeste(A,k[1],{une:1,fondu:0.3});return ok?A:"geste absent "+k[1]});return window.__A.map(a=>a&&a.k||a)})()`));
  await E(`scnGo({n:"gal",plans:[{d:60,cam:(t,k)=>{const h=G.me.h,a=cvsPt(G.me,h,3.4-${D},0.1),b=cvsPt(G.me,h,3.4,0),y=Math.max(0,GH(b[0],b[1]));return [a[0],y+1.45,a[1],b[0],y+1.05,b[1],${process.env.F || 46}]},pas:dt=>window.__A.forEach(A=>prsPas(A,dt))}]})`);
  await step(+(process.env.TS || 2)); await shot('obj_' + T); await step(1.0); await shot('obj_' + T + '2'); log(pr0, await E('({pr:renderer.info.programs.length,t:renderer.info.memory.textures,c:renderer.info.render.calls})'));
};
