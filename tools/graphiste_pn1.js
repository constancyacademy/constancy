/* ===== • Graphiste · Modèles 3D · PN1 Père Noël dans le ciel [Traîneau, 5 rennes et banderole « CONSTANCY »] =====
   Demande de Thomas (23.12.2026 18h14) : « un Père Noël qui passe dans le ciel, un peu comme l'avion, avec le mot Constancy derrière ».
   Du 1er au 25 décembre, ordinateur et téléphone. Un seul dessin en tout (traîneau, rennes, banderole et poussière d'or dans le même maillage, 12 000 triangles) et zéro entre deux passages.
   En ville, on ne voit le ciel qu'entre deux rangées d'immeubles : il vole donc dans l'axe de la rue du joueur, et la banderole pend en travers derrière le traîneau, face au joueur.
   Deux passages, l'un puis l'autre : 0. il arrive de très loin devant, fondu dans la couleur du ciel, et passe au-dessus du joueur · 1. il le double par-dessus, l'accompagne 14 s, banderole devant lui, puis s'en va au loin.
   Il ne surgit et ne disparaît jamais dans l'image. Il passe au-dessus des toits quand la rue tourne.
   Le fichier (assets/3d/pn1_pere_noel.glb) part à l'entrée en jeu, le programme est préparé pendant l'écran de chargement.
   ?pn1=0 coupe tout · ?pn1=1 (ou 2 pour commencer par le second passage) le fait voler tout de suite, à toute date (essai). L'avion à banderole ne change pas. */
const PN1 = { on: 1, test: 0, st: 0, m: null, U: null, t: 0, wait: 14, fly: 0, warm: 0, mode: 0, n: 0, s: 0, vs: 0, hold: 0, psi: 0, lat: 0, y: 60, vy: 0, roll: 0, ax: 0, az: 0, vx: 0, vz: 0, px: 0, pz: 0 };
(function () { try { const q = /[?&]pn1=(\d)/.exec(location.search); if (q && q[1] === "0") PN1.on = 0; if (q && +q[1] > 0) { PN1.test = 1; PN1.wait = 1; PN1.n = q[1] === "2" ? 1 : 0; } } catch (e) {} })();
const PN1_FAR = 900, PN1_S = 2.3, PN1_L = 17, PN1_H = 4.4, PN1_AHEAD = 68;
function pn1Season() { if (PN1.test) return true; try { const d = xmasDay(); return d >= 1 && d <= 25; } catch (e) { return false; } }
/* le mot : mêmes lettres que la banderole de l'avion, crème sur rouge, liseré or · bande du bas blanche pour les pièces colorées par leurs sommets */
function pn1Tex() { const c = document.createElement("canvas"); c.width = 1024; c.height = 320; const g = c.getContext("2d"); g.fillStyle = "#ffffff"; g.fillRect(0, 0, 1024, 320);
  g.fillStyle = "#8e0b16"; g.fillRect(0, 0, 1024, 265); g.fillStyle = "#ffc845"; g.fillRect(0, 0, 1024, 12); g.fillRect(0, 253, 1024, 12);
  g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#fff6e2"; let fs = 190; const w = "CONSTANCY"; do { fs -= 4; g.font = "900 " + fs + "px Georgia, 'Times New Roman', serif"; } while (g.measureText(w).width > 972 && fs > 60); g.fillText(w, 512, 140);
  const t = new THREE.CanvasTexture(c); t.anisotropy = 4; return t; }
/* un seul maillage : le modèle (couleurs et lumière cuites dans les sommets), la corde, la banderole recto et verso, la poussière d'or
   aP = (sorte, phase du corps, phase ou position, poids) · sorte 0 renne, 1 traîneau, 2 corde et banderole, 3 poussière */
