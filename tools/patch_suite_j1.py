# V310.160 (sprint 2/12, suite du Jour 1 · temps de jeu) : LA SUITE DU JOUR 1 SUR LES PLATEFORMES
# Sur les plateformes seulement (PORTAL défini), au Jour 1 : après la 4e livraison et avant la coupé néon, 8 missions qui existent déjà
# s'enchaînent toutes seules : livraison express 60 s ×2, course au feu, course VTC, citerne qui fuit, livraison, déménagement express
# (à pied), voleur de Mamie (s'il est tout près), taxi (s'il n'a pas eu lieu), le Rex qui s'échappe en 8e s'il est lançable proprement.
# Jamais deux fois la même d'affilée, jamais deux à la fois (j1sBusy), une phrase annonce chaque mission en tête de sa consigne (« Mission 3/8 · Course au feu. »),
# le GPS pointe la balise. Les clés de la coupé arrivent après la 8e (bandeau « 3/8 missions avant les clés. »), puis la chaîne
# « Livraison suivante » reprend comme avant. constancy.fr (PORTAL non défini) ne change pas. Rien de neuf construit : missions existantes.
# Stats : j1s-debut, j1s-relance, j1s-<n>-<mission>, j1s-impossible-<mission>, j1s-fin.
# Usage : python3 tools/patch_suite_j1.py index.html
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()

