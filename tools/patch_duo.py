# Jeu à deux : 9 crochets dans index.html, tout le reste vit dans assets/duo.js, chargé seulement avec ?duo=<code> ou en touchant « Jouer à deux »
# usage : python3 tools/patch_duo.py index.html    (se rejoue sur une autre version du jeu, refuse si un repère a bougé ou s'il est déjà posé)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read(); assert "var DUO" not in s, "déjà posé"
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:90]); s = s.replace(a, b)
# 1. à chaque image, après la conduite et avant le rendu (dernier petit pas seulement)
rep("beaconFx(destBeacon, dt); clwTick(dt);", "beaconFx(destBeacon, dt); clwTick(dt); if (L6 && DUO && DUO.x) try { DUO.x.tick(dT6); } catch (e) { if (!DUO.err) { DUO.err = 1; console.warn(\"duo\", e); } } /* jeu à deux */")
# 2. le point de l'ami sur la mini-carte
rep("const ht = hintTarget(), pulse = (Math.sin(performance.now() / 160) + 1) / 2;", "const ht = hintTarget(), pulse = (Math.sin(performance.now() / 160) + 1) / 2; if (DUO && DUO.x) try { DUO.x.carte(blip); } catch (e) {}")
# 3. même heure et même météo que l'ami (écart nul quand on joue seul)
rep("function hourNow() { return (24 + 8 -", "function hourNow() { return (24 + 8 + (DUO && DUO.dh || 0) + 24 -")
rep("  if (G.wxForce != null) return G.wxForce;\n", "  if (G.wxForce != null) return G.wxForce;\n  if (DUO && DUO.wx != null) return DUO.wx; /* jeu à deux */\n")
# 4. pendant une course à deux, la course contre une voiture de la ville reste à l'écart
rep("  const R = G.race;\n  if (!R) {\n    if (LD.el", "  const R = G.race; if (R && R.duo) return; /* jeu à deux */\n  if (!R) {\n    if (LD.el")
# 5. la tuile du menu pause, seulement quand un relais existe et hors plateformes
rep('''      <button class="pm-t" id="sndT" type="button">''', '''      ${duoOffert() ? `<button class="pm-t pk" id="duoM" type="button" translate="no">${pmIcon("share")}<span>${duoNom()}</span></button>` : ""}
      <button class="pm-t" id="sndT" type="button">''')
