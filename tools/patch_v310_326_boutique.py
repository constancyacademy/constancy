#!/usr/bin/env python3
"""V310.326 · MES1, étape 0 bis de la fiche 25 : compter les gestes de la boutique (30.12.2026)
Étapes : boutique-vue, boutique-essai-<objet>, boutique-achat-<objet>, boutique-pack-<p1, p2, p3>, boutique-paiement, boutique-stripe. Une fois par appareil et par étape (mesHit, posé par patch_v310_326_abri.py, à passer avant).
Tout part d'un seul endroit, shopStat, qui voit déjà chaque geste. L'essai offert tout seul (g01-auto) n'est pas compté. Rien ne change à l'écran, ni prix, ni texte. ?mes1=0 pour comparer.
Usage : python3 tools/patch_v310_326_boutique.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const MES1 = " in s:
    print("déjà posé"); sys.exit(0)
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
assert "|boutique-)/.test(name)" in s, "passer d'abord patch_v310_326_abri.py"
rep('function shopStat(ev, extra) { try { stat(ev + (extra ? "-" + extra : ""));', '''/* V310.326 (MES1) : les gestes de la boutique, une fois par appareil · l'essai offert tout seul ne compte pas */
const MES1 = !/[?&]mes1=0(&|$)/.test(location.search) && { boutique_vue: "vue", gadget_essai: "essai-", gadget_achete: "achat-", clic_packs: "pack-", paiement_ouvert: "paiement", paiement_stripe: "stripe" };
function shopStat(ev, extra) { try { stat(ev + (extra ? "-" + extra : "")); { const m = MES1 && MES1[ev]; if (m && !/^g01-auto/.test(extra || "")) stat("boutique-" + m + (m.endsWith("-") ? String(extra || "x").replace(/_/g, "-") : "")); }''')
open(f, "w", encoding="utf-8").write(s); print("posé")
