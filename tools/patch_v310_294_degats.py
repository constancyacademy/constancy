#!/usr/bin/env python3
# V310.294 · dégâts visibles selon la force des chocs + garage qui répare (jeux de référence : driving-school, xtreme-city-drifting)
#  · chaque choc fort laisse un enfoncement sur LA voiture du joueur (géométrie clonée, jamais celle partagée avec le trafic)
#  · enfoncements gardés dans la partie (P.dmgs par voiture), remis au chargement et au changement de modèle
#  · capot qui fume (vapeur claire puis fumée sombre) quand la voiture est très abîmée
#  · le garage répare en y passant doucement (prix selon les dégâts), textes en anglais via shT
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

JS = r'''/* V310.294 : dégâts visibles + garage qui répare */
const DMG = { mesh: null, car: null, n: -1, dirty: false, last: 0, smk: [], smT: 0, tex: null, rt: 0, off: /[?&]nodmg=1/.test(location.search) }; window.__DMG = DMG;
function dmgList(id) { if (!P) return []; P.dmgs = P.dmgs || {}; const k = id || P.car; return P.dmgs[k] || (P.dmgs[k] = []); }
function dmgLevel(id) { const L = (P && P.dmgs && P.dmgs[id || P.car]) || []; let t = 0; for (const d of L) t += d[3]; return Math.min(1, t * 0.35); }
function dmgMesh() { if (!P || !G.started || !G.ride) return null; if (G.ride.kind === "own" && !G.onFoot && carMesh) return carMesh; return (G.parked && G.parked.mesh) || null; }
function dmgHit(k) { if (DMG.off || !P || !G.started || G.dmgSkip || G.mode !== "play" || !G.ride || G.ride.kind !== "own" || G.onFoot || G.inside || (typeof DREAM !== "undefined" && DREAM.on)) return;
  const now = performance.now(); if (now - DMG.last < 450 || k < 0.3) return; DMG.last = now; const f = Math.min(1, (k - 0.25) / 0.75), L = dmgList(), sd = G.car.v >= 0 ? 1 : -1, lat = (Math.random() * 2 - 1) * 0.9, hg = Math.random();
  const near = L.find(d => d[0] === sd && Math.abs(d[1] - lat) < 0.45); if (near) near[3] = Math.min(1.4, near[3] + f * 0.7); else { if (L.length >= 9) L.shift(); L.push([sd, +lat.toFixed(2), +hg.toFixed(2), +Math.max(0.2, f).toFixed(2)]); }
  DMG.dirty = true; const lv = dmgLevel(); if (lv >= 0.45 && !DMG.warned) { DMG.warned = 1; setTimeout(() => { try { help(shT("<b>Voiture abîmée.</b> Le garage la répare : GPS, Garage.", "<b>Your car is damaged.</b> The garage fixes it: GPS, Garage."), 5); } catch (e) {} }, 900); } try { saveNow(); } catch (e) {} }
function dmgRestore(m) { m.traverse(o => { if (o.isMesh && o.userData.dGeo0) { o.geometry.dispose(); o.geometry = o.userData.dGeo0; delete o.userData.dGeo0; } }); }
function dmgBuild(m) { dmgRestore(m); const L = (P.dmgs && P.dmgs[P.car]) || []; m.userData.dmgBB = null; if (!L.length) return;
  m.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(m.matrixWorld).invert(), list = [], bb = new THREE.Box3();
  m.traverse(o => { if (!o.isMesh || o.isSkinnedMesh || o.isInstancedMesh || !o.geometry || !o.geometry.attributes.position) return; const mt = Array.isArray(o.material) ? o.material[0] : o.material; if (!mt || mt.isShaderMaterial || mt.isPointsMaterial || mt.blending === THREE.AdditiveBlending || (mt.transparent && mt.opacity < 0.5)) return; for (let q = o; q && q !== m; q = q.parent) if (/wheel|roue|tire|tyre|pneu|jante|rim/i.test(q.name || "")) return;
    const M = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld), g = o.geometry; if (!g.boundingBox) g.computeBoundingBox(); list.push([o, M]); bb.union(g.boundingBox.clone().applyMatrix4(M)); });
  if (!list.length || bb.isEmpty()) return; const W = bb.max.x - bb.min.x, H = bb.max.y - bb.min.y, Ln = bb.max.z - bb.min.z, cx = (bb.max.x + bb.min.x) / 2; m.userData.dmgBB = bb.clone();
  const D = L.map(d => { const f = Math.min(1.4, d[3]); return { x: cx + d[1] * W * 0.36, y: bb.min.y + H * (0.32 + 0.3 * d[2]), z: d[0] > 0 ? bb.max.z + Ln * 0.03 : bb.min.z - Ln * 0.03, r: Ln * (0.12 + 0.07 * f), dep: Ln * (0.018 + 0.034 * f), sd: d[0], lat: d[1] }; });
  const v = new THREE.Vector3(), Mi = new THREE.Matrix4();
  for (const [o, M] of list) { const gb = o.geometry.boundingBox.clone().applyMatrix4(M); if (!D.some(d => gb.distanceToPoint(v.set(d.x, d.y, d.z)) < d.r)) continue;
    const g0 = o.geometry, g = g0.clone(), pa = g.attributes.position, A = pa.array; Mi.copy(M).invert(); let hit = 0;
    for (let i = 0; i < pa.count; i++) { v.fromBufferAttribute(pa, i).applyMatrix4(M); let dx = 0, dy = 0, dz = 0;
      for (const d of D) { const q = Math.hypot((v.x - d.x) * 0.9, (v.y - d.y) * 1.25, v.z - d.z); if (q >= d.r) continue; const w = Math.pow(1 - q / d.r, 2), cr = 0.75 + 0.35 * Math.sin(v.x * 31 + v.y * 17) * Math.sin(v.z * 23 + v.x * 7), a = d.dep * w * cr;
        dz -= d.sd * a; dx -= Math.sign(v.x - cx) * a * 0.28 * Math.abs(d.lat); dy -= a * 0.18; }
      if (dx || dy || dz) { v.x += dx; v.y += dy; v.z += dz; v.applyMatrix4(Mi); A[i * 3] = v.x; A[i * 3 + 1] = v.y; A[i * 3 + 2] = v.z; hit = 1; } }
    if (!hit) { g.dispose(); continue; } pa.needsUpdate = true; g.computeVertexNormals(); g.computeBoundingBox(); g.computeBoundingSphere(); o.userData.dGeo0 = g0; o.geometry = g; } }
function dmgSmoke(m, lv, dt) { const bb = m.userData.dmgBB; if (!bb) return; if (!DMG.tex) { const c = document.createElement("canvas"); c.width = c.height = 64; const g = c.getContext("2d"), gr = g.createRadialGradient(32, 32, 2, 32, 32, 31); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.45, "rgba(255,255,255,.55)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); DMG.tex = new THREE.CanvasTexture(c); }
  const nk = typeof nightK === "number" ? nightK : 0, dark = lv >= 0.8;
  DMG.smT -= dt; if (lv >= 0.5 && DMG.smT <= 0 && !G.inside) { DMG.smT = dark ? 0.07 : 0.13; let sp = DMG.smk.find(p => p.t >= p.life); if (!sp && DMG.smk.length < 22) { sp = { s: new THREE.Sprite(new THREE.SpriteMaterial({ map: DMG.tex, transparent: true, depthWrite: false, opacity: 0 })), t: 9, life: 1 }; sp.s.renderOrder = 3; scene.add(sp.s); DMG.smk.push(sp); }
    if (sp) { const Ln = bb.max.z - bb.min.z; sp.s.position.set((bb.min.x + bb.max.x) / 2 + (Math.random() - 0.5) * 0.3, bb.min.y + (bb.max.y - bb.min.y) * 0.62, bb.max.z - Ln * 0.2); m.localToWorld(sp.s.position); sp.t = 0; sp.life = dark ? 1.9 : 1.4; sp.vx = (Math.random() - 0.5) * 0.4; sp.vz = (Math.random() - 0.5) * 0.4; const c0 = dark ? 0.3 : 0.88; sp.c = c0 * (1 - 0.4 * nk); sp.a = dark ? 0.8 : 0.6; sp.s.visible = true; } }
  for (const p of DMG.smk) { if (p.t >= p.life) { if (p.s.visible) p.s.visible = false; continue; } p.t += dt; const u = p.t / p.life; p.s.position.x += p.vx * dt; p.s.position.z += p.vz * dt; p.s.position.y += (1.1 + 0.6 * u) * dt; const sc = 0.6 + 2.4 * u; p.s.scale.set(sc, sc, 1); p.s.material.color.setScalar(p.c); p.s.material.opacity = p.a * Math.min(1, u * 6) * (1 - u); } }
function dmgRepairAt(d, slow, dt) { const L = P.dmgs && P.dmgs[P.car]; if (!L || !L.length || G.onFoot || !G.ride || G.ride.kind !== "own") return false; if (d > 7 || !slow) { if (d > 9) DMG.rt = 0; return false; } DMG.rt += dt; if (DMG.rt < 0.5) return true; DMG.rt = 0;
  const lv = dmgLevel(), cost = CREATOR ? 0 : Math.min(P.cash || 0, Math.max(50, Math.round(lv * 400 / 10) * 10)); P.cash -= cost; G.shownCash = P.cash; L.length = 0; DMG.dirty = true; DMG.warned = 0; GARAGE.cool = 30; GARAGE.t = 0; if (G.gpsDest === "garage") G.gpsDest = null; try { saveNow(); } catch (e) {} try { sfx.cash && sfx.cash(); } catch (e) {} try { stat("garage-repare"); } catch (e) {}
  notify("gold", shT(`<b>Garage : voiture réparée.</b> Carrosserie redressée, moteur réglé${cost ? ` · −$${fmt(cost)}` : ""}.`, `<b>Garage: car repaired.</b> Body straightened, engine tuned${cost ? ` · −$${fmt(cost)}` : ""}.`), 5); return true; }
function dmgTick(dt) { if (DMG.off || !P) return; const m = dmgMesh(); if (!m) return; const L = (P.dmgs && P.dmgs[P.car]) || [];
  if (m !== DMG.mesh || DMG.car !== P.car || DMG.dirty || (L.length && !m.userData.dmgBB && m.userData.dmgTry !== L.length)) { DMG.mesh = m; DMG.car = P.car; DMG.dirty = false; m.userData.dmgTry = L.length; try { dmgBuild(m); } catch (e) { console.warn("dmg", e); } }
  const lv = L.length ? dmgLevel() : 0; if (lv >= 0.5 || DMG.smk.length) dmgSmoke(m, lv, Math.min(dt, 0.1)); }
'''

