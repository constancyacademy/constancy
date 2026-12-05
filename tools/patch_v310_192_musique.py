# V310.192 · la musique (Thomas, 5/12 15h11 : « est-ce qu'à un seul moment je t'ai demandé qu'elle continue ensuite quand on joue ? Non… cette musique-là est vraiment pas bonne…
# va choper dans la médiathèque… qu'elle s'estompe avec une puissance constante quand la personne commence le gameplay… il faut certainement pas qu'elle reste en arrière-plan »)
# → le thème synthwave de l'écran titre de constancy.fr (Thomas 15h16 : « les musiques qu'on entend au début… c'était celle-là dont je parlais », le thème rock écarté) à la place de mus_rock · pendant le chargement seulement ·
# fondu à puissance constante (courbe cosinus) sur 3 s dès que la partie commence, puis la musique s'arrête : plus rien en arrière-plan en jeu
import re, sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)
rep('mu.src = "assets/mus_rock.mp3";', 'mu.src = "assets/mus_theme.mp3"; /* V310.192 : thème synthwave de l'écran titre de constancy.fr */')
rep('''const tgt = document.hidden || SND.on === false || cgMute || (typeof RADIO !== "undefined" && RADIO.i) ? 0 : play ? .22 : .5; if (M.g && c) M.g.gain.setTargetAtTime(tgt, c.currentTime, .6); else mu.volume = tgt; } catch (e) {} }, 400);''',
    '''if (M.fin) return; if (play) { /* V310.192 : la partie commence → fondu à puissance constante sur 3 s, puis arrêt */ M.fin = 1; const v0 = M.g ? M.g.gain.value : mu.volume, N = 64, cv = new Float32Array(N); for (let i = 0; i < N; i++) cv[i] = v0 * Math.cos(i / (N - 1) * Math.PI / 2); try { if (M.g && c) { M.g.gain.cancelScheduledValues(c.currentTime); M.g.gain.setValueCurveAtTime(cv, c.currentTime, 3); } else { let k = 0; const st = setInterval(() => { k++; mu.volume = Math.max(0, cv[Math.min(N - 1, Math.round(k / 30 * (N - 1)))]); if (k >= 30) clearInterval(st); }, 100); } } catch (e) {} setTimeout(() => { try { mu.pause(); stat("son-musique-fin"); } catch (e) {} }, 3300); return; }
          const tgt = document.hidden || SND.on === false || cgMute ? 0 : .55; if (M.g && c) M.g.gain.setTargetAtTime(tgt, c.currentTime, .6); else mu.volume = tgt; } catch (e) {} }, 400);''')
rep("const M = window.__MUS = { el: mu, g: null, lvl: .5 };", "const M = window.__MUS = { el: mu, g: null, lvl: .55 };")
rep('g.gain.value = .5; src.connect(g);', 'g.gain.value = .55; src.connect(g);')
rep('if (!M.g) mu.volume = .5;', 'if (!M.g) mu.volume = .55;')
rep('const GAME_V = "310.191";', 'const GAME_V = "310.192";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612051530', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)
print('V310.192 appliqué')

# 2) Thomas, 15h21 : « SUR TÉLÉPHONE IL N'Y A TOUJOURS PAS DE SON AU DÉBUT SUR CRAZYGAMES » · les navigateurs des téléphones (iPhone surtout) interdisent tout son avant un toucher
# dans la page du jeu (le toucher sur « Play » de CrazyGames est dans leur page, pas la nôtre) · si le son est bloqué 1 s après l'ouverture, un gros bouton « 🔊 Touche pour le son »
# pulse au-dessus de la barre : un toucher et la musique part (n'importe quel toucher marche aussi) · il disparaît dès que le son joue · stat son-bouton-vu / son-demarre-geste
s = open(P, encoding='utf-8').read()
rep('un(); ["pointerdown", "touchstart", "touchend", "mousedown", "keydown", "click"]',
    '''un(); setTimeout(() => { try { if (M.st || (SND.ctx && SND.ctx.state === "running" && !mu.paused) || !document.getElementById("plLoad")) return; const sb = document.createElement("button"); sb.type = "button"; sb.id = "plSnd"; sb.textContent = "🔊 Touche pour le son"; sb.style.cssText = "position:relative;z-index:3;margin:0 auto 14px;display:block;font:800 16px Inter,system-ui,sans-serif;color:#fff;background:rgba(255,45,149,.92);border:0;border-radius:999px;padding:12px 22px;box-shadow:0 0 0 0 rgba(255,45,149,.7);animation:plSndP 1.3s ease-in-out infinite;cursor:pointer"; const ks = document.createElement("style"); ks.textContent = "@keyframes plSndP{0%,100%{box-shadow:0 0 0 0 rgba(255,45,149,.6);transform:scale(1)}50%{box-shadow:0 0 0 12px rgba(255,45,149,0);transform:scale(1.05)}}"; document.head.appendChild(ks); const ov = document.getElementById("plLoad"); const bar = ov.querySelector(".plL"); (bar && bar.parentElement && bar.parentElement.parentElement === ov ? ov.insertBefore(sb, bar.parentElement.previousElementSibling || bar.parentElement) : ov.appendChild(sb)); stat("son-bouton-vu"); sb.addEventListener("click", () => { M.ges = 1; un(); }); const hz = setInterval(() => { if (M.st || !document.getElementById("plLoad")) { clearInterval(hz); try { sb.remove(); } catch (e) {} } }, 300); } catch (e) {} }, 1000); /* V310.192 : son bloqué par le téléphone → bouton « Touche pour le son » */ ["pointerdown", "touchstart", "touchend", "mousedown", "keydown", "click"]''')
open(P, 'w', encoding='utf-8').write(s)
import json
for l, t in [('en', 'Tap for sound'), ('es', 'Toca para el sonido'), ('pt', 'Toque para o som'), ('de', 'Tippe für Ton')]:
    p = 'assets/i18n/%s.json' % l; d = json.load(open(p, encoding='utf-8'))
    if l == 'en': d['🔊 Touche pour le son'] = '🔊 Tap for sound'
    else: d['🔊 Tap for sound'] = '🔊 ' + t
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('V310.192 · bouton du son')
