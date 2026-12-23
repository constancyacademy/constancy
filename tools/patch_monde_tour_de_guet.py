# • Développeur · Monde · D14 (Thomas, gameplay jour 1, 5:17 : « ce truc en bois… il faudrait que je fasse en sorte de pouvoir monter là haut et d'avoir un point de vue »)
# Tour de guet des Hauts de Pins montable : une échelle en bois jusqu'au balcon, le bouton du bas à droite (ou F, E) pour grimper et redescendre,
# on marche sur le balcon autour de la cabine en vue à la première personne, et le tour d'horizon existant se joue en haut au lieu du pied.
# usage : python3 tools/patch_monde_tour_de_guet.py index.html [assets/i18n]
# témoin : ?guet=0 remet la tour d'avant (décor sans échelle, tour d'horizon au pied)
import sys, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

def textes(d):
    for lg, k, v in [("en", "GRIMPER", "CLIMB"), ("de", "CLIMB", "KLETTERN"), ("es", "CLIMB", "TREPAR"), ("pt", "CLIMB", "ESCALAR"), ("ru", "CLIMB", "ЗАЛЕЗТЬ"),
                     ("en", "REDESCENDRE", "CLIMB DOWN"), ("de", "CLIMB DOWN", "ABSTEIGEN"), ("es", "CLIMB DOWN", "BAJAR"), ("pt", "CLIMB DOWN", "DESCER"), ("ru", "CLIMB DOWN", "СПУСТИТЬСЯ")]:
        f = d + "/" + lg + ".json"; T = open(f, encoding="utf-8").read()
        if k in json.loads(T): continue
        i = T.rstrip().rindex("}")
        T = T[:i].rstrip() + (',\n ' + json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) + '\n' if T.startswith("{\n") else ',' + json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False)) + T[i:]
        json.loads(T); open(f, "w", encoding="utf-8").write(T)

for d in sys.argv[2:]: textes(d)
if "const TGX = {" in s: print("déjà posé"); sys.exit(0)

