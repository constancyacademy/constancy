#!/usr/bin/env python3
"""• Développeur · Multijoueur, 27.12.2026 · CHOC1, une voiture percutée réagit pour de vrai.
Thomas, 27.12 à 17h53 : Chocs plus réalistes, les voitures touchées se déplacent, ripent, font parfois des tonneaux, sans violence envers les personnes.
· Choc à plus de 20 km/h contre une voiture qui circule (ville, ponts, routes) : elle part dans le sens du choc, ripe, pivote selon l'endroit touché, rebondit sur les murs, pousse la voiture suivante. Sur la neige, elle glisse plus loin.
· Choc fort sur le côté (70 km/h et plus) : environ une fois sur quatre, elle fait un ou deux tonneaux et retombe sur ses roues.
· Tôle froissée du côté touché, éclats et bruit déjà en place. Puis elle regagne sa voie toute seule : la rue n'est jamais bouchée.
· Personne n'est touché : elle s'arrête devant les passants, les joggeurs et le joueur à pied. Aucun conducteur éjecté.
Vitesse perdue par le joueur : inchangée. Voitures garées et voiture de police à l'arrêt : inchangées.
?choc1=0 pour revenir. Usage : python3 tools/patch_v310_325_choc1.py index.html · rejouable, après patch_v310_325_envers.py."""
MARQUE = "const CHO1 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function updateWorldLife(dt) {", """/* V310.325 · CHOC1 : une voiture percutée part, ripe, pivote, parfois en tonneau, puis regagne sa voie · ?choc1=0, essai ?choc1=1 (tonneau à chaque choc fort) */
const CHO1 = { on: !/[?&]choc1=0\\b/.test(location.search), force: /[?&]choc1=1\\b/.test(location.search), L: [], bos: [], n: 0, ton: 0 };
/* où est la voiture sur sa route (ponts et routes hors ville) : point le plus proche de l'axe */
function cho1Axe(q, x, z) { const P = q.pts, n = P.length - 1; let b = 1e12, r = null; for (let i = 0; i < n; i++) { const A = P[i], B = P[i + 1], dx = B[0] - A[0], dz = B[1] - A[1], l = dx * dx + dz * dz || 1, t = clamp(((x - A[0]) * dx + (z - A[1]) * dz) / l, 0, 1), px = A[0] + dx * t, pz = A[1] + dz * t, d = (px - x) ** 2 + (pz - z) ** 2; if (d < b) { b = d; r = { i, t, x: px, z: pz, y: q.y(i, t), sl: (q.y(i, 1) - q.y(i, 0)) / Math.sqrt(l), h: Math.atan2(dx, dz), l: Math.sqrt(l), d: Math.sqrt(d) }; } } return r; }
function cho1Route(o, type) { if (type === "ville") return null; if (type === "route") { const Q = o.Q; return { pts: Q.P, y: (i, t) => Q.h[i] + (Q.h[i + 1] - Q.h[i]) * t + 0.05, w: Q.w, pont: i => !!Q.deck[i] }; } const S = o.D.S; return { pts: S, y: (i, t) => S[i][2] + (S[i + 1][2] - S[i][2]) * t + 0.12, w: Math.abs(o.lane) / 0.22, pont: () => true }; }
/* la voiture percutée à cet endroit, si elle circule */
function cho1Qui(x, z) { const g = a => a && !a.frozen && !a.gone && !a.racer; let a = traffic.find(o => o.x === x && o.z === z && o.mesh); if (a) return g(a) && !(a.txStop > 0) ? [a, a.mesh, "ville"] : null; const m = c => c.m.position.x === x && c.m.position.z === z && c.m.visible; a = DK.cars.find(m); if (a) return g(a) ? [a, a.m, "pont"] : null; a = (RDX.cars || []).find(m); return a && g(a) ? [a, a.m, "route"] : null; }
/* choc : vitesse (vx, vz) de ce qui arrive, au point (px, pz) */
function cho1Tape(o, m, type, vx, vz, px, pz, k) { let q = o.chk; const neuf = !q;
  if (neuf) { if (CHO1.L.length >= (PHONE ? 3 : 5)) return false; const h = m.rotation.y, sp = type === "ville" ? (o.vEff == null ? o.speed : o.vEff) || 0 : o.hold ? 0 : type === "route" ? o.sp : o.sp * 26, d = carHalf(m); q = o.chk = { o, m, type, x: m.position.x, z: m.position.z, h, vx: Math.sin(h) * sp, vz: Math.cos(h) * sp, w: 0, t: 0, ph: 1, re: 0, r: 0, tn: 0, hw: d[0], hl: d[1], R: null }; q.R = cho1Route(o, type); CHO1.L.push(q); CHO1.n++; }
  if (q.ph === 2) { q.ph = 1; q.re = 0; q.t = 0; }
  const cx = q.x - px, cz = q.z - pz, cl = Math.hypot(cx, cz) || 1, vl = Math.hypot(vx, vz) || 1; let dx = vx / vl * 0.7 + cx / cl * 0.3, dz = vz / vl * 0.7 + cz / cl * 0.3; const dl = Math.hypot(dx, dz) || 1; dx /= dl; dz /= dl;
  const J = Math.min(16, Math.max(2, (vx - q.vx) * dx + (vz - q.vz) * dz) * (o.bus || q.hl > 4 ? 0.16 : 0.42)); q.vx += dx * J; q.vz += dz * J; const vm = Math.hypot(q.vx, q.vz); if (vm > 17) { q.vx *= 17 / vm; q.vz *= 17 / vm; }
  const rx = clamp(-cx, -2.2, 2.2), rz = clamp(-cz, -2.2, 2.2); q.w = clamp(q.w + (rz * dx - rx * dz) * J / 2.5, -4.2, 4.2); if (J > 5 && Math.abs(q.w) < 0.7) q.w = (Math.sign(q.w) || (Math.random() < 0.5 ? -1 : 1)) * (0.8 + Math.random() * 0.6); /* elle ripe toujours un peu */
  const lat = dx * Math.cos(q.h) - dz * Math.sin(q.h); /* + : poussée vers le flanc +x */
  if (!q.tn && !o.bus && q.hl < 3.2 && Math.abs(lat) * J > 8 && vl > 19 && (CHO1.force || Math.random() < 0.25)) { q.tn = J > 13 ? 2 : 1; q.rs = -Math.sign(lat); q.rt = 0; q.rk = 0; CHO1.ton++; }
  const lz = (rx * Math.sin(q.h) + rz * Math.cos(q.h)), lx = rx * Math.cos(q.h) - rz * Math.sin(q.h); q.bos = [lz >= 0 ? 1 : -1, clamp(lx / 0.9, -0.95, 0.95), Math.random(), clamp(k, 0.4, 1)]; q.bt = 2; return true; }
/* le joueur vient de percuter la voiture posée en (x, z) */
function cho1Choc(x, z, v0) { if (!CHO1.on || G.onFoot) return false; const a = cho1Qui(x, z), c = G.car; if (!a) return false; const sg = Math.sign(v0) || 1, h = c.vh == null ? c.h : c.vh, fx = Math.sin(h) * sg, fz = Math.cos(h) * sg, av = Math.abs(v0); return cho1Tape(a[0], a[1], a[2], fx * av, fz * av, c.x + fx * 2.1, c.z + fz * 2.1, av / 28); }
function cho1Fin(q) { q.o.chk = null; const i = CHO1.L.indexOf(q); if (i >= 0) CHO1.L.splice(i, 1); }
/* place dans sa voie un peu plus loin : [x, z, cap, y, suite] */
function cho1Voie(q) { const o = q.o; if (q.type === "ville") { if (!o.to) { o.to = pick(nb(o.from)); o.nextTo = null; } const ax = rc(o.from[0]), az = rc(o.from[1]), dx = rc(o.to[0]) - ax, dz = rc(o.to[1]) - az, L = Math.hypot(dx, dz) || 1, ux = dx / L, uz = dz / L, t = clamp(((q.x - ax) * ux + (q.z - az) * uz + 13) / L, 0.2, 0.8); return [ax + dx * t - uz * o.lane, az + dz * t + ux * o.lane, Math.atan2(dx, dz), 0, () => { o.x = q.x; o.z = q.z; o.h = q.h; o.t = t; o.turnIn = null; o.nextTo = null; o.sig = o.sigOut = 0; o.speed = 4; o.vEff = 4; }]; }
  const P = q.R.pts, dir = q.type === "route" ? o.dir : o.lane > 0 ? 1 : -1, a = cho1Axe(q.R.pts ? q.R : null, q.x, q.z); let i = a.i, r = a.t * a.l + dir * 13; const lg = j => Math.hypot(P[j + 1][0] - P[j][0], P[j + 1][1] - P[j][1]) || 1; while (r < 0 && i > 0) { i--; r += lg(i); } while (r > lg(i) && i < P.length - 2) { r -= lg(i); i++; } const t = clamp(r / lg(i), 0, 1), A = P[i], B = P[i + 1], h = Math.atan2(B[0] - A[0], B[1] - A[1]), off = (q.type === "route" ? o.Q.w / 4 : Math.abs(o.lane)) * dir * DROITE;
  return [A[0] + (B[0] - A[0]) * t - Math.cos(h) * off, A[1] + (B[1] - A[1]) * t + Math.sin(h) * off, h + (dir < 0 ? Math.PI : 0), 0, () => { if (q.type === "route") { o.u = i + t; o.dm = 0; } else { const S = P; o.u = (S[i][3] + (S[i + 1][3] - S[i][3]) * t) / S[S.length - 1][3]; o.lv = o.lane; o.yw = q.h; } }]; }
function cho1Tick(dt) { if (!CHO1.L.length && !CHO1.bos.length) return; dt = Math.min(dt, 0.05);
  const me = G.onFoot ? G.me : G.car, glisse = 1 - 0.25 * (SNOW.k || 0);
  for (const q of CHO1.L.slice()) { const o = q.o, m = q.m; q.t += dt;
    if (o.frozen || o.gone) { m.rotation.z = 0; cho1Fin(q); continue; }
    if (q.bt > 0 && --q.bt === 0) { try { const old = CHO1.bos.find(b => b.m === m); if (old) { old.L.push(q.bos); if (old.L.length > 3) old.L.shift(); dmgBuild(m, old.L); } else { CHO1.bos.push({ m, L: [q.bos] }); dmgBuild(m, [q.bos]); } } catch (e) {} }
    if (q.ph === 1) { const fx = Math.sin(q.h), fz = Math.cos(q.h); let vl = q.vx * fx + q.vz * fz, vs = q.vx * fz - q.vz * fx; /* long, côté */ const rl = q.tn && q.rt < 1 ? 5 : 9, rs = q.tn && q.rt < 1 ? 5 : 9.5;
      vl -= Math.sign(vl) * Math.min(Math.abs(vl), rl * glisse * dt); vs -= Math.sign(vs) * Math.min(Math.abs(vs), rs * glisse * dt); q.vx = vl * fx + vs * fz; q.vz = vl * fz - vs * fx; q.w *= Math.exp(-1.3 * dt); q.h += q.w * dt; const v = Math.hypot(q.vx, q.vz);
      let nx = q.x + q.vx * dt, nz = q.z + q.vz * dt;
      /* personne n'est touché : elle s'arrête avant */
      if (v > 0.3) { const ax = nx + q.vx / v * 1.6, az = nz + q.vz / v * 1.6, pr = (x, z) => (x - ax) ** 2 + (z - az) ** 2 < 6.8; if ((G.onFoot && pr(G.me.x, G.me.z)) || peds.some(p => p.mesh.visible && pr(p.mesh.position.x, p.mesh.position.z)) || joggers.some(p => p.mesh.visible && pr(p.mesh.position.x, p.mesh.position.z))) { q.vx = q.vz = 0; q.w = 0; nx = q.x; nz = q.z; } }
      if (q.type === "ville") { const t = { x: nx, z: nz }; if (collideBlocks(t, 1.5) | collideProps(t, 1.25)) { let ux = t.x - nx, uz = t.z - nz; const ul = Math.hypot(ux, uz); if (ul > 1e-4) { ux /= ul; uz /= ul; const vn = q.vx * ux + q.vz * uz; if (vn < 0) { q.vx -= 1.3 * vn * ux; q.vz -= 1.3 * vn * uz; q.w *= 0.5; if (vn < -5) { try { crash(Math.min(0.5, -vn / 26)); } catch (e) {} } } } nx = t.x; nz = t.z; } if (isWater(nx, nz)) { nx = q.x; nz = q.z; q.vx = q.vz = 0; } }
      else { const a = cho1Axe(q.R, nx, nz), lim = q.R.w / 2 - 1.2 + (q.R.pont(a.i) ? 0 : 2.5); if (a.d > lim) { const ux = (a.x - nx) / a.d, uz = (a.z - nz) / a.d, vn = q.vx * ux + q.vz * uz; nx = a.x - ux * lim; nz = a.z - uz * lim; if (vn < 0) { q.vx -= 1.3 * vn * ux; q.vz -= 1.3 * vn * uz; q.w *= 0.6; if (vn < -5) { try { clang(Math.min(1, -vn / 20)); } catch (e) {} } } } }
      /* carambolage */
      if (v > 5) for (const b of traffic) { if (b === o || b.chk || b.frozen || b.gone || b.racer || !b.mesh || !b.mesh.visible || q.type !== "ville") continue; const ex = b.x - nx, ez = b.z - nz; if (ex * ex + ez * ez > 9.6 || ex * q.vx + ez * q.vz < 0) continue; if (cho1Tape(b, b.mesh, "ville", q.vx, q.vz, nx + ex * 0.5, nz + ez * 0.5, v / 30)) { try { crash(Math.min(0.6, v / 24)); } catch (e) {} } q.vx *= 0.45; q.vz *= 0.45; break; }
      q.x = nx; q.z = nz;
      if (q.tn && q.rt < 1) { q.rt = Math.min(1, q.rt + dt / (0.55 + 0.45 * q.tn)); const u = q.rt; q.r = q.rs * Math.PI * 2 * q.tn * (1 - Math.pow(1 - u, 1.6)); const k = Math.floor(Math.abs(q.r) / Math.PI); if (k > q.rk) { q.rk = k; try { crash(0.4); } catch (e) {} } if (u >= 1) q.r = 0; }
      if (v < 0.5 && Math.abs(q.w) < 0.25 && !(q.tn && q.rt < 1)) q.re += dt; if (q.re > 0.7 || q.t > 5) { q.ph = 2; q.r = 0; const V = cho1Voie(q), D = Math.hypot(V[0] - q.x, V[1] - q.z); q.V = V; q.a = [q.x, q.z, q.h]; q.D = D; q.u = 0; q.du = clamp(D / 6, 1.3, 3.5); } }
    else { /* elle repart et reprend sa voie */ const ex = me.x - q.x, ez = me.z - q.z, dv = ex * Math.sin(q.h) + ez * Math.cos(q.h), dc = Math.abs(ex * Math.cos(q.h) - ez * Math.sin(q.h)); if (!(dv > 0 && dv < 6.5 && dc < 2.6)) q.u = Math.min(1, q.u + dt / q.du);
      const u = q.u * q.u * (2 - q.u), T = Math.min(14, q.D * 1.1), [x0, z0, h0] = q.a, [x1, z1, h1] = q.V, b0 = 2 * u ** 3 - 3 * u * u + 1, b1 = u ** 3 - 2 * u * u + u, b2 = -2 * u ** 3 + 3 * u * u, b3 = u ** 3 - u * u; let x = b0 * x0 + b1 * T * Math.sin(h0) + b2 * x1 + b3 * T * Math.sin(h1), z = b0 * z0 + b1 * T * Math.cos(h0) + b2 * z1 + b3 * T * Math.cos(h1); if (q.type === "ville" && q.u < 0.95) { const e = { x, z }; collideProps(e, 1.05); x = e.x; z = e.z; } /* contourne arbres et poteaux */
      const mx = x - q.x, mz = z - q.z, ml = Math.hypot(mx, mz);
      if (ml > 0.004) { let dh = Math.atan2(mx, mz) - q.h; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); q.h += dh * Math.min(1, dt * 7); if (m.visible) spinWheels(m, ml / dt, clamp(dh * 1.6, -0.5, 0.5), dt); } q.x = x; q.z = z;
      if (q.u >= 1) { let dh = h1 - q.h; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); q.h += dh * Math.min(1, dt * 7); if (Math.abs(dh) < 0.12) { m.rotation.z = 0; q.V[4](); cho1Fin(q); continue; } } }
    /* dessin */
    let y = 0, sl = 0; if (q.R) { const a = cho1Axe(q.R, q.x, q.z); y = a.y; sl = a.sl * Math.cos(q.h - a.h); if (!q.R.pont(a.i) && a.d > q.R.w / 2) y = Math.min(y, GH(q.x, q.z) + 0.05); }
    const cy = 0.72, W = q.hw * 0.95, H = 0.7, sr = Math.sin(q.r), cr = Math.cos(q.r), hop = q.tn && q.rt < 1 ? 0.55 * Math.sin(Math.PI * q.rt) : 0, Y = q.r ? Math.abs(sr) * W + Math.abs(cr) * H + hop - H + cy : cy, ch = Math.cos(q.h), sh = Math.sin(q.h), roulis = q.ph === 1 && !q.r ? clamp((q.vx * ch - q.vz * sh) * 0.008, -0.09, 0.09) : 0;
    m.rotation.order = "YXZ"; m.position.set(q.x + ch * cy * sr, y + Y - cy * cr, q.z - sh * cy * sr); m.rotation.set(-Math.atan(sl), q.h, q.r + roulis);
    if (q.type === "ville") { o.x = q.x; o.z = q.z; o.h = q.h; o.speed = q.ph === 2 ? 4 : 0; o.vEff = o.speed; o.dh = 0; }
    /* toujours solide pour le joueur */
    if (G.mode === "play" && !G.inside && Math.abs(me.x - q.x) < 9 && Math.abs(me.z - q.z) < 9 && (q.type === "ville" || Math.abs(y - (G.onFoot ? GH(me.x, me.z) : G.car.jy || 0)) < 2.4)) { if (!G.onFoot && carMesh) { if (q.t > 0.12) { const px = m.position.x, pz = m.position.z; carBump(q.type === "ville" ? o.x : px, q.type === "ville" ? o.z : pz, q.h, q.hw, q.hl, 1.15); } } else if (G.onFoot && !G.entering) pushRect(G.me, q.x, q.z, q.h, q.hw, q.hl, 0.45); }
    if (Math.hypot(me.x - q.x, me.z - q.z) > 260) { m.rotation.z = 0; if (q.ph === 1) q.V = cho1Voie(q); q.x = q.V[0]; q.z = q.V[1]; q.h = q.V[2]; q.V[4](); cho1Fin(q); } }
  /* tôle remise à neuf loin des yeux, ou la plus ancienne quand il y en a trop */
  for (let i = CHO1.bos.length - 1; i >= 0; i--) { const b = CHO1.bos[i], p = b.m.position; if (!b.m.visible || (p.x - me.x) ** 2 + (p.z - me.z) ** 2 > 28000 || i < CHO1.bos.length - (PHONE ? 3 : 6)) { if (CHO1.L.some(q => q.m === b.m)) continue; dmgRestore(b.m); CHO1.bos.splice(i, 1); } } }
function updateWorldLife(dt) {""")
rep("  traffic.forEach(a => {\n    // s'arrête si le joueur est juste devant", "  cho1Tick(dt);\n  traffic.forEach(a => {\n    // s'arrête si le joueur est juste devant")
rep("    if (a.frozen) return;\n    // distance de sécurité", "    if (a.frozen || a.chk) return;\n    // distance de sécurité")
rep("RDX.cars.forEach(c => { if (c.frozen) return; const P = c.Q.P", "RDX.cars.forEach(c => { if (c.frozen || c.chk) return; const P = c.Q.P")
rep("if (!DK.near || c.frozen) return; /* V310.71", "if (!DK.near || c.frozen || c.chk) return; /* V310.71")
rep("    const a = traffic.find(o => o.x === x && o.z === z && o.mesh); if (a && !a.racer && !a.frozen) {", "    if (cho1Choc(x, z, v0)) { if (k > 0.3) setTimeout(() => { try { horn(0.09); } catch (e) {} }, 700); return hit; }\n    const a = traffic.find(o => o.x === x && o.z === z && o.mesh); if (a && !a.racer && !a.frozen) {")
rep("function dmgBuild(m) { dmgRestore(m); const L = (P.dmgs && P.dmgs[P.car]) || [];", "function dmgBuild(m, L2) { dmgRestore(m); const L = L2 || (P.dmgs && P.dmgs[P.car]) || [];")

open(f, "w", encoding="utf-8").write(s)
print("choc1 posé")
