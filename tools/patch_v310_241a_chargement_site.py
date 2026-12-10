# V310.241a · CONSTANCY.FR · LE CHARGEMENT, MESURÉ PUIS RACCOURCI (tâche 2 de l'Expert jeu, 9/12 22h55)
# Rien ne change sur les plateformes. L'écran épuré par Thomas (239c) n'est PAS redessiné : même logo, mêmes textes, même place, même couleur.
#  a) site-quitte-<0-3|3-8|8-15|15-30|30plus>s si la page se cache ou se ferme avant « Touchez pour entrer », site-pret-<tranche>s à cet instant
#     (envoyés au même point que l'entonnoir, action=ev, une fois par appareil et par nom · posés dès le 1er script, avant three.js et le gros script)
#  b) le trait fin sous « La ville se construit » avance avec le vrai pourcentage (modèles chargés + ville construite), jamais figé plus de 2 s
#  c) les terres lointaines (buildRegions, devantures et détails lointains) se construisent après « Touchez pour entrer », comme sur les plateformes
#     depuis la 195 · le rêve et « Continuer » les attendent derrière le voile « La ville se construit » (jamais de terres qui apparaissent pendant la conduite)
#  d) « Cadeau : +5 000 $ » n'est plus jaune (blanc cassé) · e) accueil-source-vu-<source> repart (la 239c avait retiré la phrase qui l'envoyait)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# a) mesure, dès le 1er script (branche constancy.fr de l'écran immédiat)
a = 'window.__boot0=performance.now();window.__boot0Site=1;'
b = a + ('/* V310.241a */try{(window.__stats=window.__stats||[]);var sOK=/^https?:$/.test(location.protocol)&&!/claude\\.ai|claudeusercontent|anthropic/.test(location.hostname)&&!/[?&]nostat=1/.test(location.search)&&localStorage.getItem("skipgc")!=="t"&&localStorage.getItem("cst-testacc")!=="1"&&!/[?&]createur=1/.test(location.search);'
         'var sSrc=(function(){try{var u=new URL(location.href),q=(u.searchParams.get("s")||u.searchParams.get("utm_source")||"").toLowerCase().replace(/[^a-z0-9]/g,"").slice(0,12);if(q)return q;var a=navigator.userAgent||"";if(/Instagram/.test(a))return"ig";if(/musical_ly|BytedanceWebview|TikTok/.test(a))return"tt";if(/FBAN|FBAV/.test(a))return"fb";var r=(document.referrer||"").toLowerCase();return/instagram\\./.test(r)?"ig":/tiktok\\./.test(r)?"tt":/youtube\\.|youtu\\.be/.test(r)?"yt":/facebook\\./.test(r)?"fb":/(^|\\/\\/)(t\\.co|x\\.com|twitter\\.)/.test(r)?"x":"direct";}catch(e){return"direct";}})();'
         'var sTr=function(){var t=performance.now()/1000;return t<3?"0-3":t<8?"3-8":t<15?"8-15":t<30?"15-30":"30plus";};'
         'var sSend=function(k){try{window.__stats.push(k,k+"-"+sSrc);if(!sOK)return;var kk="cst-fu-"+k;if(localStorage.getItem(kk))return;localStorage.setItem(kk,"1");fetch("https://script.google.com/macros/s/AKfycbxFiuYqwJzJ7XlKYMkvvJ_lH8ZVk4znGWgh9TeY3YSZ3c_lsDI_dlHhhy7SYcNg3mIaIQ/exec?action=ev&e="+k+"&s="+encodeURIComponent(sSrc),{mode:"no-cors",keepalive:true,cache:"no-store"}).catch(function(){});}catch(e){}};'
         'var sQ=function(){if(window.__sitePret||window.__siteQ)return;window.__siteQ=1;sSend("site-quitte-"+sTr()+"s");};addEventListener("pagehide",sQ);document.addEventListener("visibilitychange",function(){if(document.visibilityState==="hidden")sQ();});'
         'window.__sitePretSend=function(){if(window.__sitePret)return;window.__sitePret=1;sSend("site-pret-"+sTr()+"s");};}catch(e){}')
