# V310.246a · MESURES (tâche 4 de l'Expert jeu · constancy.fr, rien de validé ne change) + trace de l'avatar remplacé en retard (tâche 1, cas non reproduit)
#  · miroir-vu-<0-15|15-30|30-60|60plus>s : temps entre « Jouer maintenant » et l'arrivée au miroir (une fois)
#  · reve-passe-<s> (existait déjà) et miroir-vu dans FUNNEL
#  · avatar-hq-tard-<mode>[-cine|-pied] : le perso réaliste arrive après le début de la partie et remplace le perso de secours (piste du perso « chauve et mince » vu par l'Expert pendant « Bravo »)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('function mirrorStart() {\n  if (!mirrorBuild()) return false; MIR.on = true;',
    'function mirrorStart() {\n  if (!mirrorBuild()) return false; MIR.on = true; try { if (DREAM.tap && !G.mirVu) { G.mirVu = 1; const s0 = (performance.now() - DREAM.tap) / 1000; stat("miroir-vu-" + (s0 < 15 ? "0-15" : s0 < 30 ? "15-30" : s0 < 60 ? "30-60" : "60plus") + "s"); } } catch (e) {} /* V310.246a */')
rep('[/^jouer-bloque-/, "jouer-bloque"] /* V310.243b */];', '[/^jouer-bloque-/, "jouer-bloque"] /* V310.243b */, [/^reve-passe-\\d+$/, "reve-passe"], [/^miroir-vu-/, "miroir-vu"] /* V310.246a */];')
rep('  const old = meMesh, nm = makeHuman(Object.assign({}, of, { player: true, skin: SKIN_TONES[lk.skin] || SKIN_TONES[1], female: lk.gender === "femme" }));',
    '  try { if (!old0q(meMesh)) stat("avatar-hq-tard-" + G.mode + (CINE.on ? "-cine" : G.onFoot && meMesh.visible ? "-pied" : "")); } catch (e) {} /* V310.246a */\n  const old = meMesh, nm = makeHuman(Object.assign({}, of, { player: true, skin: SKIN_TONES[lk.skin] || SKIN_TONES[1], female: lk.gender === "femme" }));')
rep('function hqRebuildMe() {', 'function old0q(m) { return !!(m && m.userData && m.userData.rebuild0); } /* V310.246a : vrai seulement pour un rebuild demandé (tenue), pas pour le perso de secours */\nfunction hqRebuildMe() { if (meMesh && meMesh.userData) meMesh.userData.rebuild0 = 1;')
open(p, "w", encoding="utf-8").write(s); print("246a ok")