# 1) le code, avant les reflets (CENV est défini juste avant SHAKE)
rep("/* V310.293 : reflets des carrosseries */\n", JS + "/* V310.293 : reflets des carrosseries */\n")
# 2) chaque choc du joueur marque la carrosserie
rep("bump: () => { G.bumps = (G.bumps || 0) + 1; crash(Math.min(1, Math.abs(G.car.v) / 28)); },",
    "bump: () => { G.bumps = (G.bumps || 0) + 1; crash(Math.min(1, Math.abs(G.car.v) / 28)); try { dmgHit(Math.min(1, Math.abs(G.car.v) / 28)); } catch (e) {} },")
# 3) un saut qui retombe n'enfonce rien
rep("sfx.bump && sfx.bump(); if (typeof thump", "G.dmgSkip = 1; sfx.bump && sfx.bump(); G.dmgSkip = 0; if (typeof thump")
# 4) le garage répare d'abord, puis (30 s plus tard) propose les voitures comme avant
rep("  if (d < 7 && slow && !GARAGE.cool && ((P.cars", "  if (!GARAGE.cool && dmgRepairAt(d, slow, dt)) return;\n  if (d < 7 && slow && !GARAGE.cool && ((P.cars")
# 5) tick
rep("updateGpsTrail(dt); updateGarage(dt);", "updateGpsTrail(dt); updateGarage(dt); dmgTick(dt);")
open(P, "w", encoding="utf-8").write(s)
print("ok 294")