# 1. le moteur de la suite, posé juste avant le défi éclair (insertion seule, l'ancre reste intacte)
a = "function eclairArm() {"
f = r'''/* V310.160 (sprint 2/12, suite du Jour 1) : sur les plateformes, entre la 4e livraison et la coupé néon, 8 missions qui existent déjà s'enchaînent (livraison express, course au feu, VTC, citerne, livraison, déménagement à pied, voleur de Mamie s'il est tout près, taxi s'il n'a pas eu lieu, le Rex en 8e s'il est lançable) · jamais deux fois la même d'affilée, jamais deux à la fois, une phrase annonce chaque mission, le GPS pointe la balise · les clés de la coupé arrivent après la 8e · constancy.fr ne change pas (PORTAL non défini) */
const J1S = { on: false, done: false, k: 0, N: 8, cur: null, last: null, uses: {}, bad: {}, next: 0, free: 0, wait: 0, idle: 0, log: [] };
const J1S_ROT = ["eclair", "course", "vtc", "citerne", "livraison", "voisin", "mamie", "taxi"];
const J1S_NOM = { eclair: "Livraison express", course: "Course au feu", vtc: "Course VTC", citerne: "La citerne qui fuit", livraison: "Livraison", voisin: "Déménagement express", mamie: "Le voleur de Mamie", taxi: "Rattrape le taxi", rex: "Le Rex s'échappe" };
function j1sBusy() { return !!(G.mission || G.race || CINE.on || G.inside || G.map3d || document.querySelector(".chestc, #lookCard") || /* une carte ouverte (coffre, look) : rien ne se lance par-dessus */ (typeof TX !== "undefined" && TX.on) || (FIRE.on && FIRE.st !== "done") || REXE.on || CY.on || VOL.on || (CT.on && CT.fin == null)); } /* la citerne arrêtée (CT.fin) ne fait plus que sécher ses flaques */
function j1sLock() { return !!(PORTAL && !CREATOR && G.j1Live && !J1S.done && coupeGoalOn()); }
function j1sFaites() { return Math.max(0, J1S.k - (J1S.cur ? 1 : 0)); }
function j1sRival() { const c = G.car; let best = null, bs = 1e9; traffic.forEach(a => { if (!a.mesh || !a.mesh.visible || a.frozen || a.racer || a.txTgt || a.mesh.userData.patrol || a.police || a.bus || !/^car_/.test(a.model || "") || /police/.test(a.model)) return; const d = Math.hypot(a.x - c.x, a.z - c.z); if (d < 5 || d > 70) return; let dh = a.h - c.h; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); const sc = d + (Math.abs(dh) < 0.6 ? 0 : 60); if (sc < bs) { bs = sc; best = a; } }); return best; }
function j1sCan(c, now) { if (now - (J1S.bad[c] || -1e9) < 15000) return false; const car = !G.onFoot && !!carMesh, o = G.onFoot ? G.me : G.car;
  if (c === "livraison") return true; if (c === "voisin") return !!G.onFoot && !G.entering; if (!car) return false;
  if (c === "eclair" || c === "vtc") return true;
  if (c === "course") return !(G.ride && RIDES[G.ride.kind] && !RIDES[G.ride.kind].car) && !!j1sRival();
  if (c === "citerne") return !J1S.uses.citerne && traffic.some(a => { if (!a.mesh || !a.mesh.visible || a.frozen || a.racer || a.mesh.userData.patrol || a.police || a.bus || !/^car_/.test(a.model || "") || /police/.test(a.model)) return false; const d = Math.hypot(a.x - o.x, a.z - o.z); return d >= 30 && d <= 120; }); /* les conditions de ctStart */
  if (c === "mamie") return !J1S.uses.mamie && !!(LM.mamie && Math.hypot(LM.mamie.x - o.x, LM.mamie.z - o.z) < 150);
  if (c === "taxi") return !J1S.uses.taxi && !(P.tx && P.tx.day === P.day);
  if (c === "rex") return !J1S.uses.rex && typeof REX !== "undefined" && !!(REX.d && REX.d.g && JUNGLE.gate) && Math.hypot(JUNGLE.gate[0] - o.x, JUNGLE.gate[1] - o.z) < 1500;
  return false; }
function j1sPick(now) { const last = J1S.last; if (J1S.k === J1S.N - 1 && j1sCan("rex", now)) return "rex"; if (G.onFoot && last !== "voisin" && !J1S.uses.voisin && j1sCan("voisin", now)) return "voisin";
  let best = null, bs = 1e9; J1S_ROT.forEach((c, i) => { if (c === last || !j1sCan(c, now)) return; const sc = (J1S.uses[c] || 0) * 10 + i; if (sc < bs) { bs = sc; best = c; } }); return best; }
function j1sGo(c) { const o = G.onFoot ? G.me : G.car;
  if (c === "eclair" || c === "livraison") { let x, z, k = 0, d = 0; if (!G.onFoot && j1Front(G.car, c === "eclair" ? 240 : 220, 340)) { x = G.j1F[0]; z = G.j1F[1]; } else do { x = rc(Math.floor(rand(1, NB))); z = rc(Math.floor(rand(1, NB))); d = Math.hypot(x - o.x, z - o.z); k++; } while ((d < 220 || d > 340) && k < 80);
    if (c === "eclair") { G.eclN = (G.eclN || 0) + 1; G.mission = { type: "livraison", r3: true, chain: 100 + G.eclN, eclair: { t: 60 }, dx: x, dz: z, time: 0 }; help("<b>Livraison express · 60 s · ×2.</b>", 5); }
    else { G.j1N = (G.j1N || 0) + 1; G.mission = { type: "livraison", r3: true, chain: G.j1N, dx: x, dz: z, time: 0 }; help("<b>Livraison suivante · +600 $.</b>", 5); setTimeout(routeBills, 400); }
    destBeacon.position.set(x, 0, z); destBeacon.visible = true; try { sfx.ping(); } catch (e) {} return true; }
  if (c === "course") { const a = j1sRival(); if (!a) return false; startRace(a); return !!G.race; }
  if (c === "vtc") { let x, z, k = 0, d = 0; do { x = rc(Math.floor(rand(1, NB))); z = rc(Math.floor(rand(1, NB))); d = Math.hypot(x - o.x, z - o.z); k++; } while ((d < 90 || d > 260) && k < 50); G.vtcT = 150 + Math.random() * 120;
    G.mission = { type: "vtc", px: x, pz: z, stage: 0, time: 9999 }; destBeacon.position.set(x, 0, z); destBeacon.visible = true; try { sfx.ping(); } catch (e) {}
    help(`<b>Course VTC.</b> Un client t'attend à la balise lumineuse : suis le tracé au sol. Conduis en douceur : <b>la régularité fait les 5 étoiles</b>.`, 7); return true; }
  if (c === "citerne") { const sv = P.ctD; let ok = false; G.j1Sp = 1; try { ok = ctStart(); } catch (e) {} G.j1Sp = 0; if (ok) P.ctD = sv; /* la citerne du jour (Jour 2 et plus) reste intacte */ return !!(ok && CT.on); }
  if (c === "voisin") { G.voisT = 0; offerVoisin(true); return !!(G.mission && G.mission.type === "voisin"); }
  if (c === "mamie") { startMamie(); return !!(G.mission && G.mission.type === "mamie"); }
  if (c === "taxi") { G.j1Sp = 1; try { txStart(); } catch (e) {} G.j1Sp = 0; return !!TX.on; }
  if (c === "rex") { const sv = P.rexE; let ok = false; try { ok = rexEscStart(); } catch (e) {} if (ok) P.rexE = sv; /* le Rex du Jour 2 reste intact */ return !!(ok && REXE.on); }
  return false; }
function j1sFin() { J1S.done = true; J1S.on = false; stat("j1s-fin"); const ok = P.cash >= 12000 - 1500; try { sfx.win(); } catch (e) {} G.cpCan = 0;
  help(ok ? `<b>${J1S.N} missions sur ${J1S.N}.</b> Les clés de ta coupé néon t'attendent.` : `<b>${J1S.N} missions sur ${J1S.N}.</b> Encore un peu de cash pour ta coupé.`, 7); setTimeout(j1Rearm, ok ? 9000 : 3000); }
function j1sTick() { if (!PORTAL || CREATOR || !P) return; const now = performance.now();
  if ((P.day || 1) !== 1 || (P.cars || []).includes("coupe")) { if (J1S.on) { J1S.on = false; J1S.cur = null; } return; }
  if (G.j1Arm) G.j1Live = 1; if (G.mode !== "play" || J1S.done || !G.j1Live) return;
  if (!J1S.on) { if (!((G.j1N || 0) >= 3 && G.j1Arm)) { if (j1sBusy() || G.j1Arm || G.lookWait) { J1S.idle = 0; return; } if (!J1S.idle) J1S.idle = now; if (now - J1S.idle < 25000) return; stat("j1s-relance"); } /* la 4e livraison est faite, ou la chaîne s'est arrêtée (mission abandonnée) depuis 25 s */
    J1S.on = true; J1S.next = now + 2500; stat("j1s-debut"); }
  G.j1Arm = 0; G.eclairArm = 0; /* la suite a la main : ni « Livraison suivante » ni défi éclair en parallèle */
  if (J1S.cur) { if (j1sBusy()) { J1S.free = 0; return; } if (!J1S.free) { J1S.free = now; return; } if (now - J1S.free < 800) return; J1S.cur = null; J1S.free = 0; if (J1S.k >= J1S.N) { j1sFin(); return; } J1S.next = now + 4000; return; }
  if (j1sBusy() || now < J1S.next) return; const c = j1sPick(now); if (!c) { J1S.next = now + 1000; return; }
  if (G.onFoot && c !== "voisin") { if (!J1S.wait) { J1S.wait = now; help("Remonte en voiture : la prochaine mission t'attend.", 4); } if (now - J1S.wait < 20000) { J1S.next = now + 700; return; } } J1S.wait = 0;
  let ok = false; try { ok = j1sGo(c); } catch (e) { console.warn("j1s", c, e); }
  if (ok && j1sBusy()) { J1S.cur = c; J1S.last = c; J1S.k++; J1S.uses[c] = (J1S.uses[c] || 0) + 1; J1S.log.push(c); stat("j1s-" + J1S.k + "-" + c); /* l'annonce en tête de la bulle, au-dessus de la consigne de la mission */
    const h = $("help"), m = h && h.classList.contains("on") && G.helpTimer > 0 ? h.innerHTML : ""; help(`<b>Mission ${J1S.k}/${J1S.N} · ${J1S_NOM[c]}.</b>` + (m ? "<br>" + m : ""), Math.max(5, G.helpTimer || 0)); }
  else { J1S.bad[c] = now; J1S.next = now + 300; stat("j1s-impossible-" + c); } }
'''
assert s.count(a) == 1, "site eclairArm"; s = s.replace(a, f + a)

