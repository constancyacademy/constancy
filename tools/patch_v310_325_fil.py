#!/usr/bin/env python3
"""• Développeur · Missions, 27.12.2026 · DEPART1 : on sait toujours quoi faire (retour de Thomas du 27.12, 17h53, fiche 18 a à d).
· Le fil : hors mission, la place vide en haut de l'écran dit le but, comment y aller et à quelle distance. Le même calcul règle le GPS et le point qui clignote : le texte et le tracé disent toujours la même chose, et changent ensemble. Un toucher remet le GPS sur la mission.
· GPS : une destination { x, z } posée par une mission d'action est enfin suivie (avant : effacée, le trait partait vers le Dépôt ou l'appart).
· Un véhicule qu'on vient d'acheter garde le GPS 40 s, puis le GPS revient à la mission. Le repère rose reste.
· « Change de voiture » : seulement quand l'argent est là. Sinon, le fil dit combien il manque et mène au Dépôt.
· Agences et Concession : elles ne s'ouvrent plus en passant devant, il faut s'arrêter. Au Jour 1, l'Agence Marine attend la coupé et le dit. Un article trop cher répond au toucher : ce qu'il manque, puis le chemin du Dépôt. Un bateau ou un jet-ski acheté : on est dessus tout de suite.
· Jour 1, avant la coupé : seuls les points utiles au but sont allumés.
Aucun dessin en plus. ?fil=0 pour revenir. Usage : python3 tools/patch_v310_325_fil.py index.html assets/i18n · rejouable."""
MARQUE = "const FIL = "
import json, os, sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
d18 = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"
s = open(f, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

JS = r'''/* V310.325 · DEPART1 · LE FIL · hors mission, une seule réponse à « je fais quoi ? », la même pour le texte, le GPS et la carte · ?fil=0 */
const FIL = { on: !/[?&]fil=0\b/.test(location.search), e: null, te: -1e9, html: "", best: 0, tb: 0, id: "", mine: 0, tv: 0, trav: 0, rap: 0 };
/* Jour 1, tant que la coupé néon n'est pas à lui (même dans un menu) */
function filJ1() { return !!P && (P.day || 1) === 1 && !!P.r3 && !(P.cars || []).includes("coupe") && !CREATOR; }
function filSous(n) { return fmtSp(Math.max(0, Math.ceil(n / 10) * 10)) + "\u202f$"; }
/* rien d'autre n'a la parole */
function filLibre() { return !!P && G.mode === "play" && !!G.started && !P.dream && !G.mission && !G.inside && !G.entering && !G.para && !G.ufoRide && !G.map3d && !(G.gpsDest && typeof G.gpsDest === "object") && !G.race && !CINE.on && !TX.on && !actOn() && !(FIRE.on && FIRE.st !== "done") && !REXE.on && !CY.on && !VOL.on && !(CT.on && CT.fin == null) && !J1S.cur && !misHold() && !(QK.on && QK.st !== "fin") && !(MET.on && MET.st !== "fin") && !G.stars; }
/* le but, sans la manière d'y aller : { id, t, s, k: lieu de LM, tap } */
function filBut() {
  const r = G.r3Goal; if (r && !G.j1Arm) return r[0] === "mentor" ? { id: "mentor", t: "Va voir le Mentor", s: "Il t'attend sur le ponton", k: "mentor" } : { id: "salle", t: "Va à la Salle", s: "Ta première séance t'attend", k: r[0] };
  if (coupeGoalOn()) { if (P.cash >= 12000 - 1500 && !j1sLock()) return { id: "coupe", t: "Prends ta coupé néon", s: "L'argent est là. Touche ici", tap: coupeBuy };
    if (PORTAL || G.j1Arm) return null; /* la commande suivante arrive toute seule */
    return { id: "liv", t: "Gagne ta coupé néon", s: `Il te manque ${filSous(12000 - 1500 - P.cash)}. Livre depuis le Dépôt`, k: "depot" }; }
  if (restDay()) return { id: "repos", t: "Jour de repos", s: "Rien d'obligé, balade-toi" };
  const k = P.storyAt === P.storyI ? storyStep() : null;
  if (k === "dealer") { const own = (P.cars || []).some(c => c !== "citadine"), prix = Math.min(...CARS.filter(c => c.price > 0 && !c.ex).map(c => c.price)), miss = own ? 0 : prix - P.cash, loue = !G.onFoot && G.ride && G.ride.kind === "voiture" && !G.ride.mine;
    if (miss > 0) return { id: "liv", t: "Gagne ta première vraie voiture", s: `Il te manque ${filSous(miss)}. Livre depuis le Dépôt`, k: "depot" };
    return { id: "dealer", t: own ? "Prends ta nouvelle voiture" : "Achète ta première vraie voiture", s: loue ? "Celle-ci est empruntée. La tienne est à la Concession" : own ? "Elle t'attend à la Concession" : "L'argent est là. Va à la Concession", k: "shop" }; }
  if (k === "rush") return { id: "liv", t: "Enchaîne 3 livraisons", s: `${clamp((P.deliveries || 0) - (P.storyBase || 0), 0, 3)} sur 3. Pars du Dépôt`, k: "depot" };
  if (k === "kebab" || k === "courses") return { id: k, t: k === "kebab" ? "Livre ton premier kebab" : "Livre les courses de Mamie", s: "Touche ici pour repartir", tap: () => STORY_STEPS[k].go() };
  if (k) { const T = { gym: ["Fais ta première séance", "La Salle t'attend"], mentor: ["Va voir le Mentor", "Il t'attend sur le ponton"], market: ["Fais tes courses", "À la Supérette. Budget : 30 $"], sleep: ["Rentre dormir", "Ton Appart t'attend"], park: ["Entraîne-toi face à la mer", "Au Street Workout, sur la plage"], mamie: ["Protège Mamie", "Le voleur rôde près de chez elle"] }[k]; if (T) return { id: k, t: T[0], s: T[1], k: STORY_STEPS[k].gps }; }
  const t = objJour(); for (const q of Object.keys(t)) { const c = P.counts[q] || 0; if (c >= t[q]) continue;
    if (q === "livraison") return { id: "liv", j: 1, t: "Fais tes livraisons", s: `${c} sur ${t[q]}. Pars du Dépôt`, k: "depot" };
    if (q === "salle") { const o = target(), a = LM.park, b = LM.gym; return { id: "salle", j: 1, t: "Fais ta séance", s: "Une séance par jour suffit", k: Math.hypot(o.x - a.x, o.z - a.z) < Math.hypot(o.x - b.x, o.z - b.z) ? "park" : "gym" }; }
    if (q === "mentor") return { id: "mentor", j: 1, t: "Va voir le Mentor", s: "Il t'attend sur le ponton", k: "mentor" };
    if (q === "mamie" && G.alerts.mamieActive) return { id: "mamie", j: 1, t: "Aide Mamie", s: "Elle vient de t'appeler", k: "mamie" }; }
  return { id: "fini", j: 1, t: "Journée réussie", s: "Continue, ou rentre dormir à l'Appart", k: "home" }; }
/* une destination choisie par le joueur : elle reste, un toucher ramène à la mission */
function filPerso() { const d = G.gpsUser ? G.gpsDest : null; if (typeof d !== "string" || (G.r3Goal && d === G.r3Goal[0])) { FIL.mine = 0; return null; }
  if (d === "mine") { const n = performance.now(); if (FIL.mid !== G.mineDeliv) { FIL.mid = G.mineDeliv; FIL.mine = n; } if (n - FIL.mine > 40000) { G.gpsDest = null; G.gpsUser = 0; return null; } }
  return d; }
/* l'incendie : son but reste écrit jusqu'au bout (avant : une bulle de 7 s, puis plus rien) */
function filUrgence() { if (!FIRE.on || FIRE.st !== "go" || !FIRE.sp || G.mode !== "play" || G.mission || G.inside) return null; const o = target(), p = { x: FIRE.sp.dx, z: FIRE.sp.dz }, d = Math.hypot(p.x - o.x, p.z - o.z);
  return { id: "feu", k0: "Urgence", t: "Sauve Mamie Josette du feu", s: d > 30 ? "Suis la fumée noire" : G.onFoot ? "Entre dans l'immeuble" : "Descends et entre à pied", d: `${fmtSp(d < 100 ? Math.round(d / 5) * 5 : Math.round(d / 10) * 10)} m`, k: null, p }; }
/* l'étape complète, avec la distance et le bon geste · recalculée 4 fois par seconde au plus */
function filEtape() { if (!FIL.on) return null; const n = performance.now(); if (n - FIL.te < 250) return FIL.e; FIL.te = n; FIL.e = filUrgence(); if (FIL.e || !filLibre()) return FIL.e;
  const o = target(), m = (x, z) => Math.hypot(x - o.x, z - o.z), dm = d => `${fmtSp(d < 100 ? Math.round(d / 5) * 5 : Math.round(d / 10) * 10)} m`, u = filPerso();
  if (u) { const p = gpsDestPoint(u); if (p) { const g = GPS_DEST[u], v = u === "mine" && VEH.find(x => x.id === G.mineDeliv); return FIL.e = { id: "perso", u: 1, k0: "Ta destination", t: v ? v.name : g ? g.name : "Repère", s: "Touche ici pour revenir à ta mission", d: dm(m(p.x, p.z)), p, k: g && g.key }; } }
  const b = filBut(); if (!b) return null; const e = { id: b.id, k0: b.j ? "Objectif du jour" : "Ta mission", t: b.t, s: b.s, d: "", k: b.k || null, p: null, tap: b.tap }; const L = b.k && LM[b.k]; if (!L || L.x == null) return FIL.e = e;
  const d = m(L.x, L.z); e.p = { x: L.x, z: L.z, color: L.color }; e.d = dm(d);
  if (G.onFoot) { const c = G.parked; if (c && d > 60 && m(c.x, c.z) < d) { e.s = "Remonte d'abord dans ta voiture"; e.p = { x: c.x, z: c.z, color: "#ff3fa4" }; e.k = null; e.d = dm(m(c.x, c.z)); } else if (L.foot && d < 40) e.s = "Avance jusqu'au point"; }
  else if (L.foot && d < 26) e.s = "Descends, la suite est à pied";
  return FIL.e = e; }
/* GPS : undefined = le fil n'a rien à dire, on garde la règle d'avant */
function filGps() { if (!FIL.on || filPerso() || (G.gpsDest && typeof G.gpsDest === "object")) return undefined; const e = filEtape(); return e && e.p ? e.p : null; }
/* le bandeau : la place de la mission, quand il n'y en a pas */
function filHud(box) { const e = filEtape(), n = performance.now(); if (n - FIL.tv > 300) { FIL.tv = n; filPhares(e); }
  if (!e) { if (FIL.html) { FIL.html = ""; box.classList.remove("fil", "filn"); } return false; }
  if (!FIL.css) { FIL.css = 1; const st = document.createElement("style"); st.id = "filCss"; st.textContent = "#mission.fil{width:max-content;pointer-events:auto;cursor:pointer;padding:3px 18px 5px;border-radius:16px;background:rgba(12,10,18,.42);-webkit-tap-highlight-color:transparent}@media (orientation:portrait) and (max-width:600px){#mission.fil{left:12px;transform:none;text-align:left;max-width:calc(100vw - 128px)!important;padding:4px 12px 6px}#mission.fil .t{font-size:17px!important}}#mission.fil .s b{color:#fff;font-weight:800;white-space:nowrap}#mission.filn .t{animation:filn .9s ease-out 2}@keyframes filn{0%,100%{color:inherit}40%{color:#ff8ccb}}@media (prefers-reduced-motion:reduce){#mission.filn .t{animation:none}}"; document.head.appendChild(st);
    box.addEventListener("click", ev => { if (G.mission || !box.classList.contains("fil")) return; ev.stopPropagation(); filTouche(); }); }
  const h = `<div class="k">${e.k0}</div><div class="t">${e.t}</div><div class="s"><span>${e.s}</span>${e.d ? ` · <b>${e.d}</b>` : ""}</div>`;
  if (h !== FIL.html) { FIL.html = h; box.innerHTML = h; lastMissionKey = "fil"; } const c = e.id + e.t; box.classList.remove("hidden"); box.classList.add("fil");
  if (c !== FIL.id) { FIL.id = c; FIL.best = 1e9; FIL.tb = n; filBat(box); try { stat("fil-" + e.id); } catch (x) {} }
  if (e.p) { const o = target(), d = Math.hypot(e.p.x - o.x, e.p.z - o.z); if (d < FIL.best - 20) { FIL.best = d; FIL.tb = n; } }
  if (n - Math.max(FIL.tb, FIL.rap) > 50000) { FIL.rap = n; filBat(box); } /* 50 s sans avancer : il se rappelle, sans bulle ni son */
  return true; }
function filBat(box) { box.classList.remove("filn"); void box.offsetWidth; box.classList.add("filn"); }
function filTouche() { const e = filEtape(); if (!e) return; try { stat("fil-touche-" + e.id); } catch (x) {} if (e.tap) { FIL.te = -1e9; e.tap(); return; }
  G.gpsDest = null; G.gpsUser = 0; G.gpsQuiet = false; FIL.te = -1e9; FIL.tb = performance.now(); try { sfx.ping(); } catch (x) {} const q = filEtape(); if (q && q.p) help(`<b>GPS réglé.</b> Suis le trait sur la carte.`, 4); }
/* une commande automatique n'arrive pas par-dessus une étape de l'histoire tant que le joueur s'en approche (90 s sans avancer) */
function filAttend(liv) { const e = filEtape(); return !!(e && !e.u && !e.tap && e.k0 === "Ta mission" && (liv || e.id !== "liv") && !/^(fini|repos)$/.test(e.id) && performance.now() - FIL.tb < 90000); }
/* Jour 1, avant la coupé : un seul point appelle */
function filPhares(e) { const j = filJ1(), o = target(); if (!j && !FIL.ph) return; FIL.ph = j; for (const k in beacons) { const l = LM[k]; beacons[k].visible = !j || (e && e.k === k) || (G.onFoot && !!l && k !== "marine" && k !== "airline" && Math.hypot(o.x - l.x, o.z - l.z) < 25); } }
/* agences et concession : on s'arrête, on n'est plus arrêté en passant · renvoie true si rien ne s'ouvre */
function filPorte(k) { if (!FIL.on || CREATOR) return false; const e = filEtape(), voulu = (e && e.k === k) || (G.gpsUser && G.gpsDest === k); if (!voulu && !G.onFoot && Math.abs(G.car.v || 0) > 2.5) { G.lastZone = null; return true; }
  if ((k === "marine" || k === "airline") && filJ1()) { G.car.v = 0; help(k === "marine" ? "<b>Agence Marine.</b> Elle ouvre dès que la coupé néon est à toi." : "<b>Airline Agency.</b> Elle ouvre dès que la coupé néon est à toi.", 5); return true; } return false; }
/* article trop cher : le toucher répond · L = [[bouton, ce qui manque]] */
function filCher(L) { if (!FIL.on) return; L.forEach(([b, miss]) => { if (!b || !(miss > 0)) return; b.disabled = false; b.style.opacity = ".55"; b.addEventListener("click", ev => { ev.stopImmediatePropagation();
    if (b.dataset.cher) { G.gpsDest = "depot"; G.gpsUser = 1; resume(); help("GPS réglé sur le <b>Dépôt</b>. Chaque livraison te rapproche.", 5); return; }
    b.dataset.cher = 1; b.style.opacity = "1"; b.textContent = "Aller au Dépôt"; const sm = b.parentNode.querySelector("small"); if (sm) sm.innerHTML = `<b style="font:700 12px Inter,system-ui,sans-serif;letter-spacing:0;color:#ff8ccb">Il te manque ${filSous(miss)}. Gagne-les en livrant.</b>`; try { sfx.fail(); } catch (e) {} stat("trop-cher"); }, true); }); }
/* bateau, jet-ski : acheté ou sorti, on est dessus */
function filEmbarque(id) { const v = VEH.find(x => x.id === id), r = rentals.find(a => a.mine === id); if (!FIL.on || !v || v.cat !== "mer" || !r) return; fade(() => { try { if (G.mode !== "play" || !rentals.includes(r) || G.entering) return; if (!G.onFoot) { G.car.v = 0; toggleCar(); } if (!G.onFoot) return; finishEnter({ own: false, kind: r.kind, r }); G.snapCam = true; G.gpsDest = null; G.gpsUser = 0; FIL.te = -1e9;
    help(`<b>${v.name}</b> : à toi, tu es dessus. Ta voiture t'attend à la marina.`, 6); stat("achat-embarque-" + id); } catch (e) { console.warn("embarque", e); } }); }
'''

if MARQUE in s:
    print("déjà posé")
else:
    rep("// lieu de la prochaine étape (il clignote sur la carte)\nfunction hintTarget() {\n  const M = G.mission; if (M) return null;\n",
        JS + "// lieu de la prochaine étape (il clignote sur la carte)\nfunction hintTarget() {\n  const M = G.mission; if (M) return null; if (FIL.on) { const e = filEtape(); return e ? e.k || null : null; }\n")
    rep('  } else box.classList.add("hidden");\n  // sous-titre', '  } else if (!filHud(box)) box.classList.add("hidden");\n  // sous-titre')
    rep('  if (M) {\n    box.classList.remove("hidden");\n    const mk', '  if (M) {\n    box.classList.remove("hidden"); if (FIL.html) { FIL.html = ""; box.classList.remove("fil", "filn"); }\n    const mk')
    # GPS
    rep('function gpsDestPoint(k) {\n', 'function gpsDestPoint(k) {\n  if (k && typeof k === "object") return FIL.on && k.x != null ? { x: k.x, z: k.z, color: "#ffffff" } : null; /* V310.325 : missions d\'action, course à deux */\n')
    rep('  if (G.gpsDest) { G.gpsQuiet = false; const p = gpsDestPoint(G.gpsDest); if (p) return p; G.gpsDest = null; }\n',
        '  { const q = filGps(); if (q !== undefined) return q; }\n  if (G.gpsDest) { G.gpsQuiet = false; const p = gpsDestPoint(G.gpsDest); if (p) return p; G.gpsDest = null; }\n')
    rep('< 14) { if (G.gpsDest) { G.gpsDest = null; G.gpsUser = 0; G.gpsQuiet = true; help("Tu es arrivé."); } return null; }',
        '< 14) { if (FIL.on ? filPerso() : G.gpsDest) { G.gpsDest = null; G.gpsUser = 0; G.gpsQuiet = true; help("Tu es arrivé."); } return null; }')
    # rappels : le bandeau suffit
    rep('function updateReminders(dt) {\n', 'function updateReminders(dt) {\n  if (FIL.on) return; /* V310.325 : le fil est toujours à l\'écran, plus de bulle toutes les 50 s */\n')
    # histoire : relue chaque seconde, titre juste
    rep('dealer:  { t: "Change de voiture", s: "Avec ce pourboire, tu peux t\'offrir mieux que ta poubelle. Direction la concession.",',
        'dealer:  { get t() { return FIL.on ? "Ta première vraie voiture" : "Change de voiture"; }, get s() { return FIL.on ? "Chaque livraison t\'en rapproche. Quand l\'argent est là, direction la Concession." : "Avec ce pourboire, tu peux t\'offrir mieux que ta poubelle. Direction la concession."; },')
    rep('  if (st.gps && !(G.gpsUser && G.gpsDest)) { G.gpsDest = st.gps; }\n', '  if (!FIL.on && st.gps && !(G.gpsUser && G.gpsDest)) { G.gpsDest = st.gps; }\n')
    # commande automatique
    rep('function sbBusy() { return actOn()', 'function sbBusy() { return filAttend() || actOn()')
    # défis du jour et événements : jamais par-dessus une étape en cours
    rep('if (!storyStep() || P.day > 1) offerDaily();', 'if ((!storyStep() || P.day > 1) && !filAttend(1)) offerDaily();')
    rep('function freeOffer() { if (', 'function freeOffer() { if (filAttend()) return null; if (')
    # lieux
    rep('  if (k === "shop") { G.car.v = 0; openShop(); return; }\n  if (k === "marine" || k === "airline") {', '  if (FIL.on && filUrgence()) return; /* une urgence en cours : aucun autre lieu ne propose sa mission */\n  if ((k === "shop" || k === "marine" || k === "airline") && filPorte(k)) return;\n  if (k === "shop") { G.car.v = 0; openShop(); return; }\n  if (k === "marine" || k === "airline") {')
    rep('resume(); vehDeliver(id); }));\n  on("close", resume); }\nfunction agencyPavilion', 'resume(); vehDeliver(id); filEmbarque(id); }));\n  filCher([...screen.querySelectorAll("[data-v]")].map(b => { const v = VEH.find(x => x.id === b.dataset.v); return [b, P.veh.includes(v.id) ? 0 : v.price - P.cash]; }));\n  on("close", resume); }\nfunction agencyPavilion')
    rep('    P.car = c.id; setCar(c.id); saveNow(); openShop(); storyCheck();\n  }));\n  on("close", resume);\n', '    P.car = c.id; setCar(c.id); saveNow(); openShop(); storyCheck();\n  }));\n  filCher([...screen.querySelectorAll("[data-id]")].map(b => { const c = CARS.find(x => x.id === b.dataset.id); return [b, P.cars.includes(c.id) ? 0 : c.price - P.cash]; }));\n  on("close", resume);\n')
    # au ponton, le panneau dit qui attend
    rep('const ml = label("Marina", LM.mentor.color);', 'const ml = label(FIL.on ? "Le Mentor" : "Marina", LM.mentor.color);')
    # points au sol : visibles ou non, rien d'autre ne change
    open(f, "w", encoding="utf-8").write(s); print("posé")

T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch_v310_325_fil.json"), encoding="utf-8"))
en = json.load(open(f"{d18}/en.json", encoding="utf-8")); n = 0
for l in ["en", "de", "es", "pt", "ru"]:
    p = f"{d18}/{l}.json"; d = json.load(open(p, encoding="utf-8")); brut = open(p, encoding="utf-8").read()
    for fr, t in T.items():
        k = fr if l == "en" else en.get(fr, t["en"]); v = en.get(fr, t["en"]) if l == "en" else t[l]
        if k not in d: d[k] = v; n += 1
    if l == "en": en = d
    ind = 1 if brut.startswith("{\n \"") else 0 if brut.startswith("{\n\"") else None
    sep = (",", ":") if '":"' in brut[:400] else None
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind, separators=sep) + ("\n" if brut.endswith("\n") else ""))
print("textes ajoutés", n)
