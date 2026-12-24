/* ---------- LM9 · LE PERSONNAGE QUI APPELLE · « LE COLIS SANS ADRESSE » (validé par Thomas le 22.12.2026, Iris nommée par lui le 23.12) ----------
   10 appels sur 5 jours réels, après une livraison. Chaque appel lance une mission qui existe déjà, il n'en ajoute pas. Jamais pendant la suite du Jour 1.
   Carte d'appel : carte.js (PR11). Toucher la carte = plus tard, l'appel revient après la livraison suivante. Aucune voix, aucun son en plus.
   P.lcs = { i : prochain appel (10 = histoire finie), d : dernier jour réel d'histoire } */
const LCS = { off: /[?&]lm9=0\b/.test(location.search), test: (location.search.match(/[?&]appel=(\d+)/) || [])[1], arm: 0, wait: 0, call: 0, run: null, eve: 0, evT: 0, act: [], fin: null, src: {},
  P: { iris: IRIS, josette: { img: "assets/portraits/josette.webp", nom: "Mamie Josette" }, chef: { img: "assets/portraits/chef_crew.webp", nom: "Le chef du crew" } },
  A: [["iris", "Ici Iris, du Dépôt. Je t'ai vu livrer : Pas mal. J'ai un gâteau de mariage pour toi."],
    ["iris", "Braquage en direct ! Le fourgon file vers toi, tu es le plus proche."],
    ["iris", "Un timbre est apparu sur le colis cette nuit : Un cœur. Bon, urgence près de toi !"],
    ["chef", "C'est toi, le livreur du fourgon ? On règle ça sur la route. Maintenant."],
    ["iris", "Je me suis endormie… Un 2e timbre : Une croix verte. File, une dame est en panne."],
    ["iris", "Toute la ville parle de toi. Même eux : Des paparazzis te suivent !"],
    ["josette", "Ici Mamie Josette. Les timbres, c'est moi. Chut ! Livre mes bougies au Dépôt, mon petit."],
    ["iris", "Ne bouge pas… Si, bouge ! Le Rex est sorti de la ZONE 0 !"],
    ["iris", "C'est le jour. Passe au Dépôt : Le patron te remet le colis lui-même."],
    ["iris", "Il manque un timbre : Le tien. Colle-le et ouvre. C'est de la part de toute la ville."]],
  S: ["", "Un colis sans adresse est arrivé au Dépôt. Dessus, juste : « Dans 5 jours ». À demain ?", "Je parie qu'un 2e timbre arrive cette nuit. Demain, je guette qui les colle.", "Cette fois, j'ai vu qui colle les timbres. Tu ne vas pas me croire. À demain.", "Le colis a une adresse depuis ce soir. Je te la donne demain. Dors bien."],
  F: "Bienvenue dans l'équipe. Tu es revenu chaque fois : Ici, c'est tout ce qu'on regarde." };
