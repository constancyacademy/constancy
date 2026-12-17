#!/usr/bin/env python3
# V310.290 (Thomas 17.12 17h36 : « tous les intérieurs différents, réalistes, entièrement en 3D animée, les vitesses se passent »)
#  · levier de vitesse 3D qui bouge à chaque rapport, un style par voiture :
#      citadine = long levier chromé à boule, grille en H (5) · coupé + voitures louées = levier sport court, grille en H (6)
#      GT, Minuit, Éclipse = levier séquentiel (tiré à chaque rapport, revient au centre) · SUV = sélecteur automatique P R N D
#  · compteurs : cadrans ronds à aiguilles 3D (vitesse + compte-tours) à la place de l'écran plat, petit écran central (rapport, heure, turbo)
#  · citadine : aiguille 3D sur le compteur rond (fond dessiné une seule fois)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

# 1) construction, à la fin de buildCockpit
rep("cockpit.userData.wheelModern = wheelG; }\n  cockpit.visible = false; camera.add(cockpit); scene.add(camera);",
    "cockpit.userData.wheelModern = wheelG; }\n  try { ckBuild290(); } catch (e) { console.warn(\"ck290\", e); }\n  cockpit.visible = false; camera.add(cockpit); scene.add(camera);")

JS = r'''/* V310.290 : levier 3D + cadrans à aiguilles 3D (voir l'en-tête du correctif) */
const CK2 = { lev: {}, style: "", cur: { c: 0, r: 0 }, seq: 0, gear: -9, ana: null, mx: 200, retroN: null };
function ckDialFace(max, red, unit, step, accent) { const cv = document.createElement("canvas"); cv.width = cv.height = 256; const g = cv.getContext("2d"), cx = 128, cy = 128;
  const bg = g.createRadialGradient(cx, cy - 30, 10, cx, cy, 128); bg.addColorStop(0, "#1c1b22"); bg.addColorStop(1, "#060608"); g.fillStyle = bg; g.beginPath(); g.arc(cx, cy, 127, 0, 7); g.fill();
  const P2 = (k, r) => { const t = (0.75 - 1.5 * k) * Math.PI; return [cx - Math.sin(t) * r, cy - Math.cos(t) * r]; };
  if (red < 1) { g.strokeStyle = accent; g.lineWidth = 9; g.beginPath(); for (let i = 0; i <= 24; i++) { const [x, y] = P2(red + (1 - red) * i / 24, 104); i ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); }
  g.textAlign = "center"; g.textBaseline = "middle"; const n = Math.round(max / step);
  for (let i = 0; i <= n * 2; i++) { const k = i / (n * 2), big = i % 2 === 0, [x0, y0] = P2(k, 112), [x1, y1] = P2(k, big ? 92 : 101); g.strokeStyle = k >= red ? accent : "#e9e6ef"; g.lineWidth = big ? 4 : 2; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke();
    if (big) { const [tx, ty] = P2(k, 72); g.fillStyle = k >= red ? accent : "#f4f1ea"; g.font = "600 " + (max >= 300 ? 17 : 20) + "px Inter, sans-serif"; g.fillText(String(Math.round(i / 2 * step)), tx, ty); } }
  g.fillStyle = "#9c98a8"; g.font = "600 15px Inter, sans-serif"; g.fillText(unit, cx, cy + 52); const t = new THREE.CanvasTexture(cv); t.anisotropy = 4; return t; }
function ckNeedle(parent, r, col) { const piv = new THREE.Group(); parent.add(piv); const m = new THREE.Mesh(new THREE.BoxGeometry(r * 0.07, r * 0.98, r * 0.03), new THREE.MeshBasicMaterial({ color: col })); m.position.set(0, r * 0.36, 0.004); piv.add(m);
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.13, r * 0.13, r * 0.06, 16), new THREE.MeshPhongMaterial({ color: 0x15151a, shininess: 90 })); hub.rotation.x = Math.PI / 2; hub.position.z = 0.008; piv.add(hub); piv.userData.k = 0; return piv; }
function ckBuild290() { const U = cockpit.userData, M = U.mats, clu = U.modern && U.modern[0]; if (!M || !clu) return;
  // cadrans : deux ronds à aiguilles 3D dans la casquette, petit écran au milieu
  const A = new THREE.Group(); clu.add(A); CK2.ana = A; clu.children.forEach(ch => { if (ch !== A && ch.geometry && ch.geometry.type === "PlaneGeometry") { ch.visible = false; CK2.flat = ch; } });
  const R = 0.088, rimM = M.alu; A.userData.d = [];
  [[-0.142, "spd"], [0.142, "rpm"]].forEach(([x, k]) => { const d = new THREE.Group(); d.position.set(x, 0.004, 0.016); A.add(d);
    const face = new THREE.Mesh(new THREE.CircleGeometry(R, 40), new THREE.MeshBasicMaterial({ color: 0xffffff })); d.add(face);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(R + 0.004, 0.0055, 8, 40), rimM); rim.position.z = 0.003; d.add(rim);
    const glass = new THREE.Mesh(new THREE.CircleGeometry(R, 32), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.06, depthWrite: false })); glass.position.z = 0.012; d.add(glass);
    const nd = ckNeedle(d, R * 0.9, 0xff3a2a); d.userData = { face, nd, k }; A.userData.d.push(d); });
  { const cv = document.createElement("canvas"); cv.width = 128; cv.height = 112; const t = new THREE.CanvasTexture(cv); const m = new THREE.Mesh(new THREE.PlaneGeometry(0.09, 0.079), new THREE.MeshBasicMaterial({ map: t })); m.position.set(0, -0.006, 0.016); A.add(m); CK2.mid = { c: cv, t, last: "" }; }
  // leviers : pivot au plancher, à droite du volant (le pommeau entre dans l'image en bas à droite)
  const chrome = new THREE.MeshPhongMaterial({ color: 0xd8dade, shininess: 160, specular: 0xffffff }), bak = new THREE.MeshPhongMaterial({ color: 0x111012, shininess: 110, specular: 0x666666 }), boot = new THREE.MeshPhongMaterial({ color: 0x141316, shininess: 18, specular: 0x222222 }), dkAlu = new THREE.MeshPhongMaterial({ color: 0x55575e, shininess: 120, specular: 0xcccccc }), blk = new THREE.MeshPhongMaterial({ color: 0x17161a, shininess: 36, specular: 0x333338 });
  const knobTex = (rows) => { const cv = document.createElement("canvas"); cv.width = cv.height = 128; const g = cv.getContext("2d"); g.fillStyle = "#16151a"; g.fillRect(0, 0, 128, 128); g.strokeStyle = "#e9e6ef"; g.fillStyle = "#e9e6ef"; g.lineWidth = 5; g.font = "bold 24px Inter, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
    const cols = rows.length; g.beginPath(); g.moveTo(24, 64); g.lineTo(104, 64); for (let i = 0; i < cols; i++) { const x = 24 + i * 80 / Math.max(1, cols - 1); g.moveTo(x, 30); g.lineTo(x, 98); } g.stroke(); rows.forEach(([a, b], i) => { const x = 24 + i * 80 / Math.max(1, cols - 1); if (a) g.fillText(a, x, 16); if (b) g.fillText(b, x, 114); }); const t = new THREE.CanvasTexture(cv); t.anisotropy = 4; return t; };
  const mk = (name, len, shaftR, knob, bootR, pos) => { const L = new THREE.Group(); L.position.set(pos[0], pos[1], pos[2]); L.visible = false; cockpit.add(L); const piv = new THREE.Group(); L.add(piv);
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(shaftR, shaftR * 1.3, len, 12), name === "retro" ? chrome : dkAlu); sh.position.y = len / 2; piv.add(sh); knob.position.y = len; piv.add(knob);
    const bt = new THREE.Mesh(new THREE.ConeGeometry(bootR, 0.09, 16, 1, true), boot); bt.position.y = 0.035; L.add(bt); const pl = new THREE.Mesh(new THREE.CylinderGeometry(bootR * 1.25, bootR * 1.35, 0.012, 20), M.soft); L.add(pl);
    L.userData.piv = piv; CK2.lev[name] = L; return L; };
  { const k = new THREE.Mesh(new THREE.SphereGeometry(0.03, 20, 14), bak); mk("retro", 0.36, 0.0055, k, 0.05, [0.34, -0.87, -0.64]); }
  { const k = new THREE.Group(); const b = new THREE.Mesh(new THREE.SphereGeometry(0.026, 20, 14), bak); b.scale.set(1, 0.8, 1); k.add(b); const top = new THREE.Mesh(new THREE.CircleGeometry(0.019, 24), new THREE.MeshBasicMaterial({ map: knobTex([["1", "2"], ["3", "4"], ["5", "6"], ["", "R"]]) })); top.rotation.x = -Math.PI / 2; top.position.y = 0.0205; k.add(top); const ring = new THREE.Mesh(new THREE.TorusGeometry(0.02, 0.0025, 6, 24), chrome); ring.rotation.x = Math.PI / 2; ring.position.y = -0.012; k.add(ring); mk("sport", 0.19, 0.0065, k, 0.045, [0.34, -0.685, -0.64]); }
  { const k = new THREE.Group(); const b = new THREE.Mesh(new THREE.CylinderGeometry(0.019, 0.023, 0.06, 18), blk); k.add(b); const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.008, 18), chrome); cap.position.y = 0.033; k.add(cap); const btn = new THREE.Mesh(new THREE.BoxGeometry(0.012, 0.004, 0.02), new THREE.MeshBasicMaterial({ color: 0xff2d55 })); btn.position.set(0, 0.044, 0.012); k.add(btn);
    const L = mk("seq", 0.17, 0.008, k, 0.05, [0.36, -0.71, -0.64]); const gate = document.createElement("canvas"); gate.width = 64; gate.height = 128; const gg = gate.getContext("2d"); gg.fillStyle = "#0d0d10"; gg.fillRect(0, 0, 64, 128); gg.fillStyle = "#e9e6ef"; gg.font = "bold 30px Inter, sans-serif"; gg.textAlign = "center"; gg.fillText("+", 32, 110); gg.fillText("−", 32, 34); const gp = new THREE.Mesh(new THREE.PlaneGeometry(0.05, 0.1), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(gate) })); gp.rotation.x = -Math.PI / 2; gp.position.set(0.055, 0.008, 0); L.add(gp); }
  { const k = new THREE.Group(); const b = new THREE.Mesh(new THREE.BoxGeometry(0.026, 0.05, 0.05), blk); b.position.z = 0.008; k.add(b); const cap = new THREE.Mesh(new THREE.BoxGeometry(0.027, 0.004, 0.051), dkAlu); cap.position.set(0, 0.027, 0.008); k.add(cap);
    const L = mk("auto", 0.1, 0.009, k, 0.035, [0.34, -0.585, -0.64]); const gate = document.createElement("canvas"); gate.width = 64; gate.height = 192; const gg = gate.getContext("2d"); gg.fillStyle = "#0d0d10"; gg.fillRect(0, 0, 64, 192); gg.font = "bold 30px Inter, sans-serif"; gg.textAlign = "center"; ["P", "R", "N", "D"].forEach((t, i) => { gg.fillStyle = "#e9e6ef"; gg.fillText(t, 32, 34 + i * 44); }); const gt = new THREE.CanvasTexture(gate); const gp = new THREE.Mesh(new THREE.PlaneGeometry(0.04, 0.12), new THREE.MeshBasicMaterial({ map: gt })); gp.rotation.x = -Math.PI / 2; gp.position.set(0.05, 0.008, 0); L.add(gp); L.userData.gate = { c: gate, t: gt, last: "" }; }
  // citadine : aiguille 3D sur le compteur rond
  const RT = U.retro; if (RT && RT.t) { const face = RT.g.children.find(o => o.children && o.children.some(ch => ch.material && ch.material.map === RT.t)); if (face) { CK2.retroN = ckNeedle(face, 0.075, 0xc2241a); CK2.retroN.position.z = 0.004; } }
}
function ckStyle290() { const id = G.ride && G.ride.kind !== "own" ? G.ride.kind : P.car; return id === "citadine" ? "retro" : id === "suv" ? "auto" : (id === "gt" || id === "minuit" || id === "or") ? "seq" : "sport"; }
function ckTheme290() { if (!cockpit || !CK2.ana) return; const st = ckStyle290(), id = G.ride && G.ride.kind !== "own" ? G.ride.kind : P.car; CK2.style = st; for (const k in CK2.lev) CK2.lev[k].visible = k === st;
  try { const SV = cockpit.userData.suv; if (SV && SV.g) SV.g.children.forEach(o => { if (o.geometry && o.geometry.type === "CylinderGeometry" && o.position.y > -0.8) o.visible = false; }); } catch (e) {}
  const def = CARS.find(c => c.id === id) || { max: 52 }, mx = Math.max(140, Math.ceil((def.max || 52) * 4.2 * 1.08 / 20) * 20), acc = id === "suv" ? "#c8874a" : "#ff2d55", key = mx + acc;
  if (CK2.faceKey !== key) { CK2.faceKey = key; CK2.mx = mx; const d = CK2.ana.userData.d; const step = mx > 300 ? 40 : 20; d[0].userData.face.material.map = ckDialFace(mx, 1.01, "km/h", step, acc); d[1].userData.face.material.map = ckDialFace(8, 0.8, "x1000 tr/min", 1, acc); d.forEach(x => x.userData.face.material.needsUpdate = true); }
  if (cockpit.userData.isRetro && CK2.retroN) { const RT = cockpit.userData.retro; RT.last = -2; } }
function ckTick290(dt, kmh) { if (!CK2.ana) return; if (CK2.idFor !== (P && P.car) + "|" + (G.ride && G.ride.kind)) { CK2.idFor = (P && P.car) + "|" + (G.ride && G.ride.kind); ckTheme290(); }
  const c = G.car, E = G.eng || { rpm: 0.15, gear: 1 }, h = Math.min(dt, 0.05), rpm = clamp(E.rpm || 0, 0, 1.08), gear = c.v < -0.3 ? -1 : Math.abs(c.v) < 0.3 ? 0 : (E.gear || 1);
  const spring = (piv, k) => { const u = piv.userData; u.v = (u.v || 0) + ((k - u.k) * 260 - (u.v || 0) * 26) * h; u.k += u.v * h; piv.rotation.z = (0.75 - 1.5 * u.k) * Math.PI; };
  const d = CK2.ana.userData.d; if (CK2.ana.visible !== false) { spring(d[0].userData.nd, clamp(kmh / CK2.mx, 0, 1.02)); spring(d[1].userData.nd, clamp(rpm / 1.0 * 0.95 + 0.02, 0, 1.03)); }
  if (CK2.retroN && cockpit.userData.isRetro) { const k = clamp(kmh / 140, 0, 1.05); const u = CK2.retroN.userData; u.v = (u.v || 0) + ((k - u.k) * 200 - (u.v || 0) * 22) * h; u.k += u.v * h; CK2.retroN.rotation.z = -(0.78 + 1.44 * u.k) * Math.PI - Math.PI / 2; }
  { const M2 = CK2.mid, hh = hourNow(), clock = String(Math.floor(hh) % 24).padStart(2, "0") + ":" + String(Math.floor((hh % 1) * 60)).padStart(2, "0"), gs = gear < 0 ? "R" : gear === 0 ? "N" : String(gear), n = Math.round((G.nitro || 0) / 10), key = gs + clock + n + (G.tbOn ? 1 : 0);
    if (M2 && key !== M2.last) { M2.last = key; const g = M2.c.getContext("2d"); g.fillStyle = "#050507"; g.fillRect(0, 0, 128, 112); g.textAlign = "center"; g.fillStyle = "#c9c5d3"; g.font = "600 17px Inter, sans-serif"; g.fillText(clock, 64, 20); g.fillStyle = G.tbOn ? "#ff2d55" : "#fff"; g.font = "bold 54px Anton, Impact, sans-serif"; g.fillText(gs, 64, 78); g.fillStyle = "rgba(255,255,255,.14)"; g.fillRect(16, 94, 96, 8); g.fillStyle = n < 2 ? "#ff2d55" : "#3d8bff"; g.fillRect(16, 94, 9.6 * n, 8); M2.t.needsUpdate = true; } }
  const L = CK2.lev[CK2.style]; if (!L || !L.visible) return; const piv = L.userData.piv, cur = CK2.cur;
  if (CK2.style === "retro" || CK2.style === "sport") { const n = CK2.style === "retro" ? 5 : 6; let tc = 1, tr = 0; if (gear > 0) { const g = Math.min(gear, n); tc = Math.floor((g - 1) / 2); tr = g % 2 ? -1 : 1; } else if (gear < 0) { tc = 3; tr = 1; }
    const sp = h * 9; if (Math.abs(cur.c - tc) > 0.02) { if (Math.abs(cur.r) > 0.04) cur.r += clamp(-cur.r, -sp * 1.4, sp * 1.4); else cur.c += clamp(tc - cur.c, -sp, sp); } else { cur.c = tc; cur.r += clamp(tr - cur.r, -sp * 1.4, sp * 1.4); }
    piv.rotation.z = -(cur.c - 1) * (CK2.style === "retro" ? 0.1 : 0.14); piv.rotation.x = cur.r * (CK2.style === "retro" ? 0.2 : 0.26); }
  else if (CK2.style === "seq") { if (CK2.gear !== gear && CK2.gear !== -9 && gear > 0 && CK2.gear > 0) CK2.seq = gear > CK2.gear ? 1 : -1; CK2.seq += -CK2.seq * Math.min(1, h * 7); if (Math.abs(CK2.seq) < 0.01) CK2.seq = 0; piv.rotation.x = CK2.seq * 0.3; piv.rotation.z = 0; }
  else if (CK2.style === "auto") { const pos = gear < 0 ? 1 : gear === 0 && Math.abs(c.v) < 0.3 && !G.started ? 0 : gear === 0 ? 2 : 3; cur.r += clamp(pos - cur.r, -h * 8, h * 8); L.userData.piv.position.z = -0.044 + cur.r * 0.029; piv.rotation.x = 0; }
  CK2.gear = gear; }
'''
rep("const COCK_THEME = { // cuir, garnissage, filet d'ambiance, branches de volant · du plus simple au plus luxueux",
    JS + "const COCK_THEME = { // cuir, garnissage, filet d'ambiance, branches de volant · du plus simple au plus luxueux")

