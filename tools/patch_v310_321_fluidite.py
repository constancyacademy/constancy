# V310.321 · L0c · 60 i/s : le frein mesuré par le • Testeur sur l'iMac le 23.12.2026 à 10h35 · base V310.320, GAME_V inchangé
#   Mesure : V310.320 à 4,2 Mpx, 41 à 49 i/s puis 21 à 25 dès qu'un bandeau s'affiche. Sans le filtre CSS de l'image 3D ET sans les fonds floutés
#   (backdrop-filter) posés dessus : 60 i/s. Chacun seul ne donne rien : Chrome recompose tout l'écran dès qu'il en reste un.
#   1. Couleur de l'image (saturate 1.18, contrast 1.07) : calculée dans la dernière passe du rendu à effets, avec les formules du filtre CSS.
#      · halo en dernier  : halo et couleur en UNE passe plein écran (avant : copie de l'image, puis halo ajouté = 2 passes)
#      · flou de vitesse en dernier : il porte la couleur · rêve et miroir (pas de halo) : une passe de couleur seule
#      · halo coupé (qualité automatique, palier des téléphones lents, ?nofx=1) : la couleur RESTE dans le rendu (passe de couleur seule), ordinateur
#        et téléphone. Mesure du • Testeur sur l'iMac, 23.12 12h20 : halo coupé, le filtre CSS revenait et le jeu retombait à 53 i/s, 60 sans lui.
#      · filtre CSS, exactement comme avant, seulement : après une image noire réparée, si le rendu à effets est en panne, sur la carte 3D
#        (hors jeu, rendu réduit sur téléphone), et pendant un autre filtre CSS (réveil, jumelles de nuit, drone).
#      Témoin : ?gr=0 (filtre CSS partout, comme la 320).
#   2. Fonds floutés : en jeu et pendant le rêve, panneau fermé, plus aucun backdrop-filter (teintes et opacités inchangées).
#      Menus, cartes, accueil, miroir et carte 3D gardent leur verre dépoli. Témoin : ?flou=1.
#   Compteur ?fps=1 : « filtre rendu » quand la couleur est dans le rendu, « flou non » quand les fonds floutés sont ôtés.
# usage : python3 tools/patch_v310_321_fluidite.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 1. CSS : la classe « ingr » (couleur dans le rendu) ôte le filtre de base · en jeu, aucun fond flouté
rep('#game.nograde{filter:none}',
    '#game.nograde{filter:none}#game.ingr{filter:none}/* V310.321 (L0c) : couleur calculée dans le rendu · en jeu, aucun fond flouté au-dessus de l\'image 3D */html:not(.flou) body.enjeu *,html:not(.flou) body.enjeu *::before,html:not(.flou) body.enjeu *::after{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}')

