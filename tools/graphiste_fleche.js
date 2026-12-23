/* • Graphiste · D6 : flèche de guidage plus minimaliste (proposition du 23.12.2026, 3 formes au choix de Thomas : "chevron", "pointe", "trait")
   Ce fichier ne touche à rien : La fonction est à poser par le • Développeur, le guidage reste son code.
   Pose : dans r3Arrow(), remplacer « spin.add(mk(0x14062a, 0.55, 1.16, 998)); const f = mk(0xc77dff, 0.97, 1, 999); f.position.y = 0.02; spin.add(f); » par « spin.add(r3Shape("chevron")); ». Le reste de r3Arrow et de updateR3Guide ne change pas (même groupe, même inclinaison, même place, même battement).
   Mesuré le 23.12.2026 sur main-315 (rendu logiciel) : 1 dessin et 2 triangles au lieu de 2 dessins et 10 triangles · une texture de 512 px créée une fois · bords lissés par la texture, même sans anticrénelage (téléphone).
   Planche : « • Jeu · Captures/• Graphiste · Flèche de guidage [3 formes · Proposition].jpg » */
function r3Shape(kind) {
  const S = 512, c = document.createElement("canvas"); c.width = c.height = S; const g = c.getContext("2d"), u = S / 3.6; /* 3,6 unités de côté, pointe vers le haut */
  g.translate(S / 2, S / 2); g.scale(u, -u); g.lineCap = g.lineJoin = "round";
  const P = {
    chevron(w) { for (const [y, a] of [[-0.05, 0.6], [1.05, 1]]) { g.globalAlpha = w ? a * a : a; g.lineWidth = 0.36 + w; g.beginPath(); g.moveTo(-0.95, y - 1.05); g.lineTo(0, y); g.lineTo(0.95, y - 1.05); g.stroke(); } g.globalAlpha = 1; },
    pointe(w) { g.lineWidth = 0.18 + w; g.beginPath(); g.moveTo(0, 1.3); g.lineTo(0.84, -1.2); g.lineTo(0, -0.66); g.lineTo(-0.84, -1.2); g.closePath(); g.fill(); g.stroke(); },
    trait(w) { g.lineWidth = 0.34 + w; g.beginPath(); g.moveTo(0, -1.2); g.lineTo(0, 1.2); g.moveTo(-0.9, 0.3); g.lineTo(0, 1.2); g.lineTo(0.9, 0.3); g.stroke(); }
  }, fn = P[kind] || P.chevron;
  const gr = g.createLinearGradient(0, -1.3, 0, 1.3); gr.addColorStop(0, "#9442f2"); gr.addColorStop(1, "#c77dff"); g.strokeStyle = g.fillStyle = gr; fn(0); /* la forme, violet du jeu (0xc77dff au milieu) */
  if (kind === "pointe") { g.globalCompositeOperation = "source-atop"; g.fillStyle = "rgba(255,255,255,.2)"; g.fillRect(-2, -2, 2, 4); } /* moitié gauche plus claire : pli de papier */
  g.globalCompositeOperation = "destination-over"; g.shadowColor = "rgba(20,6,42,.8)"; g.shadowBlur = S * 0.03; g.strokeStyle = g.fillStyle = "rgba(20,6,42,.5)"; fn(0.07); /* liseré et ombre douce derrière : lisible sur la neige comme de nuit */
  const t = new THREE.CanvasTexture(c), m = new THREE.Mesh(new THREE.PlaneGeometry(3.1, 3.1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide, fog: false }));
  m.renderOrder = 999; return m;
}
