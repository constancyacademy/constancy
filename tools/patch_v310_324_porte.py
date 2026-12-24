#!/usr/bin/env python3
"""V310.324 · Porte du Dino Resort (Thomas, 24.12.2026 15h48 : « je trouve ça intelligent, ça pousse les gens à jouer, à débloquer les
missions […] mettre un message quand on arrive vers la porte, pour que la personne comprenne qu'il faut débloquer »)
1. Le verrou des 2 missions d'origine est remis, devant l'arche, sur la rampe (posée par patch_v310_324_resort.py).
2. Une vraie porte à deux battants avec un cadenas : on voit qu'elle est fermée. Elle s'ouvre toute seule une fois débloquée.
3. Un panneau à l'approche, à pied et en voiture : la porte est verrouillée, et les missions à finir, cochées au fur et à mesure.
4. Une fois débloquée, elle le reste (P.resOpen), même si le joueur change d'objectif et repart à la mission 1.
Mode créateur : jamais de verrou, la porte est ouverte.
Témoin : ?porte=0 (ouvert dès le départ). Usage : python3 tools/patch_v310_324_porte.py index.html assets/i18n"""
import sys, os, re, json
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
I = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"
s = open(f, encoding="utf-8").read()
if "RES_GATE" in s:
    print("déjà posé")
