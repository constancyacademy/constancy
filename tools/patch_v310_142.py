# V310.142 · 1re livraison lisible, point « CLICK AND DRAG » (BUSINESS 16h50 sur V310.139 en ligne, tâche 3 de l'expert) :
# le rond de conduite n'est plus affiché sur un ordinateur sans écran tactile (souris + clavier) · il revient au 1er toucher sur l'écran.
import os, re
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('const joyEl = $("joy"), joyKnob = joyEl.querySelector("i"); let joyId = null, joyO = null;',
    'const joyEl = $("joy"), joyKnob = joyEl.querySelector("i"); let joyId = null, joyO = null; try { if (matchMedia("(pointer:fine)").matches && !(navigator.maxTouchPoints > 0)) { document.body.classList.add("nojoy"); const st = document.createElement("style"); st.textContent = "body.nojoy #joy,body.nojoy #joyHint{display:none!important}"; document.head.appendChild(st); addEventListener("touchstart", () => document.body.classList.remove("nojoy"), { once: true, passive: true }); } } catch (e) {} /* V310.142 : pas de rond « Click and drag » sur un ordinateur sans écran tactile */')
open(p, "w", encoding="utf-8").write(s)
w = os.path.join(R, "sw.js"); ws = open(w, encoding="utf-8").read(); ws2 = re.sub(r"const V = 'constancy-\d+';", "const V = 'constancy-202611281805';", ws, count=1); assert ws2 != ws; open(w, "w", encoding="utf-8").write(ws2)
print("OK", n, "remplacements")
# (suite, fait à la main le 28/11 17h07) assets/snd_ping.mp3 remplacé : l'ancien (1 s, note qui monte de 990 à 1 570 Hz en 0,3 s) sonnait comme un « boing »
# que Thomas entendait comme un « bruit de rebond » à chaque notification (29 appels de sfx.ping) · nouveau : note douce mi6 + harmoniques, 0,55 s, sans glissement, volume 0,5 → 0,32
