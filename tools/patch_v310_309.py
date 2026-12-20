# V310.309 · refus de Thomas (20.12 16h09) : sol qui bugue (départ, parachute, turbo, conduite longue), voiture bloquée, neige au sol + glisse, 60 i/s
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# 1 · SOL : les dalles de terrain à plus de 900 m du départ attendaient la fin du chargement complet (parfois plusieurs minutes),
#     on voyait la mer (plate, bleu-vert sombre) à leur place. Elles se construisent maintenant par petits morceaux à chaque image,
#     la plus proche de la caméra d'abord, dès l'entrée, et celles du rêve sont faites pendant le chargement.
rep('function contTile0(X, Zt, TS, SEG) {\n  let any = false;',
    'function contTile0(X, Zt, TS, SEG) { const g = contTileG(X, Zt, TS, SEG); while (!g.next().done); }\n'
    'function* contTileG(X, Zt, TS, SEG) { /* V310.309 : même calcul, découpé pour ne jamais bloquer une image */\n  let any = false;')
rep('const st = TS / SEG, n1 = SEG + 3, hg = new Float32Array(n1 * n1); for (let j = 0; j < n1; j++) for (let i = 0; i < n1; i++) hg[j * n1 + i] = landH(X + (i - 1) * st, Zt + (j - 1) * st);',
    'const st = TS / SEG, n1 = SEG + 3, hg = new Float32Array(n1 * n1); for (let j = 0; j < n1; j++) { for (let i = 0; i < n1; i++) hg[j * n1 + i] = landH(X + (i - 1) * st, Zt + (j - 1) * st); if ((j & 3) === 3) yield; }')
rep('if (RDX.ready) for (let j = 0; j < n1; j++) for (let i = 0; i < n1; i++) { const q = roadNear(X + (i - 1) * st, Zt + (j - 1) * st); if (!q) continue; const lim = q.h - 0.12 + Math.max(0, q.d - 1.5) * 0.55, k = j * n1 + i; if (hg[k] > lim) hg[k] = lim; }',
    'if (RDX.ready) for (let j = 0; j < n1; j++) { for (let i = 0; i < n1; i++) { const q = roadNear(X + (i - 1) * st, Zt + (j - 1) * st); if (!q) continue; const lim = q.h - 0.12 + Math.max(0, q.d - 1.5) * 0.55, k = j * n1 + i; if (hg[k] > lim) hg[k] = lim; } if ((j & 7) === 7) yield; }')
rep('for (let k = 0; k < pos.count; k++) { const ix = k % (SEG + 1), iy = (k / (SEG + 1)) | 0, x = X + ix * st, z = Zt + iy * st, g = (iy + 1) * n1 + ix + 1, h = hg[g]; pos.setZ(k, h);',
    'for (let k = 0; k < pos.count; k++) { if ((k & 255) === 255) yield; const ix = k % (SEG + 1), iy = (k / (SEG + 1)) | 0, x = X + ix * st, z = Zt + iy * st, g = (iy + 1) * n1 + ix + 1, h = hg[g]; pos.setZ(k, h);')
# dalles du rêve (départ vers -110, -1010, puis l'autoroute jusqu'à la ville) : construites au chargement
rep('const contTile = (X, Zt, TS, SEG) => { if (CGL.on && Math.hypot(Math.max(0, Math.abs(X + TS / 2) - TS / 2), Math.max(0, Math.abs(Zt + TS / 2) - TS / 2)) > 900) {',
    'const rD = (X, Zt, TS, px, pz) => Math.hypot(Math.max(0, Math.abs(px - X - TS / 2) - TS / 2), Math.max(0, Math.abs(pz - Zt - TS / 2) - TS / 2)); const contTile = (X, Zt, TS, SEG) => { if (CGL.on && rD(X, Zt, TS, 0, 0) > 900 && rD(X, Zt, TS, -110, -1010) > 560 && !(Math.abs(X + TS / 2 - HW.x) < TS / 2 + 420 && Zt + TS > -1500 && Zt < -400)) { /* V310.309 : sauf autour du rêve */')