else:
    def rep(a, b):
        global s
        assert s.count(a) == 1, (s.count(a), a[:100])
        s = s.replace(a, b)

    rep('function resLocalInv(x, z) {', '''/* V310.324 · PORTE DU DINO RESORT : fermée tant que 2 missions ne sont pas bouclées (règle n°8), avec un panneau qui dit lesquelles */
const RES_GATE = { on: RES_OK && !/[?&]porte=0/.test(location.search), z: 102.5, k: 0, hit: 0, bye: 0, el: null, key: "", p: null };
function resLocked() { if (!RES_GATE.on || !P || CREATOR || P.dream) return false; if (P.resOpen) return false; if ((P.storyI || 0) < 2) { RES_GATE.p = P; return true; }
  P.resOpen = 1; saveNow(); if (RES_GATE.p === P) { stat("resort-ouvert"); setTimeout(() => notify("gold", "<b>Le Dino Resort est ouvert.</b> Sa porte t'attend au fond du parc.", 8), 9000); } return false; }
function buildResGate() { const D = RES_GATE, g = new THREE.Group(), y0 = resRampY(0, D.z) - RES.y, bar = new THREE.MeshLambertMaterial({ color: 0x2b2036 }), neon = new THREE.MeshBasicMaterial({ color: 0xff2d95 }); g.position.set(RES.c[0], RES.y, RES.c[1]); g.rotation.y = RES.ang; g.userData.noSolid = true;
  const merge = L => { const p = [], n = [], ix = []; let o = 0; for (const [w, h, d, x, y] of L) { const b = new THREE.BoxGeometry(w, h, d), a = b.attributes.position, q = b.attributes.normal; for (let i = 0; i < a.count; i++) { p.push(a.getX(i) + x, a.getY(i) + y, a.getZ(i)); n.push(q.getX(i), q.getY(i), q.getZ(i)); } for (let i = 0; i < b.index.count; i++) ix.push(b.index.getX(i) + o); o += a.count; } const G2 = new THREE.BufferGeometry(); G2.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); G2.setAttribute("normal", new THREE.Float32BufferAttribute(n, 3)); G2.setIndex(ix); return G2; };
  D.leaf = [-1, 1].map(s => { const h = new THREE.Group(), A = [[8.1, 0.22, 0.2, -s * 4.05, 0.35], [8.1, 0.22, 0.2, -s * 4.05, 2.9]]; for (let i = 0; i < 12; i++) A.push([i === 0 || i === 11 ? 0.26 : 0.11, 3.1, 0.14, -s * (0.13 + i * 0.712), 1.65]); h.add(new THREE.Mesh(merge(A), bar), new THREE.Mesh(merge([[8.1, 0.1, 0.24, -s * 4.05, 3.24], [8.1, 0.1, 0.24, -s * 4.05, 1.65]]), neon)); h.position.set(s * 8.12, y0, D.z); g.add(h); return h; });
  { const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d"); x.fillStyle = "#140a1e"; x.beginPath(); x.arc(64, 64, 62, 0, 7); x.fill(); x.strokeStyle = "#ff2d95"; x.lineWidth = 6; x.beginPath(); x.arc(64, 64, 58, 0, 7); x.stroke(); x.strokeStyle = "#fff"; x.lineWidth = 9; x.beginPath(); x.arc(64, 52, 16, Math.PI, 0); x.lineTo(80, 64); x.moveTo(48, 52); x.lineTo(48, 64); x.stroke(); x.fillStyle = "#fff"; x.fillRect(38, 60, 52, 38); x.fillStyle = "#140a1e"; x.beginPath(); x.arc(64, 75, 6, 0, 7); x.fill(); x.fillRect(61, 76, 6, 13);
    const m = D.lock = new THREE.Mesh(new THREE.CircleGeometry(1.25, 28), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c) })); m.position.set(0, y0 + 1.9, D.z + 0.25); g.add(m); }
  scene.add(g); D.g = g; D.k = resLocked() ? 0 : 1; }
/* le panneau : missions déjà faites cochées, celles qui restent à faire en clair */
function resGateCard(show) { const D = RES_GATE; if (!show) { if (D.key) { D.key = ""; D.el.classList.remove("on"); } return; }
  const seq = STORY[P.objective] || STORY.cash, n = P.storyI || 0, key = seq.join() + n; if (key === D.key) return; D.key = key;
  if (!D.el) { const st = document.createElement("style"); st.textContent = "#resGate{order:1;box-sizing:border-box;width:100%;max-width:330px;padding:11px 15px 12px;border-radius:14px;border:1px solid rgba(255,45,149,.6);border-left:3px solid #ff2d95;background:linear-gradient(180deg,rgba(30,20,42,.95),rgba(12,8,18,.97));color:#fff;font:500 13px/1.35 Inter,sans-serif;text-align:left;pointer-events:auto;touch-action:none;transform:translateX(-14px);opacity:0;transition:opacity .25s,transform .25s}#resGate:not(.on){position:absolute;visibility:hidden}#resGate.on{opacity:1;transform:none}#resGate.seul{position:fixed;left:14px;top:110px;z-index:30;width:min(330px,calc(100vw - 28px))}#resGate b{display:block;font-size:14.5px;font-weight:700}#resGate p{margin:2px 0 7px;color:rgba(255,255,255,.85)}#resGate div{display:flex;align-items:center;gap:9px;margin-top:5px;font-weight:600}#resGate i{flex:none;box-sizing:border-box;width:16px;height:16px;border-radius:50%;border:2px solid #ff6fb8}#resGate .ok{color:rgba(255,255,255,.6)}#resGate .ok i{border-color:#5fe39a;background:#5fe39a;position:relative}#resGate .ok i:after{content:'';position:absolute;left:3.5px;top:.5px;width:3px;height:7px;border:solid #10301f;border-width:0 2px 2px 0;transform:rotate(42deg)}@media(orientation:landscape) and (max-height:540px){#resGate{padding:8px 12px 9px;font-size:12.5px}#resGate b{font-size:13.5px}#resGate p{margin-bottom:4px}#resGate div{margin-top:3px}}@media(orientation:portrait){#resGate{align-self:center}}"; document.head.appendChild(st); D.el = document.createElement("div"); D.el.id = "resGate"; (MSGL.el || document.body).appendChild(D.el); if (!MSGL.el) D.el.classList.add("seul"); }
  D.el.innerHTML = "<b>Porte du Dino Resort verrouillée</b><p>Termine ces missions pour l'ouvrir.</p>" + [0, 1].map(i => `<div${i < n ? ' class="ok"' : ""}><i></i><span>${STORY_STEPS[seq[i]].t}</span></div>`).join(""); D.el.classList.add("on"); stat("resort-porte"); }
/* chaque image : le verrou, la porte et le panneau (chassé d'un glissement, il revient à la prochaine approche) */
function resGateTick(dt) { const D = RES_GATE; if (!D.on) return; const play = G.mode === "play" && !!P, shut = resLocked(), o = G.onFoot ? G.me : G.car; if (!D.g) buildResGate(); const now = performance.now(); let near = false;
  if (play && o) { const dx = o.x - RES.c[0], dz = o.z - RES.c[1], dd = Math.hypot(dx, dz); if (dd < RES.R + 90) { const [lx, lz] = resLocalInv(o.x, o.z);
      if (shut) { const lim = RES.R + (G.onFoot ? 4.5 : 8); if (dd < lim) { const k = lim / Math.max(0.01, dd); o.x = RES.c[0] + dx * k; o.z = RES.c[1] + dz * k; if (!G.onFoot && o.v) o.v *= 0.2; D.hit = now; }
        near = now - D.hit < 5000 || (lz > 60 && Math.hypot(lx, lz - D.z) < (G.onFoot ? 30 : 62)); } } }
  if (!near) D.bye = 0; resGateCard(shut && near && play && !D.bye && !G.inside && !G.entering);
  const vis = camera && Math.hypot(camera.position.x - RES.c[0], camera.position.z - RES.c[1]) < 420; D.g.visible = !!vis; if (!vis) { D.k = shut ? 0 : 1; }
  D.k = clamp(D.k + (shut ? -1 : 1) * dt * 0.7, 0, 1); const e = D.k * D.k * (3 - 2 * D.k); D.leaf[0].rotation.y = e * 1.62; D.leaf[1].rotation.y = -e * 1.62; D.lock.visible = shut; }
function resLocalInv(x, z) {''')
    rep('RES.rampG.visible = d < 900; if (!show) return;', 'RES.rampG.visible = d < 900; try { resGateTick(dt); } catch (e) { if (!RES_GATE.err) { RES_GATE.err = 1; console.warn("porte", e); } } if (!show) return;')
    # le panneau vit dans la colonne des messages : même place, même glissement pour le chasser
    rep('if (innerWidth > innerHeight || !(document.querySelector(".chestt")', 'if (innerWidth > innerHeight || !(document.querySelector(".chestt") || RES_GATE.key')
    rep('e.target.closest("#help,#talkie,#voteInv,.note-bar")', 'e.target.closest("#help,#talkie,#voteInv,.note-bar,#resGate")')
    rep('else if (nb || t.id === "voteInv") t.remove();', 'else if (t.id === "resGate") { RES_GATE.bye = 1; RES_GATE.key = ""; t.classList.remove("on"); } else if (nb || t.id === "voteInv") t.remove();')
    open(f, "w", encoding="utf-8").write(s); print("posé")

