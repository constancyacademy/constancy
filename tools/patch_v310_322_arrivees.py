# V310.322 · F2 · Arrivées Facebook et Instagram sur constancy.fr : personnes ou robots (coordinateur, 23.12.2026 à 11h47, file du • Planificateur) · base V310.321, GAME_V inchangé
#   Avant : le site envoie « arrivee », « arrivee-lien », « site-pret-<temps>s » et « site-quitte-<temps>s », jamais le pourcentage chargé ni le type de visiteur.
#           Depuis le 24.11 : 19 arrivées Facebook et 11 Instagram pour 1 seul « jouer », « site prêt » jamais arrivé depuis Facebook depuis le 10.12.
#   Après (constancy.fr seulement, rien de personnel, une famille et des tranches, tout est écrit dans le NOM de l'étape car la feuille ne garde que le jour, l'étape, la source et le nombre) :
#     · Départ avant l'entrée en jeu, une fois par appareil qui n'a jamais joué :
#         depart-<chargé>-<temps>-<état>-<appareil>-<système>
#         chargé   : p0 (le jeu n'a pas encore démarré, la page arrive) · p1 (barre de 1 à 19 %) · p20 · p40 · p60 · p80 (80 à 99 %) · pret (« Touchez pour entrer » affiché)
#         temps    : 0-3 · 3-8 · 8-15 · 15-30 · 30-60 · 60-120 · 120plus (secondes depuis l'ouverture de la page)
#         état     : actif (page affichée, au moins un geste) · inerte (page affichée, aucun geste) · cache (page jamais affichée)
#         appareil : tel · tab · pc · robot          système : ios · android · windows · mac · linux · autre
#       Le pourcentage est celui de la barre que voit le visiteur (window.__sitePct, V310.306). Les étapes « site-quitte-… » restent telles quelles.
#     · Robot reconnu à sa signature (les 5 robots officiels de Meta : facebookexternalhit, meta-webindexer, meta-externalads, meta-externalagent, meta-externalfetcher ·
#       navigateur piloté : navigator.webdriver ou HeadlessChrome · téléphone annoncé sans écran tactile) :
#         arrivee-robot-<meta|pilote|sanstactile> (source : celle de l'arrivée) et arrivee-lien-robot (source : le code du lien)
#       Il ne compte plus dans aucune étape de visiteur : ni « arrivee », ni « arrivee-lien », ni « site-pret », ni « site-quitte », ni la suite. Son départ : depart-…-robot-….
#     · Page ouverte sans être affichée (préchargement, onglet de fond) : arrivee-cachee-<tel|tab|pc>. L'arrivée normale ne part que si la page s'affiche.
#     · Visiteur normal : « arrivee » et « arrivee-lien » inchangées, plus arrivee-lien-<tel|tab|pc> (source : le code du lien) qui en donne le détail par appareil.
#   Ce que voit le joueur : rien. Le bandeau « ouvre dans ton navigateur » et l'écran de chargement ne changent pas. Le script de la feuille n'est pas touché.
#   Plateformes : rien ne change (tout est derrière « pas de portail »).
#   Témoin : ?f2=0 (mesures d'avant, sans ces étapes).
# usage : python3 tools/patch_v310_322_arrivees.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 1. script d'accueil du site (avant three.js et le gros script) : qui est là
rep('q=al[q]||q;if(!q){var b0=document.getElementById("boot0");',
    'q=al[q]||q;if(!q){/* V310.322 (F2) · qui arrive sur constancy.fr : famille d\'appareil, système, signature de robot, page affichée ou non, geste ou non · aucune donnée personnelle · témoin ?f2=0 */var F2V=window.__f2={vu:1,ge:0,dv:"pc",os:"autre",rb:"",off:/[?&]f2=0\\b/.test(location.search)?1:0};try{if(!F2V.off){var f2u=navigator.userAgent||"",f2m=0;try{f2m=navigator.maxTouchPoints||0;}catch(e){}var f2d="pc";try{if(navigator.userAgentData&&navigator.userAgentData.mobile)f2d="tel";}catch(e){}if(f2d==="pc"){if(/iPad/.test(f2u)||(/Macintosh/.test(f2u)&&f2m>1)||(/Android/.test(f2u)&&!/Mobile/.test(f2u)))f2d="tab";else if(/iPhone|iPod|Android.*Mobile|Mobi/.test(f2u))f2d="tel";}F2V.dv=f2d;F2V.os=/iPhone|iPad|iPod/.test(f2u)||(/Macintosh/.test(f2u)&&f2m>1)?"ios":/Android/.test(f2u)?"android":/Windows/.test(f2u)?"windows":/Macintosh|Mac OS X/.test(f2u)?"mac":/Linux|CrOS/.test(f2u)?"linux":"autre";F2V.rb=/facebookexternalhit|meta-webindexer|meta-externalads|meta-externalagent|meta-externalfetcher/i.test(f2u)?"meta":(navigator.webdriver||/HeadlessChrome/.test(f2u))?"pilote":(f2d==="tel"&&!f2m&&!("ontouchstart" in window))?"sanstactile":"";F2V.vu=document.visibilityState==="hidden"?0:1;document.addEventListener("visibilitychange",function(){if(document.visibilityState!=="hidden")F2V.vu=1;});var f2n=["pointerdown","touchstart","keydown","wheel","mousemove"],f2g=function(e){try{if(e&&e.isTrusted===false)return;F2V.ge=1;f2n.forEach(function(n){removeEventListener(n,f2g,true);});}catch(er){}};f2n.forEach(function(n){addEventListener(n,f2g,{passive:true,capture:true});});}}catch(e){}var b0=document.getElementById("boot0");')

