# V310.278 · Testeur 16/12 23h37 (lot 1 b) : montant annoncé = montant payé
# · la 1re commande annonce « +1 800 $ · ×3 » avec la prime du Jour 1 (elle affichait +600 $ et payait 1 800 $)
# · le bonus de niveau gagné pendant la livraison s'affiche dans le message « Livré » (il était caché dessous)
# Usage : python3 tools/patch_v310_278_montants.py entree.html sortie.html
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

rep('const bonus = after * 100; P.cash += bonus;', 'const bonus = after * 100; P.cash += bonus; G.lvlB = { l: after, b: bonus, t: performance.now() };')
rep(': M.r3 ? (M.chain && j1Prime() ? "+" + fmtSp(1800) + " $ · ×3" : "+600 $")', ': M.r3 ? (j1Prime() ? "+" + fmtSp(1800) + " $ · ×3" : "+600 $")')
rep('if (M.type === "livraison" && M.r3 && ok) { destBeacon.visible = false; addCash(600);',
    'if (M.type === "livraison" && M.r3 && ok) { destBeacon.visible = false; G.lvlB = null; const pr3 = j1Prime(); addCash(600); const lvT = () => G.lvlB ? `<br><b style="color:var(--gold)">NIVEAU ${G.lvlB.l} !</b> +$${fmt(G.lvlB.b)}` : ""; /* V310.278 */')
rep('''help(tip ? `<b>Livré.</b> <b style="color:var(--cash)">${pTx}</b><br>Pourboire du client : <b style="color:var(--cash)">+${fmtSp(tip)} $</b>. Ta coupé t'attend.` : `<b>Livré.</b> <b style="color:var(--cash)">${pTx}</b>`, tip ? 6 : 5);''',
    '''help((tip ? `<b>Livré.</b> <b style="color:var(--cash)">${pTx}</b><br>Pourboire du client : <b style="color:var(--cash)">+${fmtSp(tip)} $</b>. Ta coupé t'attend.` : `<b>Livré.</b> <b style="color:var(--cash)">${pTx}</b>`) + lvT(), tip || G.lvlB ? 6 : 5);''')
rep('''`<b>Livré.</b> Le client te remercie. <b style="color:var(--cash)">+600 $</b> · Ta première livraison.`, 7);''',
    '''`<b>Livré.</b> Le client te remercie. <b style="color:var(--cash)">${pr3 ? "+" + fmtSp(1800) + " $ · ×3" : "+600 $"}</b> · Ta première livraison.` + lvT(), 7);''')
rep('''« Tu es toujours là pour moi. » <b style="color:var(--cash)">+600 $</b>` :''', '''« Tu es toujours là pour moi. » <b style="color:var(--cash)">${pr3 ? "+" + fmtSp(1800) + " $ · ×3" : "+600 $"}</b>` + lvT() :''')
open(dst, "w", encoding="utf-8").write(s)
print("ok montants")
