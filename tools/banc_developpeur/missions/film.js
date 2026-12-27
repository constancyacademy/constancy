// film.js : images serrées de l'entrée et de la sortie de scène · A=1 début, A=2 fin
module.exports = async ({ p, E, step, shot, txt, log, PH }) => { const T = process.env.T || 'h', A = +(process.env.A || 1);
  await step(2); await E('(G.car.x=G.mission.dx-9*Math.sin(G.car.h),G.car.z=G.mission.dz-9*Math.cos(G.car.h),0)'); await step(1); for (let i = 0; i < 12; i++) { await step(0.5); if (await E('CV.on')) break; }
  if (A === 2) { await E('(cvsSort(),CVS.n={kind:"voiture",r:{kind:"voiture",mesh:CV.mesh,x:CV.px,z:CV.pz,h:CV.h0}},G.entering={t:0,n:CVS.n},cvsAssis(),cvsPart(),0)'); await E('(G.car.x=G.mission.dx,G.car.z=G.mission.dz-30,G.car.v=12,G.car.h=0,0)'); await step(0.5); }
  else { await step(1); await E('(G.car.x=CV.px+3.4,G.car.z=CV.pz-24,G.car.v=12,G.car.h=0,0)'); }
  let n = 0; for (let i = 0; i < 40 && !(await E('SCN.on')); i++) await step(0.1); log(await E('SCN.on')); for (let i = 0; i < 9; i++) { await shot('f' + T + n++); await step(0.17); }
  for (let i = 0; i < 90 && (await E('SCN.on')); i++) await step(0.1); for (let i = 0; i < 9; i++) { await shot('f' + T + n++); await step(0.17); } };