# 2. la suite tourne à chaque image, juste avant l'enchaînement du Jour 1 (elle lui reprend la main pendant les 8 missions)
a = "try { updateRouteBills(dt); j1Tick(); eclairTick();"
b = "try { updateRouteBills(dt); j1sTick(); /* V310.160 */ j1Tick(); eclairTick();"
assert s.count(a) == 1, "site boucle"; s = s.replace(a, b)

# 3. la citerne qui fuit peut venir au Jour 1 quand c'est la suite qui la lance (G.j1Sp, comme le taxi en V310.154)
a = "!CINE.on && carMesh && (P.day || 1) >= 2 && !(P.ctD && P.ctD.d === todayStr()); }"
b = "!CINE.on && carMesh && ((P.day || 1) >= 2 || G.j1Sp) && !(P.ctD && P.ctD.d === todayStr()); }"
assert s.count(a) == 1, "site ctEligible"; s = s.replace(a, b)

# 4. le GPS suit la balise des missions de la suite qui ne sont pas des G.mission (course au feu, citerne, taxi, Rex)
a = "function gpsTarget() {\n  const M = G.mission;"
b = a + ' if (!M && J1S.cur && destBeacon && destBeacon.visible) return { x: destBeacon.position.x, z: destBeacon.position.z, color: "#ffffff" }; /* V310.160 (sprint 2/12, suite du Jour 1) : le GPS pointe la mission en cours */'
assert s.count(a) == 1, "site gpsTarget"; s = s.replace(a, b)

