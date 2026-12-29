#!/usr/bin/env python3
"""• Développeur · Missions, 27.12.2026 · PROPOSE1 : après une mission d'histoire, rien ne démarre seul (fiche 17 f, demandé par le • Planificateur).
· « Rattrape la voiture » et « Rattrape le taxi » se proposent : « J'y vais » (toucher, Entrée, croix de la manette), ou on continue de rouler et la commande suivante arrive.
· Le texte, la paie (500 $ ou 100 $), l'ordre et la règle « une fois par jour » ne changent pas.
· Pendant 45 s après une mission d'histoire, aucune action, incendie, cyclone, séisme, météore ou volcan ne part au hasard.
À poser après patch_v310_325_mentor.py. Aucun dessin en plus.
?propose=0 pour revenir. Usage : python3 tools/patch_v310_325_propose.py index.html assets/i18n · rejouable."""
MARQUE = "const PROP = "
import json, os, sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
d18 = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"
s = open(f, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

JS = r'''/* ---------- V310.325 · PROPOSE1 · UNE MISSION À CÔTÉ SE PROPOSE, ELLE NE S'IMPOSE PAS · ?propose=0 ----------
   propOffre({ id, titre, txt, gain, go() → vrai si la mission est partie, non() })
   « J'y vais », Entrée ou la croix de la manette l'acceptent. Continuer de rouler, ou la croix de la carte, la refusent. */
const PROP = { on: !/[?&]propose=0\b/.test(location.search), o: null, el: null, t: 0, D: 9, oui: 0, cible: null, fin: -1e9 };
/* juste après une mission d'histoire, rien ne part au hasard */
function propCalme() { return PROP.on && (!!PROP.el || performance.now() - PROP.fin < 45000); }
function propHistoire() { PROP.fin = performance.now(); }
function propCss() { if (document.getElementById("propCss")) return; const st = document.createElement("style"); st.id = "propCss"; st.textContent = `#propCard{order:1;position:relative;overflow:hidden;box-sizing:border-box;width:100%;max-width:340px;padding:10px 14px 12px;border-radius:14px;background:linear-gradient(180deg,rgba(30,26,40,.95),rgba(12,10,18,.96));border:1px solid rgba(255,255,255,.14);border-left:2px solid #34e0ff;color:#f6f3ee;font:500 13.5px/1.32 Inter,system-ui,sans-serif;pointer-events:auto;opacity:0;transform:translateX(-14px);transition:opacity .3s,transform .3s}#propCard.on{opacity:1;transform:none}#propCard b{display:block;padding-right:30px;font-size:11.5px;letter-spacing:.06em;color:#7fe9ff;margin-bottom:2px}#propCard .pl{display:flex;align-items:center;gap:12px;margin-top:8px}#propCard .pg{border:0;border-radius:12px;min-height:44px;padding:0 18px;background:linear-gradient(135deg,#ff3ea5,#c22b86);color:#fff;font:800 15px Inter,system-ui,sans-serif;cursor:pointer}#propCard .pg kbd{margin-left:8px;font:700 13px Inter,system-ui,sans-serif;opacity:.8}#propCard .pn{font-size:12px;line-height:1.3;color:#cfc8d8}#propCard .pn i{display:block;font-style:normal;font-weight:700;font-size:13.5px;color:#ffc83d}#propCard .px{position:absolute;right:0;top:0;width:44px;height:40px;border:0;background:none;color:#fff;opacity:.7;font-size:18px;cursor:pointer}#propCard u{position:absolute;left:0;bottom:0;width:100%;height:3px;background:#34e0ff;transform-origin:0 50%}body.inmenu #propCard,body.ufoon #propCard{visibility:hidden}@media (orientation:landscape) and (max-height:540px){#propCard{font-size:12px;padding:7px 12px 9px}#propCard .pl{margin-top:5px}}`; document.head.appendChild(st); }
function propOffre(o) { if (PROP.el) return false; const lane = MSGL.el || document.getElementById("lane"); if (!lane) return false; propCss(); aplHide(); const d = document.createElement("div"); d.id = "propCard"; d.setAttribute("role", "group");
  d.innerHTML = `<b>${o.titre}</b><span>${o.txt}</span><div class="pl"><button type="button" class="pg"><span>J'y vais</span>${TOUCH_DEV() ? "" : "<kbd>↵</kbd>"}</button><span class="pn"><i>${o.gain}</i><span>Ou continue de rouler.</span></span></div><button type="button" class="px">✕</button><u></u>`;
  d.addEventListener("pointerdown", e => e.stopPropagation()); d.querySelector(".pg").addEventListener("click", e => { e.stopPropagation(); propOui(); }); d.querySelector(".px").addEventListener("click", e => { e.stopPropagation(); propNon("ferme"); });
  lane.appendChild(d); PROP.o = o; PROP.el = d; PROP.t = PROP.D; PROP.oui = 0; addEventListener("keydown", propTouche); requestAnimationFrame(() => d.classList.add("on")); try { sfx.ping(); } catch (e) {} stat("propose-" + o.id); return true; }
function propTouche(e) { if (e.code !== "Enter" && e.code !== "NumpadEnter" || e.repeat || G.mode !== "play" || /^(INPUT|TEXTAREA)$/.test((document.activeElement || {}).tagName)) return; e.preventDefault(); propOui(); }
function propRange() { const d = PROP.el, o = PROP.o; PROP.el = PROP.o = null; removeEventListener("keydown", propTouche); if (d) { d.classList.remove("on"); d.style.pointerEvents = "none"; setTimeout(() => d.remove(), 320); } return o; }
/* accepter : si la voiture n'est plus là, on cherche encore 5 s */
function propOui() { if (!PROP.el || PROP.oui) return; PROP.oui = 1; PROP.t = 5; stat("propose-" + PROP.o.id + "-oui"); propEssai(); }
function propEssai() { let ok = false; try { ok = PROP.o.go(); } catch (e) { console.warn("propose", e); } if (ok) propRange(); }
function propNon(r) { const o = propRange(); if (!o) return; stat("propose-" + o.id + "-" + r); if (o.non) try { o.non(); } catch (e) {} }
function propTick(dt) { if (!PROP.el || G.mode !== "play") return; PROP.t -= dt; PROP.el.lastChild.style.transform = `scaleX(${clamp(PROP.t / (PROP.oui ? 5 : PROP.D), 0, 1)})`; if (G.mission || G.race || G.onFoot || G.inside) { propNon("autre"); return; } if (PROP.oui) propEssai(); if (PROP.el && PROP.t <= 0) propNon(PROP.oui ? "perdu" : "roule"); }
/* « Rattrape la voiture » : la même poursuite qu'avant, une fois acceptée */
function propTaxi(a) { const taxi = a.model === "car_taxi", j1 = !!G.j1Sp; return propOffre({ id: "taxi", titre: taxi ? "RATTRAPE LE TAXI" : "RATTRAPE LA VOITURE", txt: taxi ? "« Mon téléphone est resté dans le taxi, là ! »" : "« Mon téléphone est resté dans la voiture, là ! »", gain: "+500 $",
  go() { const s = G.j1Sp; G.j1Sp = 1; PROP.cible = a; try { txStart(); } finally { G.j1Sp = s; PROP.cible = null; } if (TX.on) TX.j1 = j1; return TX.on; }, non() { P.tx = { day: P.day }; saveNow(); setTimeout(j1Rearm, 300); } }); }
'''
if MARQUE in s: print("déjà posé")
else:
    rep("const TX = { on: false, a: null, t: 0, near: 0, el: null };", JS + "const TX = { on: false, a: null, t: 0, near: 0, el: null };")
    # la voiture : proposée, puis suivie si on accepte (devant de 15 à 60 m, sinon la plus proche jusqu'à 110 m)
    rep("if (!txEligible() || G.onFoot || !carMesh) return; const c = G.car;", "if (!txEligible() || G.onFoot || !carMesh || PROP.el && !PROP.cible) return; const c = G.car;")
    rep("if (d < (G.j1Sp ? 15 : 25) || d > (G.j1Sp ? 60 : 110)) return; if (G.j1Sp) {", "if (d < (a === PROP.cible ? 0 : G.j1Sp ? 15 : 25) || d > (G.j1Sp && !PROP.cible ? 60 : 110)) return; if (G.j1Sp && !PROP.cible) {")
    rep("const sc = d + (a.model === \"car_taxi\" ? -40 : 0);", "const sc = d + (a.model === \"car_taxi\" ? -40 : 0) - (a === PROP.cible ? 1000 : 0);")
    rep("if (!best) return;\n  TX.on = true;", "if (!best) return; if (PROP.on && !PROP.cible && !G.crForce && !CREATOR && !misJ1()) { propTaxi(best); return; }\n  TX.on = true;")
    rep("if (TX.on) { G.j1TxDone = 1;", "if (TX.on || PROP.el) { G.j1TxDone = 1;")
    # la commande suivante attend la réponse
    rep("function j1Tick() { if (actOn() || misHold()) return;", "function j1Tick() { if (actOn() || misHold() || PROP.el) return;")
    rep("function sbBusy() { return filAttend() ||", "function sbBusy() { return !!PROP.el || filAttend() ||")
    # rien au hasard juste après une mission d'histoire
    rep("if (!lcsHold() && !TX.on && actEligible()", "if (!lcsHold() && !TX.on && !propCalme() && actEligible()")
    rep("function freeOffer() { if (filAttend()) return null;", "function freeOffer() { if (filAttend() || propCalme()) return null;")
    for q in ["cy", "sq", "met", "fire"]:
        rep(f"function {q}Eligible() {{ return P &&", f"function {q}Eligible() {{ return P && !propCalme() &&")
    rep("function volEligible() { const v = SAVANE.volc; if (!v || !P ||", "function volEligible() { const v = SAVANE.volc; if (!v || !P || propCalme() ||")
    rep("function cvBack(r) {", "function cvBack(r) { if (r === \"arrivee\") propHistoire();")
    rep("if (pressed(0) && G.onFoot) jump();", "if (pressed(0) && G.onFoot) jump(); else if (pressed(0) && PROP.el) propOui();")
    rep("function cvTick(dt) { aplTick(dt);", "function cvTick(dt) { aplTick(dt); propTick(dt);")
    open(f, "w", encoding="utf-8").write(s); print("posé")

T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch_v310_325_propose.json"), encoding="utf-8"))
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
