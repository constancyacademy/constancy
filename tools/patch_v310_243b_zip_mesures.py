# V310.243b · ACCUEIL DES ZIPS, MESURE (tâche 1 de l'Expert jeu, 10/12 15h25 · plateformes seulement, rien ne se redessine)
#  · zip-quitte-<0-3|3-8|8-15|15-30|30plus>s : la page se cache ou se ferme avant « partie-lancee » (posée dès le 1er script, avant three.js, comme site-quitte)
#  · jouer-bloque-<pct>-h<pages cachées>-<mode> : « jouer » touché, page visible, et pas de « partie-lancee » 20 s plus tard
#  · les deux dans FUNNEL (jouer-bloque sous le nom « jouer-bloque »)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

a = 'if(!/^(itch|ng|gj|y8|cg|pk|pg|dc|kg)$/.test(q))return;'
b = ('/* V310.243b */if(q){try{(window.__stats=window.__stats||[]);var zOK=q!=="gs"&&/^https?:$/.test(location.protocol)&&!/claude\\.ai|claudeusercontent|anthropic/.test(location.hostname)&&!/[?&]nostat=1/.test(location.search)&&localStorage.getItem("skipgc")!=="t";'
     'var zTr=function(){var t=performance.now()/1000;return t<3?"0-3":t<8?"3-8":t<15?"8-15":t<30?"15-30":"30plus";};'
     'var zS=function(k){try{window.__stats.push(k,k+"-"+q);if(!zOK)return;var kk="cst-fu-"+k;if(localStorage.getItem(kk))return;localStorage.setItem(kk,"1");fetch("https://script.google.com/macros/s/AKfycbxFiuYqwJzJ7XlKYMkvvJ_lH8ZVk4znGWgh9TeY3YSZ3c_lsDI_dlHhhy7SYcNg3mIaIQ/exec?action=ev&e="+k+"&s="+encodeURIComponent(q),{mode:"no-cors",keepalive:true,cache:"no-store"}).catch(function(){});}catch(e){}};'
     'var zQ=function(){if(window.__zipIn||window.__zipQ)return;window.__zipQ=1;zS("zip-quitte-"+zTr()+"s");};addEventListener("pagehide",zQ);document.addEventListener("visibilitychange",function(){if(document.visibilityState==="hidden")zQ();});}catch(e){}}'
     + a)
rep(a, b)
rep('function stat(name) { try {', 'function stat(name) { try { if (name === "partie-lancee") window.__zipIn = 1; else if (name === "jouer" && PORTAL && !window.__jbT) { window.__jbT = setTimeout(() => { try { if (window.__zipIn || document.visibilityState !== "visible") return; let md = "x"; try { md = String(G.mode || "x"); } catch (e) {} stat("jouer-bloque-" + Math.floor((window.__plPct || 0) / 20) * 20 + "-h" + (window.__hidN || 0) + "-" + md); } catch (e) {} }, 20000); } /* V310.243b */')
rep('...["0-3", "3-8", "8-15", "15-30", "30plus"].flatMap(t => [[new RegExp("^site-quitte-" + t + "s$"), "site-quitte-" + t + "s"], [new RegExp("^site-pret-" + t + "s$"), "site-pret-" + t + "s"]]) /* V310.241a */];',
    '...["0-3", "3-8", "8-15", "15-30", "30plus"].flatMap(t => [[new RegExp("^site-quitte-" + t + "s$"), "site-quitte-" + t + "s"], [new RegExp("^site-pret-" + t + "s$"), "site-pret-" + t + "s"], [new RegExp("^zip-quitte-" + t + "s$"), "zip-quitte-" + t + "s"]]) /* V310.241a · V310.243b */, [/^jouer-bloque-/, "jouer-bloque"] /* V310.243b */];')
open(p, "w", encoding="utf-8").write(s); print("243b ok")