function pn1Geo(src) { const p0 = src.attributes.position, c0 = src.attributes.color, u0 = src.attributes.uv, P = [], C = [], T = [], A = [], I = [];
  for (let i = 0; i < p0.count; i++) { const b = c0.getW(i) / (c0.normalized ? 255 : 1), bp = b > 1 ? b / 255 : b, deer = bp < 0.97; P.push(p0.getX(i) * PN1_S, p0.getY(i) * PN1_S, p0.getZ(i) * PN1_S);
    const k = c0.normalized ? 1 / 255 : 1; C.push(c0.getX(i) * k, c0.getY(i) * k, c0.getZ(i) * k); T.push(0.5, 0.05); A.push(deer ? 0 : 1, bp, deer ? u0.getX(i) : 0, deer ? u0.getY(i) : 0); }
  for (let i = 0; i < src.index.count; i++) I.push(src.index.getX(i));
  const v = (x, y, z, r, g, b, u, w, k, bp, s, q) => { P.push(x, y, z); C.push(r, g, b); T.push(u, w); A.push(k, bp, s, q); return P.length / 3 - 1; };
  /* banderole en travers, sous le traîneau et derrière lui, tenue par une barre dorée et deux cordes · bouts un peu en arrière */
  const yT = -2.0, W2 = PN1_L / 2, zc = x => -7.5 - (x / W2) * (x / W2) * 1.6, N = 20, gold = [0.95, 0.72, 0.28];
  const bar = (x0, y0, z0, x1, y1, z1, e, f0, f1) => { const q = [[-e, 0], [0, e], [e, 0], [0, -e]].map(([a, b]) => [v(x0 + (x1 === x0 ? a : 0), y0 + b, z0 + (x1 === x0 ? 0 : a), ...gold, 0.5, 0.05, 2, 0, 0, f0), v(x1 + (x1 === x0 ? a : 0), y1 + b, z1 + (x1 === x0 ? 0 : a), ...gold, 0.5, 0.05, 2, 0, 0, f1)]); for (let i = 0; i < 4; i++) { const [a, b] = q[i], [c, d] = q[(i + 1) % 4]; I.push(a, b, c, b, d, c, a, c, b, b, c, d); } };
  for (let i = 0; i < 6; i++) { const a = -W2 - 0.3 + (PN1_L + 0.6) * i / 6, b = -W2 - 0.3 + (PN1_L + 0.6) * (i + 1) / 6; bar(a, yT + 0.1, zc(a), b, yT + 0.1, zc(b), 0.12, 0, 0); }
  for (const x of [1, -1]) bar(x * 1.0, 1.4, -3.3, x * W2 * 0.8, yT + 0.1, zc(W2 * 0.8), 0.06, 0, 0);
  for (const side of [1, -1]) { const o = P.length / 3; for (let i = 0; i <= N; i++) for (let j = 0; j < 3; j++) { const f = i / N, x = (f - 0.5) * PN1_L, g = j / 2;   /* le mot se lit de gauche à droite, de devant comme de derrière */
        v(x, yT - g * PN1_H, zc(x) + 0.03 * side, 1, 1, 1, side > 0 ? f : 1 - f, 1 - g * 265 / 320, 2, 0, f, g); }
    for (let i = 0; i < N; i++) for (let j = 0; j < 2; j++) { const a = o + i * 3 + j, b = a + 1, c = a + 3, d = a + 4; if (side > 0) I.push(a, b, c, b, d, c); else I.push(a, c, b, b, c, d); } }
  let sd = 7; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 64; i++) { const x = (rnd() - 0.5) * 7, y = 0.5 + rnd() * 5, s = i / 64, q = [[0, 1], [0.62, 0], [0, -1], [-0.62, 0]].map(([a, b], j) => v(x, y, j, 1, 0.86, 0.5, 0.5, 0.05, 3, s, a, b)); I.push(q[0], q[2], q[1], q[0], q[3], q[2]); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(C, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(T, 2)); g.setAttribute("aP", new THREE.Float32BufferAttribute(A, 4)); g.setIndex(I);
  g.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, 3, 0), 62); return g; }
function pn1Mat() { const U = PN1.U = { uPT: { value: 0 }, uPV: { value: 0 }, uPB: { value: 1 } }, m = new THREE.MeshBasicMaterial({ map: pn1Tex(), vertexColors: true }); m.userData.noSnow = true; m.name = "pn1";
  m.onBeforeCompile = sh => { sh.uniforms.uPT = U.uPT; sh.uniforms.uPV = U.uPV; sh.uniforms.uPB = U.uPB;
    sh.vertexShader = "attribute vec4 aP; uniform float uPT; uniform float uPB;\n" + sh.vertexShader.replace("#include <begin_vertex>", `#include <begin_vertex>
      float pS = 1.0; if (aP.x < 1.5) vColor.rgb *= uPB;
      if (aP.x < 0.5) { float g = uPT * 7.5, h = g + aP.z * 6.2832; transformed.z += sin(h) * aP.w * 1.0; transformed.y += (cos(h) * 0.45 + 0.1) * aP.w; transformed.y += sin(g + aP.y * 6.2832) * 0.2; }
      else if (aP.x < 1.5) { transformed.y += sin(uPT * 1.7) * 0.16; }
      else if (aP.x < 2.5) { transformed.y += sin(uPT * 1.7) * 0.16; transformed.z += (sin(aP.z * 11.0 - uPT * 3.6) * 0.5 + sin(uPT * 2.3) * 0.35 - 0.7) * aP.w; }
      else { float l = fract(aP.y + uPT * 0.16); pS = (1.0 - l) * min(1.0, l * 12.0) * (0.55 + 0.45 * sin(uPT * 9.0 + aP.y * 91.0)); transformed.z = -3.0 - l * 34.0; transformed.x *= 0.5 + l * 1.6; transformed.y = transformed.y * (0.7 + l) + 1.0 - l * l * 4.0; }`)
      .replace("#include <project_vertex>", `vec4 mvPosition = modelViewMatrix * vec4(transformed, 1.0); if (aP.x > 2.5) mvPosition.xy += aP.zw * 0.55 * pS; gl_Position = projectionMatrix * mvPosition;`);
    sh.fragmentShader = "uniform float uPV;\n" + sh.fragmentShader.replace("#include <fog_fragment>", `#include <fog_fragment>
      #ifdef USE_FOG
        gl_FragColor.rgb = mix(fogColor, gl_FragColor.rgb, uPV);
      #endif`); };
  return m; }
