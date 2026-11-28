# V310.139 (expert jeu, 28/11 16h) · DATA D10 + barre de chargement qui ne fige plus à 57 % + aucune carte du coffre pendant la 1re livraison
# python3 tools/patch_v310_139.py index.html (base dbc6061 = V310.138)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, ("introuvable ou multiple", a[:80], s.count(a))
    s = s.replace(a, b)
# 1. D10 : un joueur qui recharge la page (ou revient) gardait son rang sans son étape -> « Dernière étape » vide dans le tableau (13 % des joueurs CrazyGames du 28/11)
rep('if (!PL.rank) PL.rank = +(localStorage.getItem("cst-pl-rank") || 0); if (st[0] <= PL.rank && PL.t) return;',
    'if (!PL.rank) { PL.rank = +(localStorage.getItem("cst-pl-rank") || 0); if (PL.rank) PL.step = localStorage.getItem("cst-pl-step") || PL.step; } /* V310.139 (expert, D10) : le rang revient avec son étape */ if (st[0] <= PL.rank && PL.t) return;')
rep('    const q = "?action=pl&id=" + id + "&s="',
    '    if ((PL.rank || 0) >= 2 && !PL.step) { try { PL.step = localStorage.getItem("cst-pl-step") || ""; } catch (e) {} if (!PL.step) { const f = Object.values(PL_STEPS).find(v => v[0] === PL.rank); PL.step = f ? f[1] : "En jeu"; } } /* V310.139 (expert, D10) : jamais d\'étape vide */\n    const q = "?action=pl&id=" + id + "&s="')
# 2. Mesure : nombre de chargements de la page dans cet onglet (2 et plus = rechargement ou plantage relancé par le navigateur) et vrai % téléchargé pendant le chargement
rep('function plTest() {',
    'try { PL.nl = +(sessionStorage.getItem("cst-pl-nl") || 0) + 1; sessionStorage.setItem("cst-pl-nl", String(PL.nl)); } catch (e) { PL.nl = 1; } /* V310.139 (expert) : chargements de la page dans cet onglet */\nfunction plTest() {')
rep('+ (plTest() ? "&t=1" : "");',
    '+ "&nl=" + (PL.nl || 1) + (window.__plReal != null && G.mode !== "play" ? "&rp=" + window.__plReal : "") + (window.__fpsM && window.__fpsM.length ? "&fps=" + Math.round(window.__fpsM[window.__fpsM.length - 1].f) : "") /* V310.139 (expert) : chargements de la page, vrai % téléchargé, images par seconde mesurées en jeu (FPSM) · l’appareil part avec &dv et &os (commande de la BUSINESS du 28/11) */ + (plTest() ? "&t=1" : "");')
# 3. Barre : après 25 s elle ne se fige plus à 57 % (27 joueurs CrazyGames partis devant « 57 % » après 26 à 137 s) · elle avance doucement vers 85 % tant que le téléchargement n'est pas fini, jamais en arrière
rep('fake = window.__pkWait ? 0 : Math.min(.95, (Date.now() - (window.__pkT || t0)) / 25000), pct = Math.round(Math.min(.99, Math.max(real * .9, fake * .6)) * 100); window.__plPct = pct;',
    'fs = (Date.now() - (window.__pkT || t0)) / 1000, fake = window.__pkWait ? 0 : (fs < 25 ? .6 * fs / 25 : .6 + .25 * (1 - Math.exp(-(fs - 25) / 45))), pct = Math.max(window.__plPct || 0, Math.round(Math.min(.99, Math.max(real * .9, fake)) * 100)); window.__plPct = pct; window.__plReal = Math.round(real * 100); /* V310.139 (expert) : la barre ne fige plus à 57 % après 25 s et ne recule jamais (elle retombait de 90 à 60 % juste avant l\'entrée en jeu) */')