/* 3 commandes de l'histoire, ajoutées à la table des colis (LM1) : elles ne sortent jamais au hasard */
const LCS_C = CMD_T.length; CMD.src.rien = { p: 3, mesh: null };
CMD_T.push({ k: "carton", cli: "client_responsable", txt: "Les bougies de Mamie Josette", jg: "", at: "seat", sz: 0.62 }, { k: "rien", cli: "client_responsable", txt: "Le quai du Dépôt", jg: "", at: "seat", sz: 0.62 }, { k: "carton", cli: "client_repartitrice", txt: "Adresse du colis : Chez toi", jg: "", at: "seat", sz: 0.62 });
if (!LCS.off) COLL.costume.push({ id: "depot", n: "Tenue du Dépôt", d: "Veste rose et pantalon marine, comme Iris.", look: { shirt: 0xff4fa3, pants: 0x1b2a4a, shoes: 0xf4f2ee }, u: ["depot"] });
function lcsOn() { return !LCS.off && !!P && !CREATOR && !misJ1() && ((P.day || 1) > 1 || (P.cars || []).includes("coupe")); }
function lcsI() { return LCS.test != null && !LCS.tDone ? +LCS.test : (P.lcs && P.lcs.i) || 0; }
function lcsDue() { if (!lcsOn()) return false; const i = lcsI(); if (i >= 10) return false; if (i === 7 && !(REX.d && REX.d.g && JUNGLE.gate)) return false; /* le parc arrive après la ville : l'appel du Rex l'attend */ return LCS.test != null || i % 2 === 1 || i === 0 || !P.lcs || P.lcs.d !== todayStr(); } /* une journée d'histoire par jour réel */
function lcsHold() { return !!(LCS.arm || LCS.call || LCS.fin); }
function lcsStamps() { const i = (P.lcs && P.lcs.i) || 0; return i >= 10 ? 5 : Math.floor(i / 2); }
function lcsRow(px, nb) { const n = nb == null ? lcsStamps() : nb; return [1, 2, 3, 4, 5].map(k => desSvg("tim" + k, px, k > n)).join(""); }
function lcsSay(who, txt, s, fin, row) { const c = LCS.P[who]; aplSay({ img: c.img, nom: c.nom, txt, s, fin }); if (row == null || !APL.el) return; const d = document.createElement("div"); d.style.cssText = "display:flex;align-items:center;gap:3px;margin-top:4px"; d.innerHTML = desSvg("colis", 20) + lcsRow(17, row); APL.el.lastChild.appendChild(d); }
/* une livraison vient d'être payée (ou pas) */
function lcsEnd(M, ok) { if (LCS.off || !P || CREATOR || M.type !== "livraison") return; if (M.lcs != null) { LCS.run = null; if (!ok) return; if (M.lcs === 6) return;
    if (M.lcs === 8) { lcsSet(9); LCS.arm = 1; LCS.wait = 3.2; } else if (M.lcs === 9) { LCS.fin = { t: 0, x: M.dx, z: M.dz, st: 0 }; } return; }
  if (ok && !LCS.fin && lcsDue()) { LCS.arm = 1; LCS.wait = 2.8; } }
function lcsSet(i) { P.lcs = { i, d: todayStr() }; LCS.tDone = 1; try { saveNow(); } catch (e) {} }
function lcsCall() { const i = lcsI(), A = LCS.A[i]; if (i === 9) { lcsGo(9); return; } LCS.call = 1; stat("appel-" + (i + 1)); lcsSay(A[0], A[1], 4.6, () => { LCS.call = 0; if (APL.t > 0) { stat("appel-plus-tard"); return; } lcsGo(i); }, i > 1 ? Math.floor(i / 2) : null); }
/* la mission de l'appel : une mission qui existe déjà */
function lcsGo(i) { let ok = false; const at = (x, z, cmd) => { G.mission = { type: "livraison", r3: true, chain: 300 + i, dx: x, dz: z, time: 0, cmd, jg: 1, lcs: i }; destBeacon.position.set(x, 0, z); destBeacon.visible = true; try { sfx.ping(); } catch (e) {} setTimeout(() => { try { routeBills(); } catch (e) {} }, 400); return true; };
  if (G.mission || G.race || G.onFoot || G.mode !== "play") return;
  if (i === 0) { const c = G.car; let x, z, k = 0, d = 0; if (j1Front(c, 200, 340)) { x = G.j1F[0]; z = G.j1F[1]; } else do { x = rc(Math.floor(rand(1, NB))); z = rc(Math.floor(rand(1, NB))); d = Math.hypot(x - c.x, z - c.z); k++; } while ((d < 200 || d > 340) && k < 80); ok = at(x, z, 1); }
  else if (i === 6) ok = at(LM.depot.x, LM.depot.z, LCS_C); else if (i === 8) ok = at(LM.depot.x, LM.depot.z, LCS_C + 1);
  else if (i === 9) { ok = at(LM.home.x, LM.home.z, LCS_C + 2); ["client_repartitrice", "client_josette", "client_mariee", "client_soignante", "client_chefcrew"].forEach((k, q) => setTimeout(() => lcsWant(k), 1500 + q * 1500)); }
  else if (i === 7) { try { ok = !!(REX.d && REX.d.g && JUNGLE.gate) && rexEscStart(); } catch (e) { ok = false; } ok = ok && REXE.on; }
  else { G.crForce = true; try { ok = actStart({ 1: "fourgon", 2: "rouge", 3: "crew", 4: "panne", 5: "paparazzi" }[i]) && ACT.on; } catch (e) { ok = false; } G.crForce = false; }
  if (!ok) { stat("appel-impossible-" + (i + 1)); return; } LCS.run = { i, k: ACT.k }; if (i < 8) lcsSet(i + 1); else if (i === 8) LCS.tDone = 1; stat("appel-mission-" + (i + 1)); }
