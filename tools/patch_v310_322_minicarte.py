# V310.322 (L0f) · La mini-carte est dessinée dans le rendu du jeu
#   Mesure du • Testeur sur l'iMac de Thomas (Chrome), le 23.12.2026 à 14h09, même avenue à pleine vitesse, qualité gelée, tranches de 1,8 s alternées :
#     · Mini-carte normale : 24 à 60 i/s, dont 13 tranches sur 21 sous 30 i/s.
#     · Mini-carte rendue invisible sans la retirer (opacité 0) : 57 à 60 i/s, 21 tranches sur 21.
#     · Un rond de même taille avec la même ombre, à la place de la toile : 57 à 60 i/s, 21 sur 21.
#   C'est donc la toile 2D posée par-dessus le jeu qui coûte, ni sa forme, ni son ombre, ni son dessin (il continue dans les 3 cas).
#   Correctif : la toile reste à sa place, invisible (opacité 0), donc mise en page, clic, guide et dessin de la carte inchangés. Son image est envoyée
#   dans une texture et dessinée par une plaque, après la scène, dans la toile du jeu : même rond, même fond, mêmes liserés, mêmes ombres portées
#   (profil exact du flou d'un disque), même bascule 3D en roulant (perspective 380 px, origine au milieu du bord bas).
#   Actif par défaut sur Mac avec Chrome et ses cousins (là où le frein est mesuré). Ailleurs : comme avant.
#   Retour à la toile, tout seul : quand la toile du jeu porte un filtre CSS, une transformation ou une opacité (jumelles de nuit, réveil, carte 3D,
#   image noire réparée, rendu à effets en panne), si l'habillage CSS de la mini-carte n'est plus celui que la plaque reproduit, à la moindre erreur.
#   La plaque n'est dessinée que dans les images de la boucle du jeu (renderFrame0x) : ni dans la photo, ni dans les rendus annexes.
#   Ce qui change à l'image, à connaître :
#     · La mini-carte prend la définition du jeu (elle s'adoucit quand la qualité automatique baisse la définition).
#     · Le voile d'éblouissement du soleil (#glare) passe maintenant aussi sur la mini-carte (5 % au plus, soleil bas tout à gauche).
#       L'assombrissement de l'œil face au soleil (#adapt) est compensé dans la plaque (exact jusqu'à 84 % de blanc).
#   Témoins : ?mmgl=0 (toile comme avant) · ?mmgl=1 (plaque partout, téléphone compris, pour comparer) · ?mmglr=N (image envoyée 1 fois sur N)
#             · console : __MMG.on = false ou true bascule en direct, sans recharger. Compteur ?fps=1 : « carte rendu » ou « carte toile ».
# usage : python3 tools/patch_v310_322_minicarte.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 1. CSS : la toile de la mini-carte devient invisible quand la plaque la remplace
rep('#minimap{box-shadow:0 0 0 1px rgba(255,255,255,.22),0 0 0 5px rgba(12,12,16,.55),0 10px 16px -4px rgba(0,0,0,.55),0 22px 40px -8px rgba(0,0,0,.5),inset 0 0 0 1px rgba(0,0,0,.6)}',
    '#minimap{box-shadow:0 0 0 1px rgba(255,255,255,.22),0 0 0 5px rgba(12,12,16,.55),0 10px 16px -4px rgba(0,0,0,.55),0 22px 40px -8px rgba(0,0,0,.5),inset 0 0 0 1px rgba(0,0,0,.6)}#minimap.mmgl{opacity:0!important}/* V310.322 (L0f) : dessinée dans le rendu du jeu */')

