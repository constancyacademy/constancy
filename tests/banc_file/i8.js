module.exports = async ({ p, E, step, shot, log }) => {
  await E(`(()=>{G.mission=null;J1S.cur=null;P.day=2;P.nightStart=0;P.dayT=DAY_SECONDS*0.2;const r=rentals.find(a=>a.kind==="avion");finishEnter({kind:"avion",r});G.car.alt=160;G.car.v=42;G.car.x=0;G.car.z=600;G.car.h=Math.PI;G.camView=1;G.snapCam=true})()`);
  for (const t of [0.5, 8, 9]) { await step(t, 15); await E('G.car.alt=160;G.car.x=0;G.car.z=600;G.car.h=Math.PI;G.car.pitch=0;G.snapCam=true'); log(await E('JSON.stringify([hourNow().toFixed(1),FLYN.k.toFixed(2),nightK.toFixed(2),G.car.alt,G.car.v])')); await shot('i8_' + t); }
  await E('G.car.alt=0;G.car.v=0'); await step(13, 10); log('au sol', await E('JSON.stringify([hourNow().toFixed(1),FLYN.k,nightK.toFixed(2),G.car.alt])'));
};
