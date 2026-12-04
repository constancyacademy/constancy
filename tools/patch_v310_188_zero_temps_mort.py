# V310.188 · tâche 3 de l'expert (4/12) : zéro temps mort entre les missions du Jour 1 (plateformes)
# La mission suivante est proposée dans les 3 s : livraison suivante 1,2 s après la précédente (3,5 s avant), après le taxi 1,2 s (2,5 + 3,5 s avant), après l'incendie 1,8 s (4 + 3,5 s avant),
# suite du Jour 1 : 0,5 + 1,5 s entre deux missions (0,8 + 4 s avant), départ de la suite 1 s (2,5 s avant).
# L'annonce dit la distance : « Livraison suivante · 120 m · +600 $. » (la flèche violette et le bandeau des livraisons r3 sont déjà là).
import re, sys, json
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)

rep('function j1Tick() { if (!G.j1Arm || G.mode !== "play" || G.mission || G.inside || CINE.on || performance.now() - G.j1Arm < 3500) return;',
    'function j1Tick() { if (!G.j1Arm || G.mode !== "play" || G.mission || G.inside || CINE.on || performance.now() - G.j1Arm < 1200) return; /* V310.188 : 1,2 s (3,5 s avant) */')
rep('setTimeout(j1Rearm, 2500); /* V310.154 */', 'setTimeout(j1Rearm, 1200); /* V310.154 · V310.188 : 1,2 s */', 2)
rep('FIRE.st = "done"; setTimeout(j1Rearm, 4000); /* V310.154 */', 'FIRE.st = "done"; setTimeout(j1Rearm, 1800); /* V310.154 · V310.188 : 1,8 s */')
rep('J1S.on = true; J1S.next = now + 2500; stat("j1s-debut"); }', 'J1S.on = true; J1S.next = now + 1000; stat("j1s-debut"); } /* V310.188 : 1 s (2,5 s avant) */')
rep('if (now - J1S.free < 800) return; J1S.cur = null; J1S.free = 0; if (J1S.k >= J1S.N) { j1sFin(); return; } J1S.next = now + 4000; return; }',
    'if (now - J1S.free < 500) return; J1S.cur = null; J1S.free = 0; if (J1S.k >= J1S.N) { j1sFin(); return; } J1S.next = now + 1500; return; } /* V310.188 : 0,5 + 1,5 s (0,8 + 4 s avant) */')
# l'annonce avec la distance
rep('else { G.j1N = (G.j1N || 0) + 1; G.mission = { type: "livraison", r3: true, chain: G.j1N, dx: x, dz: z, time: 0 }; help("<b>Livraison suivante · +600 $.</b>", 5); setTimeout(routeBills, 400); }',
    'else { G.j1N = (G.j1N || 0) + 1; G.mission = { type: "livraison", r3: true, chain: G.j1N, dx: x, dz: z, time: 0 }; help(`<b>Livraison suivante · ${Math.max(10, Math.round(Math.hypot(x - o.x, z - o.z) / 10) * 10)} m · +600 $.</b>`, 5); setTimeout(routeBills, 400); }')
rep('help("<b>Livraison suivante · +600 $.</b>", 6); stat("mission-enchainee-" + G.j1N);',
    'help(`<b>Livraison suivante · ${Math.max(10, Math.round(Math.hypot(x - c.x, z - c.z) / 10) * 10)} m · +600 $.</b>`, 6); stat("mission-enchainee-" + G.j1N);')
rep('const GAME_V = "310.187";', 'const GAME_V = "310.188";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612041530', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)
T = {'Livraison suivante · # m · +# $.': 'Next order · # m · +# $.'}
X = {'es': {'Next order · # m · +# $.': 'Siguiente pedido · # m · +# $.'}, 'pt': {'Next order · # m · +# $.': 'Próximo pedido · # m · +# $.'}, 'de': {'Next order · # m · +# $.': 'Nächste Bestellung · # m · +# $.'}}
for l, add in [('en', T)] + list(X.items()):
    p = 'assets/i18n/%s.json' % l; d = json.load(open(p, encoding='utf-8')); d.update(add)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('V310.188 appliqué')

# le plus long trou mesuré (tests/temps_mort.js sur V310.187) : 57,7 s entre la fin de l'incendie et la carte du coffre du Jour 2
# (la carte attendait que la bulle d'aide se taise, jusqu'à 40 s, pendant que la livraison suivante attendait la carte) → la carte part 1,2 s après l'incendie, la bulle se ferme quand elle arrive (une seule consigne à l'écran)
s = open(P, encoding='utf-8').read()
rep('if (cj2Busy(w > 40000)) { CJ2.free = 0; return; } CJ2.free += dt; if (CJ2.free < 2500) return; cj2Show(); }',
    'if (cj2Busy(w > 3000)) { CJ2.free = 0; return; } CJ2.free += dt; if (CJ2.free < 1200) return; cj2Show(); } /* V310.188 : la bulle d\'aide n\'est plus attendue que 3 s (40 s avant) */')
rep('function cj2Show() { CJ2.go = 1;', 'function cj2Show() { try { const h = $("help"); if (h) h.classList.remove("on"); G.helpTimer = 0; } catch (e) {} /* V310.188 : une seule consigne */ CJ2.go = 1;')
open(P, 'w', encoding='utf-8').write(s)
print('V310.188 · carte du coffre sans attente')

# 2e mesure (V310.188 premier jet) : 11,6 s avant la carte « Make it yours » et 11,4 s entre l'incendie et la carte du coffre
s = open(P, encoding='utf-8').read()
# carte « Make it yours » : premier essai à 1 s (3 s avant), 1 s libre au lieu de 4 (tests toutes les 0,5 s)
rep('if (busy) free = 0; else free++; if (free >= 4) { G.lookWait = 0; lookCard(); return; } if (n < 240) setTimeout(go, 1000); else G.lookWait = 0; }; setTimeout(go, 3000); }',
    'if (busy) free = 0; else free++; if (free >= 2) { G.lookWait = 0; lookCard(); return; } if (n < 480) setTimeout(go, 500); else G.lookWait = 0; }; setTimeout(go, 1000); } /* V310.188 : la carte 1 s après la fin du message de Thomas (4 à 7 s avant) */')
# incendie : le badge « Le quartier compte sur toi » reste 4 s (7 s avant), la carte du coffre ne l'attend plus 9 s
rep('setTimeout(() => notify("gold", "<b>Badge · Le quartier compte sur toi</b>", 7), 1800);', 'setTimeout(() => notify("gold", "<b>Badge · Le quartier compte sur toi</b>", 3.5), 800); /* V310.188 : 3,5 s, à 0,8 s */')
open(P, 'w', encoding='utf-8').write(s)
print('V310.188 · carte du look et badge de l\'incendie')

# message de Thomas après la 1re livraison : 1,2 s après la livraison (2,6 s avant, 5,9 s mesurées avec l'attente de la voiture)
s = open(P, encoding='utf-8').read()
rep('startPrologue(() => { CINE.bravo = 0; }); }; setTimeout(go, 2600); }', 'startPrologue(() => { CINE.bravo = 0; }); }; setTimeout(go, 1200); } /* V310.188 : 1,2 s (2,6 s avant) */')
open(P, 'w', encoding='utf-8').write(s)
print('V310.188 · message de Thomas plus tôt')
