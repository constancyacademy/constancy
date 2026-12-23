module.exports = async ({ p, E, step, shot, PH, log }) => {
  await E(`(()=>{G.mission=null;J1S.cur=null;P.day=2;P.nightStart=0;P.dayT=DAY_SECONDS*${process.env.H || 0.2};if(!G.onFoot)toggleCar();})()`); await step(2.5);
  log('pied', await E('G.onFoot+" "+G.mode')); await E('G.me.x=-300,G.me.z=-900,G.me.lvl=null,G.gpsDest=null'); await step(1); await E('callUfo()');
  log('ride', await E('!!G.ufoRide')); await step(7.4 + 4.5 + 6 + 3.6, 20);
  log('aide', await E('document.getElementById("help").innerText+" | "+getComputedStyle(document.getElementById("help")).visibility+" | "+document.body.className+" | tip "+!!(G.ufoRide&&G.ufoRide.tip8)'));
  await step(0.5, 20); await shot('ln8_0', 1);
  const vb = await p.$('#viewBtn'), bb = await vb.boundingBox(); log('oeil', bb, await vb.isVisible()); PH ? await p.touchscreen.tap(bb.x + bb.width / 2, bb.y + bb.height / 2) : await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2);
  await step(0.7, 20); log('bord', await E('JSON.stringify([G.ufoRide.ob,G.camView,meMesh.visible])')); await shot('ln8_1', 1);
  const drag = async (x0, y0, x1, y1) => { if (PH) { const c = await p.context().newCDPSession(p); await c.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: x0, y: y0 }] }); await c.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x1, y: y1 }] }); await step(1.2, 20); await c.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); } else { await p.mouse.move(x0, y0); await p.mouse.down(); await p.mouse.move(x1, y1, { steps: 3 }); await step(1.2, 20); await p.mouse.up(); } };
  const W = PH ? 844 : 1280, H = PH ? 390 : 720;
  await drag(W * 0.4, H * 0.8, W * 0.4 + (PH ? 190 : 370), H * 0.8); log('gauche', await E('JSON.stringify([G.lookYaw,G.lookPitch,!!G.joy])')); await shot('ln8_2');
  await drag(W * 0.5, H * 0.4, W * 0.5, H * 0.4 + (PH ? 180 : 300)); log('bas', await E('JSON.stringify([G.lookYaw,G.lookPitch])')); await shot('ln8_3');
  await p.keyboard.press('v'); await step(0.5, 20); log('retour ext', await E('!!G.ufoRide.ob')); await shot('ln8_4');
  await p.keyboard.press('v'); let k = 0; while (k++ < 24 && await E('!!G.ufoRide')) await step(2, 15); await step(1); log('fin', await E('JSON.stringify([!!G.ufoRide,meMesh.visible,document.body.className,G.me.x,G.me.z,G.camView,document.getElementById("viewBtn").className])')); await shot('ln8_5', 1);
};
