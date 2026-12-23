# V310.321 · D6 : flèche violette de guidage, forme « A · Chevron » · base V310.320, GAME_V inchangé
#   Choix de Thomas du 23.12.2026 à 09h21 (carte de choix du fil • Graphiste, 3 formes en image).
#   La forme vient du • Graphiste (branche graphiste-rendu, tools/graphiste_fleche.js, commit 6254a9b) : deux chevrons violets, le second en transparence,
#   dessinés une fois dans une texture de 512 px · 1 dessin et 2 triangles au lieu de 2 dessins et 10 triangles, bords lissés par la texture.
#   Le groupe, l'inclinaison, la place, la rotation et le battement de la flèche ne changent pas (r3Arrow et updateR3Guide gardent tout le reste).
#   Témoin : ?d6=0 garde l'ancienne forme.
# usage : python3 tools/patch_v310_321_fleche.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

rep('function r3Arrow() { if (R3A.g) return R3A.g;',
    '''/* V310.321 (D6, choix de Thomas du 23.12 : forme A · Chevron, dessin du • Graphiste) : deux chevrons violets pointe vers l'avant, le second en transparence, liseré et ombre douce derrière pour rester lisible sur la neige comme de nuit · 3,6 unités de côté dans une texture de 512 px, faite une fois */
function r3Shape() { const S = 512, c = document.createElement("canvas"); c.width = c.height = S; const g = c.getContext("2d"), u = S / 3.6; g.translate(S / 2, S / 2); g.scale(u, -u); g.lineCap = g.lineJoin = "round";
  const fn = w => { for (const [y, a] of [[-0.05, 0.6], [1.05, 1]]) { g.globalAlpha = w ? a * a : a; g.lineWidth = 0.36 + w; g.beginPath(); g.moveTo(-0.95, y - 1.05); g.lineTo(0, y); g.lineTo(0.95, y - 1.05); g.stroke(); } g.globalAlpha = 1; };
  const gr = g.createLinearGradient(0, -1.3, 0, 1.3); gr.addColorStop(0, "#9442f2"); gr.addColorStop(1, "#c77dff"); g.strokeStyle = g.fillStyle = gr; fn(0);
  g.globalCompositeOperation = "destination-over"; g.shadowColor = "rgba(20,6,42,.8)"; g.shadowBlur = S * 0.03; g.strokeStyle = g.fillStyle = "rgba(20,6,42,.5)"; fn(0.07);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(3.1, 3.1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide, fog: false })); m.renderOrder = 999; return m; }
function r3Arrow() { if (R3A.g) return R3A.g;''')
rep('spin.add(mk(0x14062a, 0.55, 1.16, 998)); const f = mk(0xc77dff, 0.97, 1, 999); f.position.y = 0.02; spin.add(f); tilt.add(spin);',
    'if (/[?&]d6=0\\b/.test(location.search)) { spin.add(mk(0x14062a, 0.55, 1.16, 998)); const f = mk(0xc77dff, 0.97, 1, 999); f.position.y = 0.02; spin.add(f); } else spin.add(r3Shape()); /* V310.321 (D6) */ tilt.add(spin);')
open(p, "w", encoding="utf-8").write(s); print("ok")
