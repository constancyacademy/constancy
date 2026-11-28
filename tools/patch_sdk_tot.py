# SDK TÔT, dans la même version que V310.139 (expert jeu, 28/11 16h30) · CrazyGames : SDK chargé dès le haut de la page et loadingStart tout de suite
# Tableau de bord CrazyGames du 27/11 : 97 visites -> 64 « lancent le chargement » -> 57 jouent. 34 % des visites partent avant.
# Le SDK n'était injecté que par le gros script (après les 2,7 Mo de la page) : loadingStart partait tard, rien n'était compté avant.
# Indépendant de V310.139 (aucune ligne commune) : s'applique avant ou après. Seulement sur la porte cg, rien ne change ailleurs.
# python3 tools/patch_sdk_tot.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, ("introuvable ou multiple", a[:80], s.count(a))
    s = s.replace(a, b)
EARLY = '<script>/* V310.139 (expert, SDK tôt) : SDK CrazyGames chargé dès le haut de la page, loadingStart tout de suite (avant : seulement après le gros script) */(function(){try{var q=String(window.CONSTANCY_PORTAIL||new URLSearchParams(location.search).get("portail")||"").toLowerCase().replace(/[^a-z0-9]/g,"");if(q!=="cg"&&q!=="crazygames"&&q!=="crazy")return;window.__cgEarly=performance.now();var sc=document.createElement("script");sc.async=true;sc.src="https://sdk.crazygames.com/crazygames-sdk-v3.js";sc.onload=function(){try{window.__cgSdkT=performance.now();var P=window.CrazyGames.SDK.init();window.__cgInitP=P;P.then(function(){try{if(!window.__cgTitle&&!window.__cgLS){window.CrazyGames.SDK.game.loadingStart();window.__cgLS=performance.now();}}catch(e){}}).catch(function(){});}catch(e){window.__cgEarlyErr=1;}};sc.onerror=function(){window.__cgEarlyErr=1;};document.head.appendChild(sc);}catch(e){window.__cgEarlyErr=1;}})();</script>'
rep('<head><meta charset="utf-8">', '<head><meta charset="utf-8">\n' + EARLY)
rep('window.CrazyGames.SDK.init().then(() => { PSDK.cg = window.CrazyGames.SDK;',
    '(window.__cgInitP || window.CrazyGames.SDK.init()).then(() => { PSDK.cg = window.CrazyGames.SDK; /* V310.139 (SDK tôt) : même init que le haut de la page */')
rep('else if (!PSDK.ready) PSDK.cg.game.loadingStart(); } catch (e) {} /* V310.131',
    'else if (!PSDK.ready && !window.__cgLS) { PSDK.cg.game.loadingStart(); window.__cgLS = performance.now(); } } catch (e) {} /* V310.131')
rep('document.head.appendChild(s2); } } catch (e) {} }; document.head.appendChild(sc); } catch (e) {} })();',
    'document.head.appendChild(s2); } } catch (e) {} }; if (PORTAL === "cg" && window.__cgEarly && !window.__cgEarlyErr) { const w = () => { if (window.__cgInitP) sc.onload(); else if (window.__cgEarlyErr) document.head.appendChild(sc); else setTimeout(w, 50); }; w(); } /* V310.139 (SDK tôt) : le SDK est déjà chargé par le haut de la page, on ne le charge pas 2 fois */ else document.head.appendChild(sc); } catch (e) {} })();')
open(p, "w", encoding="utf-8").write(s); print("ok SDK tôt")