rep(a, b)
rep('window.__stats = [];', 'window.__stats = window.__stats || []; /* V310.241a : garde les mesures posées avant le gros script */')
# même nom dans la liste de l'entonnoir (si un jour elles passent par stat(), elles arrivent quand même au tableau)
rep('[/^partie-importee-ok$/, "precu"]];', '[/^partie-importee-ok$/, "precu"], ...["0-3", "3-8", "8-15", "15-30", "30plus"].flatMap(t => [[new RegExp("^site-quitte-" + t + "s$"), "site-quitte-" + t + "s"], [new RegExp("^site-pret-" + t + "s$"), "site-pret-" + t + "s"]]) /* V310.241a */];')
rep('built.then(() => { bootReady = true;', 'built.then(() => { bootReady = true; try { if (!PORTAL && window.__sitePretSend) window.__sitePretSend(); } catch (e) {} /* V310.241a */ try { if (!PORTAL && RGNL.r) setTimeout(() => { try { RGNL.map = false; regionsLater(); } catch (e) {} }, 250); } catch (e) {} /* V310.241a : les terres pendant « Touchez pour entrer » */')

# b) le trait fin avance avec le vrai pourcentage (constancy.fr seulement, pendant « La ville se construit »)
a = 'const bootP = screen.querySelector(".boot"), autoGo = !!navigator.webdriver || /autostart/.test(location.search) || !!AFTER || PFAST || PAUTO; if (!autoGo) bootP.classList.add("gate", "wait");'
b = a + ' /* V310.241a */ if (!PORTAL && bootP) { const em = bootP.querySelector(".bgW em"); if (em) { em.style.cssText = "animation:none;transform:none;left:0;width:2%;background:linear-gradient(90deg,#ff6fb8,#3ff0ff);transition:width .35s linear"; let pd = 2; const tk = setInterval(() => { try { if (!bootP.isConnected || bootP.classList.contains("ready")) { em.style.width = "100%"; clearInterval(tk); return; } const real = PLOAD.t ? PLOAD.n / PLOAD.t : 0, bw = window.__bwF || 0, tgt = Math.min(99, 4 + 30 * real + 65 * bw); pd = Math.max(pd, tgt, Math.min(tgt + 8, 99, pd + 0.25)); em.style.width = pd.toFixed(1) + "%"; window.__sitePct = Math.floor(pd); } catch (e) { clearInterval(tk); } }, 200); } }'
rep(a, b)

# c) terres après « Touchez pour entrer » aussi sur constancy.fr
rep('ok: () => !!PORTAL && !LIGHT && !CREATOR && !/[?&]terres=0/.test(location.search) };', 'ok: () => !LIGHT && !CREATOR && !/[?&]terres=0/.test(location.search) }; /* V310.241a : aussi sur constancy.fr (lancées dès « Touchez pour entrer », voir siteTerres) */\n'
    'function siteTerres(f) { if (PORTAL || !RGNL.r || RGNL.done) { f(); return; } try { regionsLater(); } catch (e) {} stat("site-attend-terres"); const v = document.createElement("div"); v.className = "dveil"; v.innerHTML = \'<b>Constancy City</b><i></i><small>La ville se construit.</small>\'; document.body.appendChild(v); requestAnimationFrame(() => v.classList.add("on")); const t0 = performance.now(), w = () => { if (!RGNL.done && performance.now() - t0 < 25000) { setTimeout(w, 120); return; } try { stat("site-terres-" + (RGNL.done ? "ok" : "delai") + "-" + Math.round((performance.now() - t0) / 1000) + "s"); } catch (e) {} f(); setTimeout(() => { v.classList.remove("on"); setTimeout(() => v.remove(), 600); }, 250); }; w(); } /* V310.241a */')
rep('stat("jouer"); if (!/noreve/.test(location.search) && !navigator.webdriver && !G.pfast) startDream();', 'stat("jouer"); if (!/noreve/.test(location.search) && !navigator.webdriver && !G.pfast) siteTerres(startDream); /* V310.241a */')
rep("dailyReturn(); const next0 = () => { if (G.newDay) welcomeBack(); else startPlay(); }, next = () => {", "dailyReturn(); const next00 = () => { if (G.newDay) welcomeBack(); else startPlay(); }, next0 = () => siteTerres(next00) /* V310.241a */, next = () => {")

# d) plus de jaune
rep('.boot .bootph .bpGift{color:#ffd36e;', '.boot .bootph .bpGift{color:#f4f1ea;')
# e) accueil-source-vu sans la phrase (239c)
rep('PORTAL ? "" : "siteboot"); /* V310.207b', 'PORTAL ? "" : "siteboot"); try { const c0 = String(SRC_NOW || ""); if (!PORTAL && c0 && c0 !== "direct" && LANG !== "en") stat("accueil-source-vu-" + c0.replace(/[^a-z0-9]/g, "").slice(0, 12)); } catch (e) {} /* V310.241a : envoyée avant par la phrase retirée en 239c */ /* V310.207b')

open(p, "w", encoding="utf-8").write(s); print("241a ok")