function pn1Load() { PN1.st = 1; try { new THREE.GLTFLoader().load("assets/3d/pn1_pere_noel.glb", g => { try { let s = null; g.scene.traverse(o => { if (o.isMesh && !s) s = o; }); const m = PN1.m = new THREE.Mesh(pn1Geo(s.geometry), pn1Mat()); m.name = "pn1_pere_noel"; m.castShadow = m.receiveShadow = false; m.raycast = function () {}; m.userData.keepCPU = true; m.userData.dyn = true; m.rotation.order = "YXZ"; m.frustumCulled = false; m.position.set(0, -400, 0); m.scale.setScalar(0.001); m.visible = true; scene.add(m); s.geometry.dispose(); PN1.warm = 3; PN1.st = 2; } catch (e) { PN1.st = 3; } }, undefined, () => { PN1.st = 3; }); } catch (e) { PN1.st = 3; } }
/* le plus haut sous un point : immeubles des pâtés, tours, relief */
function pn1Top(x, z) { let h = 0; try { h = Math.max(0, GH(x, z) + 6); } catch (e) {} try { const i = Math.floor((x + HALF) / STEP), j = Math.floor((z + HALF) / STEP); for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) { const L = BLOCK_BOXES.get((i + a) + "," + (j + b)); if (L) for (const q of L) { const t = q.length > 4 && isFinite(q[4]) ? q[4] : 14; if (t < 400 && x > q[0] - 7 && x < q[2] + 7 && z > q[1] - 7 && z < q[3] + 7 && t > h) h = t; } } } catch (e) {} return h; }
/* l'axe de la rue : là où regarde la caméra, ramené sur la rue quand on est presque dans son sens (le quadrillage de la ville suit x et z) */
function pn1Axis(first) { const e = camera.matrixWorld.elements; let h = Math.hypot(e[8], e[10]) < 0.15 && !first ? PN1.psi : Math.atan2(-e[8], -e[10]); const me = target(); if (Math.abs(me.x) < HALF + 60 && Math.abs(me.z) < HALF + 60) { const q = Math.round(h / (Math.PI / 2)) * Math.PI / 2; if (Math.abs(h - q) < 0.42) h = q; } return h; }
function pn1Tick(dt) { if (!PN1.on || PN1.st === 3) return; try {
    if (G.mode !== "play" && G.mode !== "map") return; if (!PN1.st) { if (pn1Season()) pn1Load(); return; } const m = PN1.m; if (!m) return;
    if (PN1.warm) { if (--PN1.warm === 0) { m.visible = false; m.frustumCulled = true; m.scale.setScalar(1); } return; }   /* 3 images hors de vue, pendant l'écran de chargement : le programme est prêt avant le premier vol */
    const me = target(), hide = G.mode === "map" || !!G.inside || CINE.on || (typeof DREAM !== "undefined" && DREAM.on) || (typeof MIR !== "undefined" && MIR.on); dt = Math.min(0.1, Math.max(0, dt || 0));
    if (!PN1.fly) { if (m.visible) m.visible = false; if (hide || !pn1Season() || (ACT.on && /^(traineau|renne|hotte)$/.test(ACT.k))) return; PN1.wait -= dt; if (PN1.wait > 0) return;
      PN1.mode = PN1.n++ % 2; PN1.fly = 1; PN1.t = 0; PN1.hold = 0; PN1.psi = pn1Axis(true); PN1.lat = 0; PN1.vy = 0; PN1.roll = 0; PN1.ax = PN1.px = me.x; PN1.az = PN1.pz = me.z; PN1.vx = PN1.vz = 0;
      if (PN1.mode) { PN1.s = -190; PN1.y = 62; PN1.vs = 30; } else { PN1.s = PN1_FAR; PN1.y = 110; PN1.vs = -70; } }
    PN1.t += dt; PN1.U.uPT.value = PN1.t;
    /* le centre du tour suit le joueur sans à-coup (masse et ressort amorti, vitesse comprise) */
    let dx = me.x - PN1.px, dz = me.z - PN1.pz; PN1.px = me.x; PN1.pz = me.z; if (dx * dx + dz * dz > 2500) { PN1.ax += dx; PN1.az += dz; dx = dz = 0; }
    if (dt > 0) { const w = 0.8, tx = dx / dt, tz = dz / dt; PN1.vx += (w * w * (me.x - PN1.ax) + 2 * w * (tx - PN1.vx)) * dt; PN1.vz += (w * w * (me.z - PN1.az) + 2 * w * (tz - PN1.vz)) * dt; PN1.ax += PN1.vx * dt; PN1.az += PN1.vz * dt; }
    /* l'axe du vol tourne avec la rue du joueur */
    const pT = pn1Axis(false), dp = Math.atan2(Math.sin(pT - PN1.psi), Math.cos(pT - PN1.psi)), wl = Math.max(0.2, Math.min(0.7, 90 / Math.max(1, Math.abs(PN1.s)))), wp = Math.max(-wl, Math.min(wl, dp * 0.9)); PN1.psi += wp * dt; const fx = Math.sin(PN1.psi), fz = Math.cos(PN1.psi);
    /* place le long de l'axe, en mètres devant le joueur : jamais plus lent que la voiture quand il vient vers elle */
    const vc = Math.max(0, PN1.vx * fx + PN1.vz * fz), s = PN1.s; let vT; if (PN1.mode) { if (PN1.hold < 14) { vT = Math.min(26, (PN1_AHEAD - s) * 0.42); if (s > PN1_AHEAD - 12) PN1.hold += dt; } else vT = Math.min(70, 10 + (s - PN1_AHEAD) * 0.22); } else vT = -Math.max(13 + Math.max(0, s - 170) * 0.09, vc + 12);
    PN1.vs += (vT - PN1.vs) * Math.min(1, dt * 1.1); PN1.s += PN1.vs * dt;
    if ((PN1.mode && PN1.s > PN1_FAR) || (!PN1.mode && PN1.s < -260)) { PN1.fly = 0; PN1.wait = PN1.test ? 5 : 110; m.visible = false; return; }
    /* centré sur l'axe de la rue quand on roule dedans */
    let x = PN1.ax + fx * PN1.s, z = PN1.az + fz * PN1.s, L = 0; const alongZ = Math.abs(fz) > 0.985, alongX = Math.abs(fx) > 0.985; if ((alongZ || alongX) && Math.abs(x) < HALF && Math.abs(z) < HALF) { const q = alongZ ? x : z, a0 = -HALF + 8, a = a0 + Math.round((q - a0) / STEP) * STEP; if (Math.abs(a - q) < 20) L = a - q; }
    PN1.lat += (L - PN1.lat) * Math.min(1, dt * 0.8); if (Math.abs(fz) > Math.abs(fx)) x += PN1.lat; else z += PN1.lat; x += Math.sin(PN1.t * 0.5) * 1.1 * fz; z -= Math.sin(PN1.t * 0.5) * 1.1 * fx;
    const D = PN1.mode ? 1 : -1, hx = fx * D, hz = fz * D; let top = 0; for (const d of [-14, 0, 14, 35, 60, 90]) top = Math.max(top, pn1Top(x + hx * d, z + hz * d));
    const cy = camera.position.y, as = Math.abs(PN1.s), base = Math.max(0, GH(me.x, me.z)) + 24.5 + as * 0.088 + (PN1.s < 40 ? Math.min(16, (40 - PN1.s) * 0.2) : 0), yT = Math.max(base, top > 0 ? top + 12 : 0, cy > 45 ? cy + 4 + as * 0.1 : 0);
    PN1.vy += (Math.max(-9, Math.min(16, (yT - PN1.y) * 0.8)) - PN1.vy) * Math.min(1, dt * 1.8); PN1.y += PN1.vy * dt; const gs = Math.max(14, Math.abs(PN1.vs + (PN1.vx * fx + PN1.vz * fz)));
    PN1.roll += (Math.max(-0.35, Math.min(0.35, -wp * 0.6)) * D - PN1.roll) * Math.min(1, dt * 2);
    m.position.set(x, PN1.y, z); m.rotation.set(-Math.max(-0.22, Math.min(0.22, PN1.vy / gs)) * 0.6 - 0.04, PN1.psi + (PN1.mode ? 0 : Math.PI) + Math.cos(PN1.t * 0.5) * 0.03, PN1.roll);
    PN1.U.uPV.value = Math.max(0, Math.min(1, (PN1_FAR - PN1.s) / 350)); const nk = typeof nightK === "number" ? nightK : 0; PN1.U.uPB.value = 1 + 0.55 * nk; m.material.color.setScalar(0.98 - 0.04 * nk);   /* la nuit, le traîneau est éclairé par ses lanternes */ m.visible = !hide; } catch (e) { PN1.on = 0; try { if (PN1.m) PN1.m.visible = false; console.warn("pn1", e); } catch (_) {} } }
try { window.__PN1 = () => PN1; } catch (e) {}
