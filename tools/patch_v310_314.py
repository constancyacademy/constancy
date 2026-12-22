# V310.314 · base V310.313, rien d'autre du validé ne change
#   · fumée des dégâts : liée à la voiture cassée seulement (bouffées effacées quand on change de voiture, rien n'est émis par une voiture qui n'est pas celle des dégâts, bouffées jamais figées en l'air)
#   · mesure ?fps=1 : chaque relevé de 30 s porte son numéro de fenêtre, le calcul (ms), le rendu (ms), les dessins, la définition, halo/filtre et la part d'images lentes
#   · banc d'essai ?diag=1 : 9 réglages de 5 s chacun, voiture arrêtée, pour trouver sur le vrai matériel ce qui fait tomber les i/s (rien ne change sans ?diag=1)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# ---------- fumée liée à la voiture cassée ----------
rep("function dmgTick(dt) { if (DMG.off || !P) return; const m = dmgMesh(); if (!m) return; const L = (P.dmgs && P.dmgs[P.car]) || [];\n  if (m !== DMG.mesh || DMG.car !== P.car || DMG.dirty",
    "function dmgSmkClear() { for (const p of DMG.smk) { p.t = p.life; if (p.s.visible) p.s.visible = false; } } /* V310.314 */\n"
    "function dmgTick(dt) { if (DMG.off || !P) return; const m = dmgMesh(); if (!m) { if (DMG.mesh) { DMG.mesh = null; dmgSmkClear(); } return; } const L = (P.dmgs && P.dmgs[P.car]) || [];\n"
    "  if (m !== DMG.mesh || DMG.car !== P.car) dmgSmkClear(); /* V310.314 (Thomas 22.12 : « on en prend une autre, elle fume aussi ») : les bouffées de l'ancienne voiture ne restent pas autour de la suivante */\n"
    "  if (m !== DMG.mesh || DMG.car !== P.car || DMG.dirty")
rep("function dmgBuild(m) { dmgRestore(m); const L = (P.dmgs && P.dmgs[P.car]) || []; m.userData.dmgBB = null; if (!L.length) return;",
    "function dmgBuild(m) { dmgRestore(m); const L = (P.dmgs && P.dmgs[P.car]) || []; m.userData.dmgBB = null; m.userData.dmgFor = null; if (!L.length) return; m.userData.dmgFor = P.car;")
rep("DMG.smT -= dt; if (bb && lv >= 0.5 && DMG.smT <= 0 && !G.inside) {",
    "DMG.smT -= dt; if (bb && lv >= 0.5 && DMG.smT <= 0 && !G.inside && m.parent && m.userData.dmgFor === P.car) { /* V310.314 : seule la voiture des dégâts fume */")

# ---------- mesure ?fps=1 enrichie ----------
rep('const FPSC = { on: /[?&]fps=1/.test(location.search), n: 0, t: 0, el: null };',
    'const FPSC = { on: /[?&](fps|diag)=1/.test(location.search), n: 0, t: 0, el: null };')