# l'ancien constructeur (après le chargement complet) est remplacé par ctbTick
rep('setTimeout(tl, 400); }); }', '/* V310.309 : dalles construites par ctbTick dès l\'entrée */ void tl; }); }')
i = s.index('function contTile0(X, Zt, TS, SEG) {')
s = s[:i] + r'''/* V310.309 · constructeur de dalles : chaque image, quelques millisecondes, la dalle manquante la plus proche de la caméra (ou de la voiture et de ce qu'elle a devant elle) d'abord */
const CTB = { g: null, t: null, n: 0, ms: 0 };
function ctbPick() { const L = CGL.tiles; if (!L.length) return null; const P = []; try { if (camera) P.push([camera.position.x, camera.position.z, 1]); const o = target(); if (o) { P.push([o.x, o.z, 0.8]); const v = (G.car && G.car.v) || 0, h = (G.car && G.car.h) || 0; if (Math.abs(v) > 3) P.push([o.x + Math.sin(h) * v * 4, o.z + Math.cos(h) * v * 4, 0.9]); } } catch (e) {} if (!P.length) P.push([0, 0, 1]);
  let bi = 0, bd = 1e18; L.forEach((q, i) => { const cx = q[0] + q[2] / 2, cz = q[1] + q[2] / 2; for (const p of P) { const d = Math.hypot(Math.max(0, Math.abs(p[0] - cx) - q[2] / 2), Math.max(0, Math.abs(p[1] - cz) - q[2] / 2)) * p[2]; if (d < bd) { bd = d; bi = i; } } }); CTB.d = bd; return L.splice(bi, 1)[0]; }
function ctbTick() { requestAnimationFrame(ctbTick); if (CONT.q || (!CTB.g && !CGL.tiles.length)) return; const t0 = performance.now(), busy = G.mode === "play" || (typeof DREAM !== "undefined" && DREAM.on), bud = !busy ? 9 : CTB.d < 150 ? 7 : 2.6;
  while (performance.now() - t0 < bud) { if (!CTB.g) { const t = ctbPick(); if (!t) break; CTB.t = t; CTB.g = contTileG(t[0], t[1], t[2], t[3]); }
    let r; try { r = CTB.g.next(); } catch (e) { console.warn("dalle", e); r = { done: true }; } if (r.done) { const t = CTB.t; CTB.g = null; CTB.n++; CONT_PEND.delete(contKey(t[0] + t[2] / 2, t[1] + t[2] / 2)); try { cullChunks.big = null; } catch (e) {} GRS.cx = 1e9; GFIELD.cx = 1e9; GFIELD.cool = 0; GFIELD.fx = 1e9; if (!CGL.tiles.length) { window.__cgTiles = 1; break; } } }
  CTB.ms += performance.now() - t0; }
requestAnimationFrame(ctbTick);
''' + s[i:]

# 2 · VITESSE : à la souris (« clique et glisse ») et au doigt, glisser vers le haut, même en diagonale pour tourner, donne les pleins gaz
#     (avant : 31 px vers le haut = 52 % des gaz = voiture plafonnée à 75 km/h)
rep('if (G.joy) { fwd = -G.joy.y; side = G.joy.x; joyBrake = Math.hypot(G.joy.x, G.joy.y) < 0.2; if (Math.abs(fwd) < 0.12) fwd = 0;',
    'if (G.joy) { fwd = -G.joy.y; side = G.joy.x; joyBrake = Math.hypot(G.joy.x, G.joy.y) < 0.2; if (Math.abs(fwd) < 0.12) fwd = 0; else if (fwd > 0 && !G.onFoot) { const r = Math.hypot(G.joy.x, G.joy.y); if (fwd / r > 0.12) fwd = clamp((r - 0.15) / 0.2, 0.35, 1); } /* V310.309 : pleins gaz dès que le curseur monte un peu, même en tournant */')