# 2. le code : couleur dans le rendu
rep('function spdBlurPass() { if (!THREE.ShaderPass || /[?&]noblur=1/.test(location.search)) return null; return new THREE.ShaderPass({ uniforms: { tDiffuse: { value: null }, uK: { value: 0 }, uA: { value: 1.6 } },',
    '''/* V310.321 · L0c · 60 i/s (mesure du • Testeur sur l'iMac, 23.12 10h35 : le filtre CSS de l'image 3D et les fonds floutés posés dessus obligeaient Chrome à recomposer tout l'écran, 21 à 25 i/s, 60 sans eux) : la couleur (saturate 1.18, contrast 1.07, formules du filtre CSS) se calcule dans la dernière passe du rendu à effets, halo allumé ou coupé (2e mesure, 12h20 : halo coupé par la qualité automatique, le filtre CSS revenait, 53 i/s contre 60) · filtre CSS comme avant seulement après une image noire réparée, rendu à effets en panne, carte 3D, et pendant un autre filtre CSS (réveil, jumelles, drone) · témoins ?gr=0 et ?flou=1 */
const GR = { on: !/[?&]gr=0\\b/.test(location.search), flou: /[?&]flou=1\\b/.test(location.search), s: 1.18, c: 1.07, m: -1, fail: 0, ej: null, pass: null,
  F: "uniform vec2 uGr;\\nvec3 cGr(vec3 c) { c = clamp(mix(vec3(dot(c, vec3(0.213, 0.715, 0.072))), c, uGr.x), 0.0, 1.0); return clamp(c * uGr.y + (0.5 - 0.5 * uGr.y), 0.0, 1.0); }\\n" };
try { if (GR.flou) document.documentElement.classList.add("flou"); } catch (e) {}
function grInit() { if (!GR.on || !FXR.comp || !FXR.bloom || !THREE.ShaderPass) return; const B = FXR.bloom, V = "varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }", u = () => ({ value: new THREE.Vector2(GR.s, GR.c) });
  GR.copy0 = B.materialCopy; GR.basic0 = B.basic; GR.nul = new THREE.MeshBasicMaterial({ visible: false });
  GR.compo = new THREE.ShaderMaterial({ uniforms: { tDiffuse: B.copyUniforms.tDiffuse, opacity: B.copyUniforms.opacity, tS: { value: null }, uGr: u() }, vertexShader: V, fragmentShader: "uniform sampler2D tDiffuse; uniform sampler2D tS; uniform float opacity; varying vec2 vUv;\\n" + GR.F + "void main() { vec4 b = clamp(texture2D(tDiffuse, vUv) * opacity, 0.0, 1.0); gl_FragColor = vec4(cGr(clamp(texture2D(tS, vUv).rgb + b.rgb * b.a, 0.0, 1.0)), 1.0); }", depthTest: false, depthWrite: false });
  const P = new THREE.ShaderPass(new THREE.ShaderMaterial({ uniforms: { tDiffuse: { value: null }, uGr: u() }, vertexShader: V, fragmentShader: "uniform sampler2D tDiffuse; varying vec2 vUv;\\n" + GR.F + "void main() { gl_FragColor = vec4(cGr(texture2D(tDiffuse, vUv).rgb), 1.0); }", depthTest: false, depthWrite: false })); P.enabled = false; FXR.comp.addPass(P); GR.pass = P; }
function grUse() { /* la couleur passe par le rendu partout où le rendu à effets existe, halo allumé ou coupé (qualité automatique, palier des téléphones lents) : jamais de retour au filtre CSS en jeu · exceptions : rendu à effets en panne (GR.fail), image noire réparée, carte 3D, et un autre filtre CSS à la place de la couleur de base */ if (!GR.pass || GR.fail || !FXR.comp || NOIR.fix || G.map3d) return false; const c = renderer.domElement; return !(c.classList.contains("nograde") || c.style.filter || /(?:^| )(?:waking|scope-nv|scope-pk)(?: |$)/.test(document.body.className)); }
function grSet(m) { /* 0 : comme avant (filtre CSS) · 1 : halo et couleur en une passe · 2 : flou de vitesse en dernier, il porte la couleur · 3 : couleur seule (rêve, miroir) */ if (!GR.pass) return; const B = FXR.bloom;
  if (m !== GR.m) { GR.m = m; try { renderer.domElement.classList.toggle("ingr", m > 0); } catch (e) {} B.materialCopy = m === 1 ? GR.compo : GR.copy0; B.basic = m === 1 ? GR.nul : GR.basic0; B.enabled = m !== 3; GR.pass.enabled = m === 3; if (FXR.rb) FXR.rb.uniforms.uGr.value.set(m === 2 ? GR.s : 1, m === 2 ? GR.c : 1); }
  if (m === 1) GR.compo.uniforms.tS.value = FXR.comp.readBuffer.texture; else if (m === 3 && FXR.rb) FXR.rb.enabled = false; }
function grJeu() { /* en jeu et pendant le rêve, panneau fermé : aucun fond flouté au-dessus de l'image 3D (règle CSS « body.enjeu ») */ let ej = false; try { ej = (G.mode === "play" || !!(DREAM && DREAM.on)) && screen.classList.contains("hidden"); } catch (e) {} if (ej !== GR.ej) { GR.ej = ej; try { document.body.classList.toggle("enjeu", ej); } catch (e) {} } }
function spdBlurPass() { if (!THREE.ShaderPass || /[?&]noblur=1/.test(location.search)) return null; return new THREE.ShaderPass({ uniforms: { tDiffuse: { value: null }, uK: { value: 0 }, uA: { value: 1.6 }, uGr: { value: new THREE.Vector2(1, 1) } },''')
rep('fragmentShader: "uniform sampler2D tDiffuse; uniform float uK; uniform float uA; varying vec2 vUv; void main() { vec2 d = vUv - vec2(0.5, 0.56); float r = length(d * vec2(uA, 1.0)); float m = smoothstep(0.26, 0.78, r) * uK; vec4 c = texture2D(tDiffuse, vUv); if (m < 0.003) { gl_FragColor = c; return; } vec2 st = d * m * 0.011; vec4 a = c; for (int i = 1; i < 8; i++) a += texture2D(tDiffuse, vUv - st * float(i)); gl_FragColor = mix(c, a / 8.0, min(1.0, m * 2.2)); }" }); }',
    'fragmentShader: "uniform sampler2D tDiffuse; uniform float uK; uniform float uA; varying vec2 vUv;\\n" + GR.F + "void main() { vec2 d = vUv - vec2(0.5, 0.56); float r = length(d * vec2(uA, 1.0)); float m = smoothstep(0.26, 0.78, r) * uK; vec4 c = texture2D(tDiffuse, vUv); if (m < 0.003) { gl_FragColor = vec4(cGr(c.rgb), c.a); return; } vec2 st = d * m * 0.011; vec4 a = c; for (int i = 1; i < 8; i++) a += texture2D(tDiffuse, vUv - st * float(i)); vec4 o = mix(c, a / 8.0, min(1.0, m * 2.2)); gl_FragColor = vec4(cGr(o.rgb), o.a); }" }); } /* V310.321 : uGr = (1, 1) ne change rien, (1.18, 1.07) pose la couleur */')
