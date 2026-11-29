# V310.150 (Thomas, 30/11 00h33) · 1) « la barre de chargement reste bloquée à 90 % pendant 20 à 40 s : Assure-toi que ça ne soit plus le cas » · 2) « fais-moi tomber des putains de billets, rajoute des explosions, des feux d'artifice dans tous les sens la première minute »
# 1) La barre valait 90 % × l'avancement des modèles, puis restait figée à 90 % pendant la construction de la ville (la page est bloquée par moments, le JavaScript ne tourne plus) · maintenant : dès que les fichiers sont là, le texte passe à « Starting the engine » et la barre continue de 90 à 99 % toute seule,
#    animée par le navigateur (transform, elle avance même quand la page est bloquée), le % suit aussi (90 → 99 en ~20 s) · la barre ne recule jamais.
# 2) LA PREMIÈRE MINUTE EN JEU (chaque ouverture, une fois) : pluie de billets Constancy autour du joueur (un seul dessin, 60 billets sur ordinateur, 36 sur téléphone), chaque billet attrapé = +$10, feux d'artifice partout pendant 60 s (gros les 8 premières secondes),
#    une explosion de couleurs toutes les 2 à 6 s sur le côté de la route devant le joueur (boule de feu, onde, étincelles, petite secousse), puis tout s'arrête proprement.
import os, re
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
# --- 1) barre
rep('<i style="display:block;height:100%;width:3%;background:linear-gradient(90deg,#ff2d95,#3ff0ff);transition:width .3s"></i>',
    '<i style="display:block;height:100%;width:100%;transform-origin:0 50%;transform:scaleX(.03);will-change:transform;background:linear-gradient(90deg,#ff2d95,#3ff0ff);transition:transform .3s"></i>')
rep('Loading the city · <b>0%</b>', '<span class="plL">Loading the city</span> · <b>0%</b>')
rep('pct = Math.max(window.__plPct || 0, Math.round(Math.min(.99, Math.max(real * .9, fake)) * 100));',
    'pct0 = Math.round(Math.min(.99, Math.max(real * .9, fake)) * 100); if (pct0 !== window.__plP0) { window.__plP0 = pct0; window.__plSt = Date.now(); } if ((real >= .99 || (pct0 >= 80 && Date.now() - window.__plSt > 4000)) && !window.__plR1) { window.__plR1 = Date.now(); try { const bi = ov.querySelector("i"); bi.style.transition = "transform 24s cubic-bezier(.08,.6,.25,1)"; bi.style.transform = "scaleX(.99)"; const lb = ov.querySelector(".plL"); if (lb) lb.textContent = "Starting the engine"; } catch (e) {} } /* V310.150 : plus jamais figée à 90 % */ const pct = Math.max(window.__plPct || 0, window.__plR1 ? Math.round(90 + 9 * (1 - Math.exp(-(Date.now() - window.__plR1) / 9000))) : 0, pct0);')
rep('ov.querySelector("b").textContent = pct + "%"; ov.querySelector("i").style.width = Math.max(3, pct) + "%";',
    'ov.querySelector("b").textContent = pct + "%"; if (!window.__plR1) ov.querySelector("i").style.transform = "scaleX(" + Math.max(3, pct) / 100 + ")";')