rep('function lvlGH(x, z, lvl) { if (lvl == null) return GH(x, z);',
    '''/* • Monde · tour de guet montable (Thomas, gameplay jour 1, 5:17) · ?guet=0 = avant · st : 0 au sol, 1 il grimpe, 2 sur le balcon, 3 il redescend */
const TGX = { on: !/[?&]guet=0/.test(location.search), y: null, x: 0, z: 0, ry: 0, st: 0, t: 0, FL: 14.8, LX: -3.02, IN: 2.2, OUT: 2.42 };
function tgW(lx, lz) { const c = Math.cos(TGX.ry), s = Math.sin(TGX.ry); return [TGX.x + lx * c + lz * s, TGX.z - lx * s + lz * c]; }
function tgPut(x, z, y, ry) { // échelle fondue dans le lot de la tour (même matière) : aucun dessin de plus
  if (!TGX.on) return; if (y == null) { TGX.want = [x, z, ry]; return; } let mat = null; MODELS.lookout3.proto.traverse(m => { if (m.isMesh && !mat) mat = m.material; }); if (!mat) return;
  ry += Math.PI / 2; Object.assign(TGX, { x, z, y, ry }); /* échelle côté crête : le sol y est plat et le balcon s'ouvre sur la ville */ const [fx, fz] = tgW(TGX.LX - 0.5, 0), y0 = GH(fx, fz) - 0.6 - y, y1 = 16.35, pos = [], nor = [], col = [];
  const box = (w, h, d, bx, by, bz, k) => { const g = new THREE.BoxGeometry(w, h, d).toNonIndexed(); g.translate(bx, by, bz); const a = g.attributes; for (let i = 0; i < a.position.count; i++) { pos.push(a.position.getX(i), a.position.getY(i), a.position.getZ(i)); nor.push(Math.round(a.normal.getX(i) * 127), Math.round(a.normal.getY(i) * 127), Math.round(a.normal.getZ(i) * 127)); col.push(0.4 * k, 0.29 * k, 0.19 * k); } };
  for (const sd of [-1, 1]) { box(0.1, y1 - y0, 0.1, TGX.LX, (y0 + y1) / 2, sd * 0.32, 0.9); for (const by of [4.1, 8.9]) box(1.1, 0.08, 0.08, TGX.LX + 0.55, by, sd * 0.32, 0.8); }
  TGX.r0 = y0 + 0.5; for (let ry_ = y0 + 0.5, i = 0; ry_ < y1 - 0.1; ry_ += 0.36, i++) box(0.06, 0.07, 0.6, TGX.LX, ry_, 0, 1.05 + (i % 3) * 0.08);
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(pos), 3)); g.setAttribute("normal", new THREE.BufferAttribute(new Int8Array(nor), 3, true)); g.setAttribute("color", new THREE.BufferAttribute(new Float32Array(col), 3)); addGeo(mat, g, x, y, z, ry); }
function tgLate() { // nouveau joueur : le lieu est construit avant l'arrivée du modèle, la tour est posée dès qu'il est là
  const w = TGX.want; if (!w || !MODELS.lookout3 || batches.size) return; TGX.want = null; tgPut(w[0], w[1], poiPut("lookout3", w[0], w[1], w[2], 1, -0.3), w[2]); if (TGX.y == null) return; flushBatches(); try { farFogAll(); } catch (e) {} try { cullChunks.big = null; } catch (e) {} const q = self.__VP && self.__VP.spots.find(o => o.id === "guet"); if (q) q.y = TGX.y + 24.5; }
function tgNear() { // 1 : au pied de l'échelle, 2 : en haut
  if (TGX.y == null || !G.onFoot || G.inside || G.entering || G.swimming) return 0; if (TGX.st) return TGX.st === 2 ? 2 : 0; const [fx, fz] = tgW(TGX.LX - 0.6, 0); return Math.hypot(G.me.x - fx, G.me.z - fz) < 2.6 && (G.me.jy || 0) < 0.1 ? 1 : 0; }
function tgBtn() { const n = tgNear(); if (!n) return !!TGX.st; const me = G.me; TGX.t = 0; TGX.x0 = me.x; TGX.z0 = me.z; me.v = 0; me.jy = 0; me.vy = 0; if (n === 1) { TGX.st = 1; TGX.y0 = GH(me.x, me.z); try { stat("tour-de-guet"); } catch (e) {} } else { TGX.st = 3; tgView(G.camView === 3); } return true; }
function tgView(fp) { G.fpv = fp; const vb = $("viewBtn"); if (vb) vb.classList.toggle("on", !!fp); G.snapCam = true; G.lookYaw = 0; G.lookPitch = 0; }
function tgLimbs(h, dt) { // mains et pieds posés sur les barreaux pendant la montée, après l'animation
  const T = TGX, u = h.userData, on = (T.st === 1 || T.st === 3) && T.cl; if (!on) { T.L = null; return; }
  if (!T.B || T.Bh !== h) { T.Bh = h; T.B = [["upperarm_l", "lowerarm_l", "hand_l", 1, 1.98, 0], ["upperarm_r", "lowerarm_r", "hand_r", -1, 1.98, 1], ["thigh_l", "calf_l", "foot_l", 1, 0.62, 1], ["thigh_r", "calf_r", "foot_r", -1, 0.62, 0]].map(a => [h.getObjectByName(a[0]), h.getObjectByName(a[1]), h.getObjectByName(a[2]), a[3], a[4], a[5]]); }
  if (!T.L) T.L = [null, null, null, null]; h.updateMatrixWorld(true); const V = GSV, fx = Math.sin(h.rotation.y), fz = Math.cos(h.rotation.y), yf = h.position.y - T.y;
  T.B.forEach((b, i) => { const [up, lo, en, sd, dy, od] = b; if (!up || !lo || !en) return; let n = Math.floor((yf + dy - T.r0) / 0.36); if (((n % 2) + 2) % 2 !== od) n--; const yt = T.r0 + n * 0.36 + (i > 1 ? 0.16 : 0.05), c = T.L[i], yv = c == null || Math.abs(yt - c) > 1.3 ? yt : c + clamp(yt - c, -dt * 11, dt * 11); T.L[i] = yv; const w = Math.min(1, Math.abs(yt - yv) * 4);
    const p = tgW(T.LX - (i > 1 ? 0.16 : 0.07) - w * 0.1, 0), S = up.getWorldPosition(V.a), la = lo.getWorldPosition(V.t).distanceTo(S), lb = en.getWorldPosition(V.e).distanceTo(V.t), X = V.t.set(p[0] + fz * sd * 0.2, T.y + yv, p[1] - fx * sd * 0.2), D = V.d.copy(X).sub(S); let L = D.length(); const mx = (la + lb) * 0.985; if (L > mx) { D.multiplyScalar(mx / L); L = mx; } X.copy(S).add(D); D.normalize();
    const ca = clamp((la * la + L * L - lb * lb) / (2 * la * L), -1, 1), sa = Math.sqrt(1 - ca * ca), Q = i > 1 ? V.p.set(fx + fz * sd * 0.35, 0.25, fz - fx * sd * 0.35) : V.p.set(fz * sd - fx * 0.2, -0.9, -fx * sd - fz * 0.2); Q.addScaledVector(D, -Q.dot(D)).normalize(); const E = V.e.copy(S).addScaledVector(D, la * ca).addScaledVector(Q, la * sa);
    const aim = (o, ch, from, to) => { const q = o.parent.getWorldQuaternion(V.q).invert(), dir = V.n.copy(to).sub(from).normalize().applyQuaternion(q), ax = V.f.copy(ch.position).normalize().applyQuaternion(o.quaternion); V.r.setFromUnitVectors(ax, dir).multiply(o.quaternion); o.quaternion.copy(V.r); o.updateMatrixWorld(true); };
    aim(up, lo, S, E); aim(lo, en, lo.getWorldPosition(V.a), X); }); }
function tgOff() { TGX.cl = false;  if (TGX.st === 2) tgView(G.camView === 3); TGX.st = 0; G.me.lvl = null; }
function tgTick(dt) {
  if (!TGX.st) return false; const me = G.me, T = TGX, top = T.y + T.FL; if (G.inside || G.swimming || Math.hypot(me.x - T.x, me.z - T.z) > 7) { tgOff(); return false; }
  const hIn = Math.atan2(Math.cos(T.ry), -Math.sin(T.ry)), [fx, fz] = tgW(T.LX - 0.42, 0), [bx, bz] = tgW(-2.4, 0), gy = GH(fx, fz), H = top - gy, sp = 4.2, tc = H / sp, turn = (h, k) => { let d = h - me.h; d = Math.atan2(Math.sin(d), Math.cos(d)); me.h += d * Math.min(1, dt * k); };
  let y = me.lvl == null ? T.y0 : me.lvl, an = 0; G.sprint = G.sprintMax = false; me.jy = 0; T.t += dt;
  if (T.st === 1) { const t = T.t, a = 0.45; turn(hIn, 12);
    if (t < a) { const k = t / a; me.x = T.x0 + (fx - T.x0) * k; me.z = T.z0 + (fz - T.z0) * k; y = GH(me.x, me.z); an = 3; }
    else if (t < a + tc) { me.x = fx; me.z = fz; y = gy + (t - a) * sp + Math.sin((t - a) * 14) * 0.05; an = -1; }
    else { const k = Math.min(1, (t - a - tc) / 0.6); me.x = fx + (bx - fx) * k; me.z = fz + (bz - fz) * k; y = top + Math.sin(k * Math.PI) * 0.75; an = 2; if (k >= 1) { y = top; T.st = 2; me.h = hIn + Math.PI; tgView(true); } } }
  else if (T.st === 3) { // il fait le tour du balcon jusqu'à l'échelle, puis descend
    const c = Math.cos(T.ry), s = Math.sin(T.ry), dx = me.x - T.x, dz = me.z - T.z, lx = dx * c - dz * s, lz = dx * s + dz * c;
    if (!T.go) { const a = Math.atan2(lz, -lx); if (Math.abs(a) > 0.12) { const n = a - Math.sign(a) * Math.min(Math.abs(a), dt * 1.9), cx = -Math.cos(n), cz = Math.sin(n), q = 2.4 / Math.max(Math.abs(cx), Math.abs(cz)); const w = tgW(cx * q, cz * q); turn(Math.atan2(w[0] - me.x, w[1] - me.z), 12); me.x = w[0]; me.z = w[1]; y = top; an = 4; } else { T.go = T.t; T.x0 = me.x; T.z0 = me.z; } }
    if (T.go) { const t = T.t - T.go, k = Math.min(1, t / 0.6); turn(hIn, 12); if (k < 1) { me.x = T.x0 + (fx - T.x0) * k; me.z = T.z0 + (fz - T.z0) * k; y = top + Math.sin(k * Math.PI) * 0.75; an = 2; } else { me.x = fx; me.z = fz; y = top - (t - 0.6) * sp * 1.25; an = -1; if (y <= gy) { T.go = 0; tgOff(); const w = tgW(T.LX - 1.1, 0); me.x = w[0]; me.z = w[1]; me.h = hIn + Math.PI; G.snapCam = true; return false; } } } }
  else { const inp = input(); T.go = 0; G.fpv = true; /* en vue extérieure la caméra passerait dans la cabine */ me.turn = (me.turn || 0) + (inp.side - (me.turn || 0)) * Math.min(1, dt * 11); me.h -= me.turn * 2.6 * dt; const v = me.v = inp.fwd > 0.05 ? 1 + inp.fwd * 2.2 : inp.fwd < -0.05 ? -1.6 : 0, c = Math.cos(T.ry), s = Math.sin(T.ry), dx = me.x + Math.sin(me.h) * v * dt - T.x, dz = me.z + Math.cos(me.h) * v * dt - T.z;
    let lx = clamp(dx * c - dz * s, -T.OUT, T.OUT), lz = clamp(dx * s + dz * c, -T.OUT, T.OUT); if (Math.abs(lx) < T.IN && Math.abs(lz) < T.IN) { if (Math.abs(lx) > Math.abs(lz)) lx = Math.sign(lx) * T.IN; else lz = (lz < 0 ? -1 : 1) * T.IN; } // entre la cabine et la rambarde
    [me.x, me.z] = tgW(lx, lz); y = top; an = Math.abs(v); }
  me.lvl = y; me.speed = an > 0 ? an : 0; if (T.st !== 2) me.v = 0;
  if (meMesh) { meMesh.position.set(me.x, y + 0.25, me.z); meMesh.rotation.set(0, me.h, 0, "YXZ"); T.cl = an < 0; animHuman(meMesh, Math.max(0, an), dt); }
  return true; }
function lvlGH(x, z, lvl) { if (lvl == null) return GH(x, z); if (TGX.st && G.onFoot && lvl === G.me.lvl) return Math.hypot(x - TGX.x, z - TGX.z) < 4.6 ? lvl : GH(x, z);''')
rep('poiPut("lookout3", bx, bz, 0.3, 1, -0.3); poiLabel("Tour de guet", "#ffb24a", bx, bh + 24, bz); vpReg({ id: "guet", n: "Tour de guet · Les Hauts de Pins", x: bx, z: bz, y: bh + 19.5, r: 7 });',
    'tgPut(bx, bz, poiPut("lookout3", bx, bz, 0.3, 1, -0.3), 0.3); poiLabel("Tour de guet", "#ffb24a", bx, bh + 24, bz); vpReg({ id: "guet", n: "Tour de guet · Les Hauts de Pins", x: bx, z: bz, y: bh + (TGX.y != null ? 24.5 : 19.5), r: 7 });')
