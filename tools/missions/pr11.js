/* ---------- PR11 · LE CONVOYAGE · 2e commande du Jour 1 (Thomas, 23.12.2026) ----------
   Iris appelle : la Constancy City attend dans la rue, le joueur la ramène, un tremplin bas sur la route, une demi-seconde de ralenti, sans une rayure.
   La commande reste une livraison ordinaire du Jour 1 (même paie, même suite). Au moindre doute (modèle pas prêt, à pied, rue pas droite) : la livraison simple d'avant.
   La voiture du joueur n'est jamais remplacée dans la sauvegarde (P.car ne change pas), elle revient à l'arrivée. */
const CV = { off: /[?&]convoyage=0\b/.test(location.search), force: /[?&]mission=convoyage\b/.test(location.search), on: 0, M: null, mesh: null, old: null, ramp: null, R: null, t: 0, nd: 0, b0: 0, bt: 0, air: 0, rest: null };
const CV_V = 44; /* m/s à l'écran : 158 km/h, un peu plus que la citadine (40) */
function cvReady() { try { const m = NACM(); return !!(m && m.proto); } catch (e) { return false; } }
function cvNo(r) { try { stat("convoyage-secours-" + r); } catch (e) {} CV.why = r; return false; }
/* le modèle se prépare juste après la 1re paie, pas pendant l'apparition */
function cvPrep() { if (CV.mesh || CV.off || CV.vu || !cvReady()) return; const d = CARS.find(c => c.id === "nacre"); if (!d) return; aplPre(IRIS.img); const m = makeCar(d); if (!m) return; m.visible = false; scene.add(m); CV.mesh = m; }
/* tremplin : un seul dessin, couleurs dans les sommets */
function cvRamp(x, z, h, y0) { const L = 7, W = 5, H = 1.1, P0 = [], C = [], col = new THREE.Color();
  const q = (a, b, c, d, hex) => { col.setHex(hex); [a, b, c, a, c, d].forEach(p => { P0.push(p[0], p[1], p[2]); C.push(col.r, col.g, col.b); }); };
  const y = u => H * u / L, w = W / 2; /* u : le long de la pente (z local), v : en travers (x local) */
  q([-w, 0, 0], [-w, H, L], [w, H, L], [w, 0, 0], 0x241a36); q([-w, 0, 0], [-w, 0, L], [-w, H, L], [-w, H, L], 0x150f22); q([w, 0, 0], [w, H, L], [w, H, L], [w, 0, L], 0x150f22); q([-w, 0, L], [w, 0, L], [w, H, L], [-w, H, L], 0x150f22);
  const bar = (u0, u1, v0, v1, hex) => q([v0, y(u0) + 0.03, u0], [v0, y(u1) + 0.03, u1], [v1, y(u1) + 0.03, u1], [v1, y(u0) + 0.03, u0], hex);
  bar(L - 0.35, L, -w, w, 0xff3ea5); bar(0, L - 0.35, -w, -w + 0.18, 0xff3ea5); bar(0, L - 0.35, w - 0.18, w, 0xff3ea5); q([-w, H - 0.16, L + 0.02], [w, H - 0.16, L + 0.02], [w, H + 0.02, L + 0.02], [-w, H + 0.02, L + 0.02], 0xff3ea5);
  [1.1, 2.9, 4.7].forEach(u => [-1, 1].forEach(s => { const a = [0, y(u + 0.9) + 0.035, u + 0.9], b = [0, y(u + 1.35) + 0.035, u + 1.35], c = [s * 1.5, y(u + 0.45) + 0.035, u + 0.45], d = [s * 1.5, y(u) + 0.035, u]; q(a, b, c, d, 0x3de0ff); }));
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P0, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(C, 3)); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide })); m.position.set(x, y0, z); m.rotation.y = h; scene.add(m); return m; }
function cvRampOff() { if (CV.R) { const i = RAMPS.indexOf(CV.R); if (i >= 0) RAMPS.splice(i, 1); CV.R = null; } if (CV.ramp) { scene.remove(CV.ramp); CV.ramp.geometry.dispose(); CV.ramp.material.dispose(); CV.ramp = null; } }
function cvDrop() { const m = CV.mesh; CV.mesh = null; if (m) { m.visible = false; if (m.parent) m.parent.remove(m); } if (CV.rest) { const r = CV.rest.m; CV.rest = null; if (r.parent) r.parent.remove(r); } }
/* pose la commande à la place de la « Livraison suivante » · renvoie true si le convoyage part */
function cvTry(force) { if (CV.off || CV.on || CV.vu || CREATOR || !P) return false; if (!force && ((P.day || 1) !== 1 || (G.j1N || 0) !== 0 || (P.deliveries || 0) !== 1)) return false;
  if (G.onFoot || !carMesh || !G.ride || G.ride.kind !== "own" || P.car === "nacre") return cvNo("a-pied"); if (!cvReady()) return cvNo("modele");
  const c = G.car; if (!j1Straight(c, 200, 330, 270)) return cvNo("rue"); const [x, z, d] = G.j1F; cvPrep(); if (!CV.mesh) return cvNo("modele");
  const hx = Math.abs(x - c.x) > Math.abs(z - c.z), sg = Math.sign(hx ? x - c.x : z - c.z), h = hx ? (sg > 0 ? Math.PI / 2 : -Math.PI / 2) : (sg > 0 ? 0 : Math.PI), at = s => hx ? [c.x + sg * s, z] : [x, c.z + sg * s];
  const s1 = clamp(10 + 1.2 * Math.abs(c.v || 0), 17, 56), a = at(s1), y1 = Math.max(0, GH(a[0], a[1])); CV.px = a[0] - Math.cos(h) * 6.6; CV.pz = a[1] + Math.sin(h) * 6.6; CV.mesh.position.set(CV.px, y1, CV.pz); CV.mesh.rotation.set(0, h + 0.3, 0); CV.mesh.visible = true; /* garée à droite, hors de la file, de trois quarts : on la voit derrière la citadine */
  /* tremplin au milieu d'un pâté de maisons, 60 à 130 m plus loin, jamais au-dessus du canal, 75 m au moins pour freiner ensuite */
  CV.R = null; for (let k = 0, best = 1e9; k < NB; k++) { const m = rc(k) + STEP / 2, s = (m - (hx ? c.x : c.z)) * sg - 3.5; if (s < s1 + 55 || s > s1 + 130 || s > d - 100) continue; if (!hx && m > RZ0 - 30 && m < RZ1 + 30) continue; const p = at(s), y0 = GH(p[0], p[1]); if (Math.abs(y0 - y1) > 0.3 || isWater(p[0], p[1])) continue; const sc = Math.abs(s - s1 - 85); if (sc < best) { best = sc; CV.R = { x: p[0], z: p[1], h, L: 7, W: 5, H: 1.1, y0 }; } }
  if (CV.R) { RAMPS.push(CV.R); CV.ramp = cvRamp(CV.R.x, CV.R.z, h, CV.R.y0); }
  G.j1N = (G.j1N || 0) + 1; const M = G.mission = { type: "livraison", r3: true, chain: G.j1N, dx: x, dz: z, time: 0, d0: d, cv: 1, cvN: 5, cmd: -2 }; destBeacon.position.set(x, 0, z); destBeacon.visible = true; try { sfx.ping(); } catch (e) {}
  CV.on = 1; CV.vu = 1; CV.M = M; CV.t = 0; CV.air = 0; CV.jump = 0; CV.busy = 0; CV.nd = P.deliveries || 0; try { R3A.t = 0; R3A.yw = null; R3A.i0 = R3A.pl = performance.now(); } catch (e) {}
  aplSay({ img: IRIS.img, nom: IRIS.nom, txt: "Ici Iris, du Dépôt. Pas mal. Maintenant, ramène-moi cette voiture. Sans une rayure.", s: 7 });
  stat("convoyage-vu"); stat("mission-enchainee-" + G.j1N); setTimeout(() => { try { if (G.mission === M) routeBills(); } catch (e) {} }, 400); return true; }
