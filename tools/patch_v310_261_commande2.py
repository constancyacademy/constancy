# V310.261 · Fuite n°1 du jour, la 2e commande (Expert 14/12 13h30, tâche 2) · d'abord mesurer : quand un joueur des plateformes part pendant la 2e commande, on note depuis combien de temps il a été payé et où il en est (distance qui reste, cinématique, pas encore de commande, écran ouvert)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
rep('stat("quitte-ecran-" + k + "-" + tr + "s"); } catch (e) {} }',
    'stat("quitte-ecran-" + k + "-" + tr + "s"); if (k === "commande2") { try { const now = performance.now(), sp = G.pay1 ? (now - G.pay1) / 1000 : -1, ts = sp < 0 ? "x" : sp < 10 ? "0-10" : sp < 30 ? "10-30" : sp < 60 ? "30-60" : sp < 120 ? "60-120" : "120plus", M = G.mission, o = G.onFoot ? G.me : G.car; let ph; if (typeof CINE !== "undefined" && CINE.on) ph = "cine"; else if (document.querySelector("#screen:not(.hidden) .card, #screen:not(.hidden) .panel, .chestc, #lookCard")) ph = "ecran"; else if (!M || M.type !== "livraison") ph = "sans"; else { const d = Math.hypot(o.x - M.dx, o.z - M.dz); ph = d < 50 ? "0-50m" : d < 150 ? "50-150m" : d < 300 ? "150-300m" : "300m-plus"; } stat("quitte-commande2-" + ts + "s-" + ph + (G.onFoot ? "-pied" : "")); } catch (e) {} } /* V310.261 : quitte-commande2-<temps depuis la 1re paie>-<où il en est> */ } catch (e) {} }')
# 261b · le toast du défi du jour (« Mission sans choc. Défi du jour : 1/2. ») recouvrait « Livraison suivante · 150 m · +600 $. » pendant les 10 premières secondes de la 2e commande (capture c261) · pendant une commande enchaînée du Jour 1, le défi compte toujours mais ne prend plus la bulle
i=s.find("function dailyAdd(k, v) {"); j=s.find("if (S.prog >= D.n) {", i); assert i>0 and j>i and j-i<1200
blk=s[i:j]; n=blk.count("help(`"); assert n==3, n
s=s[:i]+blk.replace("help(`","dHelp(`")+s[j:]
rep("function dailyAdd(k, v) {", "function dHelp(t, sec) { if (P && (P.day || 1) === 1 && ((G.mission && G.mission.r3) || G.j1Arm)) return; help(t, sec); } /* V310.261b */\nfunction dailyAdd(k, v) {")
# 261c · la bulle « Livraison suivante · # m · +600 $. » était recouverte au bout d'une seconde (« Prime du Jour 1 · ×3. », défi du jour) · elle revient d'elle-même tant que la commande n'est pas prise en main (une fois, 2,4 s après)
rep('if (coupeLast()) stat("coupe-plus-une"); stat("mission-enchainee-" + G.j1N); setTimeout(routeBills, 400); }',
    'if (coupeLast()) stat("coupe-plus-une"); stat("mission-enchainee-" + G.j1N); setTimeout(routeBills, 400); { const M2 = G.mission, h0 = $("help").innerHTML; setTimeout(() => { try { if (G.mission !== M2 || G.mode !== "play") return; const h = $("help"); if (h.innerHTML !== h0 || !h.classList.contains("on")) { h.innerHTML = h0; h.classList.add("on"); G.helpTimer = 4.5; } } catch (e) {} }, 2400); } /* V310.261c */ }')
import re
m=re.search(r'GAME_V = "(310\.[\d.]+)"',s); s=s.replace(m.group(0),'GAME_V = "310.261"',1)
open(p,'w').write(s); print("ok")