# --- 2) première minute
rep('function shopFireworks() {', r'''/* V310.150 (Thomas, 30/11 00h33 : « fais-moi tomber des putains de billets, rajoute des explosions, des feux d'artifice dans tous les sens la première minute ») · une fois par ouverture, les 60 premières secondes en jeu */
const HYPE = { on: false, done: false, t: 0, im: null, b: [], acc: 0, n: 0, cashT: 0, nextBoom: 2.2, booms: [], fm: null, m4: null, q: null, e: null, v: null, s3: null, dir: null };
function hypeStart() { if (HYPE.done || G.mode !== "play") return; HYPE.done = true; HYPE.on = true; HYPE.t = 0; try { stat("hype-debut"); } catch (e) {}
  try { celebrate(60); window.__fwBig = 1; setTimeout(() => { window.__fwBig = 0; }, 8000); shopFireworks(); } catch (e) {}
  try { dreamBillAssets(); const N = TOUCH_DEV() ? 36 : 60, im = new THREE.InstancedMesh(DBILL.geo, DBILL.mat, N); im.frustumCulled = false; im.name = "hypeBillets"; try { im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); } catch (e) {} scene.add(im); HYPE.im = im; HYPE.b = [];
    HYPE.m4 = new THREE.Matrix4(); HYPE.q = new THREE.Quaternion(); HYPE.e = new THREE.Euler(); HYPE.v = new THREE.Vector3(); HYPE.s3 = new THREE.Vector3(0.6, 0.6, 0.6); HYPE.dir = new THREE.Vector3(); for (let i = 0; i < N; i++) HYPE.b.push(hypeBill({}, true)); } catch (e) { HYPE.im = null; } }
function hypeFwd() { const d = HYPE.dir || new THREE.Vector3(); try { camera.getWorldDirection(d); } catch (e) { d.set(0, 0, -1); } d.y = 0; if (d.lengthSq() < 1e-4) d.set(0, 0, -1); return d.normalize(); }
function hypeBill(b, first) { const o = target(), f = hypeFwd(), a = Math.random() * 6.283, r = 2 + Math.random() * 20, cx = o.x + f.x * 12, cz = o.z + f.z * 12; b.x = cx + Math.cos(a) * r; b.z = cz + Math.sin(a) * r; b.g = GH(b.x, b.z); b.y = b.g + (first ? 4 + Math.random() * 26 : 16 + Math.random() * 14); b.vy = -(2.2 + Math.random() * 1.8); b.ph = Math.random() * 6.283; b.sp = 1.5 + Math.random() * 3; b.dead = false; return b; }
function hypeBoom() { const o = target(), f = hypeFwd(), sd = Math.random() < 0.5 ? -1 : 1, fw = 28 + Math.random() * 26, sw = sd * (11 + Math.random() * 12), x = o.x + f.x * fw - f.z * sw, z = o.z + f.z * fw + f.x * sw, y = GH(x, z) + 1.2;
  if (!HYPE.fm) HYPE.fm = new THREE.SpriteMaterial({ map: fireTex("fire"), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }); const mat = HYPE.fm.clone(), grp = new THREE.Group(), parts = [];
  for (let k = 0; k < 9; k++) { const sp = new THREE.Sprite(mat); sp.frustumCulled = false; sp.position.set(x, y, z); grp.add(sp); const a = Math.random() * 6.283, el = Math.random() * 1.1; parts.push({ s: sp, v: new THREE.Vector3(Math.cos(a) * Math.cos(el), Math.sin(el) + 0.5, Math.sin(a) * Math.cos(el)).multiplyScalar(5 + Math.random() * 8), z0: 3 + Math.random() * 3 }); }
  scene.add(grp); HYPE.booms.push({ grp, mat, parts, t: 0 }); try { fwBurst(x, y + 9 + Math.random() * 8, z); } catch (e) {} try { shakeAdd(0.3); } catch (e) {} try { navigator.vibrate && navigator.vibrate(25); } catch (e) {} HYPE.n++; }
function updateHype(dt) { if (!HYPE.on || G.mode !== "play") return; const nw = performance.now(); HYPE.t += Math.min(0.25, Math.max(dt, (nw - (HYPE.lt || nw)) / 1000)); HYPE.lt = nw; const T = HYPE.t, end = T > 60, o = target(); let live = 0;
  if (HYPE.im) { const im = HYPE.im, rr = G.onFoot ? 2.4 : 4.2;
    for (let i = 0; i < HYPE.b.length; i++) { const b = HYPE.b[i]; if (b.dead) { HYPE.m4.makeScale(0, 0, 0); im.setMatrixAt(i, HYPE.m4); continue; } live++;
      b.y += b.vy * dt; b.x += Math.sin(T * b.sp + b.ph) * 1.1 * dt; b.z += Math.cos(T * b.sp * 0.8 + b.ph) * 1.1 * dt;
      if (Math.abs(b.x - o.x) < rr && Math.abs(b.z - o.z) < rr && b.y - b.g < 4) { HYPE.acc++; if (end) b.dead = true; else hypeBill(b); }
      else if (b.y < b.g + 0.05 || Math.hypot(b.x - o.x, b.z - o.z) > 45) { if (end) b.dead = true; else hypeBill(b); }
      HYPE.e.set(Math.sin(T * b.sp + b.ph) * 1.2, T * b.sp * 0.6 + b.ph, Math.cos(T * b.sp * 1.3 + b.ph) * 0.8); HYPE.q.setFromEuler(HYPE.e); HYPE.v.set(b.x, b.y, b.z); HYPE.m4.compose(HYPE.v, HYPE.q, HYPE.s3); im.setMatrixAt(i, HYPE.m4); }
    im.instanceMatrix.needsUpdate = true; if (end && !live) { scene.remove(im); HYPE.im = null; } }
  if (HYPE.acc && (HYPE.cashT -= dt) <= 0) { HYPE.cashT = 0.35; try { addCash(HYPE.acc * 10, true); } catch (e) {} HYPE.got = (HYPE.got || 0) + HYPE.acc; HYPE.acc = 0; }
  if (!end && T >= HYPE.nextBoom) { HYPE.nextBoom = T + (T < 15 ? 2 : 3.5) + Math.random() * 2.5; try { hypeBoom(); } catch (e) {} }
  for (let k = HYPE.booms.length - 1; k >= 0; k--) { const B = HYPE.booms[k]; B.t += dt; const t = B.t; B.parts.forEach(p => { p.s.position.addScaledVector(p.v, dt); p.v.multiplyScalar(Math.max(0, 1 - dt * 2.4)); p.v.y += 2 * dt; p.s.scale.setScalar(p.z0 * (0.5 + Math.min(1, t / 0.2) * 1.7 + t)); }); B.mat.opacity = Math.max(0, 1 - Math.max(0, t - 0.35) / 1.1); if (t > 1.5) { scene.remove(B.grp); B.mat.dispose(); HYPE.booms.splice(k, 1); } }
  if (end && !HYPE.im && !HYPE.booms.length) { HYPE.on = false; try { stat("hype-fin-billets-" + Math.min(200, HYPE.got || 0)); } catch (e) {} } }
window.__hype = () => HYPE;
function shopFireworks() {''')
rep('if (!DR) { setTimeout(giveBonusDM, 2500); setTimeout(() => { confirmPoll(); confirmNudge(); }, 4000); returnStats(); jour1Check(); }',
    'if (!DR) { setTimeout(giveBonusDM, 2500); setTimeout(() => { confirmPoll(); confirmNudge(); }, 4000); returnStats(); jour1Check(); setTimeout(() => { try { hypeStart(); } catch (e) {} }, 700); }')
rep('updateFireworks(dt); updateUfo(dt);', 'updateFireworks(dt); try { updateHype(dt); } catch (e) {} updateUfo(dt);')
open(p, "w", encoding="utf-8").write(s)
w = os.path.join(R, "sw.js"); ws = open(w, encoding="utf-8").read(); ws2 = re.sub(r"const V = 'constancy-\d+';", "const V = 'constancy-202611300045';", ws, count=1); assert ws2 != ws; open(w, "w", encoding="utf-8").write(ws2)
print("OK", n, "remplacements")
