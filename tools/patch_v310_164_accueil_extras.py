# V310.164 (suite) · tâches 2 et 3 de l'expert jeu, sur la 1re image de constancy.fr (écran boot0 du site, V310.164)
# 2. Dans le navigateur d'Instagram, Facebook ou TikTok : une ligne au-dessus du logo « Pour jouer à fond, ouvre dans ton navigateur : ••• puis « Ouvrir dans le navigateur ». » · ne bloque rien
#    + stat ouvert-hors-instagram quand un lien ?s=ig s'ouvre hors d'Instagram (le joueur a suivi le conseil)
# 3. « Installer l'appli gratuite » : petit bouton rose néon sous « Jouer maintenant », seulement sur téléphone dans Safari ou Chrome (pas dans une appli, pas déjà installé),
#    il ouvre le guide d'installation dès que le jeu est prêt (stat installer-appli-touche) · « Jouer maintenant » reste le plus gros bouton
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
# ligne « ouvre dans ton navigateur » et bouton d'installation dans l'écran boot0 du site
rep("""window.__boot0=performance.now();window.__boot0Site=1;""",
    """try{var ua=navigator.userAgent||"",ia=/Instagram|FBAN|FBAV|musical_ly|BytedanceWebview|TikTok/.test(ua),ios=/iPhone|iPad|iPod/.test(ua),mob=ios||/Android.*Mobile/.test(ua),sa=window.matchMedia&&matchMedia("(display-mode: standalone)").matches||navigator.standalone;if(ia){var h=document.createElement("div");h.id="b0ia";h.style.cssText="position:absolute;top:calc(14px + env(safe-area-inset-top));left:14px;right:14px;padding:10px 14px;border-radius:14px;background:rgba(11,4,24,.72);border:1px solid rgba(255,255,255,.18);font:600 13px/1.35 Inter,system-ui,sans-serif;text-align:left;pointer-events:none";h.innerHTML='Pour jouer à fond, ouvre dans ton navigateur : touche <b>'+(ios?"•••":"⋮")+'</b> en haut à droite, puis <b>« Ouvrir dans le navigateur »</b>.';b0.appendChild(h);window.__b0ia=1;}else if(mob&&!sa&&!sv){var ib=document.createElement("button");ib.id="b0inst";ib.type="button";ib.style.cssText="all:unset;margin-top:12px;padding:9px 18px;border-radius:999px;border:1.5px solid #ff2d95;color:#ff6fb5;font:700 14px Inter,system-ui,sans-serif;cursor:pointer";ib.textContent="Installer l'appli gratuite";var lg=document.getElementById("b0log");b0.insertBefore(ib,lg||document.getElementById("b0bar"));}}catch(e){}
window.__boot0=performance.now();window.__boot0Site=1;""")
rep("""if(l)l.style.visibility="hidden";if(br)br.style.display="block";};};""",
    """if(l)l.style.visibility="hidden";if(br)br.style.display="block";var ia0=document.getElementById("b0ia"),in0=document.getElementById("b0inst");if(ia0)ia0.style.display="none";if(in0)in0.style.visibility="hidden";if(k==="install"&&g)g.textContent="Le guide s'ouvre dans un instant…";};};""")
rep("""if(l0){l0.addEventListener("click",tap("login"));l0.addEventListener("touchend",tap("login"));}return;}""",
    """if(l0){l0.addEventListener("click",tap("login"));l0.addEventListener("touchend",tap("login"));}var i0=document.getElementById("b0inst");if(i0){i0.addEventListener("click",tap("install"));i0.addEventListener("touchend",tap("install"));}return;}""")
# le jeu : stats et ouverture du guide d'installation
rep('if (window.__tap0 === "login") stat("accueil-touche-tot-compte"); } catch (e) {}', 'if (window.__tap0 === "login") stat("accueil-touche-tot-compte"); if (window.__tap0 === "install") stat("installer-appli-touche"); } catch (e) {}')
rep('if (window.__tap0 === "login" && !PORTAL) setTimeout(() => { const t = document.getElementById("tlogin"); if (t && G.mode === "title") t.click(); }, 60); /* V310.164 */',
    'if (window.__tap0 === "login" && !PORTAL) setTimeout(() => { const t = document.getElementById("tlogin"); if (t && G.mode === "title") t.click(); }, 60); if (window.__tap0 === "install" && !PORTAL) setTimeout(() => { try { if (G.mode === "title") installGuide(); } catch (e) {} }, 60); /* V310.164 */')
rep('try { if (window.__boot0Site) { stat("accueil-image0"); window.__boot0Ms = Math.round(window.__boot0); } } catch (e) {}',
    'try { if (window.__boot0Site) { stat("accueil-image0"); if (window.__b0ia) stat("accueil-conseil-navigateur"); window.__boot0Ms = Math.round(window.__boot0); } if (!PORTAL && SRC === "ig" && !/Instagram|FBAN|FBAV/.test(navigator.userAgent || "")) stat("ouvert-hors-instagram"); } catch (e) {}')
open(p, "w", encoding="utf-8").write(s); print("OK accueil (navigateur, installer)", p)
