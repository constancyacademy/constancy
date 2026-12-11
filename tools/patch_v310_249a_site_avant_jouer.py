# V310.249a · ta tâche 3 de l'Expert jeu (11/12 04h15) : constancy.fr · « site-quitte-avant-jouer-<s> »
# Un visiteur qui voit le site prêt (« Touchez pour entrer » / « Jouer maintenant ») puis part ou change d'onglet SANS toucher « Jouer » n'était compté nulle part
# (site-quitte ne compte que les départs AVANT que le site soit prêt). Tranches depuis l'arrivée : 0-15, 15-30, 30-60, 60-120, 120plus. Une fois par visite. Mesure seulement, rien de visible.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('var sQ=function(){if(window.__sitePret||window.__siteQ)return;window.__siteQ=1;sSend("site-quitte-"+sTr()+"s");};',
    'var sQ=function(){if(window.__siteQ)return;if(window.__sitePret){try{if((window.__stats||[]).indexOf("jouer")>=0)return;}catch(e){}var t=performance.now()/1000;window.__siteQ=1;sSend("site-quitte-avant-jouer-"+(t<15?"0-15":t<30?"15-30":t<60?"30-60":t<120?"60-120":"120plus")+"s");return;}window.__siteQ=1;sSend("site-quitte-"+sTr()+"s");};/* V310.249a */')
rep('[/^jouer-bloque-/, "jouer-bloque"] /* V310.243b */,', '[/^jouer-bloque-/, "jouer-bloque"] /* V310.243b */, ...["0-15", "15-30", "30-60", "60-120", "120plus"].map(t => [new RegExp("^site-quitte-avant-jouer-" + t + "s$"), "site-avant-jouer-" + t + "s"]) /* V310.249a */,')
open(p, "w", encoding="utf-8").write(s); print("249a ok")
