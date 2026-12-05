# V310.194 · VIDÉO DE CHARGEMENT SUR ORDINATEUR (Thomas 5/12 : « on n'est pas sur du format horizontal… des SFX sur chacune des images, des choses qui
# apportent de la crédibilité, qui excitent le joueur avant même de commencer… différents points de vue… faire défiler les images plus rapidement »)
# Sur ordinateur (souris, écran plus large que haut) : assets/load/v2 = 960 × 540 à 60 i/s, 15 plans (1 toutes les 0,78 s), plein écran, un bruitage
# par plan (tools/video_chargement_pc.py). Le téléphone garde v1 (vertical, 1,08 Mo). Le bruitage s'entend dès que le son de la page est ouvert
# (même règle que la musique : coupé si l'onglet est caché, si le son du jeu ou de CrazyGames est coupé) et s'éteint en 0,6 s quand la partie commence.
import sys, base64
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
P2 = base64.b64encode(open('assets/load/v2_poster.webp', 'rb').read()).decode()
rep('const box = document.createElement("div"); box.id = "plSlides";',
    'const VPC = (() => { try { return !matchMedia("(pointer:coarse)").matches && innerWidth > innerHeight * 1.1; } catch (e) { return false; } })(), PST2 = VPC ? "data:image/webp;base64,' + P2 + '" : PST; /* V310.194 : vidéo horizontale avec bruitages sur ordinateur */\n      const box = document.createElement("div"); box.id = "plSlides";')
rep('bg.style.backgroundImage = "url(" + PST + ")"; box.appendChild(bg);', 'bg.style.backgroundImage = "url(" + PST2 + ")"; box.appendChild(bg);')
rep('v.preload = "auto"; v.poster = PST; v.style.backgroundImage = "url(" + PST + ")"; box.appendChild(v);',
    'v.preload = "auto"; v.poster = PST2; v.style.backgroundImage = "url(" + PST2 + ")"; if (VPC) v.style.cssText += ";left:0;top:0;width:100%;height:100%;transform:none;aspect-ratio:auto;object-fit:cover"; box.appendChild(v);')
rep('v.src = v.canPlayType(\'video/mp4; codecs="avc1.42E01E"\') ? "assets/load/v1.mp4" : "assets/load/v1.webm";',
    'v.src = v.canPlayType(\'video/mp4; codecs="avc1.42E01E"\') ? (VPC ? "assets/load/v2.mp4" : "assets/load/v1.mp4") : (VPC ? "assets/load/v2.webm" : "assets/load/v1.webm"); try { stat(VPC ? "chargement-video-pc" : "chargement-video-tel"); } catch (e) {}')
rep('const kill = setInterval(() => { if (!document.getElementById("plLoad")) { clearInterval(kill); try { v.pause(); v.removeAttribute("src"); v.load(); } catch (e) {} } }, 500);',
    '''const kill = setInterval(() => { if (!document.getElementById("plLoad")) { clearInterval(kill); const end = () => { try { v.pause(); v.removeAttribute("src"); v.load(); } catch (e) {} }; if (!v.muted && v.volume > 0) { let k = 0; const f = setInterval(() => { k++; try { v.volume = Math.max(0, .9 * Math.cos(k / 6 * Math.PI / 2)); } catch (e) {} if (k >= 6) { clearInterval(f); end(); } }, 100); } else end(); } }, 500); /* V310.194 : les bruitages s'éteignent en 0,6 s */
      if (VPC) { const sfx = setInterval(() => { try { if (!document.getElementById("plLoad")) { clearInterval(sfx); return; } let cgMute = false; try { cgMute = !!(PSDK.cg && PSDK.cg.game && PSDK.cg.game.settings && PSDK.cg.game.settings.muteAudio); } catch (e) {} const M = window.__MUS, on = !!(M && M.st && !M.fin) && !document.hidden && SND.on !== false && !cgMute;
        if (on && v.muted) { v.muted = false; v.volume = .9; const pr = v.play(); if (pr && pr.catch) pr.catch(() => { v.muted = true; v.play().catch(() => {}); }); if (!window.__plSfx) { window.__plSfx = 1; try { stat("chargement-bruitages"); } catch (e) {} } } else if (!on && !v.muted) v.muted = true; } catch (e) {} }, 300); }''')
open(P, 'w', encoding='utf-8').write(s)
print('V310.194c appliqué · affiche PC', len(P2), 'car.')
