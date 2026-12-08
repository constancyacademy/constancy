# V310.222a · Playgama (Directeur 8/12 9h05) : « Ad Shows per Play » = 0,00 pour une cible de 0,30 · la pub interstitielle était bien demandée après chaque livraison réussie,
# mais elle attendait un moment sans mission et la commande suivante arrive en 1,2 s (chaîne du Jour 1, puis 220) : elle ne partait jamais
# · la commande suivante (j1Tick, commande automatique de 220) attend maintenant la pub demandée (8 s au plus) et la pub en cours · la pub part 1 s après la livraison si l'écran est libre
# · toujours après le message et la carte du look (V310.176), au plus une toutes les 3 min, jamais pendant une mission · porte pg (et gp, même mécanisme)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('function j1Tick() { if (G.proloWait && performance.now() - G.proloWait < 20000) return; /* V310.191 */', 'function pgHold() { try { const w = pgInter.want; return !!pgInter.busy || !!(w && performance.now() - w.t < 8000); } catch (e) { return false; } } /* V310.222a */\nfunction j1Tick() { if (G.proloWait && performance.now() - G.proloWait < 20000) return; /* V310.191 */ if (pgHold()) return; /* V310.222a : la pub Playgama passe avant la commande suivante */')
rep('function sbBusy() { return G.mode !== "play"', 'function sbBusy() { return pgHold() || G.mode !== "play"')
rep('if (busy || now - w.t < 1800) return; pgInter.want = null; pgInter(); }', 'if (busy || now - w.t < 1000) return; pgInter.want = null; pgInter(); } /* V310.222a : 1 s (1,8 s avant, la commande suivante passait devant) */')
rep('const GAME_V = "310.221";', 'const GAME_V = "310.222";')
open(p, "w", encoding="utf-8").write(s); print("222a OK")