rep('for (const o of V.spots) { const d = Math.hypot(px - o.x, pz - o.z);', 'for (const o of V.spots) { if (o.id === "guet" && TGX.y != null && TGX.st !== 2) { if (Math.hypot(px - o.x, pz - o.z) > 15) V.away[o.id] = 1; continue; } /* tour de guet : le tour d\'horizon se gagne en haut */ const d = Math.hypot(px - o.x, pz - o.z);')
rep('if ((V.ck -= dt) > 0) return false; V.ck = 0.5;', 'if ((V.ck -= dt) > 0) return false; V.ck = 0.5; if (TGX.want) tgLate();')
rep('if (g === meMesh) { jumpPose(g, dt); legTuck(g); }', 'if (g === meMesh) { jumpPose(g, dt); legTuck(g); if (TGX.st) try { tgLimbs(g, dt); } catch (e) {} }')
rep('V.a0 = Math.atan2(o.x - camera.position.x, o.z - camera.position.z);', 'V.a0 = Math.atan2(o.x - camera.position.x, o.z - camera.position.z); if (o.id === "guet" && TGX.st === 2) { const w = tgW(-7, 0); V.p0.set(w[0], TGX.y + 17, w[1]); V.a0 = Math.atan2(-Math.cos(TGX.ry), Math.sin(TGX.ry)); } /* le tour d\'horizon part au-dessus du vide, face à la ville, sans traverser la cabine */')
rep('function jump() { if (G.saut) return;', 'function jump() { if (G.saut || TGX.st) return;')
rep('  if (G.saut && gstMe(dt)) return;\n  const me = G.me, inp = input();', '  if (G.saut && gstMe(dt)) return; if (TGX.st && tgTick(dt)) return;\n  const me = G.me, inp = input();')
rep('function toggleCar() {\n', 'function toggleCar() {\n  if (TGX.y != null && G.mode === "play" && tgBtn()) return;\n')
rep('  const near = G.onFoot ? nearestRide() : null;\n  $("exitBtn").textContent = !G.onFoot ?', '  const tgn = tgNear(), near = tgn ? { own: true } : G.onFoot && !TGX.st ? nearestRide() : null;\n  $("exitBtn").textContent = tgn ? (tgn === 1 ? "GRIMPER" : "REDESCENDRE") : !G.onFoot ?')
open(p, "w", encoding="utf-8").write(s); print("posé")