function lcsLive() { const r = LCS.run; if (!r) return false; return r.i === 7 ? REXE.on : r.i >= 1 && r.i <= 5 ? ACT.on : !!(G.mission && G.mission.lcs === r.i); }
/* les personnages de l'histoire : chargés à la demande, 1 dessin chacun, retirés ensuite */
function lcsWant(k) { if (LCS.src[k]) return; LCS.src[k] = { p: 1 }; const S0 = cmdSrc(k); if (S0) { LCS.src[k] = S0; return; }
  try { new THREE.GLTFLoader().load("assets/3d/" + k + ".glb", g => { try { const sc = g.scene; sc.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(sc), h = bb.max.y - bb.min.y; sc.traverse(o => { if (o.isMesh) { o.frustumCulled = false; o.castShadow = false; } }); LCS.src[k] = { sc, s: 1.75 / h, y0: bb.min.y, an: g.animations || [] }; } catch (e) {} }, undefined, () => {}); } catch (e) {} }
function lcsActor(k, x, z, clip, sz) { const S = LCS.src[k]; if (!S || !S.sc) return null; const o = THREE.SkeletonUtils.clone(S.sc), w = new THREE.Group(); o.scale.setScalar(S.s * (sz || 1)); o.position.y = -S.y0 * S.s * (sz || 1); w.add(o); w.position.set(x, Math.max(0, l0bGY(x, z)), z); const mx = new THREE.AnimationMixer(o), a = S.an.find(q => q.name === clip) || S.an[0]; if (a) { mx.clipAction(a).play(); mx.update(Math.random()); } scene.add(w); const A = { w, mx, k }; LCS.act.push(A); return A; }
function lcsClear() { LCS.act.forEach(A => { try { A.mx.stopAllAction(); scene.remove(A.w); } catch (e) {} }); LCS.act = []; }
/* le 5e jour, devant chez lui : le timbre à coller, puis toute la ville est là */
function lcsStampCard() { misCss(); const d = document.createElement("button"); d.id = "lcsPut"; d.type = "button"; d.style.cssText = "position:fixed;left:50%;top:44%;transform:translate(-50%,-50%);z-index:42;display:flex;flex-direction:column;align-items:center;gap:10px;padding:16px 24px 18px;border-radius:20px;border:1px solid rgba(255,62,165,.6);background:linear-gradient(180deg,rgba(30,26,40,.96),rgba(12,10,18,.97));color:#f6f3ee;font:800 16px Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 0 34px rgba(255,62,165,.35)";
  d.innerHTML = desSvg("colis", 84) + `<div id="lcsTim" style="display:flex;gap:7px">${lcsRow(30)}</div><span>Colle ton timbre</span>`; d.addEventListener("pointerdown", e => e.stopPropagation()); d.addEventListener("click", e => { e.stopPropagation(); lcsPut(); }); document.body.appendChild(d); }