rep('const FPSL = { a: {}, t: 0, gpu: null };',
    'const FPSL = { a: {}, t: 0, gpu: null, w: 0, nf: 0, nl: 0, cs: 0, rs: 0, ds: 0, lt: 0, rf: 0, dc: 0, wr: 0 }; /* V310.314 : fenêtre, calcul, rendu, dessins, images lentes */\n'
    'function fpsFrame() { const nw = performance.now(); if (!FPSL.wr && renderer) { FPSL.wr = 1; const R0 = renderer.render; renderer.render = function (a, b) { const t0 = performance.now(); R0.call(this, a, b); FPSL.rf += performance.now() - t0; FPSL.dc += this.info.render.calls; }; }\n'
    '  if (FPSL.lt) { const iv = nw - FPSL.lt; FPSL.nf++; if (iv > 20) FPSL.nl++; FPSL.cs += loop.cpu || 0; FPSL.rs += FPSL.rf; FPSL.ds += FPSL.dc; if (DIAG.on) diagFrame(iv); } FPSL.lt = nw; FPSL.rf = 0; FPSL.dl = FPSL.dc; FPSL.dc = 0; }\n'
    'function fpsSuf() { const n = Math.max(1, FPSL.nf), pr = renderer ? renderer.getPixelRatio() : 0; const s = "-w" + FPSL.w + "-c" + Math.round(FPSL.cs / n) + "-r" + Math.round(FPSL.rs / n) + "-d" + Math.round(FPSL.ds / n) + "-p" + Math.round(pr * 100) + "-fx" + (typeof FXR !== "undefined" && FXR.on ? 1 : 0) + "ng" + (cv.classList.contains("nograde") ? 1 : 0) + "-l" + Math.round(FPSL.nl / n * 100); FPSL.nf = FPSL.nl = FPSL.cs = FPSL.rs = FPSL.ds = 0; return s; }\n'
    'function fpsSend(nm) { window.__fpsq = (window.__fpsq || []).concat([nm]); try { fetch(VERIFY_URL + "?action=ev&e=" + encodeURIComponent(nm) + "&s=fpstest" + devQ(), { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {}); } catch (e) {} }\n'
    '/* V310.314 · banc d\'essai ?diag=1 : sur le vrai matériel, voiture arrêtée, chaque réglage 5 s (après 1,5 s de mise en place), pour savoir ce qui fait tomber les i/s */\n'
    'const DIAG = { on: /[?&]diag=1/.test(location.search), st: 0, i: 0, t0: 0, n: 0, nl: 0, c: 0, r: 0, d: 0, ms: 0, res: [], el: null, snap: null, hid: [] };\n'
    'const DIAG_K = ["base", "def1", "sanshalo", "sansfiltre", "vue55", "sansombres", "sansvehicules", "sanspietons", "base2"];\n'
    'function diagGpu() { if (FPSL.gpu == null) { FPSL.gpu = "x"; try { const gl = renderer.getContext(), ex = gl.getExtension("WEBGL_debug_renderer_info"); const r = String(ex ? gl.getParameter(ex.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER) || "x"); FPSL.gpu = r.replace(/ANGLE|Unspecified Version|Metal Renderer|OpenGL Engine|Direct3D11|vs_5_0|ps_5_0|\\(0x[0-9a-f]+\\)/gi, " ").toLowerCase().replace(/[^a-z0-9]+/g, "_").replace(/^_+|_+$/g, "").slice(0, 28) || "x"; } catch (e) {} } return FPSL.gpu; }\n'
    'function diagApply(k) { const S = DIAG.snap; DIAG.hid.forEach(([o, v]) => { o.visible = v; }); DIAG.hid = []; if (S.sh) { for (const m of SUNSH.cast) m.castShadow = true; renderer.shadowMap.autoUpdate = true; }\n'
    '  renderer.setPixelRatio(k === "def1" ? Math.min(1, S.pr) : S.pr); FXR.on = k === "sanshalo" ? false : S.fx; cv.classList.toggle("nograde", k === "sansfiltre" ? true : S.ng); G.viewK = k === "vue55" ? 0.55 : S.vk; try { fxSize(); } catch (e) {}\n'
    '  if (k === "sansombres" && S.sh) { for (const m of SUNSH.cast) m.castShadow = false; renderer.shadowMap.autoUpdate = false; }\n'
    '  const hide = m => { if (m) { DIAG.hid.push([m, m.visible]); m.visible = false; } }; /* caché au rendu seulement, remis à chaque image pendant la mesure */\n'
    '  if (k === "sansvehicules") { traffic.forEach(a => hide(a.mesh)); rentals.forEach(r => hide(r.mesh)); }\n'
    '  if (k === "sanspietons") scene.traverse(o => { if (!o.isSkinnedMesh || !o.visible) return; for (let q = o; q; q = q.parent) if (q === meMesh || q === carMesh) return; hide(o); }); } /* tous les humains animés sauf le joueur */\n'
    'function diagShow(t) { if (!DIAG.el) { DIAG.el = document.createElement("div"); DIAG.el.style.cssText = "position:fixed;right:8px;top:calc(8px + env(safe-area-inset-top,0px));z-index:99;font:600 11px/1.4 ui-monospace,monospace;color:#fff;background:rgba(10,12,20,.82);padding:8px 10px;border-radius:8px;pointer-events:none;white-space:pre;max-width:70vw;overflow:hidden"; document.body.appendChild(DIAG.el); } DIAG.el.textContent = t; }\n'
    'function diagFrame(iv) { const now = performance.now();\n'
    '  if (DIAG.st === 0) { if (G.mode !== "play" || !G.playT0) return; G.idle = 0; const el0 = (now - G.playT0) / 1000, w = Math.max(30 - el0, DEFER.q.length && el0 < 90 ? 1 : 0); if (w > 0) { /* et après les constructions de fond */ diagShow(shT("Banc d\'essai dans " + Math.ceil(w) + " s\\nArrête la voiture en ville, ne touche plus à rien (1 min).", "Benchmark in " + Math.ceil(w) + " s\\nStop the car in town, hands off (1 min).")); return; }\n'
    '    DIAG.snap = { pr: renderer.getPixelRatio(), fx: !!FXR.on, ng: cv.classList.contains("nograde"), vk: G.viewK || 1, sh: !!(SUNSH.on && !SUNSH.cut) }; window.__virtOn = true; DIAG.st = 1; DIAG.i = 0; DIAG.t0 = now; diagApply(DIAG_K[0]); return; }\n'
    '  if (DIAG.st !== 1) return; G.idle = 0; /* ni police ni dino pendant la mesure */ const k = DIAG_K[DIAG.i], el = now - DIAG.t0; for (const h of DIAG.hid) h[0].visible = false;\n'
    '  if (el < 1500) { DIAG.n = DIAG.nl = DIAG.c = DIAG.r = DIAG.d = DIAG.ms = 0; diagShow(shT("Banc d\'essai ", "Benchmark ") + (DIAG.i + 1) + "/" + DIAG_K.length + " · " + k + "\\n" + DIAG.res.map(x => x.txt).join("\\n")); return; }\n'
    '  DIAG.n++; DIAG.ms += iv; if (iv > 20) DIAG.nl++; DIAG.c += loop.cpu || 0; DIAG.r += FPSL.rf; DIAG.d += FPSL.dc;\n'
    '  if (el < 6500) return; const n = Math.max(1, DIAG.n), f = 1000 / (DIAG.ms / n), o = { k, f: +f.toFixed(1), l: Math.round(DIAG.nl / n * 100), c: +(DIAG.c / n).toFixed(1), r: +(DIAG.r / n).toFixed(1), d: Math.round(DIAG.d / n), p: renderer.getPixelRatio() };\n'
    '  o.txt = k.padEnd(13) + String(o.f).padStart(5) + " fps · slow " + o.l + "% · cpu " + o.c + " · gl " + o.r + " ms · " + o.d + " dc · pr " + o.p.toFixed(2); DIAG.res.push(o);\n'
    '  fpsSend("diag-" + k + "-f" + Math.round(o.f) + "-l" + o.l + "-c" + Math.round(o.c) + "-r" + Math.round(o.r) + "-d" + o.d + "-p" + Math.round(o.p * 100) + "-" + diagGpu());\n'
    '  DIAG.i++; DIAG.t0 = now; if (DIAG.i < DIAG_K.length) { diagApply(DIAG_K[DIAG.i]); return; }\n'
    '  diagApply("base"); window.__virtOn = false; DIAG.st = 2; window.__diag = DIAG.res.map(x => Object.assign({}, x, { txt: undefined })); fpsSend("diag-fin-" + Math.round(innerWidth) + "x" + Math.round(innerHeight) + "-dpr" + devicePixelRatio + "-" + diagGpu());\n'
    '  diagShow(shT("Banc d\'essai terminé ✓ (envoyé)\\n", "Benchmark done ✓ (sent)\\n") + DIAG.res.map(x => x.txt).join("\\n")); }')
