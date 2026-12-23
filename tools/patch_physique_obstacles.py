#!/usr/bin/env python3
# • Développeur · Physique · V310.323 · TOUT DEVIENT UN OBSTACLE (Thomas, 23.12.2026 17h36 : « je passe encore à travers des arbres […] tout doit être un obstacle »)
# usage : python3 tools/patch_physique_obstacles.py index.html   (rejouable : « déjà posé »)   témoin : ?obst=0
# 1. arbres des forêts, de la campagne, du mont, du parc, vergers, cactus et rochers : un tronc solide chacun · 2. à pied : troncs, poteaux et mobilier arrêtent le joueur
# 3. choc franc contre un tronc ou un poteau (arrêt, léger rebond), jamais traversé même à pleine vitesse · 4. glissières, clôtures, bottes de paille, conteneurs, enceinte du parc
# 5. murs invisibles du mont : le feuillage des pins et les rochers enterrés ne posent plus de grandes boîtes · aucun objet dessiné en plus
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const OBST = {" in s: print("déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

# --- registre des obstacles
rep("const PROPC = new Map();\n", """const PROPC = new Map();
/* V310.323 · OBSTACLES (Thomas 23.12 : « tout doit être un obstacle ») · ?obst=0 remet l'ancien comportement · e[4] = matière cognée, lue par le bruit de choc (G.hitEl) */
const OBST = { on: !/[?&]obst=0\\b/.test(location.search), n: 0, t: 0 };
function obstAdd(x, z, r, el) { if (!OBST.on || !isFinite(x + z)) return null; const e = addProp(x, z, r); e[4] = el; OBST.n++; return e; }
function obstBar(x, z, w, d, a) { if (!OBST.on || !isFinite(x + z)) return; if (roadDist(x, z) < 0) return; /* une glissière qui coupe un carrefour ne ferme pas la route */ const b = sudBox(x, z, w, d, a); b[6] = "barriere"; OBST.n++; } /* clôture ou glissière : on glisse le long */
/* rayon du tronc (ou du rocher) des espèces semées, à l'échelle 1 · buissons, fougères et herbes se traversent */
const OBST_R = { pine: 0.34, fir: 0.32, broad: 0.44, palm: 0.36, autumn: 0.38, cactus: 0.42, rock: 1.3 };
function obstNear(x, z, r) { const gx = Math.floor(x / 16), gz = Math.floor(z / 16); for (let a = gx - 1; a <= gx + 1; a++) for (let b = gz - 1; b <= gz + 1; b++) { const l = PROPC.get(a + "," + b); if (l) for (let i = 0; i < l.length; i++) { const e = l[i], m = r + e[2]; if (e[3] != null || m <= 0) continue; const dx = x - e[0], dz = z - e[1]; if (dx * dx + dz * dz < m * m) return true; } } return false; }
/* à grande vitesse on avance de plusieurs mètres par image : le trajet est vérifié tous les 0,8 m, un tronc n'est jamais sauté */
function obstSweep(c, x0, z0, two) { const dx = c.x - x0, dz = c.z - z0, L = Math.hypot(dx, dz); if (L < 0.9 || L > 14 || DK.onDeck) return; const n = Math.ceil(L / 0.8), k = two ? 0 : 1.43 * Math.sign(c.v || 1), r = two ? 0.8 : 1.15, fx = Math.sin(c.h) * k, fz = Math.cos(c.h) * k; if (obstNear(x0 + fx, z0 + fz, r)) return; for (let i = 1; i < n; i++) { const x = x0 + dx * i / n, z = z0 + dz * i / n; if (obstNear(x + fx, z + fz, r)) { c.x = x; c.z = z; return; } } }
/* choc : tronc, poteau, rocher = arrêt franc et léger rebond · barrière = on glisse le long · mur = comme avant */
function obstHit(c, dt) { const now = performance.now(), av = Math.abs(c.v), first = now - OBST.t > 450, H = collideProps, el = H.el || "mur"; OBST.t = now;
  const son = () => { if (!first || av < 1.5) return; G.hitEl = el; const k = clamp(av / 28, 0.08, 1); if (av > 10) G.bumps = (G.bumps || 0) + 1; crash(k); if (av > 10) try { dmgHit(k); } catch (e) {} }; /* son, dégâts comme un mur, mais jamais de tonneau par-dessus un tronc : la voiture s'arrête */
  if (H.bar) { son(); railSlide.dt = dt; railSlide(c, H.bar[0], H.bar[1]); return; }
  if (H.metal && av > 3) clang(av / 22);
  if (H.nx == null) { if (av > 10) { G.hitEl = "mur"; sfx.bump(); } c.v *= Math.pow(0.02, dt); return; }
  son(); const h = c.vh == null ? c.h : c.vh, sg = Math.sign(c.v || 1), into = -(Math.sin(h) * sg * H.nx + Math.cos(h) * sg * H.nz);
  if (into > 0.6) c.v *= -0.12; else if (into > 0.05) c.v *= 1 - into; }
""")
rep("""(d < m && d > 0.001) { o.x = x + dx / d * m; o.z = z + dz / d * m; hit = true; if (rr <= 0.26) collideProps.metal = true;""",
    """(d < m && d > 0.001) { o.x = x + dx / d * m; o.z = z + dz / d * m; hit = true; if (OBST.on) { if (rr > 2.5) collideProps.el = "mur"; else { collideProps.el = e[4] || (rr <= 0.26 ? "poteau" : rr <= 0.36 ? "arbre" : "objet"); collideProps.nx = dx / d; collideProps.nz = dz / d; } } if (rr <= 0.26) collideProps.metal = true;""")

# --- à pied : les objets arrêtent aussi le joueur (jamais testés avant : la marche passait par le chemin « nage »)
rep("if (!swim && collideProps(o, Math.min(rad, 1.2))) hit = true;",
    "if (!swim) { if (collideProps(o, Math.min(rad, 1.2))) hit = true; } else if (OBST.on && o === G.me && !G.swimming && o.lvl == null && (o.jy || 0) < 1.6 && !(FAIR.boxes && PIER.x0 && Math.abs(o.z - PIER.z) < 70 && o.x < PIER.x0 + 4 && o.x > Math.min(PIER.x0, PIER.x1) - 40) && collideProps(o, 0.35)) hit = true;")

# --- voiture et moto
rep("collideProps.metal = false; collideProps.brk = Math.abs(c.v) > 4 ? c : null; if (two) hitPosts(c, c.v, c.h, 0.8);",
    "collideProps.metal = false; collideProps.el = collideProps.nx = collideProps.bar = null; if (OBST.on) obstSweep(c, wx0, wz0, two); collideProps.brk = Math.abs(c.v) > 4 ? c : null; if (two) hitPosts(c, c.v, c.h, 0.8);")
rep("collideProps.brk = null; if (_hit) { if (collideProps.metal && Math.abs(c.v) > 3)",
    "collideProps.brk = null; if (_hit && OBST.on) obstHit(c, dt); else if (_hit) { if (collideProps.metal && Math.abs(c.v) > 3)")
rep("hit = true; if (b[5]) pushSudBoxes.zone = true; }",
    "hit = true; if (b[5]) pushSudBoxes.zone = true; if (b[6] && OBST.on) { collideProps.el = b[6]; collideProps.bar = b[2] > b[3] ? [c, -s] : [s, c]; } }")

# --- arbres en vrai modèle (campagne, mont, parc, ville) : le tronc seul, jamais la boîte du feuillage (murs invisibles du mont)
rep("addGeo(kind === \"autumn\" ? M.birch : M.bark, v.trunk, x, y, z, ry, H, H, H); addGeo(M[kind], v.leaves, x, y, z, ry, H, H, H);",
    "if (OBST.on) SOLC.mute = 1; try { addGeo(kind === \"autumn\" ? M.birch : M.bark, v.trunk, x, y, z, ry, H, H, H); addGeo(M[kind], v.leaves, x, y, z, ry, H, H, H); } finally { SOLC.mute = 0; } obstAdd(x, z, clamp(H * 0.03, 0.28, 0.6), \"arbre\");")
rep("{ if (SOLC && SOLC.st.length) { try { SOLC.q.push([0, geo,", "{ if (SOLC && SOLC.st.length && !SOLC.mute) { try { SOLC.q.push([0, geo,")
# rochers des zones : un rond à hauteur de pare-chocs, rien si le sommet dépasse à peine du sol
rep("const mn = Math.min(w, d), mx = Math.max(w, d), c = {", "if (OBST.on && (y0 + h - gy < 0.8 || Math.hypot(cx, cz) < 0.2)) return; /* ras du sol, ou objet mesuré à l'origine : mur invisible en plein centre-ville */ const mn = Math.min(w, d), mx = Math.max(w, d), c = {")
rep("c.ok = 1; if (mn < 1.6 && mx < 3.2)", "c.ok = 1; if (OBST.on && solReg.roc) obstAdd(cx, cz, clamp(mn * 0.36, 0.35, 2.4), \"rocher\"); else if (mn < 1.6 && mx < 3.2)")
rep("solReg(x + lx * c + lz * s, z - lx * s + lz * c, (f[1] - f[0]) * Math.abs(sx), (f[3] - f[2]) * Math.abs(sz), ry, h, y + f[4] * sy); }",
    "solReg.roc = geo.type === \"DodecahedronGeometry\" || geo.type === \"IcosahedronGeometry\" || !!geo.userData.roc; try { solReg(x + lx * c + lz * s, z - lx * s + lz * c, (f[1] - f[0]) * Math.abs(sx), (f[3] - f[2]) * Math.abs(sz), ry, h, y + f[4] * sy); } finally { solReg.roc = false; } }")
rep("const geo = rockGeo(7); /* V305.2", "const geo = rockGeo(7); geo.userData.roc = 1; /* V305.2")

# --- forêts semées
rep("im.setColorAt(i, _c); });\n    im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true; im.frustumCulled = false; im.visible = false; scene.add(im);",
    "im.setColorAt(i, _c); });\n    const obR = OBST_R[B.kind], obP = OBST.on && obR ? B.list.map(q => B.kind === \"rock\" && q[3] < 0.55 ? null : obstAdd(q[0], q[2], obR * q[3], B.kind === \"rock\" ? \"rocher\" : \"arbre\")) : null;\n    im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true; im.frustumCulled = false; im.visible = false; scene.add(im);")
rep("RGN.cells.push({ im, cx: B.cx, cz: B.cz, cy, r: rr + 22, kind: B.kind, on: false });", "RGN.cells.push({ im, cx: B.cx, cz: B.cz, cy, r: rr + 22, kind: B.kind, on: false, ob: obP });")
rep("if (c.orig && c.orig[i]) c.orig[i].copy(z0); ch = true; n++; }", "if (c.orig && c.orig[i]) c.orig[i].copy(z0); if (c.ob && c.ob[i]) c.ob[i][2] = -99; ch = true; n++; }")
rep("if (lilasHide(e[12], e[14])) { c.im.setMatrixAt(i, z0); n++; }", "if (lilasHide(e[12], e[14])) { c.im.setMatrixAt(i, z0); if (c.ob && c.ob[i]) c.ob[i][2] = -99; n++; }")
# vergers
rep("addGeo(trunk, stem, x, h + 0.6, z); addGeo(leaf, crown,", "obstAdd(x, z, 0.3, \"arbre\"); addGeo(trunk, stem, x, h + 0.6, z); addGeo(leaf, crown,")

# --- barrières, clôtures, bottes de paille, conteneurs, pylônes
rep("rails.push({ x: px, y, z: pz, ry, l: tl });", "rails.push({ x: px, y, z: pz, ry, l: tl }); obstBar(px, pz, 0.3, tl * 1.04, ry);")
rep("o.updateMatrix(); ir.setMatrixAt(i * 2 + j, o.matrix); }); });", "o.updateMatrix(); ir.setMatrixAt(i * 2 + j, o.matrix); }); obstBar(x, z, 0.3, st * 1.08, Math.atan2(-gz, gx)); });")
rep("addModelGeo(\"c_fence\", fx, csH(fx, fz), fz, 0, 1); }", "addModelGeo(\"c_fence\", fx, csH(fx, fz), fz, 0, 1); obstBar(fx, fz, 3.4, 0.3, 0); }")
rep("for (let k = -4; k <= 4; k++) for (const [u, v, ry] of [[k * S / 4, -S, 0],", "for (const [u, v, w, d] of [[0, -S, 2 * S, 0.3], [0, S, 2 * S, 0.3], [-S, 0, 0.3, 2 * S], [S, 0, 0.3, 2 * S]]) { const [x, z] = P(u, v); obstBar(x, z, w, d, a); }\n      for (let k = -4; k <= 4; k++) for (const [u, v, ry] of [[k * S / 4, -S, 0],")
rep("o.scale.set(1, 1 + Math.abs(y - y2) / (H - 0.6), L); o.updateMatrix(); panel.setMatrixAt(npn++, o.matrix);", "o.scale.set(1, 1 + Math.abs(y - y2) / (H - 0.6), L); o.updateMatrix(); panel.setMatrixAt(npn++, o.matrix); obstBar((x + x2) / 2, (z + z2) / 2, 0.5, L + 0.7, ry);")
rep("addGeo(hayM, new THREE.BoxGeometry(1.2, 0.8, 2.4), x,", "obstAdd(x, z, 0.85, \"objet\"); addGeo(hayM, new THREE.BoxGeometry(1.2, 0.8, 2.4), x,")
rep("const st = 1 + Math.floor(r() * 3); for (let s = 0; s < st; s++) periPut(c, M.cont", "const st = 1 + Math.floor(r() * 3); if (OBST.on) { const co = Math.cos(c.ry), si = Math.sin(c.ry), lx = -16 + j * 13.2, lz = -6 + i * 2.7; sudBox(c.x + lx * co + lz * si, c.z - lx * si + lz * co, 12.2, 2.45, c.ry); } for (let s = 0; s < st; s++) periPut(c, M.cont")
rep("periPut({ x: px, z: pz, y, ry }, M.steel, BX(0.5, 16, 0.5), 0, 8, 0);", "obstAdd(px, pz, 0.4, \"poteau\"); periPut({ x: px, z: pz, y, ry }, M.steel, BX(0.5, 16, 0.5), 0, 8, 0);")
# palmiers de l'allée de la Palme : dessinés, jamais posés comme obstacles
rep("PALM_SPOTS.push([x, pz, y + 0.16, 10.5 + ((x * 7) % 3), (x * 0.37) % 6.283]);", "PALM_SPOTS.push([x, pz, y + 0.16, 10.5 + ((x * 7) % 3), (x * 0.37) % 6.283]); obstAdd(x, pz, 0.8, \"arbre\");")
open(p, "w", encoding="utf-8").write(s); print("posé : obstacles")