function lcsPut() { const F = LCS.fin, d = document.getElementById("lcsPut"); if (!F || F.st !== 2) return; F.st = 3; F.t = 0; lcsSet(10); if (d) { d.style.pointerEvents = "none"; d.querySelector("#lcsTim").innerHTML = lcsRow(30); const s = d.querySelector("#lcsTim").lastChild; if (s.animate) s.animate([{ transform: "scale(2.4) rotate(-14deg)", opacity: 0 }, { transform: "scale(1)", opacity: 1 }], { duration: 340, easing: "cubic-bezier(.2,1.4,.4,1)" }); setTimeout(() => d.remove(), 1100); } try { sfx.win(); } catch (e) {} stat("colis-ouvert"); }
function lcsFin(dt) { const F = LCS.fin, c = G.onFoot ? G.me : G.car; if (G.mode !== "play") return; F.t += dt;
  if (F.st === 0 && F.t > 2.2 && !APL.el) { F.st = 1; F.t = 0; lcsSay("iris", LCS.A[9][1], 5, null, 4); lcsStampCard(); F.st = 2; }
  else if (F.st === 2 && F.t > 20) lcsPut(); /* sans toucher, le timbre se colle seul : la main n'est jamais retirée */
  else if (F.st === 3 && F.t > 1) { F.st = 4; F.t = 0; const h = c.h, L = ["client_repartitrice", "client_josette", "client_mariee", "client_soignante", "client_chefcrew"].slice(0, PHONE ? 3 : 5), dc = 5;
      L.forEach((k, i) => { const a = [2.5, -2.5, 4, -4, 5.4][i], /* de chaque côté : la voiture ne les cache pas */ x = c.x + Math.sin(h) * dc + Math.cos(h) * a, z = c.z + Math.cos(h) * dc - Math.sin(h) * a, A = lcsActor(k, x, z, k === "client_chefcrew" ? "arms" : i % 2 ? "dance" : "greet_big"); if (A) A.w.rotation.y = Math.atan2(c.x - x, c.z - z); });
      lcsSay("iris", LCS.F, 6.5, null, 5); notify("gold", "<b>Tenue du Dépôt</b> · <span>Elle est dans ta collection.</span>", 7); try { shopFireworks(); } catch (e) {} }
  else if (F.st === 4) { if (F.t > 9 && (F.t > 16 || LCS.act.every(A => Math.hypot(A.w.position.x - c.x, A.w.position.z - c.z) > 25))) { lcsClear(); LCS.fin = null; } } }
function lcsTick(dt) { if (LCS.off || !P) return; LCS.act.forEach(A => { if (Math.hypot(A.w.position.x - camera.position.x, A.w.position.z - camera.position.z) < 80) A.mx.update(dt); }); if (LCS.fin) lcsFin(dt);
  if (LCS.arm) { if (G.mode === "play") { LCS.wait -= dt; if (LCS.wait <= 0) { if (misFree() && !APL.el && !G.onFoot) { LCS.arm = 0; lcsCall(); } else if (LCS.wait < -8) LCS.arm = 0; } } return; }
  /* le fourgon ramené au Dépôt : le responsable attend au quai */
  if (ACT.on && ACT.k === "fourgon" && ACT.st === 1 && LCS.run) { if (!LCS.dk) { LCS.dk = 1; lcsWant("client_responsable"); } if (LCS.dk === 1 && LCS.src.client_responsable.sc) { LCS.dk = 2; const s = cmdSpot(LM.depot.x, LM.depot.z), A = lcsActor("client_responsable", s[0], s[1], "greet_big"); if (A) A.w.rotation.y = Math.atan2(LM.depot.x - s[0], LM.depot.z - s[1]); LCS.dkT = 12; } } else if (LCS.dk) { LCS.dkT = (LCS.dkT || 0) - dt; if (LCS.dkT <= 0) { LCS.dk = 0; lcsClear(); } }
  const r = LCS.run; if (r) { if (!lcsLive()) { LCS.run = null; if (r.i % 2 && r.i < 8) { LCS.eve = (r.i + 1) / 2; LCS.evT = 3.2; } } }
  if (LCS.eve && G.mode === "play" && !APL.el && !CINE.on && (LCS.evT -= dt) <= 0) { const j = LCS.eve; LCS.eve = 0; stat("appel-soir-" + j); lcsSay("iris", LCS.S[j], 5, null, j - 1); } }
function cmdSpot(x0, z0) { for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, x = x0 + Math.cos(a) * 3.6, z = z0 + Math.sin(a) * 3.6; let b = false; try { b = !!collide({ x, z }, 0.45); } catch (e) {} if (!b) return [x, z]; } return [x0 + 3.6, z0]; }