# 3 · NEIGE AU SOL (Thomas 20.12 : « pourquoi la map n'est pas blanche ? pourquoi ça glisse pas ? ») : ville et terres blanches du 20/12 au 6/1, la voiture glisse
rep('ok: /[?&]neige=1/.test(location.search) };', 'ok: !/[?&]neige=0/.test(location.search) }; /* V310.309 : neige au sol pour la sortie de Noël (Thomas 20.12 16h09) */')
rep('const sp = Math.abs(c.v), grip = 2.85 * (1 - 0.38 * Math.min(1, sp / 55)) * (WX.wet > 0.5 ? 0.9 : 1);\n  c.h -= c.s * grip * dt * clamp(c.v / 7, -1, 1);\n  const wx0 = c.x, wz0 = c.z; c.x += Math.sin(c.h) * c.v * dt; c.z += Math.cos(c.h) * c.v * dt;',
    'const sp = Math.abs(c.v), grip = 2.85 * (1 - 0.38 * Math.min(1, sp / 55)) * (WX.wet > 0.5 ? 0.9 : 1);\n  c.h -= c.s * grip * dt * clamp(c.v / 7, -1, 1);\n'
    '  /* V310.309 · GLISSE SUR LA NEIGE : la voiture va où elle allait avant de tourner (dérive), elle rattrape son cap moins vite */ const snk = (SNOW.k > 0.02 && !(RIDES[G.ride.kind] && !RIDES[G.ride.kind].car) && !G.inside && !DREAM.on) ? SNOW.k : 0;\n'
    '  if (c.vh == null || !snk || sp < 3 || ROLL.on) c.vh = c.h; else { let dd = Math.atan2(Math.sin(c.h - c.vh), Math.cos(c.h - c.vh)); c.vh += dd * Math.min(1, dt * (10 - 7.2 * snk)); dd = Math.atan2(Math.sin(c.h - c.vh), Math.cos(c.h - c.vh)); if (Math.abs(dd) > 0.55) c.vh = c.h - Math.sign(dd) * 0.55; c.drift = dd; c.v *= Math.pow(1 - 0.12 * Math.abs(dd), dt); }\n'
    '  const wx0 = c.x, wz0 = c.z; c.x += Math.sin(c.vh) * c.v * dt; c.z += Math.cos(c.vh) * c.v * dt;')
rep('  if (inp.brake) c.v *= Math.pow(0.06, dt);\n  else if (inp.fwd > 0 || tb) { if (c.v < 0) c.v += 30 * dt;',
    '  const snb = SNOW.k > 0.02 && !G.inside ? SNOW.k : 0; /* V310.309 : sur la neige, freinage plus long */\n  if (inp.brake) c.v *= Math.pow(0.06 + 0.2 * snb, dt);\n  else if (inp.fwd > 0 || tb) { if (c.v < 0) c.v += 30 * dt;')
rep('else if (inp.fwd < 0) { if (c.v > 0.5) c.v -= 34 * -inp.fwd * dt;', 'else if (inp.fwd < 0) { if (c.v > 0.5) c.v -= 34 * (1 - 0.5 * snb) * -inp.fwd * dt;')

# carte : les photos satellite (prises de jour, sans neige) passent en blanc quand la ville est enneigée, l'eau reste bleue
rep('function satNight(g, x0, z0, w, px) {', r"""function satSnow(g, px) { /* V310.309 : carte blanche sous la neige */ try { const im = g.getImageData(0, 0, px, px), d = im.data; for (let i = 0; i < d.length; i += 4) { const r = d[i], gg = d[i + 1], b = d[i + 2]; if (b > r + 22 && b >= gg - 12) continue; const l = (r * 0.3 + gg * 0.59 + b * 0.11) / 255, w = 0.72, v = 168 + l * 86; d[i] = r * (1 - w) + v * w; d[i + 1] = gg * (1 - w) + (v + 3) * w; d[i + 2] = b * (1 - w) + (v + 8) * w; } g.putImageData(im, 0, 0); } catch (e) {} }
function satNight(g, x0, z0, w, px) {""")
rep('if (im && im.complete && im.naturalWidth) { g.drawImage(im, 0, 0, px, px); if (nightK > 0.2) satNight(g, x0, z0, w, px);',
    'if (im && im.complete && im.naturalWidth) { g.drawImage(im, 0, 0, px, px); if (SNOW.k > 0.5) satSnow(g, px); if (nightK > 0.2) satNight(g, x0, z0, w, px);')

# la neige au sol se pose dès la 1re image (avant : fondu de 3 s, et pas avant 12 s de jeu quand les effets sont actifs)
rep('try { snowFallTick(dt); } catch (e) {} /* V310.308.2 : neige dès le titre et le rêve */', 'try { snowFallTick(dt); } catch (e) {} /* V310.308.2 : neige dès le titre et le rêve */ try { snowTick(dt); } catch (e) {} /* V310.309 */')
rep('const t = on && !inside ? 1 : 0; SNOW.k += (t - SNOW.k) * Math.min(1, dt * (inside ? 8 : 1.5));', 'const t = on && !inside ? 1 : 0; if (!SNOW.i0) { SNOW.i0 = 1; SNOW.k = t; } /* V310.309 : blanche dès la 1re image */ SNOW.k += (t - SNOW.k) * Math.min(1, dt * (inside ? 8 : 1.5));')

