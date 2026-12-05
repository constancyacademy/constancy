# V310.195 · SONS DU JEU COUPÉS PENDANT L'ÉCRAN DE CHARGEMENT (Thomas 5/12 21h18 : « dès qu'on a la vidéo au début, on a les bruits des robots… il faut
# évidemment l'enlever sur le générique de lancement ») · depuis V310.190 le son est ouvert dès l'écran de chargement, et le jeu tourne déjà dessous
# (moteur en dents de scie, sirène, ambiances, bruitages) : tous les sons du jeu passent maintenant par une porte, fermée tant que l'écran de
# chargement est là sur les plateformes, ouverte en 0,4 s quand il part · seule la musique de chargement s'entend (elle passe à côté de la porte)
# + sable : Thomas 21h18 « en bas c'est trop sombre… on ne doit pas dénaturer les couleurs de la ville… juste diminuer ce bug » → le sable garde
#   sa couleur (assombri de 12 % au plus la nuit au lieu de 52 %), le halo rose reste à 35 % sur le sable
import sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('const c = SND.ctx = window.__ac0 || new A();', '''const c = SND.ctx = window.__ac0 || new A();
    /* V310.195 : porte des sons du jeu (fermée sous l'écran de chargement des plateformes, la musique de chargement passe à côté) */ try { const gate = SND.gate = c.createGain(); gate.gain.value = PORTAL && document.getElementById("plLoad") ? 0 : 1; gate.__direct = 1; gate.connect(c.destination); const oc = AudioNode.prototype.connect; AudioNode.prototype.connect = function (d, ...a) { return oc.call(this, d === c.destination && !this.__direct ? gate : d, ...a); };
      if (PORTAL) { const gi = setInterval(() => { try { const ld = !!document.getElementById("plLoad"); gate.gain.setTargetAtTime(ld ? 0 : 1, c.currentTime, ld ? 0.05 : 0.15); if (!ld) clearInterval(gi); } catch (e) {} }, 250); } } catch (e) { SND.gate = null; }''')
rep('const src = c.createMediaElementSource(mu), g = c.createGain(); g.gain.value = .55; src.connect(g); g.connect(c.destination);', 'const src = c.createMediaElementSource(mu), g = c.createGain(); g.gain.value = .55; src.connect(g); g.__direct = 1; /* V310.195 : à côté de la porte des sons */ g.connect(c.destination);')
rep('sm.color.setRGB(1 - 0.52 * nightK, 1 - 0.5 * nightK, 1 - 0.45 * nightK)', 'sm.color.setRGB(1 - 0.12 * nightK, 1 - 0.12 * nightK, 1 - 0.1 * nightK) /* V310.195c (Thomas 21h18 : en bas trop sombre) : couleur gardée */')
open(P, 'w', encoding='utf-8').write(s); print('V310.195c appliqué')
