# V310.165 · tâche 7 de l'expert jeu (file du 2/12 22h40) : la partie retrouvée le lendemain sur CrazyGames (retour J1 téléphone 2,04 % → 2,74 %)
# La partie est aussi gardée par le module de données du SDK CrazyGames (SDK.data, gardé chez CrazyGames pour un joueur connecté), comme bridge.storage chez Playgama :
# · écriture : copie de chaque sauvegarde, au plus une toutes les 15 s, et tout de suite quand la page passe en arrière-plan
# · lecture : dès que le SDK est prêt (haut de la page), si la copie CrazyGames est plus avancée que la partie du navigateur (jour plus grand, ou +500 $ gagnés), elle la remplace ;
#   si le jeu avait déjà regardé la partie, la page se recharge UNE fois (comme Playgama) · stats cg-data-retrouvee, cg-data-ecrite · porte cg seulement, jamais bloquant
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
# lecture au plus tôt : dans le script du haut de la page, dès que l'init du SDK est faite
rep('P.then(function(){try{if(!window.__cgTitle&&!window.__cgLS){window.CrazyGames.SDK.game.loadingStart();window.__cgLS=performance.now();}}catch(e){}}).catch(function(){});',
    'P.then(function(){try{if(!window.__cgTitle&&!window.__cgLS){window.CrazyGames.SDK.game.loadingStart();window.__cgLS=performance.now();}}catch(e){}try{var K="constancy-beta-v1",d=window.CrazyGames.SDK.data;if(d){var v=d.getItem("cst-partie");if(typeof v==="string"&&v.length>20){var o=JSON.parse(v),l=localStorage.getItem(K),lo=null;try{lo=l?JSON.parse(l):null;}catch(e2){}if(o&&o.day&&(!lo||o.day>(lo.day||0)||(o.day===(lo.day||0)&&(o.earned||0)>(lo.earned||0)+500))){localStorage.setItem(K,v);window.__cgDataRestore=1;if(window.__cgBootRead){var f=0;try{f=sessionStorage.getItem("cst-cgr");}catch(e3){}if(!f){try{sessionStorage.setItem("cst-cgr","1");}catch(e4){}location.reload();return;}}}}}window.__cgDataReady=1;}catch(e){window.__cgDataReady=1;}}).catch(function(){});')
# le gros script note s'il est passé avant la copie (aucune lecture après coup : jamais de partie qui change sous les pieds du joueur)
rep('const store = {\n  load() { try { const r = localStorage.getItem(SAVE_KEY);', 'const store = {\n  load() { try { window.__cgBootRead = 1; const r = localStorage.getItem(SAVE_KEY);')
rep('if (PORTAL === "pg") PSDK.pgLast = js; } catch (e) {} },', 'if (PORTAL === "pg") PSDK.pgLast = js; if (PORTAL === "cg") PSDK.cgLast = js; /* V310.165 : copie dans SDK.data */ } catch (e) {} },')
# écriture : au plus une toutes les 15 s, et en arrière-plan
rep('if (PORTAL === "pg") document.addEventListener("visibilitychange", () => { if (document.hidden) pgFlush(); });',
    'if (PORTAL === "pg") document.addEventListener("visibilitychange", () => { if (document.hidden) pgFlush(); });\nfunction cgFlush() { try { const d = window.CrazyGames && window.CrazyGames.SDK && window.CrazyGames.SDK.data; if (!d || !window.__cgDataReady || !PSDK.cgLast || PSDK.cgLast === PSDK.cgSent) return; PSDK.cgT = Date.now(); d.setItem("cst-partie", PSDK.cgLast); PSDK.cgSent = PSDK.cgLast; window.__cgSaved = (window.__cgSaved || 0) + 1; if (!cgFlush.s) { cgFlush.s = 1; try { stat("cg-data-ecrite"); } catch (e) {} } } catch (e) {} } /* V310.165 (tâche 7) */\nif (PORTAL === "cg") { document.addEventListener("visibilitychange", () => { if (document.hidden) cgFlush(); }); setInterval(() => { let rr = window.__cgDataRestore === 1; try { if (sessionStorage.getItem("cst-cgr") === "1") { rr = true; sessionStorage.setItem("cst-cgr", "2"); } } catch (e) {} if (rr && typeof stat === "function") { window.__cgDataRestore = 2; try { stat("cg-data-retrouvee"); } catch (e) {} } if (Date.now() - (PSDK.cgT || 0) > 15000) cgFlush(); }, 5000); }')
open(p, "w", encoding="utf-8").write(s); print("OK SDK.data CrazyGames", p)