# 2. le bloc
BLOC = r'''/* V310.322 (L0f · mesure du • Testeur sur l'iMac, 23.12 14h09 : mini-carte affichée 24 à 60 i/s en roulant, rendue invisible sans la retirer 57 à 60 sur 21 tranches) : sur Mac avec Chrome, la mini-carte est dessinée dans le rendu du jeu, par une plaque posée après la scène, au lieu d'une toile 2D posée par-dessus · la toile reste à sa place, invisible : mise en page, clic, guide et dessin inchangés · même rond, mêmes liserés, mêmes ombres (profil exact du flou d'un disque), même bascule 3D · retour à la toile quand la toile du jeu porte un filtre CSS (jumelles, réveil, carte 3D) et à la moindre erreur · témoins ?mmgl=0, ?mmgl=1 (partout), ?mmglr=N, et __MMG.on dans la console */
const MMG = (() => { let on = false, rate = 1; try { const q = location.search, ua = navigator.userAgent || ""; on = !/[?&]mmgl=0/.test(q) && (/[?&]mmgl=1/.test(q) || (/Mac/.test(navigator.platform || ua) && /Chrome\//.test(ua) && !!(window.matchMedia && matchMedia("(pointer:fine)").matches))); rate = Math.max(1, +((/[?&]mmglr=(\d+)/.exec(q) || [0, 1])[1]) || 1); } catch (e) {} return { on, rate, live: 0, err: 0, ok: null, vis: 0, al: 1, ad: 0, n: 0, dirty: 1, x: 0, y: 0, R: 80, W: 1, H: 1, lr: 0, cs: null, mat: null }; })(); window.__MMG = MMG;
const MMG_V = "uniform vec2 uO; uniform vec2 uS; uniform float uR; uniform vec2 uT; varying vec2 vQ;\nvoid main() {\n  vec2 q = vec2(position.x, -position.y) * (uR + 64.0);\n  float y = q.y - uR, w = 1.0 - y * uT.y / 380.0;\n  vec2 s = uO + vec2(q.x, y * uT.x) / w;\n  vQ = q;\n  gl_Position = vec4((s.x / uS.x * 2.0 - 1.0) * w, (1.0 - s.y / uS.y * 2.0) * w, 0.0, w);\n}"; /* repère CSS : centre du rond, y vers le bas · bascule : rotateX autour du milieu du bord bas, perspective(380px), comme mmTilt */
const MMG_F = "uniform sampler2D map; uniform sampler2D uP; uniform float uR; uniform float uA; uniform float uK; varying vec2 vQ;\nfloat mmD(float d, float r, float aa) { return clamp((r - d) / aa + 0.5, 0.0, 1.0); }\nvoid main() {\n  float d = length(vQ), aa = max(length(vec2(dFdx(d), dFdy(d))), 0.0001), k = mmD(d, uR, aa), D = uR + 96.0;\n  float a4 = 0.5 * texture2D(uP, vec2(length(vQ - vec2(0.0, 22.0)) / D, 0.5)).g;\n  float a3 = 0.55 * texture2D(uP, vec2(length(vQ - vec2(0.0, 10.0)) / D, 0.5)).r;\n  float a2 = 0.55 * mmD(d, uR + 5.0, aa), a1 = 0.22 * mmD(d, uR + 1.0, aa);\n  vec4 o = vec4(0.0, 0.0, 0.0, a4);\n  o = o * (1.0 - a3) + vec4(0.0, 0.0, 0.0, a3);\n  o = o * (1.0 - a2) + vec4(vec3(12.0, 12.0, 16.0) / 255.0 * a2, a2);\n  o = o * (1.0 - a1) + vec4(a1);\n  float w1 = 1.0 - mmD(d, uR - 1.0, aa), ko = w1 * (1.0 - k);\n  vec3 ci = vec3(27.0, 26.0, 32.0) / 255.0 * (1.0 - 0.6 * w1);\n  vec4 t = texture2D(map, vQ / (2.0 * uR) + 0.5);\n  ci = t.rgb + ci * (1.0 - t.a);\n  gl_FragColor = vec4((ci * k + o.rgb * ko) * uK, k + o.a * ko) * uA;\n}"; /* même ordre de peinture que le navigateur : les 4 ombres portées du CSS de #minimap, de la plus basse à la plus haute, découpées 1 px à l'intérieur du rond (fond opaque) · puis le rond : fond #1b1a20, liseré intérieur sur son dernier pixel, image de la toile · couleurs prémultipliées · bords lissés sur 1 pixel d'écran, mesuré contre la toile */
function mmglLut(R) { const N = 256, D = R + 96, px = new Uint8Array(N * 4), i0e = x => { if (x < 3.75) { const y = (x / 3.75) * (x / 3.75); return Math.exp(-x) * (1 + y * (3.5156229 + y * (3.0899424 + y * (1.2067492 + y * (0.2659732 + y * (0.0360768 + y * 0.0045813)))))); } const y = 3.75 / x; return (0.39894228 + y * (0.01328592 + y * (0.00225319 + y * (-0.00157565 + y * (0.00916281 + y * (-0.02057706 + y * (0.02635537 + y * (-0.01647633 + y * 0.00392377)))))))) / Math.sqrt(x); },
    prof = (rho, r, sg) => { const n = 96, h = r / n, s2 = sg * sg; let tot = 0; for (let i = 0; i <= n; i++) { const t = i * h; tot += (i === 0 || i === n ? 1 : i % 2 ? 4 : 2) * (t / s2) * Math.exp(-(rho - t) * (rho - t) / (2 * s2)) * i0e(rho * t / s2); } return Math.min(1, Math.max(0, tot * h / 3)); }; /* disque de rayon r flouté par une gaussienne d'écart sg, lu à la distance rho du centre */
  for (let i = 0; i < N; i++) { const rho = (i + 0.5) / N * D; px[i * 4] = Math.round(255 * prof(rho, R - 4, 8)); px[i * 4 + 1] = Math.round(255 * prof(rho, R - 8, 20)); px[i * 4 + 3] = 255; } return px; } /* rouge : ombre « 0 10px 16px -4px » · vert : ombre « 0 22px 40px -8px » (écart = moitié du flou CSS) */
function mmglLook() { try { const cs = getComputedStyle(mm), z = v => String(v).replace(/\s+/g, ""); return z(cs.boxShadow) === "rgba(255,255,255,0.22)0px0px0px1px,rgba(12,12,16,0.55)0px0px0px5px,rgba(0,0,0,0.55)0px10px16px-4px,rgba(0,0,0,0.5)0px22px40px-8px,rgba(0,0,0,0.6)0px0px0px1pxinset" && z(cs.backgroundColor) === "rgb(27,26,32)" && parseFloat(cs.borderTopWidth) === 0 && z(cs.borderTopLeftRadius) === "50%"; } catch (e) { return false; } } /* la plaque reproduit cet habillage-là : s'il change un jour, la toile reprend la main */
function mmglSet(v) { MMG.live = v ? 1 : 0; try { mm.classList.toggle("mmgl", !!v); if (v) mm.style.transform = ""; } catch (e) {} MMK.a = -1; /* la bascule est reposée par mmTilt, dans le bon mode */ }
function mmglFail(e) { MMG.err = 1; mmglSet(0); try { console.warn("mini-carte : retour à la toile", e); } catch (e2) {} }
function mmglMake() { const T = THREE, tex = new T.CanvasTexture(mm); tex.minFilter = tex.magFilter = T.LinearFilter; tex.generateMipmaps = false; tex.flipY = false; tex.premultiplyAlpha = true;
  const lut = new T.DataTexture(mmglLut(MMG.R), 256, 1, T.RGBAFormat); lut.minFilter = lut.magFilter = T.LinearFilter; lut.generateMipmaps = false; lut.needsUpdate = true; MMG.lr = MMG.R;
  const mat = new T.ShaderMaterial({ uniforms: { map: { value: tex }, uP: { value: lut }, uO: { value: new T.Vector2() }, uS: { value: new T.Vector2(1, 1) }, uR: { value: 80 }, uT: { value: new T.Vector2(1, 0) }, uA: { value: 1 }, uK: { value: 1 } }, vertexShader: MMG_V, fragmentShader: MMG_F, transparent: true, premultipliedAlpha: true, depthTest: false, depthWrite: false, fog: false, toneMapped: false, extensions: { derivatives: true } }); mat.userData.noGfx = 1; /* ni étalonnage ni neige : les couleurs de la toile, telles quelles */
  const mesh = new T.Mesh(new T.PlaneGeometry(2, 2), mat); mesh.frustumCulled = false; const sc = new T.Scene(); sc.add(mesh); MMG.tex = tex; MMG.lut = lut; MMG.sc = sc; MMG.cam = new T.Camera(); MMG.mat = mat; }
function mmglRead() { if (MMG.err) return; if (!MMG.on) { if (MMG.live) mmglSet(0); return; } /* au début de l'image : la mise en page est propre, ces lectures ne forcent aucun calcul */
  try { if (MMG.ok == null) { MMG.ok = mmglLook() ? 1 : 0; if (!MMG.ok) { MMG.err = 1; return; } }
    const c = renderer.domElement, S = MMG.cs || (MMG.cs = (() => { const o = { g: getComputedStyle(c), m: getComputedStyle(mm), p: [], ad: null }; for (let e = mm.parentElement; e && e !== document.body && e !== document.documentElement; e = e.parentElement) o.p.push(getComputedStyle(e)); const ad = document.getElementById("adapt"); if (ad) o.ad = getComputedStyle(ad); return o; })());
    const plain = !!(G.started && P) && S.g.filter === "none" && S.g.transform === "none" && +S.g.opacity > 0.999; if (plain !== !!MMG.live) mmglSet(plain); if (!plain) return;
    const r = mm.getBoundingClientRect(), g = c.getBoundingClientRect(); let al = 1; const vis = r.width > 2 && r.height > 2 && g.width > 2 && g.height > 2 && !mm.classList.contains("dpsous") && S.m.visibility === "visible"; if (vis) for (let i = 0; i < S.p.length; i++) al *= +S.p[i].opacity;
    MMG.vis = vis && al > 0.004 ? 1 : 0; MMG.al = Math.min(1, al); MMG.x = r.left - g.left + r.width / 2; MMG.y = r.bottom - g.top; MMG.R = r.width / 2; MMG.W = g.width; MMG.H = g.height; MMG.ad = S.ad ? Math.min(0.5, Math.max(0, +S.ad.opacity || 0)) : 0;
  } catch (e) { mmglFail(e); } }
function mmglDraw() { if (!MMG.live || !MMG.vis || MMG.err) return; /* après la scène, dans les seules images de la boucle du jeu · ne lève jamais d'erreur */
  try { const neuf = !MMG.mat; if (neuf) mmglMake(); const U = MMG.mat.uniforms, a = MMK.a > 0 ? MMK.a * Math.PI / 180 : 0;
    if (Math.abs(MMG.R - MMG.lr) > 0.25) { MMG.lut.image.data.set(mmglLut(MMG.R)); MMG.lut.needsUpdate = true; MMG.lr = MMG.R; }
    U.uO.value.set(MMG.x, MMG.y); U.uS.value.set(MMG.W, MMG.H); U.uR.value = MMG.R; U.uT.value.set(Math.cos(a), Math.sin(a)); U.uA.value = MMG.al; U.uK.value = 1 / (1 - MMG.ad); /* uK : compense le voile noir #adapt, posé au-dessus de la toile du jeu */
    if (MMG.dirty && MMG.n++ % MMG.rate === 0) { MMG.tex.needsUpdate = true; MMG.dirty = 0; }
    const I = renderer.info.render, c0 = I.calls, t0 = I.triangles, ac = renderer.autoClear; renderer.setRenderTarget(null); renderer.autoClear = false;
    try { renderer.render(MMG.sc, MMG.cam); } finally { renderer.autoClear = ac; I.calls = c0; I.triangles = t0; }
    if (neuf) { const gl = renderer.getContext(), pp = renderer.properties.get(MMG.mat), pr = pp.currentProgram || pp.program; if (!pr || !pr.program || !gl.getProgramParameter(pr.program, gl.LINK_STATUS)) throw new Error("shader de la mini-carte"); } /* 1re image : si la carte graphique refuse le shader, la toile revient (jamais d'écran sans mini-carte) */
  } catch (e) { mmglFail(e); } }
function mmTilt() {'''
rep('function mmTilt() {', BLOC)