function cvTake() { const M = CV.M; CV.busy = 1; fade(() => { CV.busy = 0; if (CV.on !== 1 || G.mission !== M || G.onFoot || G.entering || !carMesh || G.ride.kind !== "own" || G.mode !== "play") return;
    const c = G.car; CV.old = carMesh; if (CV.old.parent) CV.old.parent.remove(CV.old); carMesh = CV.mesh; carMesh.visible = true; carMesh.position.set(c.x, c.jy || 0, c.z); carMesh.rotation.y = c.h;
    G.ride = { kind: "voiture", snd: "nacre", cv: 1, def: Object.assign({}, RIDES.voiture, { max: CV_V, id: "nacre" }) }; c.v = Math.min(c.v, 26); CV.on = 2; CV.t = 0; CV.b0 = G.bumps || 0; CV.bt = 0; stat("convoyage-volant"); }); }
/* rend sa voiture au joueur, là où il est · la Constancy City reste garée à côté quelques secondes */
function cvBack(r) { const c = G.car, nac = CV.mesh; if (CV.M && r !== "arrivee") CV.M.cv = 0; CV.on = 0; CV.busy = 0; CV.M = null; cvRampOff(); if (!CV.old) { cvDrop(); return; } const old = CV.old; CV.old = null;
  scene.add(old); old.visible = true;
  if (!G.onFoot && carMesh === nac) { carMesh = old; old.position.set(c.x, c.jy || 0, c.z); old.rotation.set(0, c.h, 0); G.ride = { kind: "own" }; G.turbo = false;
    if (r === "arrivee") { const x = c.x - Math.cos(c.h) * 4.4, z = c.z + Math.sin(c.h) * 4.4; nac.position.set(x, Math.max(0, GH(x, z)), z); nac.rotation.set(0, c.h, 0); CV.mesh = null; CV.rest = { m: nac, x, z, t: 9 }; return; } }
  else { const p = G.parked || (G.parked = {}); p.mesh = old; if (p.x == null) { const s = CV.last || c; p.x = s.x; p.z = s.z; p.h = s.h || 0; } old.position.set(p.x, Math.max(0, GH(p.x, p.z)), p.z); old.rotation.set(0, p.h, 0); } /* voiture perdue en route (eau, sortie) : la sienne l'attend au bord */
  if (r !== "arrivee") stat("convoyage-secours-" + r); cvDrop(); }