# 4. Aucune carte qui couvre l'écran pendant la 1re livraison (BUSINESS 28/11 : « Your chest is waiting · Open » vue dans l'aperçu CrazyGames pendant la 1re livraison) : la carte du coffre n'apparaît qu'après la 1re livraison
rep('function chestToast() { if (!chestDue() || G.mode !== "play" || !G.started || G.inside ||',
    'function chestToast() { if (!chestDue() || G.mode !== "play" || !G.started || G.inside || (P.deliveries || 0) < 1 /* V310.139 (expert) : jamais pendant la 1re livraison */ ||')
# 5. 1re image en moins d'1 s sur les plateformes : écran de chargement en HTML pur, affiché dès les premiers octets, AVANT three.js et le gros script (mesuré : 9,4 s d'écran vide à 400 Ko/s avant le chargement animé), et une 1re ligne de data « Accueil · 0 % » envoyée tout de suite (les joueurs qui partent avant le gros script étaient invisibles dans le tableau)
BOOT0 = '''<div id="boot0" style="display:none;position:fixed;inset:0;z-index:2147482000;flex-direction:column;align-items:center;justify-content:center;background:radial-gradient(ellipse at 50% 40%,#2a0f4a 0%,#0b0418 70%);color:#fff;text-align:center;pointer-events:none"><div style="font:400 34px 'EB Garamond',Georgia,serif;letter-spacing:.06em">Constancy</div><div style="margin-top:18px;width:200px;height:4px;border-radius:4px;background:rgba(255,255,255,.12);overflow:hidden;position:relative"><i style="position:absolute;top:0;left:0;width:34%;height:100%;background:linear-gradient(90deg,transparent,#ff2d95,transparent);animation:b0sh 1.2s linear infinite"></i></div><div style="margin-top:12px;font:600 12px Inter,system-ui,sans-serif;opacity:.7;letter-spacing:.14em">LOADING</div></div>
<style>@keyframes b0sh{0%{transform:translateX(-120%)}100%{transform:translateX(320%)}}</style>
<script>/* V310.139 (expert) : écran de chargement immédiat et 1re ligne de data sur les plateformes, avant three.js et le gros script */(function(){try{var q=String(window.CONSTANCY_PORTAIL||new URLSearchParams(location.search).get("portail")||"").toLowerCase().replace(/[^a-z0-9]/g,""),al={crazygames:"cg",crazy:"cg",poki:"pk",playgama:"pg",newgrounds:"ng",gamejolt:"gj",itchio:"itch"};q=al[q]||q;if(!/^(itch|ng|gj|y8|cg|pk|pg)$/.test(q))return;var b=document.getElementById("boot0");if(b)b.style.display="flex";window.__boot0=performance.now();
if(/[?&]nostat=1/.test(location.search)||localStorage.getItem("skipgc")==="t"||!/^https?:$/.test(location.protocol)||/claude\\.ai|claudeusercontent|anthropic/.test(location.hostname)||localStorage.getItem("cst-pl-rank"))return;var id=localStorage.getItem("cst-pl-id");if(!id){id=Math.random().toString(36).slice(2,10)+Math.random().toString(36).slice(2,6);localStorage.setItem("cst-pl-id",id);}
var U="https://script.google.com/macros/s/AKfycbxFiuYqwJzJ7XlKYMkvvJ_lH8ZVk4znGWgh9TeY3YSZ3c_lsDI_dlHhhy7SYcNg3mIaIQ/exec",go=function(){try{fetch(U+"?action=pl&id="+id+"&s="+q+"&d=1&m=0&nl=1&e="+encodeURIComponent("Accueil · 0 % · "+Math.round(performance.now()/1000)+" s"),{mode:"no-cors",keepalive:true,cache:"no-store"}).catch(function(){});}catch(e){}};go();addEventListener("pagehide",function(){if(window.__plPct==null)go();});}catch(e){}})();</script>
'''
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js">', BOOT0 + '<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js">')
rep('/* ============ Démarrage ============ */', '/* ============ Démarrage ============ */\ntry { const b0 = document.getElementById("boot0"); if (b0) b0.remove(); } catch (e) {} /* V310.139 (expert) : l’écran HTML immédiat laisse la place au chargement animé, dans la même image */')
open(p, "w", encoding="utf-8").write(s); print("ok V310.139")