rep('''  on("res", resume); on("stopG", stopMenu);''', '''  on("duoM", duoPanneau); on("res", resume); on("stopG", stopMenu);''')
# 6. la tornade de la fuite à deux : celle du jeu (cyBuild, cyAnim, sa fin), conduite par assets/duo.js au lieu de la mission des 3 habitants · passe avant ou après patch_realisme_tornade.py
rep("  CY.t += dt; const T = performance.now() / 1000, g = CY.grp, o = G.onFoot ? G.me : G.car;", "  if (CY.st === \"duo\") { duoVent(dt); return; } /* jeu à deux */\n  CY.t += dt; const T = performance.now() / 1000, g = CY.grp, o = G.onFoot ? G.me : G.car;")
# 7. le GPS de la course, du convoi et de la fuite
rep("function gpsDestPoint(k) {\n", "function gpsDestPoint(k) {\n  if (k && k.duo) return { x: k.x, z: k.z, color: \"#3de0ff\" }; /* jeu à deux */\n")
# 8. le chargement
bloc = r'''/* JEU À DEUX · ?duo=<code de 8 signes> ou tuile « Jouer à deux » · sinon : rien n'est téléchargé, un seul test par image */
var DUO = { x: null, dh: null, wx: null, local: "", relais: "" /* adresse du relais en ligne : vide tant que Thomas n'a pas dit oui, et la tuile n'existe pas */ };
function duoOffert() { return !!(DUO && DUO.relais && (!PORTAL || DUO.local) && !CREATOR && P && !(typeof DREAM !== "undefined" && DREAM.on)); }
function duoNom() { return ({ fr: "Jouer à deux", en: "Play together", de: "Zu zweit spielen", es: "Jugar a dos", pt: "Jogar a dois", ru: "Играть вдвоём" })[LANG2 || LANG] || "Play together"; }
const DUO_A = { duo: DUO, get relais() { return DUO.relais; }, G, CARS, SKIN_TONES, sfx, makeCar, makeRide, makeHuman, lookOf, setClip, spinWheels, brakeLights, glowTexture, humains: HUMANS, NB, rc, show, resume, stat, menu: () => openMenu(), envoi: invSend,
  get lang() { return LANG2 || LANG; }, get P() { return P; }, get scene() { return scene; }, get camera() { return camera; }, get carMesh() { return carMesh; }, get meMesh() { return meMesh; }, get nightK() { return nightK; }, get humainsPrets() { return !!HQ.ready; }, get reve() { return !!DREAM.on; }, get balise() { return destBeacon; },
  heure: () => hourNow(), vitesseHeure: 24 / DAY_SECONDS, pluie: () => clamp(SNOW.k > 0.5 ? 0 : wxTarget(), 0, 1), occupe: () => !!((typeof TX !== "undefined" && TX.on) || actOn() || CINE.on || REXE.on || CY.on), vole: k => { const R = RIDES[k]; return !!(R && (R.plane || R.boat || !R.car && !/moto|scoot/.test(k))); }, compte: t => ldCount(t, true), gain: n => { addCash(n, true); try { saveNow(); } catch (e) {} },
  lien: c => (DUO.local ? location.origin + location.pathname : GAME_URL) + "?duo=" + c + "&p=" + pid() + (DUO.local ? "&relais=" + encodeURIComponent(DUO.local) : ""),
  nouveau: () => { const c = Array.from(crypto.getRandomValues(new Uint8Array(8)), v => "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"[v & 31]).join(""); duoLance(c); stat("duo-invite"); return c; },
  engin: duoEngin, mesh: duoMesh, habille: duoHabille, genre: duoGenre, place: duoPlace, carBox, choDeg: typeof choDeg === "function" ? choDeg : null, siege: k => { const R = RIDES[k]; return !R || !!(R.seat || R.car); }, tornade: duoTornade, drapeau: duoDrapeau, lacet: duoLacet, mont: MT, help, somme: n => LANG === "fr" && !LANG2 ? fmtSp(n) + "\u202f$" : "$" + fmt(n), inscrit: () => { if (PORTAL || CREATOR || !P || P.email || P.emA1 || G.emailGate || G.mode !== "play" || G.inside) return; P.emA1 = 1; saveNow(); openEmailGate(null, 0, "duo-fuite"); }, gare: g => { g.mesh.position.set(g.x, Math.max(0, GH(g.x, g.z)), g.z); g.mesh.rotation.y = g.h; }, sol: (x, z) => GH(x, z), tenue: () => duoGad(DUO_ME, null), train: (c, x, y, z) => jetGearK(c, y < GH(x, z) + 16 ? 1 : 0),
  arrete: () => { if (DUO.x) DUO.x.quitte(); DUO.x = null; duoAdresse(null); } };
/* ce que je conduis, en quelques mots, pour que l'ami refabrique le même véhicule : modèle, peinture, gadgets */
const DUO_PEINT = /white|lightblue|body|paint|main/i, DUO_CAR = "g01 g21 g05 g06 g28 g02 g03 g07 g10 g22 g23 g32", DUO_ME = "g11 g12 g13 g14 g15 g24 g25 g29 g30 g31";
function duoGenre(k) { const R = RIDES[k]; return !R ? "auto" : R.plane ? "air" : R.boat ? "mer" : R.car ? "auto" : "deux"; }
function duoGad(ids, V) { try { const on = Object.values(gOn()), c = P.gadCol || {}; return ids.split(" ").filter(i => on.includes(i) && (!V || gFits(i, V))).map(i => i + "." + (c[i] | 0)).join("-"); } catch (e) { return ""; } }
function duoEngin() { const k = G.ride && G.ride.kind, r = {}; if (G.onFoot || !carMesh || !k || k === "none") return r;
  if (G.ride.mine) r.mod = "mien." + G.ride.mine; else if (k !== "own") carMesh.traverse(o => { if (!r.mod && o.userData && o.userData.key) r.mod = o.userData.key; if (r.col == null && k === "voiture" && o.isMesh && o.material && DUO_PEINT.test(o.material.name || "")) r.col = o.material.color.getHex(); });
  if (k === "avion" && !G.ride.mine) { let b = null; carMesh.traverse(o => { if (o.isMesh && o.material && o.material.vertexColors && (!b || o.geometry.attributes.position.count > b.geometry.attributes.position.count)) b = o; }); if (b && b.material.color.getHex() !== 0xffffff) r.col = b.material.color.getHex(); }
  const V = vCur(); if (V) r.gv = duoGad(DUO_CAR, V); return r; }
/* le véhicule de l'ami · encore = rappel quand un modèle tardif arrive */
function duoMesh(f, encore) { const k = f.engin, mine = /^mien\./.test(f.mod || "") ? VEH.find(v => v.id === f.mod.slice(5)) : null, n0 = SPIN.length; let c = null;
  if (k === "own") c = makeCar(CARS.find(q => q.id === f.auto) || CARS[0]);
  else if (!RIDES[k]) return null;
  else { const m = mine ? mine.model : { chasse: "jet", tank: "tank", avion: "plane_small", airbus: "plane_liner", jetski: "jetski", bateau: "speedboat" }[k]; if (m && !MODELS[m] && MODEL_DEFS[m]) { whenModel(m, encore); if (LATE_M.test(m)) loadLateModels(); }
    if (mine) c = vehMesh(mine); else if (k === "voiture") c = makeCar({ id: "trafic", color: f.col || 0 }, { model: MODELS[f.mod] && /^(car_|c_|bus|taxi|ambulance|firetruck)/.test(f.mod) ? f.mod : "car_city", keepPaint: f.col == null }); else c = k === "moto" && /cross/.test(f.mod || "") ? makeCross() : makeRide(k); if (k === "avion" && f.col != null) planePaint(c, f.col); }
  if (c) for (let i = n0; i < SPIN.length; i++) SPIN[i].f = () => c.visible ? c.userData.duoV || 0 : 0; return c; }
/* les petites pièces d'un gadget qui partagent une matière deviennent un seul dessin (60 i/s) */
function duoFond(racine, L) { racine.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(racine.matrixWorld).invert(), par = new Map(); L.forEach(g => g.traverse(o => { if (!o.isMesh || Array.isArray(o.material) || !o.geometry.attributes.position || o.onBeforeRender !== THREE.Object3D.prototype.onBeforeRender) return; const k = o.material.uuid + "|" + o.renderOrder; if (!par.has(k)) par.set(k, []); par.get(k).push(o); }));
  par.forEach(M => { if (M.length < 2) return; const G2 = M.map(o => { const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone(); return g.applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld)); }), n = G2.reduce((a, g) => a + g.attributes.position.count, 0), B = new THREE.BufferGeometry();
    [["position", 3], ["normal", 3], ["uv", 2]].forEach(([k, t]) => { if (!G2.every(g => g.attributes[k])) return; const A = new Float32Array(n * t); let i = 0; G2.forEach(g => { A.set(g.attributes[k].array, i); i += g.attributes[k].count * t; }); B.setAttribute(k, new THREE.BufferAttribute(A, t)); });
    const m = new THREE.Mesh(B, M[0].material); m.renderOrder = M[0].renderOrder; m.userData.gShop = M[0].userData.gShop || 1; M.forEach(o => { if (o.parent) o.parent.remove(o); o.children.slice().forEach(c => racine.attach(c)); }); G2.forEach(g => g.dispose()); racine.add(m); }); }
/* les gadgets de l'ami, posés avec ses couleurs et son nom à la place des miens le temps de la pose */
function duoHabille(o, liste, f, perso) { const tk = [], g0 = P.gadCol, n0 = P.pseudo, l0 = P.look, w0 = GSHOP.wrapMats.length, L = String(liste || "").split("-").filter(x => /^g\d\d\.\d+$/.test(x)).map(x => x.split(".")), ok = (perso ? DUO_ME : DUO_CAR).split(" "); if (!L.length) return tk; const cl = vCls(f.engin); let peint = null; const fixes = [];
  try { P.gadCol = {}; L.forEach(([i, c]) => { P.gadCol[i] = Math.min(9, +c); }); P.pseudo = f.n || "Constancy"; if (perso) P.look = Object.assign({}, f.look);
    L.sort((a, b) => ok.indexOf(a[0]) - ok.indexOf(b[0])).forEach(([i, c]) => { if (!ok.includes(i)) return; try { if (perso) { const r = gadgetOnMe(i, o, tk, {}); if (i === "g14" || i === "g11") r.forEach(q => q.isObject3D && duoFond(q, [q])); } else { const r = gadgetOnCar(i, o, tk, { cls: cl }); if (i === "g21") peint = PAINT_COLS[+c] || 0; if (i === "g22" && +c === 1 && peint != null) r.forEach(q => q.traverse && q.traverse(m => { if (m.isMesh && m.material.shininess === 90) m.material.color.setHex(peint); })); r.forEach(q => { if (!q.isObject3D) return; if (i === "g02" || i === "g03") duoFond(q, [q]); else if (i !== "g32") fixes.push(q); }); } } catch (e) { console.warn("duo gadget", i, e); } }); if (fixes.length) duoFond(o, fixes); }
  finally { P.gadCol = g0; if (n0 === undefined) delete P.pseudo; else P.pseudo = n0; P.look = l0; GSHOP.wrapMats.length = w0; } return tk; }
/* où poser la voiture de celui qui rejoint : derrière l'ami s'il est sur la terre ferme, sinon la route la plus proche */
function duoPlace(x, y, z, h, air) { const route = (a, b) => { if (isWater(a, b)) return false; if (Math.abs(a) < HALF && Math.abs(b) < HALF) { for (let i = 0; i <= NB; i++) if (Math.abs(a - rc(i)) < 4 || Math.abs(b - rc(i)) < 4) return true; return false; } const r = roadNear(a, b); return !!r && r.d < 0; };
  if (!air && y < GH(x, z) + 3) { const a = x - Math.sin(h) * 9, b = z - Math.cos(h) * 9; if (!isWater(a, b) && !isWater(x, z) && Math.abs(GH(a, b) - GH(x, z)) < 3) return [a, b, h]; }
  for (let r = 6; r <= 1500; r += 6 + r * 0.02) for (let k = 0; k < 32; k++) { const t = k / 32 * 6.2832, a = x + Math.sin(t) * r, b = z + Math.cos(t) * r; if (route(a, b)) return [a, b, Math.atan2(x - a, z - b)]; } return null; }
/* fuite à deux : 1 = la tornade du jeu arrive, 2 = où elle est, 0 = elle se défait (fin du jeu : 6 s) */
function duoTornade(a, x, z) { if (a === 2) { if (CY.on && CY.st === "duo" && CY.grp) CY.grp.position.set(x, Math.max(0, GH(x, z)), z); return; }
  const vl = document.getElementById("cyVeil"); if (a === 0) { if (!CY.on || CY.st !== "duo") return; if (vl) { vl.style.opacity = "0"; setTimeout(() => vl.remove(), 2600); } CY.st = "fin"; CY.fade = 6; G.wxForce = CY.wx; cyWind(false); return; }
  if (CY.on) cyClean(); if (vl) vl.remove(); CY.on = true; CY.st = "duo"; CY.t = 0; CY.n = 0; CY.ppl = []; CY.fade = 0; cyBuild(x, z); CY.wx = G.wxForce == null ? null : G.wxForce; WX.was = 1; G.wxForce = 0.95; WX.rain = Math.max(WX.rain, 0.75); cyWind(true);
  const v = document.createElement("div"); v.id = "cyVeil"; v.style.cssText = "position:fixed;inset:0;z-index:30;pointer-events:none;opacity:0;transition:opacity 2.5s;background:" + (typeof TORN !== "undefined" && TORN.on ? "radial-gradient(ellipse at 50% 45%,rgba(58,72,48,.10) 25%,rgba(34,46,34,.58) 100%)" : "radial-gradient(ellipse at 50% 40%,rgba(40,48,52,0) 35%,rgba(22,28,32,.55) 100%)"); document.body.appendChild(v); requestAnimationFrame(() => requestAnimationFrame(() => { v.style.opacity = "1"; })); }
function duoVent(dt) { const g = CY.grp, o = G.onFoot ? G.me : G.car; if (!g) return; CY.t += dt; const D = Math.hypot(o.x - g.position.x, o.z - g.position.z); cyAnim(dt, performance.now() / 1000, 1); cyWindVol(D); if (D < 180) shakeAdd(0.04 + 0.1 * (1 - D / 180)); }
/* le drapeau rouge, planté sur le dernier replat de la route de la montagne : on le voit contre le ciel en montant, toutes les voitures y arrivent · 2 dessins, seulement pendant la fuite */
const DUO_FIN = 287; let DUO_F = null; function duoDrapeau(on) { const e = MROAD[DUO_FIN]; if (on && !DUO_F) { const d = Math.hypot(MT.x - e[0], MT.z - e[1]), x = e[0] + (MT.x - e[0]) / d * 7, z = e[1] + (MT.z - e[1]) / d * 7, y = GH(x, z), g = new THREE.Group(), fg = new THREE.PlaneGeometry(6.4, 3.8, 16, 4); fg.translate(3.2, 0, 0);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.2, 14, 10), new THREE.MeshLambertMaterial({ color: 0xe9e6df })), f = new THREE.Mesh(fg, new THREE.MeshLambertMaterial({ color: 0xe0121f, emissive: 0x3a0206, side: THREE.DoubleSide })); m.position.set(x, y + 6, z); f.position.set(x + 0.15, y + 11, z); g.add(m, f); scene.add(g); const w = { m: f, base: fg.attributes.position.array.slice() }; FLAGW.list.push(w); DUO_F = { g, w }; }
  else if (!on && DUO_F) { scene.remove(DUO_F.g); FLAGW.list.splice(FLAGW.list.indexOf(DUO_F.w), 1); DUO_F.g.children.forEach(o => { o.geometry.dispose(); o.material.dispose(); }); DUO_F = null; } return e; }
/* sur la montagne, le GPS suit les lacets au lieu de couper tout droit */
function duoLacet(x, z) { if (z > -1470) return MROAD[2]; let b = 1e9, i = 0; MROAD.forEach((p, k) => { const d = (p[0] - x) ** 2 + (p[1] - z) ** 2; if (k <= DUO_FIN && d < b) { b = d; i = k; } }); return MROAD[Math.min(DUO_FIN, i + 6)]; }
function duoAdresse(c) { try { const u = new URL(location.href); if (c) u.searchParams.set("duo", c); else u.searchParams.delete("duo"); history.replaceState(history.state, "", u); } catch (e) {} } /* la page rechargée retrouve la même partie à deux */
function duoCharge(f) { if (window.CST_DUO) return f(); const sc = document.createElement("script"); sc.src = "assets/duo.js"; sc.onload = f; document.head.appendChild(sc); }
function duoLance(c) { DUO.x = window.CST_DUO(DUO_A, c); duoAdresse(c); }
function duoPanneau() { duoCharge(() => window.CST_DUO_PANNEAU(DUO_A)); }
try { const q = new URLSearchParams(location.search), code = q.get("duo") || "", ess = q.get("relais") || ""; if (/^wss?:\/\/(127\.0\.0\.1|localhost):\d+$/.test(ess)) DUO.relais = DUO.local = ess; /* un relais donné par l'adresse n'est accepté que sur la machine elle-même */
  if (/^[A-HJ-NP-Z2-9]{8}$/.test(code) && DUO.relais && (!PORTAL || DUO.local)) duoCharge(() => duoLance(code)); } catch (e) { console.warn("duo", e); }
'''
a = "window.__W = () => ({ SHUT, WALKERS,"; assert s.count(a) == 1; i = s.index(a); s = s[:i] + bloc + s[i:]
open(p, "w", encoding="utf-8").write(s); print("jeu à deux posé :", p)