# 5. bandeau de la coupé : tant que la suite n'est pas finie, « 3/8 missions avant les clés. » à la place du cash, et pas de bouton
a = 'if (cg) { const c = Math.min(P.cash, cpr); $("mainT").textContent = `${fmtSp(Math.floor(c))}\\u202f$ sur 12\\u202f000\\u202f$.`; $("mainBar").style.width = clamp(c / cpr * 100, 2, 100) + "%";'
b = ('if (cg) { const c = Math.min(P.cash, cpr), j1l = P.cash >= cpr - 1500 && j1sLock(); /* V310.160 (sprint 2/12, suite du Jour 1) : sur les plateformes, les clés après les 8 missions */ '
     '$("mainT").textContent = j1l ? `${j1sFaites()}/${J1S.N} missions avant les clés.` : `${fmtSp(Math.floor(c))}\\u202f$ sur 12\\u202f000\\u202f$.`; $("mainBar").style.width = (j1l ? clamp(j1sFaites() / J1S.N * 100, 2, 100) : clamp(c / cpr * 100, 2, 100)) + "%";')
assert s.count(a) == 1, "site bandeau coupé"; s = s.replace(a, b)
a = "const can = P.cash >= cpr - 1500; /* V310.139 : remise du Jour 1 */"
b = "const can = P.cash >= cpr - 1500 && !j1sLock(); /* V310.139 : remise du Jour 1 · V310.160 : après la suite du Jour 1 sur les plateformes */"
assert s.count(a) == 1, "site bouton coupé"; s = s.replace(a, b)
a = "if (miss > 0 && miss < 1000 && !G.cp900)"
b = "if (miss > 0 && miss < 1000 && !G.cp900 && !j1sLock())"
assert s.count(a) == 1, "site il te manque"; s = s.replace(a, b)

open(p, "w", encoding="utf-8").write(s); print("OK", p)

ep = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n", "en.json")
d = json.load(open(ep, encoding="utf-8"))
d.update({
  "Mission #/# · Livraison express.": "Mission #/# · Express delivery.",
  "Mission #/# · Course au feu.": "Mission #/# · Street race.",
  "Mission #/# · Course VTC.": "Mission #/# · Ride-hailing fare.",
  "Mission #/# · La citerne qui fuit.": "Mission #/# · The leaking tanker.",
  "Mission #/# · Livraison.": "Mission #/# · Delivery.",
  "Mission #/# · Déménagement express.": "Mission #/# · Express move.",
  "Mission #/# · Le voleur de Mamie.": "Mission #/# · Grandma's thief.",
  "Mission #/# · Rattrape le taxi.": "Mission #/# · Catch the taxi.",
  "Mission #/# · Le Rex s'échappe.": "Mission #/# · The Rex escaped.",
  "#/# missions avant les clés.": "#/# missions to unlock the keys.",
  "# missions sur #.": "# missions out of #.",
  "Les clés de ta coupé néon t'attendent.": "Your neon coupe keys are waiting.",
  "Encore un peu de cash pour ta coupé.": "A little more cash for your coupe.",
  "Remonte en voiture : la prochaine mission t'attend.": "Get back in your car: your next mission is waiting.",
  "Course VTC.": "Ride-hailing fare.",
  "#… #… #… Partez !": "#… #… #… Go!",
  "Il t'a eu cette fois. Prochain feu, prochaine chance.": "He got you this time. Next light, next chance.",
  "Le client monte : « Bonjour ! Pas trop vite, s'il vous plaît. »": "The customer gets in: “Hi! Not too fast, please.”",
  "Le client monte : « Salut ! Je suis un peu en avance, prends ton temps. »": "The customer gets in: “Hey! I'm a bit early, take your time.”",
  "Le client monte : « Bonsoir. J'ai eu une longue journée… »": "The customer gets in: “Evening. It's been a long day…”",
  "Conduite parfaite.": "Perfect driving.",
  "# choc.": "# bump.", "# chocs.": "# bumps.",
})
json.dump(d, open(ep, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("OK", ep, len(d))