# 2. script d'accueil : un robot reconnu ne compte dans aucune étape de visiteur · le départ avant l'entrée en jeu porte le pourcentage, le temps, l'état, l'appareil et le système
rep('var sSend=function(k){try{window.__stats.push(k,k+"-"+sSrc);if(!sOK)return;var kk="cst-fu-"+k;if(localStorage.getItem(kk))return;',
    'var sSend=function(k,kk){try{window.__stats.push(k,k+"-"+sSrc);if(!sOK)return;if(F2V.rb&&!/robot/.test(k))return;/* V310.322 (F2) */kk="cst-fu-"+(kk||k);if(localStorage.getItem(kk))return;')
rep('var sQ=function(){if(window.__siteQ)return;',
    '/* V310.322 (F2) : départ avant l\'entrée en jeu, une fois par appareil qui n\'a jamais joué */var sDep=function(){try{if(F2V.off||sv||localStorage.getItem("cst-fu-jouer"))return;var p=-1;try{if(typeof window.__sitePct==="number")p=window.__sitePct;}catch(e){}var t=performance.now()/1000;sSend("depart-"+(window.__sitePret?"pret":p<0?"p0":p<20?"p1":"p"+Math.min(80,Math.floor(p/20)*20))+"-"+(t<3?"0-3":t<8?"3-8":t<15?"8-15":t<30?"15-30":t<60?"30-60":t<120?"60-120":"120plus")+"-"+(!F2V.vu?"cache":F2V.ge?"actif":"inerte")+"-"+(F2V.rb?"robot":F2V.dv)+"-"+F2V.os,"depart");}catch(e){}};var sQ=function(){if(window.__siteQ)return;')
rep('var t=performance.now()/1000;window.__siteQ=1;sSend("site-quitte-avant-jouer-"', 'var t=performance.now()/1000;window.__siteQ=1;sDep();sSend("site-quitte-avant-jouer-"')
rep('return;}window.__siteQ=1;sSend("site-quitte-"+sTr()+"s");};', 'return;}window.__siteQ=1;sDep();sSend("site-quitte-"+sTr()+"s");};')