rep('fxSize(); FXR.on = !/[?&]nofx=1/.test(location.search);',
    'fxSize(); FXR.on = !/[?&]nofx=1/.test(location.search); try { grInit(); } catch (e) { GR.fail = 1; GR.pass = null; } /* V310.321 */')

# 3. le rendu : choix de la passe qui porte la couleur
rep('  if (FXR.on && FXR.comp && !MIR.on && !(DREAM && DREAM.on)) { const nk = typeof nightK === "number" && !G.inside ? nightK : 0;',
    '  let gu = false; try { grJeu(); gu = grUse(); } catch (e) { gu = false; } /* V310.321 (L0c) */\n  if (FXR.on && FXR.comp && !MIR.on && !(DREAM && DREAM.on)) { const nk = typeof nightK === "number" && !G.inside ? nightK : 0;')
rep('    try { FXR.comp.render(); noirTest(); return; } catch (e) { if (renderHeal(e) && RHEAL.n < 3) return; FXR.on = false; FXR.fail = true; } }',
    '    try { grSet(gu ? (FXR.rb && FXR.rb.enabled ? 2 : 1) : 0); FXR.comp.render(); noirTest(); return; } catch (e) { try { grSet(0); } catch (e2) {} if (renderHeal(e) && RHEAL.n < 3) return; FXR.on = false; FXR.fail = true; GR.fail = 1; /* rendu à effets en panne : filtre CSS comme avant */ } }')
rep('SNOW.t0 = tn; } catch (e) {} renderer.render(scene, camera); noirTest(); } catch (e) { renderHeal(e); } }',
    'SNOW.t0 = tn; } catch (e) {} if (gu && !GR.fail && FXR.comp) { try { grSet(3); FXR.comp.render(); noirTest(); return; } catch (e) { GR.fail = 1; try { grSet(0); } catch (e2) {} if (renderer.getRenderTarget()) renderer.setRenderTarget(null); } } else grSet(0); /* V310.321 : rêve, miroir et halo coupé : couleur seule, dans le rendu */ renderer.render(scene, camera); noirTest(); } catch (e) { renderHeal(e); } }')

# 4. compteur ?fps=1
rep('filtre ${cv.classList.contains("nograde") ? "ôté" : "oui"} · halo ${typeof FXR !== "undefined" && FXR.on ? "oui" : "non"}',
    'filtre ${cv.classList.contains("nograde") ? "ôté" : cv.classList.contains("ingr") ? "rendu" : "oui"} · halo ${typeof FXR !== "undefined" && FXR.on ? "oui" : "non"} · flou ${document.body.classList.contains("enjeu") ? "non" : "oui"}')
open(p, "w", encoding="utf-8").write(s); print("ok")
