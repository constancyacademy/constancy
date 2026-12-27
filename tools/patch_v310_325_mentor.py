#!/usr/bin/env python3
"""• Développeur · Missions, 27.12.2026 · MENTOR1 : une vraie discussion à la place des clics (retour de Thomas du 27.12, 17h53, fiche 18 j à l).
· Le joueur marche jusqu'au Mentor, les deux se font face et se parlent : la vue passe de l'un à l'autre, gestes des mains, oui et non de la tête. Le texte avance seul, un toucher l'accélère.
· Trois réponses courtes à côté des visages. Le joueur dit la sienne, le Mentor réagit et explique.
· Même leçon et mêmes gains qu'avant (menGain, partagé avec l'ancien écran). Environ 25 secondes hors temps de réponse.
· Le Mentor ne démarre jamais seul : la carte reste, avec « Parler au Mentor ».
Se sert du moteur de scènes SCN : à poser après patch_v310_325_convoi.py et patch_v310_325_cine.py. Aucun dessin en plus, aucune voix nouvelle.
?mentor1=0 pour revenir. Usage : python3 tools/patch_v310_325_mentor.py index.html assets/i18n · rejouable."""
MARQUE = "const MEN = "
import json, os, sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
d18 = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"
s = open(f, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

JS = r'''/* ---------- V310.325 · MENTOR1 · LA DISCUSSION AVEC LE MENTOR · ?mentor1=0 ---------- */
const MEN = { on: !/[?&]mentor1=0\b/.test(location.search), mesh: null, choix: -1, bon: 0, v: new THREE.Vector3(), q: new THREE.Quaternion(), r: new THREE.Quaternion() };
/* la récompense de la leçon, la même pour la discussion et pour l'ancien écran */
function menGain(good) { const mind = Math.round(good * 4 * P.mult), biz = Math.round(good * 2 * P.mult);
  P.mindset += mind; P.biz += biz; P.counts.mentor = (P.counts.mentor || 0) + 1; if (coupeGoalOn()) { addCash(600); if (G.r3Goal) stat("mission-guidee-boite-fin"); j1Arm(); } P.mentorDone = (P.mentorDone || 0) + 1; addXP(100); saveNow(); sfx.win(); storyCheck(); return { mind, biz }; }
/* oui et non de la tête, par-dessus l'animation en cours */
function menTete(g, dt) { const u = g.userData, T = u.tete, b = u.teteB || (u.teteB = g.getObjectByName("Head")); T.t += dt; if (!b || T.t > T.d) { u.tete = null; return; }
  const w = Math.sin(Math.PI * T.t / T.d), a = T.oui ? (0.1 + 0.16 * Math.sin(T.t * 9)) * w : 0.34 * Math.sin(T.t * 7.5) * w, h = g.rotation.y; MEN.v.set(T.oui ? Math.cos(h) : 0, T.oui ? 0 : 1, T.oui ? -Math.sin(h) : 0);
  const p = b.parent.getWorldQuaternion(MEN.q); MEN.v.applyQuaternion(p.invert()); b.quaternion.premultiply(MEN.r.setFromAxisAngle(MEN.v, a)); b.updateMatrixWorld(true); }
function menSigne(g, oui, d) { if (g) g.userData.tete = { oui, t: 0, d }; }
function menCss() { if (document.getElementById("menCss")) return; const st = document.createElement("style"); st.id = "menCss"; st.textContent = `#cine.scn .scQ span{text-wrap:balance}#cine.scn .scA{position:absolute;right:calc(4vw + env(safe-area-inset-right,0px));top:50%;transform:translateY(-50%);width:min(400px,40vw);display:flex;flex-direction:column;gap:9px}#cine.scn .scA button{all:unset;box-sizing:border-box;cursor:pointer;min-height:46px;display:flex;align-items:center;padding:9px 16px;border-radius:14px;background:rgba(10,8,16,.72);box-shadow:inset 0 0 0 1px rgba(255,255,255,.22);color:#fff;font:600 clamp(14px,1.7vmin + 7px,18px)/1.25 Inter,system-ui,sans-serif;transition:background .2s,box-shadow .2s,opacity .25s;animation:menIn .3s both}#cine.scn .scA button:nth-child(2){animation-delay:.07s}#cine.scn .scA button:nth-child(3){animation-delay:.14s}@keyframes menIn{from{transform:translateY(8px);opacity:0}}#cine.scn .scA button:focus-visible{box-shadow:inset 0 0 0 2px #fff}#cine.scn .scA button.oui{background:rgba(16,92,58,.92);box-shadow:inset 0 0 0 2px #4be39b}#cine.scn .scA button.non{background:rgba(110,26,44,.92);box-shadow:inset 0 0 0 2px #ff6b81}#cine.scn .scA.fini button:not(.oui):not(.non){opacity:.35}#cine.scn.rep .scP{display:none}@media (orientation:landscape){#cine.scn.rep .scQ{left:calc(4vw + env(safe-area-inset-left,0px));transform:none;width:44vw;text-align:left}}@media (orientation:portrait){#cine.scn .scA{left:5vw;right:5vw;width:auto;top:auto;bottom:calc(9vh + 14px + env(safe-area-inset-bottom,0px));transform:none}#cine.scn.rep .scQ{bottom:auto;top:calc(9vh + 14px + env(safe-area-inset-top,0px));width:90vw;max-width:none}}`; document.head.appendChild(st); }
function menReponses(q) { const d = SCN.el; if (!d) return; MEN.choix = -1; d.classList.add("rep"); const A = document.createElement("div"); A.className = "scA"; q.o.forEach((o, k) => { const b = document.createElement("button"); b.type = "button"; b.dataset.k = k; b.textContent = o; b.addEventListener("pointerdown", e => e.stopPropagation()); b.addEventListener("click", e => { e.stopPropagation(); menChoisir(k); }); A.appendChild(b); }); d.appendChild(A); MEN.A = A; MEN.Q = q; }
function menChoisir(k) { const q = MEN.Q; if (!q || MEN.choix >= 0 || !SCN.on || k >= q.o.length) return; MEN.choix = k; const ok = k === q.a; if (ok) { MEN.bon++; sfx.cash(); } else sfx.fail(); MEN.A.classList.add("fini"); MEN.A.children[q.a].classList.add("oui"); if (!ok) MEN.A.children[k].classList.add("non"); MEN.fin = SCN.t + 0.7; }
function menRanger() { if (MEN.A) MEN.A.remove(); MEN.A = null; if (SCN.el) SCN.el.classList.remove("rep"); }
/* un toucher : la réplique suivante · la dernière rend la main */
function menAvance() { const S = SCN.S; if (!S) return; if (MEN.A) { if (MEN.choix >= 0) MEN.fin = 0; return; } if (SCN.i + 1 < S.plans.length) scnPlan(SCN.i + 1); else scnFin(0); }
function menTouche(e) { const n = /^(?:Digit|Numpad)([123])$/.exec(e.code), B = MEN.A ? [...MEN.A.children] : null; if (B && n) menChoisir(+n[1] - 1); else if (B && /^Arrow(Up|Down)$/.test(e.code)) { const i = B.indexOf(document.activeElement); B[i < 0 ? 0 : (i + (e.code === "ArrowDown" ? 1 : B.length - 1)) % B.length].focus(); } else if (/^(Enter|Space|Escape)$/.test(e.code)) { if (!e.repeat) { if (B && B.includes(document.activeElement)) document.activeElement.click(); else if (SCN.T > 0.35) menAvance(); } } else return false; e.preventDefault(); e.stopPropagation(); return true; }
function menScene() { const H = MEN.mesh; if (!MEN.on || !H || !H.parent || !G.onFoot || G.swimming || Math.hypot(G.me.x - H.position.x, G.me.z - H.position.z) > 14) return false; menCss();
  const M = { x: H.position.x, z: H.position.z }, y = H.position.y, h0 = H.rotation.y, L = { x: M.x - 1.75, z: M.z }, h = Math.PI / 2, dit = "Idle_Talking_Loop", ecoute = "Idle_Loop";
  const nom = "Le Mentor", tour = (dt, qui) => { if (beacons.mentor) beacons.mentor.visible = false; const loin = Math.hypot(G.me.x - L.x, G.me.z - L.z) > 0.25; if (loin) cvsMarche(dt, L.x, L.z, 2.6); else { let a = h - G.me.h; a = Math.atan2(Math.sin(a), Math.cos(a)); G.me.h += a * Math.min(1, dt * 8); meMesh.rotation.set(0, G.me.h, 0); setClip(meMesh, qui === 1 ? dit : ecoute, 0.9, 0.3); } let b = Math.atan2(G.me.x - M.x, G.me.z - M.z) - H.rotation.y; b = Math.atan2(Math.sin(b), Math.cos(b)); H.rotation.y += b * Math.min(1, dt * 6); H.visible = true; setClip(H, qui === 2 ? dit : ecoute, 0.95, 0.3); };
  /* les vues, toujours du même côté des deux visages : av = vers le Mentor depuis le joueur, dr = à droite */
  const vue = (o, av, dr, ht, o2, a2, d2, h2, fv) => { const a = cvsPt(o, h, av, dr), b = cvsPt(o2, h, a2, d2); return [a[0], y + ht, a[1], b[0], y + h2, b[1], fv]; }, large = () => innerWidth > innerHeight ? 1 : 0;
  const deux = t => vue(L, 0.55, (large() ? 3.7 : 5.8) - t * 0.09, 1.72, L, 0.9, 0, large() ? 1.2 : 1.05, 40), surMentor = (t, serre) => vue(L, -0.95 + t * 0.03, 0.72, 1.78, M, 0, 0.62 * large(), large() ? 1.62 : 1.78, serre || 38), surJoueur = t => vue(M, 0.95 - t * 0.03, 0.72, 1.78, L, 0, 0.1, 1.5, 38), visage = t => vue(M, -1.75 + t * 0.03, 0.62, 1.7, M, 0, 0.05, 1.66, 38);
  const qs = QUIZ.slice().sort(() => Math.random() - 0.5).slice(0, 3), plans = [{ d: 2.6, qui: nom, txt: "Te voilà. J'ai trois questions pour toi.", cam: deux, pas: dt => tour(dt, 2) }];
  qs.forEach((q, i) => { plans.push(
    { d: 0.6, max: 1e9, qui: nom, txt: q.q, cam: t => i === 1 ? surMentor(Math.min(t, 9), 32) : surMentor(Math.min(t, 9)), deb: () => { menReponses(q); }, pas: (dt, t) => { tour(dt, t < 2.6 && MEN.choix < 0 ? 2 : 0); }, att: () => MEN.choix < 0 || SCN.t < MEN.fin },
    { d: 1.5, qui: "Toi", cam: surJoueur, deb() { this.txt = q.o[Math.max(0, MEN.choix)]; menRanger(); menSigne(H, true, 1.3); }, pas: dt => tour(dt, 1) },
    { d: 3.4, qui: nom, cam: i === 1 ? deux : visage, deb() { const ok = MEN.choix === q.a; this.av = ok ? "Exactement." : "Pas tout à fait."; this.ok = ok; this.txt = q.e; menSigne(H, ok, 1.5); }, pas: (dt, t) => { if (t > 1.6 && t - dt <= 1.6) menSigne(meMesh, true, 1.2); tour(dt, 2); } }); });
  const fin = { d: 4.2, qui: nom, txt: "Moi aussi, j'ai commencé en bas. La différence, c'est que je n'ai jamais arrêté.", cam: deux, deb() { const g = menGain(MEN.bon); this.titre = MEN.bon === 3 ? "Tu as les codes." : MEN.bon ? "Tu y es presque." : "Reviens me voir."; this.sous = `Mindset +${g.mind} · Business +${g.biz}`; }, pas: dt => tour(dt, 2) }; plans.push(fin); MEN.bon = 0;
  return scnGo({ n: "mentor", cote: 1, tap: menAvance, touche: menTouche, avant: () => { G.me.lvl = null; meMesh.visible = true; }, plans, fin: () => { menRanger(); if (beacons.mentor) beacons.mentor.visible = true; H.rotation.y = h0; setClip(H, dit); H.userData.tete = meMesh.userData.tete = null; } }); }
'''
if MARQUE in s: print("déjà posé")
else:
    rep("function startQuiz() {\n  setMode(\"quiz\");", JS + "function startQuiz() {\n  if (menScene()) return;\n  setMode(\"quiz\");")
    rep("""    const mind = Math.round(good * 4 * P.mult), biz = Math.round(good * 2 * P.mult);
    P.mindset += mind; P.biz += biz; P.counts.mentor = (P.counts.mentor || 0) + 1; if (coupeGoalOn()) { addCash(600); if (G.r3Goal) stat("mission-guidee-boite-fin"); j1Arm(); } P.mentorDone = (P.mentorDone || 0) + 1; addXP(100); saveNow(); sfx.win(); storyCheck();
""", "    const { mind, biz } = menGain(good);\n")
    rep('"Mindset + business", startQuiz);', '"Mindset + business", startQuiz, MEN.on ? "Parler au Mentor" : undefined);')
    rep("hair: 0x111111 }); mentor.position.set(HALF + 34, 0.6, bC(5));", "hair: 0x111111 }); MEN.mesh = mentor; mentor.position.set(HALF + 34, 0.6, bC(5));")
    rep("if (u.gstH > 0) gstHead(g);", "if (u.gstH > 0) gstHead(g); if (u.tete) menTete(g, dt);")
    # --- le moteur de scènes : un toucher peut avancer au lieu de passer, une réplique peut attendre une réponse ---
    rep("if (SCN.T > 0.35) scnFin(1); });", "if (SCN.T > 0.35) (SCN.S.tap || scnFin)(1); });")
    rep("function scnKey(e) { if (!SCN.on) return; if", "function scnKey(e) { if (!SCN.on) return; if (SCN.S.touche) { SCN.S.touche(e); return; } if")
    rep("SCN.t > p.d + 3))", "SCN.t > p.d + (p.max || 3)))")
    rep('q.children[1].textContent = p.txt || "";', 'q.children[1].textContent = p.txt || ""; if (p.av) { const a = document.createElement("strong"); a.textContent = p.av; a.style.color = p.ok ? "#4be39b" : "#ff8a9b"; q.children[1].prepend(a, " "); }')
    # --- manette : A avance ou choisit, le stick change de réponse ---
    rep('GPAD.state = null; const sc = $("screen"),', 'GPAD.state = null; const sc = SCN.on && MEN.A ? MEN.A : $("screen"),')
    rep('if ((pressed(1) || pressed(9)) && typeof resume === "function"', 'if (SCN.on) { if (!MEN.A && SCN.T > 0.35 && (pressed(0) || pressed(1))) (SCN.S.tap || scnFin)(1); }\n    else if ((pressed(1) || pressed(9)) && typeof resume === "function"')
    open(f, "w", encoding="utf-8").write(s); print("posé")

T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch_v310_325_mentor.json"), encoding="utf-8"))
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
