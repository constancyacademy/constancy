// film3.js : la fin de la mission 2, de l'arrivée au retour au volant · 12 images par seconde
module.exports = async ({ p, E, step, shot, log }) => { const f = 12, pas = 1 / f - 0.016, T = process.env.T || 'fin'; let n = 0;
  await step(2); await E('(G.car.x=G.mission.dx-9*Math.sin(G.car.h),G.car.z=G.mission.dz-9*Math.cos(G.car.h),0)'); await step(1); for (let i = 0; i < 12; i++) { await step(0.5); if (await E('CV.on')) break; }
  await E('(window.__o=carMesh,cvsSort(),CVS.n={kind:"voiture",r:{kind:"voiture",mesh:CV.mesh,x:CV.px,z:CV.pz,h:CV.h0}},G.entering={t:0,n:CVS.n},cvsAssis(),cvsPart(),0)'); await step(1);
  await E('(G.car.x=G.mission.dx,G.car.z=G.mission.dz-120,G.car.v=0,G.car.h=0,0)'); await step(8); await E('(G.car.z=G.mission.dz-34,G.car.v=14,G.snapCam=true,0)'); await step(0.3, 30, `()=>{__EV('(G.car.v=14,0)')}`);
  for (let i = 0; i < 138; i++) { await step(pas, 60, `()=>{__EV('CV.on===2&&(G.car.v=14)')}`); await shot('v/' + T + '_' + String(n++).padStart(4, '0')); } log('fin', await E('[CV.on,SCN.dir,G.mode]')); };