function cvLand(d) { CV.jump = 1; stat("convoyage-saut"); try { if (typeof thump === "function") thump(0.3); } catch (e) {} }
/* pub et cartes : jamais par-dessus le convoyage */
function cvAd(f) { if (CV.on === 1 || CV.on === 2) return; if (CV.on === 3) { setTimeout(() => cvAd(f), 1000); return; } f(); }
function cvTick(dt) { aplTick(dt); if (CV.off) return; const c = G.car;
  if (CV.rest) { const r = CV.rest; r.t -= dt; if (r.t <= 0 || Math.hypot(c.x - r.x, c.z - r.z) > 70) { if (r.m.parent) r.m.parent.remove(r.m); CV.rest = null; } }
  if (!CV.on) { if (CV.force && !CV.vu && !G.onFoot && carMesh && G.playT0 && performance.now() - G.playT0 > 3000 && !G.inside && !CINE.on && cvReady()) { if (G.mission) { G.mission = null; destBeacon.visible = false; } G.j1Arm = 0; if (!cvTry(true)) CV.force = false; }
    else if (!CV.vu && !CV.mesh && G.j1Arm && (P.day || 1) === 1 && (P.deliveries || 0) === 1 && !(G.j1N > 0) && !G.onFoot) cvPrep(); return; }
  CV.t += dt; const M = CV.M;
  if (CV.on < 3 && G.mission !== M) { /* livrée, ou abandonnée */ if ((P.deliveries || 0) > CV.nd && CV.on === 2) { CV.on = 3; CV.t = 0; cvRampOff(); stat("convoyage-arrivee-" + (5 - M.cvN));
        aplSay({ img: IRIS.img, nom: IRIS.nom, txt: M.cvN === 5 ? "Pas une rayure. Un jour, elle sera à toi." : "Un jour, elle sera à toi.", s: 5 }); }
      else if (!CV.busy) { aplHide(); cvBack((P.deliveries || 0) > CV.nd ? "arrivee" : "abandon"); } return; }
  if (CV.on === 1) { if (G.onFoot) { M.cv = 0; aplHide(); cvBack("a-pied"); return; } if (!CV.busy && (Math.hypot(c.x - CV.px, c.z - CV.pz) < 11 || CV.t > 8) && !(c.air > 0) && G.ride.kind === "own") cvTake(); return; }
  if (carMesh !== CV.mesh) { if (M) M.cv = 0; cvBack("perdue"); return; }
  if (!(c.air > 0) && !isWater(c.x, c.z)) CV.last = { x: c.x, z: c.z, h: c.h };
  if (CV.on === 2) { const nb = G.bumps || 0; CV.bt -= dt; if (nb > CV.b0) { CV.b0 = nb; if (CV.bt <= 0 && M.cvN > 0) { M.cvN--; CV.bt = 1; } }
    if (c.air > 0.1 && c.jv < 2.4 && !CV.slow && CV.R) { CV.slow = 1; ralGo(0.5, 0.35); } return; }
  /* 3 : livrée · la commande suivante attend, la voiture ralentit, puis chacun retrouve la sienne */
  if (G.j1Arm) G.j1Arm = performance.now(); if (!CV.busy && CV.t > 1.6 && (Math.abs(c.v) < 7 || CV.t > 4) && !(c.air > 0)) { CV.busy = 1; fade(() => { if (CV.on === 3) cvBack("arrivee"); }); } }
function cvTxt(M) { let h = "Sans une rayure "; for (let i = 0; i < 5; i++) h += `<i style="display:inline-block;width:14px;height:5px;border-radius:3px;margin:0 2px 1px 0;vertical-align:middle;background:${i < M.cvN ? "#3de0ff" : "rgba(255,255,255,.28)"}"></i>`; return h; }