# 2) l'écran plat n'est plus dessiné (cadrans 3D à la place) · compteur rétro sans aiguille dessinée
rep("  const G2 = cockpit.userData.gauge, c = G.car, rpm = (G.eng && G.eng.rpm) || 0.12,",
    "  if (CK2.ana) return; /* V310.290 : cadrans 3D */\n  const G2 = cockpit.userData.gauge, c = G.car, rpm = (G.eng && G.eng.rpm) || 0.12,")
rep("const t = ang(v); g.strokeStyle = \"#c2241a\"; g.lineWidth = 5; g.lineCap = \"round\"; g.beginPath(); g.moveTo(128 - Math.cos(t) * 18, 128 - Math.sin(t) * 18); g.lineTo(128 + Math.cos(t) * 100, 128 + Math.sin(t) * 100); g.stroke(); g.fillStyle = \"#1a1712\";",
    "if (!CK2.retroN) { const t = ang(v); g.strokeStyle = \"#c2241a\"; g.lineWidth = 5; g.lineCap = \"round\"; g.beginPath(); g.moveTo(128 - Math.cos(t) * 18, 128 - Math.sin(t) * 18); g.lineTo(128 + Math.cos(t) * 100, 128 + Math.sin(t) * 100); g.stroke(); } g.fillStyle = \"#1a1712\";")