# 3. la bascule 3D de la toile n'est posée que quand c'est la toile qui s'affiche (la plaque fait la sienne)
rep('mm.style.transform = a ? `perspective(380px) rotateX(${a}deg)` : "";',
    'mm.style.transform = a && !MMG.live ? `perspective(380px) rotateX(${a}deg)` : "";')

# 4. la texture suit chaque dessin de la toile (ville et plan de l'appartement)
rep('function drawMinimap() {\n  try { mmTilt(); } catch (e) {}',
    'function drawMinimap() {\n  MMG.dirty = 1; try { mmTilt(); } catch (e) {}')

# 5. lecture de la mise en page au début de l'image
rep('  if (!renderer) return;\n  // résolution adaptative : si le téléphone peine',
    '  if (!renderer) return;\n  mmglRead(); /* V310.322 (L0f) */\n  // résolution adaptative : si le téléphone peine')

# 6. la plaque, après chacun des 3 rendus à l'écran de la boucle
rep('grSet(gu ? (FXR.rb && FXR.rb.enabled ? 2 : 1) : 0); FXR.comp.render(); noirTest(); return;',
    'grSet(gu ? (FXR.rb && FXR.rb.enabled ? 2 : 1) : 0); FXR.comp.render(); mmglDraw(); noirTest(); return;')
rep('grSet(3); FXR.comp.render(); noirTest(); return;',
    'grSet(3); FXR.comp.render(); mmglDraw(); noirTest(); return;')
rep('renderer.render(scene, camera); noirTest(); } catch (e) { renderHeal(e); } }',
    'renderer.render(scene, camera); mmglDraw(); noirTest(); } catch (e) { renderHeal(e); } }')

# 7. compteur ?fps=1
rep('flou ${document.body.classList.contains("enjeu") ? "non" : "oui"}',
    'flou ${document.body.classList.contains("enjeu") ? "non" : "oui"}${MMG.live ? " · carte rendu" : MMG.on ? " · carte toile" : ""}')
open(p, "w", encoding="utf-8").write(s)
print("ok")
