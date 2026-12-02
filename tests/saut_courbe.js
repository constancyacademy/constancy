// V310.155 · courbe de la caméra en vue première personne pendant un saut en courant, image par image à 60 i/s, ANCIENNE formule contre NOUVELLE (mêmes équations que index.html)
function run(nouv) { const dt = 1 / 60, me = { jy: 0, vy: 0, v: 7 }, G = { fpBob: 0, fpBobA: 0.0315, fpL: 0, fpLv: 0, landT: 0 }; const ys = [];
  for (let f = 0; f < 120; f++) { if (f === 20) { me.vy = 5.5; me.jy = 0.02; G.landT = 0; if (nouv) G.fpLv -= 2.5; }
    if (me.jy > 0) { me.vy -= (me.vy > 0 ? 12.5 : (nouv ? 16 : 19)) * dt; me.jy += me.vy * dt; if (me.jy <= 0) { const hard = me.vy < -3, vi = me.vy; me.jy = 0; me.vy = 0; if (nouv) G.fpLv += Math.max(-2.4, vi * 0.32); if (hard) G.landT = 0.28; } }
    if (G.landT > 0) G.landT = Math.max(0, G.landT - dt);
    const sv = me.v; let bobA, land;
    if (nouv) { const bobT = me.jy > 0.01 ? 0 : Math.min(0.045, sv * 0.0045); G.fpBobA += (bobT - G.fpBobA) * Math.min(1, dt * 9); bobA = G.fpBobA; G.fpLv += (-160 * G.fpL - 15 * G.fpLv) * dt; G.fpL += G.fpLv * dt; land = -Math.max(-0.2, Math.min(0.06, G.fpL)); }
    else { bobA = me.jy > 0.01 ? 0 : Math.min(0.045, sv * 0.0045); land = G.landT > 0 ? Math.sin(Math.PI * (1 - G.landT / 0.28)) * 0.14 : 0; }
    G.fpBob += dt * (5 + sv * 0.55); ys.push(2.05 + me.jy * 0.92 + Math.abs(Math.sin(G.fpBob)) * bobA - land); }
  const d1 = ys.slice(1).map((y, i) => y - ys[i]), d2 = d1.slice(1).map((d, i) => d - d1[i]);
  // cassures du saut seulement (images 15 à 110), le balancement de la course mis à part
  return { pireCassure: +Math.max(...d2.slice(15, 110).map(Math.abs)).toFixed(4), tassement: +(2.05 - Math.min(...ys.slice(50))).toFixed(3), montee: +(Math.max(...ys) - 2.05).toFixed(2), courbe: ys.filter((_, i) => i % 6 === 0).map(y => (y - 2.05).toFixed(2)).join(' ') }; }
console.log('AVANT ', JSON.stringify(run(false))); console.log('APRÈS ', JSON.stringify(run(true)));
