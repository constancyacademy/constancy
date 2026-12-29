module.exports = async ({ p, E, step, shot, txt, log, PH }) => {
  await step(2); await E('(G.car.x=G.mission.dx-9*Math.sin(G.car.h),G.car.z=G.mission.dz-9*Math.cos(G.car.h),0)'); await step(1); for (let i = 0; i < 12; i++) { await step(0.5); if (await E('CV.on')) break; }
  await E('(window.__o=carMesh,cvsSort(),CVS.n={kind:"voiture",r:{kind:"voiture",mesh:CV.mesh,x:CV.px,z:CV.pz,h:CV.h0}},G.entering={t:0,n:CVS.n},cvsAssis(),cvsPart(),0)'); await step(1);
  await E('(G.car.x=G.mission.dx,G.car.z=G.mission.dz-120,G.car.v=0,G.car.h=0,0)'); await step(8); await E('(G.car.z=G.mission.dz-12,G.car.v=12,0)');
  for (let i = 0; i < 40 && !(await E('SCN.on')); i++) await step(0.1);
  log('scene', await E('SCN.on')); for (let k = 0; k < 12; k++) { await step(1); log(k, await E('({mode:G.mode,m:G.mission&&G.mission.type,act:ACT.on&&ACT.k,tx:TX.on,arm:!!G.j1Arm,cv:CV.on,j1n:G.j1N,liv:P.deliveries})'), await txt()); } await shot('suite' + (process.env.T || '')); };
