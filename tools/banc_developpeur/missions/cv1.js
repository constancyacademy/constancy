module.exports = async ({ p, E, step, shot, txt, log, PH }) => { const T = process.env.T || (PH ? 'h' : 'pc');
  const st = async n => log(n, await E(`({mode:G.mode,foot:G.onFoot,ride:G.ride&&G.ride.kind,cv:G.ride&&G.ride.cv,on:CV.on,why:CV.why,scn:SCN.on&&[SCN.i,+SCN.t.toFixed(2)],m:G.mission&&G.mission.type,n:G.mission&&G.mission.cvN,cible:(()=>{const t=gpsTarget();return t&&[Math.round(t.x),Math.round(t.z)]})(),pos:[Math.round(target().x),Math.round(target().z)],v:+(G.car.v||0).toFixed(1),iris:!!CVS.iris,cash:P.cash,liv:P.deliveries,own:carMesh===CV.mesh})`), await txt());
  const go = async s => { await step(s, 30, `()=>{const t=__EV('gpsTarget()');if(!t||__EV('G.mode')!=='play'||__EV('G.onFoot'))return false;__EV('(()=>{const t=gpsTarget(),c=G.car;const r=gpsRoute();let q=[t.x,t.z];if(r&&r.pts)for(const a of r.pts)if(Math.hypot(a[0]-c.x,a[1]-c.z)>9){q=a;break}const a=Math.atan2(q[0]-c.x,q[1]-c.z);c.h=a;c.v=Math.min(22,c.v+0.6)})()');}`).catch(e => log('go', e.message.slice(0, 200))); };
  // 1re livraison
  await step(2); await E('(G.car.x=G.mission.dx-9*Math.sin(G.car.h),G.car.z=G.mission.dz-9*Math.cos(G.car.h),0)'); await step(1); await st('livre1');
  for (let i = 0; i < 12; i++) { await step(0.7); if (await E('CV.on')) break; } await step(0.6); await st('appel'); await shot('a1' + T);
  for (let i = 0; i < 30 && !(await E('SCN.on')); i++) { await step(0.35, 30, `()=>{if(__EV('SCN.on'))return true;__EV('(()=>{const t=gpsTarget(),c=G.car;if(!t||G.mode!=="play"||G.onFoot)return;const d=Math.hypot(t.x-c.x,t.z-c.z);if(c.v>=0&&d>12)c.v=Math.min(16,c.v+0.5)})()')}`); if (i === 3) { await st('va'); await shot('a2' + T); } }
  await st('scene'); if (process.env.SKIP) { await step(0.5); await p.evaluate(() => document.querySelector('#cine').dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true }))); await step(0.1); await st('passee'); await shot('sk' + T); }
  else for (const [n, s] of [['b1', 0.5], ['b2', 0.7], ['b3', 1.5], ['b4', 0.9], ['b5', 1], ['b6', 0.8], ['b7', 0.4], ['b8', 0.4], ['b9', 0.7]]) { await step(s); await st(n); await shot(n + T); }
  await step(1); await st('part'); await shot('c1' + T);
  if (process.env.PIED) { await E('(toggleCar(),0)'); await step(1); await st('pied'); await shot('p1' + T); await E('(toggleCar(),0)'); await step(3); await st('remonte'); await shot('p2' + T); }
  if (process.env.PERDU) { await E('(toggleCar(),0)'); await step(1); await E('(G.me.x+=140,0)'); await step(1); await st('perdue'); await shot('p3' + T); return; }
  for (let i = 0; i < 14 && (await E('CV.on')) === 2; i++) await go(1.2); await st('arrive'); await shot('d0' + T);
  for (let i = 0; i < 20 && !(await E('SCN.on')) && (await E('CV.on')); i++) await step(0.3); await st('scene2');
  for (const [n, s] of [['d1', 0.6], ['d2', 1], ['d3', 0.9], ['d4', 0.9], ['d5', 1], ['d6', 0.8], ['d7', 0.5], ['d8', 0.6], ['d9', 1.5]]) { await step(s); await st(n); await shot(n + T); }
};