rep('function fpsTick(dt) { try { fpsMeasure(dt); } catch (e) {} try { voteFrame(); } catch (e) {} /* V310.185 (expert) */ if (!FPSC.on) return; FPSC.n++;',
    'function fpsTick(dt) { try { fpsMeasure(dt); } catch (e) {} try { voteFrame(); } catch (e) {} /* V310.185 (expert) */ if (!FPSC.on) return; try { fpsFrame(); } catch (e) {} FPSC.n++;')
rep('const nm = "fpsq-" + kk + "-min" + Math.round(B.mn) + "-moy" + Math.round(B.s / B.n) + "-" + FPSL.gpu; FPSL.a[kk] = { mn: 1e9, s: 0, n: 0 }; window.__fpsq = (window.__fpsq || []).concat([nm]);',
    'const nm = "fpsq-" + kk + "-min" + Math.round(B.mn) + "-moy" + Math.round(B.s / B.n) + "-" + FPSL.gpu + (kk === "jeu" || !FPSL.a.jeu || !FPSL.a.jeu.n ? fpsSuf() : ""); FPSL.a[kk] = { mn: 1e9, s: 0, n: 0 }; window.__fpsq = (window.__fpsq || []).concat([nm]);')
rep('const now = performance.now(); if (!FPSL.t) FPSL.t = now; if (now - FPSL.t < 30000) return; FPSL.t = now;',
    'const now = performance.now(); if (!FPSL.t) FPSL.t = now; if (now - FPSL.t < 30000) return; FPSL.t = now; FPSL.w++;')
rep("${ri ? ri.render.calls : 0} dessins", "${FPSL.dl || (ri ? ri.render.calls : 0)} dessins")
rep('const GAME_V = "310.313";', 'const GAME_V = "310.314";')
open(p, "w", encoding="utf-8").write(s); print("ok")