# 4 · 60 i/s SUR LA CARTE : sur ordinateur, entre 1 250 et 2 600 m la carte dessinait toute l'île en 3D · si l'ordinateur passe sous 58 i/s, la vue d'ensemble (photo) prend le relais dès 1 300 m
rep('const far = M3.d > M3OVD() && (TOUCH_DEV() || M3.d > 2600);',
    'const nowF = performance.now(), dtF = nowF - (M3.fT || nowF); M3.fT = nowF; if (G.map3d && M3.d > 700 && dtF > 0 && dtF < 200) { M3.slow = dtF > 17.6 ? (M3.slow || 0) + dtF : Math.max(0, (M3.slow || 0) - dtF * 0.5); if (M3.slow > 450 && !M3.farLo) { M3.farLo = 1; try { stat("carte-vue-photo-60ips"); } catch (e) {} } } /* V310.309 */ const far = M3.d > M3OVD() && (TOUCH_DEV() || M3.d > (M3.farLo ? 1250 : 2600));')
rep('const k = clamp((M3.d - M3OVD()) / 250, 0, 1); M3.ov.visible = far;', 'const k = M3.farLo && !TOUCH_DEV() ? clamp((M3.d - 1250) / 120, 0, 1) : clamp((M3.d - M3OVD()) / 250, 0, 1); M3.ov.visible = far;')
# le constructeur de dalles se fait plus discret quand l'image est déjà juste
rep("bud = !busy ? 9 : CTB.d < 150 ? 7 : 2.6;", "fdt = t0 - (CTB.lt || t0); CTB.lt = t0; const bud = !busy ? 9 : CTB.d < 150 ? 7 : fdt > 15.5 ? 1.2 : 2.6;")

# neige : jamais sur la voiture du joueur, son habitacle ni les personnages (avant : carrosserie et tableau de bord blanchis) · teinte de nuit bleutée, sans éblouir
rep('const inj = function (sh) { if (!(this.isMeshLambertMaterial || this.isMeshPhongMaterial || this.isMeshStandardMaterial) || this.userData.noSnow) return;',
    'const inj = function (sh) { if (!(this.isMeshLambertMaterial || this.isMeshPhongMaterial || this.isMeshStandardMaterial) || this.userData.noSnow || this.skinning) return; /* V310.309 */')
rep('sh.uniforms.uSnow = SNOW.u;', 'sh.uniforms.uSnow = SNOW.u; sh.uniforms.uSnowC = SNOW.c;')
rep('sh.fragmentShader = "uniform float uSnow;\\nvarying float vSnowUp;\\n" + f.replace("#include <alphamap_fragment>", "#include <alphamap_fragment>\\nif (uSnow > 0.0) diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.92, 0.94, 0.97),',
    'sh.fragmentShader = "uniform float uSnow;\\nuniform vec3 uSnowC;\\nvarying float vSnowUp;\\n" + f.replace("#include <alphamap_fragment>", "#include <alphamap_fragment>\\nif (uSnow > 0.0) diffuseColor.rgb = mix(diffuseColor.rgb, uSnowC,')
rep('MP.customProgramCacheKey = function () { return (this.__obc || base).toString(); };', 'MP.customProgramCacheKey = function () { return (this.__obc || base).toString() + (this.userData && this.userData.noSnow ? "|ns" : ""); };')
rep('const SNOW = { u: { value: 0 }, k: 0,', 'const SNOW = { u: { value: 0 }, c: { value: new THREE.Color(0.92, 0.94, 0.97) }, k: 0,')
rep('if (!SNOW.i0) { SNOW.i0 = 1; SNOW.k = t; }', 'if (!SNOW.i0) { SNOW.i0 = 1; SNOW.k = t; } { const nk = typeof nightK === "number" ? clamp(nightK, 0, 1) : 0; SNOW.c.value.setRGB(0.92 - 0.3 * nk, 0.94 - 0.27 * nk, 0.97 - 0.17 * nk); } SNOW.f = (SNOW.f || 0) + 1; if (SNOW.k > 0) { /* chaque image (≈ 0,03 ms) : habitacle jamais sous la neige */ const ns = r => { if (r) r.traverse(o => { if (o.material) for (const m of [].concat(o.material)) if (m && m.userData && !m.userData.noSnow) { m.userData.noSnow = true; m.needsUpdate = true; } }); }; ns(carMesh); ns(NCK); if (camera) ns(camera); } { const hg = SNOW.k > 0.5; /* V310.309 : herbe et fleurs sous la neige (terrain blanc) */ if (hg || SNOW.gh) { for (const g of [GRS.im, GFIELD.im]) if (g) g.visible = !hg; SNOW.gh = hg; } }')
rep('const GAME_V = "310.308.2";', 'const GAME_V = "310.309";')
open(p, "w", encoding="utf-8").write(s)
print("ok")