# 3. gros script : l'arrivée (robot, page cachée, visiteur normal)
rep('const SRC_KEYS = new Set(["arrivee", "jouer",',
    '''/* V310.322 (F2 · arrivées Facebook et Instagram : personnes ou robots · coordinateur, 23.12) · constancy.fr seulement, rien de personnel, tout est dans le nom de l'étape (la feuille ne garde que le jour, l'étape, la source et le nombre) · robot reconnu à sa signature (les 5 robots officiels de Meta, navigateur piloté, téléphone annoncé sans écran tactile) : « arrivee-robot-<meta|pilote|sanstactile> » et « arrivee-lien-robot », plus aucune étape de visiteur · page ouverte sans être affichée : « arrivee-cachee-<tel|tab|pc> », l'arrivée normale ne part que si la page s'affiche · visiteur normal : « arrivee » et « arrivee-lien » inchangées, plus « arrivee-lien-<tel|tab|pc> » · le départ avant l'entrée en jeu (« depart-… ») part du script d'accueil · témoin ?f2=0 */
const F2V = (() => { try { if (!PORTAL && window.__f2 && !window.__f2.off) return window.__f2; } catch (e) {} return { vu: 1, ge: 0, dv: "pc", os: "autre", rb: "", off: 1 }; })(), ROBOT = F2V.off ? "" : F2V.rb;
function f2Ev(e, s, key) { try { if (PORTAL || !VERIFY_URL || NOSTAT || !onWeb || TESTACC()) return; const k = "cst-fu-" + key; if (localStorage.getItem(k)) return; localStorage.setItem(k, "1"); fetch(VERIFY_URL + "?action=ev&e=" + e + "&s=" + encodeURIComponent(s || "direct") + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); } catch (er) {} }
/* V310.219b : arrivée par lien, avec le code du lien lui-même (SRC garde la 1re source du navigateur) · V310.322 (F2) : et son détail par appareil */
function arriveeLien(c) { try { if (!c || PORTAL || !VERIFY_URL || NOSTAT || !onWeb || TESTACC()) return; const k = "cst-fu-lien-" + c; if (localStorage.getItem(k)) return; localStorage.setItem(k, "1"); const send = e => fetch(VERIFY_URL + "?action=ev&e=" + e + "&s=" + encodeURIComponent(c) + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); window.__stats.push("arrivee-lien-" + c); send("arrivee-lien"); if (!F2V.off) { window.__stats.push("arrivee-lien-" + F2V.dv + "-" + c); send("arrivee-lien-" + F2V.dv); } } catch (e) {} }
function arrivee() { let c = ""; try { c = String(SRC_NOW || "").toLowerCase().replace(/[^a-z0-9]/g, "").slice(0, 24); } catch (e) {} const go = () => { stat("arrivee"); arriveeLien(c); };
  if (PORTAL || F2V.off) return go();
  if (ROBOT) { stat("arrivee-robot-" + ROBOT); f2Ev("arrivee-robot-" + ROBOT, SRC, "arrivee-robot"); if (c) { try { window.__stats.push("arrivee-lien-robot-" + c); } catch (e) {} f2Ev("arrivee-lien-robot", c, "lien-robot-" + c); } return; }
  if (F2V.vu) return go();
  stat("arrivee-cachee-" + F2V.dv); f2Ev("arrivee-cachee-" + F2V.dv, c || SRC, "arrivee-cachee");
  const on = () => { try { if (document.visibilityState === "hidden") return; document.removeEventListener("visibilitychange", on); } catch (e) {} go(); }; document.addEventListener("visibilitychange", on); }
const SRC_KEYS = new Set(["arrivee", "jouer",''')
rep('if (window.__stats.length < 400) window.__stats.push(...nm); if (NOSTAT || !onWeb || TESTACC()) return; SQ.push(...nm);',
    'if (window.__stats.length < 400) window.__stats.push(...nm); if (NOSTAT || !onWeb || TESTACC()) return; if (ROBOT && !/^arrivee-robot/.test(name)) return; /* V310.322 (F2) : un robot reconnu ne compte dans aucune étape de visiteur (la liste locale window.__stats, elle, reste complète) */ SQ.push(...nm);')
rep('''setTimeout(() => stat("arrivee"), 0);
/* V310.219b : arrivée par lien, avec le code du lien lui-même (SRC garde la 1re source du navigateur) */ setTimeout(() => { try { if (PORTAL || !VERIFY_URL || NOSTAT || !onWeb || TESTACC()) return; const c = String(SRC_NOW || "").toLowerCase().replace(/[^a-z0-9]/g, "").slice(0, 24); if (!c) return; const k = "cst-fu-lien-" + c; if (localStorage.getItem(k)) return; localStorage.setItem(k, "1"); window.__stats.push("arrivee-lien-" + c); fetch(VERIFY_URL + "?action=ev&e=arrivee-lien&s=" + encodeURIComponent(c) + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); } catch (e) {} }, 0);
''', '''setTimeout(arrivee, 0); /* V310.322 (F2) : « arrivee » puis « arrivee-lien », robots et pages jamais affichées rangés à part */
''')
open(p, "w", encoding="utf-8").write(s)
print("ok")
