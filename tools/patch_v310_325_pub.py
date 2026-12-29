#!/usr/bin/env python3
"""V310.325 · PUB1, Playgama : une pub qui ne s'ouvre pas ne retient plus la commande suivante, et nos comptes de pub sont enregistrés (29.12.2026)
Constat du • Testeur, 28.12 : Avec une pub qui ne vient pas, la 2e commande n'arrive qu'au bout de 11 à 12 s. Relevé de l'• Analyste, 29.12 : Les étapes pub-pg et pg-inter n'arrivent nulle part.
· pgHold : Sur Playgama, la commande attend au plus 3 s une pub demandée. Si la pub s'ouvre, elle attend sa fin, comme avant.
· mesHit : Laisse passer pub-pg-… et pg-inter-…, une fois par partie, comme pg-ready-….
Le moment de la 1re pub ne change pas : 0,30 pub par partie est demandé par Playgama. Autres plateformes : Inchangées. ?pub1=0 pour revenir.
Usage : python3 tools/patch_v310_325_pub.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const PUB1 = " in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function pgHold() { try { const w = pgInter.want; return", "const PUB1 = !/[?&]pub1=0\\b/.test(location.search);\nfunction pgHold() { try { const w = pgInter.want; if (PUB1 && PORTAL === \"pg\") return pgInter.busy ? !!pgInter.vue || Date.now() - pgInter.t < 3000 : !!(w && performance.now() - w.t < 3000); /* V310.325 (PUB1) : une pub qui ne s'ouvre pas ne retient plus la commande */ return")
rep("pgInter.busy = 1; pgInter.t = Date.now(); let open = 0, fin = 0; stat(\"pub-pg-inter-demande\");", "pgInter.busy = 1; pgInter.vue = 0; pgInter.t = Date.now(); let open = 0, fin = 0; stat(\"pub-pg-inter-demande\");")
rep("if (!open) { open = 1; stat(\"pub-pg-inter-vue\");", "if (!open) { open = 1; pgInter.vue = 1; stat(\"pub-pg-inter-vue\");")
rep("|pg-pause-|pg-ready-|", "|pg-pause-|pg-ready-|pub-pg-|pg-inter-|")
open(f, "w", encoding="utf-8").write(s)
print("posé")