FR = {"Porte du Dino Resort verrouillée": "Dino Resort gate locked", "Termine ces missions pour l'ouvrir.": "Finish these missions to open it.", "Le Dino Resort est ouvert.": "The Dino Resort is open.", "Sa porte t'attend au fond du parc.": "Its gate is waiting for you at the back of the park."}
T = {  # anglais : de, es, pt, ru
 "Dino Resort gate locked": ("Tor zum Dino Resort verschlossen", "Puerta del Dino Resort cerrada", "Portão do Dino Resort trancado", "Ворота Dino Resort закрыты"),
 "Finish these missions to open it.": ("Schließe diese Missionen ab, um es zu öffnen.", "Termina estas misiones para abrirla.", "Termine estas missões para abri-lo.", "Пройди эти миссии, чтобы открыть их."),
 "The Dino Resort is open.": ("Das Dino Resort ist offen.", "El Dino Resort está abierto.", "O Dino Resort está aberto.", "Dino Resort открыт."),
 "Its gate is waiting for you at the back of the park.": ("Das Tor am Ende des Parks wartet auf dich.", "Su puerta te espera al fondo del parque.", "O portão espera você no fundo do parque.", "Ворота ждут тебя в глубине парка."),
}
for i, lg in enumerate(["en", "de", "es", "pt", "ru"]):
    p = os.path.join(I, lg + ".json")
    if not os.path.exists(p): continue
    raw = open(p, encoding="utf-8").read(); d = json.loads(raw); k = 0
    for a, b in (FR.items() if lg == "en" else [(a, v[i - 1]) for a, v in T.items()]):
        if a not in d: d[a] = b; k += 1
    if k:
        m = re.match(r"\{\n( +)", raw); open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=len(m.group(1))) if m else json.dumps(d, ensure_ascii=False, separators=(",", ":")))
    print(lg, k)