# le fond rétro n'est redessiné qu'une fois quand l'aiguille est en 3D
rep("const RT = cockpit.userData.retro, v = Math.round(Math.min(150, Math.abs(kmh))); if (v === RT.last) return;",
    "const RT = cockpit.userData.retro, v = CK2.retroN ? -1 : Math.round(Math.min(150, Math.abs(kmh))); if (v === RT.last) return;")

# 3) animation à chaque image, avec le compteur
rep("if (cockpit.visible) { drawGauge(Math.abs(c.v) * 4.2); drawNav(dt); xmasCock(dt);",
    "if (cockpit.visible) { drawGauge(Math.abs(c.v) * 4.2); try { ckTick290(dt, Math.abs(c.v) * 4.2); } catch (e) {} drawNav(dt); xmasCock(dt);")

# 4) citadine : le combiné moderne ne réapparaît plus par-dessus le compteur rétro (ckDash le rallumait)
rep("CKD.on = on; const t = on && !!CKD.g; if (CKD.g) CKD.g.visible = t; if (clu) clu.visible = !t; }",
    "CKD.on = on; const t = on && !!CKD.g; if (CKD.g) CKD.g.visible = t; if (clu) clu.visible = !t && !cockpit.userData.isRetro; }")
open(P, "w", encoding="utf-8").write(s)
print("ok")
