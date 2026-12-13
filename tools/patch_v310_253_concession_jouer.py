# V310.253 · Thomas 13/12 (MODIFICATION « 13.12 ») · 253a concession de nouveau ouverte (voitures, deux-roues) · 253b plus de bouton « Jouer » rose différent au lancement de constancy.fr
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:70],c); s=s.replace(a,b)
# ---------- 253a : deux fonctions s'appelaient openShop · la boutique des néons (ajoutée après) remplaçait la concession partout ----------
i0=s.find("function openShop(focusId, tab) {"); assert i0>0
head, tail = s[:i0-15000], s[i0-15000:]
# toute la partie néons (toasts, boutique, packs, pub récompensée) appelle désormais openNeonShop
n_before=tail.count("openShop")
tail=tail.replace("openShop(", "openNeonShop(").replace("openShop._", "openNeonShop._")
s=head+tail
rep('$("shopBtn").addEventListener("click", () => { if (G.mode === "play") openNeonShop(); });', '$("shopBtn").addEventListener("click", () => { if (G.mode === "play") openNeonShop(); }); /* V310.253a : bouton néon = boutique des néons */')
rep('on("shopM", () => openShop());', 'on("shopM", () => openNeonShop()); /* V310.253a */')
rep("function openNeonShop(focusId, tab) {", "/* V310.253a (Thomas 13/12 : « à la concession on nous propose directement des gadgets néon ») : renommée, elle portait le même nom que la Concession et la remplaçait */ function openNeonShop(focusId, tab) {")
assert s.count("function openShop(")==1, s.count("function openShop(")
assert s.count("function openNeonShop(")==1
# ---------- 253b : écran immédiat de constancy.fr = le même écran que celui qui suit (logo, « Le jeu »), sans autre bouton ----------
a_css='b0.style.cssText="display:flex;position:fixed;inset:0;z-index:2147482000;flex-direction:column;align-items:center;justify-content:flex-end;padding:0 24px calc(64px + env(safe-area-inset-bottom));box-sizing:border-box;color:#fff;text-align:center;background:#000;font-family:Inter,system-ui,sans-serif";'
i=s.find(a_css); assert i>0 and s.count(a_css)==1
j=s.find("b0.innerHTML='",i); k=s.find("';\ntry{var ua",j); assert j>0 and k>j
new = ('b0.style.cssText="display:block;position:fixed;inset:0;z-index:2147482000;background:transparent;color:#fff;font-family:Inter,system-ui,sans-serif";'
       '/* V310.253b (Thomas 13/12 : « il y a un autre bouton Jouer qui s\'affiche en rose ») : l\'écran immédiat est maintenant le même que l\'écran de chargement qui suit (logo, ligne, « Le jeu »), dessiné dans #screen · un toucher n\'importe où compte toujours comme « Jouer maintenant » (V310.164), sans bouton à l\'écran */'
       'try{var sc0=document.getElementById("screen"),en0=/[?&]lang=en\\b/.test(location.search);if(sc0&&!sc0.innerHTML){sc0.className="siteboot";sc0.innerHTML=\'<div class="panel boot"><div class="logo bootlogo">\'+"Constancy".split("").map(function(ch,i){return \'<span style="animation-delay:\'+(0.15+i*0.09)+\'s">\'+ch+"</span>";}).join("")+\'</div><div class="bootline" style="animation:none;transform:scaleX(0)"></div><p class="bootsub">\'+(en0?"The game":"Le jeu")+"</p></div>";}}catch(e){}'
       "b0.innerHTML='<button id=\"b0go\" type=\"button\" aria-label=\"Jouer\" style=\"all:unset;position:absolute;inset:0;cursor:pointer;-webkit-tap-highlight-color:transparent;opacity:0\"></button>")
s=s[:i]+new+s[k:]
rep('}else if(mob&&!sa&&!sv){var ib=document.createElement("button");ib.id="b0inst";', '}else if(false&&mob&&!sa&&!sv){var ib=document.createElement("button");ib.id="b0inst";')
s=s.replace('GAME_V = "310.252"','GAME_V = "310.253"')
assert s.count('GAME_V = "310.253"')==1
open(p,'w',encoding='utf-8').write(s)
print("ok, openShop renommés dans la partie néons :", n_before)
