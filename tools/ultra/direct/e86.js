// teinte de la laque loin des lampadaires : mêmes images, 3 réglages (UL.U.uuPb), de trois quarts avant et de profil. Images dans /tmp/lq_*.jpg
if (!await p.evaluate(() => !!window.__UBANC)) await p.evaluate(() => new Promise((a, b) => { const s = document.createElement('script'); s.src = window.__UD + 'banc.js'; s.onload = a; s.onerror = b; document.body.appendChild(s); }));
await p.evaluate(z => { window.__UBANC.sec = 1; window.__pasFixe(33.333); return window.__UBANC.fige(z); }, -205);
const V = [[0, 0], [0.8, 0.10], [0.9, 0.22]], C = [[-3.0, 0.95, 5.6, -0.1, 0.62, 0.2, 62], [-4.3, 1.05, -0.2, 0, 0.72, 0.15, 68]], o = [];
const Z = -156.83;
for (let c = 0; c < C.length; c++) for (let i = 0; i < V.length; i++) { await p.evaluate(({ v, c, z }) => { const D = window.__ULTRAD, UL = window.__ULTRA, T = window.__T(), W = window.__W(), K = T.cam, f = window.__DF = D.draw; UL.U.uuPb.value.set(v[0], v[1]); window.__Q = null; let n = 0;
  D.draw = () => { W.G.car.z = z; W.G.car.v = 0; UL.cubeAll = true; const x = W.G.car.x, a = K.fov; K.position.set(x + c[0], c[1], z + c[2]); K.up.set(0, 1, 0); K.lookAt(x + c[3], c[4], z + c[5]); K.fov = c[6]; K.updateProjectionMatrix(); K.updateMatrixWorld(); f(); K.fov = a; K.updateProjectionMatrix(); if (++n === 4) { window.__Q = T.renderer.domElement.toDataURL('image/jpeg', 0.94); window.__pauseJeu(true); } }; window.__pauseJeu(false); }, { v: V[i], c: C[c], z: Z });
  for (let k = 0; k < 600 && !await p.evaluate(() => !!window.__Q); k++) await new Promise(r => setTimeout(r, 100)); save('/tmp/lq_' + c + i + '.jpg', await p.evaluate(() => { window.__ULTRAD.draw = window.__DF; return window.__Q; })); }
return 'ok';
