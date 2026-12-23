const T = window.__T(), W = window.__W(); const v = new THREE.Vector3(), d = new THREE.Vector3(); const rec = {};
window.__hold = true;
for (let k = 0; k < 36; k++) { await window.__step(2);
  T.peds.forEach((p, i) => { if (!p.baby) return; const h = p.mesh; if (!h.visible) return; h.updateMatrixWorld(true); p.baby.getWorldPosition(v); h.getWorldDirection(d); const rel = v.clone().sub(h.position);
    const u = h.userData; (rec[i] = rec[i] || { clip: u.clip || (u.act && u.act._clip && u.act._clip.name) || "?", sp: +p.speed.toFixed(2), a: [], y: [], dist: 0 });
    rec[i].a.push(+(rel.x * d.x + rel.z * d.z).toFixed(2)); rec[i].y.push(+rel.y.toFixed(2)); rec[i].dist = +Math.hypot(h.position.x - T.camera.position.x, h.position.z - T.camera.position.z).toFixed(0); rec[i].clip = u.clip || rec[i].clip; }); }
const out = {}; for (const i in rec) { const r = rec[i]; out[i] = { clip: r.clip, sp: r.sp, dist: r.dist, n: r.a.length, amin: Math.min.apply(null, r.a), amax: Math.max.apply(null, r.a), amoy: +(r.a.reduce((x, y) => x + y, 0) / r.a.length).toFixed(2), ymin: Math.min.apply(null, r.y), ymax: Math.max.apply(null, r.y) }; }
return out;
