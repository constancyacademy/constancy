# V310.190 · LE SON DÈS L'ÉCRAN DE CHARGEMENT (Thomas, 5/12 10h25-10h27 : « Y a pas de son sur Crazy Games… le son n'enclenche qu'à compter du moment où on va sur le menu…
# on est censé avoir une musique représentative de notre jeu… la plus dynamique possible… les bruitages mis en avant… le son doit figurer dès le début »)
# Plateformes : 1) le moteur du son du jeu est créé dès l'écran de chargement et la musique « mus_rock » (la plus rythmée des 5 : 129 battements/min, la plus forte énergie) part tout de suite
# si la plateforme l'autorise · sinon au tout 1er toucher, clic ou touche, n'importe où (écran de chargement compris, plus besoin d'un bouton du menu) · 2) en jeu, la musique continue
# plus bas sous le moteur et les bruitages, coupée par le bouton du son, la radio, une pub, l'onglet caché ou le réglage « son coupé » de CrazyGames · 3) bruitages des catastrophes
# plus forts (explosions du volcan, séisme, météore ×1,5 · vent du cyclone ×1,4)
import re, sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)
MUS = r''' /* V310.190 : le son dès l'écran de chargement (musique + moteur du son), déverrouillé au 1er geste n'importe où si la plateforme ne l'autorise pas d'office */
      try { try { audioInit(); } catch (e) {} const mu = new Audio(); mu.src = "assets/mus_rock.mp3"; mu.loop = true; mu.preload = "auto"; mu.setAttribute("playsinline", ""); const M = window.__MUS = { el: mu, g: null, lvl: .5 };
        try { const c = SND.ctx; if (c) { const src = c.createMediaElementSource(mu), g = c.createGain(); g.gain.value = .5; src.connect(g); g.connect(c.destination); M.g = g; } } catch (e) { M.g = null; } if (!M.g) mu.volume = .5;
        const un = () => { try { audioInit(); } catch (e) {} try { const c = SND.ctx; if (c && c.state !== "running") c.resume().catch(() => {}); } catch (e) {} try { if (mu.paused) { const pr = mu.play(); if (pr && pr.catch) pr.catch(() => {}); } } catch (e) {} try { if (SND.ctx && SND.ctx.state === "running" && !mu.paused && !M.st) { M.st = 1; stat("son-demarre-" + (M.ges ? "geste" : "direct")); } } catch (e) {} };
        un(); ["pointerdown", "touchstart", "touchend", "mousedown", "keydown", "click"].forEach(ev => addEventListener(ev, () => { M.ges = 1; un(); }, { capture: true, passive: true }));
        setInterval(() => { try { if (!M.st) un(); const c = SND.ctx, play = typeof G !== "undefined" && G.mode === "play" && !document.getElementById("plLoad"); let cgMute = false; try { cgMute = !!(PSDK.cg && PSDK.cg.game && PSDK.cg.game.settings && PSDK.cg.game.settings.muteAudio); } catch (e) {}
          const tgt = document.hidden || SND.on === false || cgMute || (typeof RADIO !== "undefined" && RADIO.i) ? 0 : play ? .22 : .5; if (M.g && c) M.g.gain.setTargetAtTime(tgt, c.currentTime, .6); else mu.volume = tgt; } catch (e) {} }, 400); } catch (e) {}
'''
rep('      v.addEventListener("playing", () => { if (!window.__plVid)', MUS + '      v.addEventListener("playing", () => { if (!window.__plVid)')
rep('const t = c.currentTime, out = c.createGain(); out.gain.value = 1; out.connect(c.destination); const s = c.createBufferSource(); s.buffer = SND.boomB', 'const t = c.currentTime, out = c.createGain(); out.gain.value = 1.5; /* V310.190 : catastrophes plus fortes */ out.connect(c.destination); const s = c.createBufferSource(); s.buffer = SND.boomB')
rep('CY.wg.gain.setTargetAtTime(0.42 * k', 'CY.wg.gain.setTargetAtTime(0.6 * k')
rep('const GAME_V = "310.189";', 'const GAME_V = "310.190";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612051100', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)
print('V310.190 appliqué')
