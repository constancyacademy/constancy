# V310.312 · 60 i/s sur téléphone sans perte d'image (Thomas 22.12 9h48 : « 1 % oui, pas plus ») · base V310.310.1, rien d'autre ne change
#   (essayé puis retiré : animations des passants lointains et trafic invisible une image sur deux, gain nul mesuré au cloud)
#   2. Téléphone : anticrénelage du rendu avec halo ×2 au lieu de ×4 (écran Retina, anticrénelage du canvas déjà coupé sur téléphone)
#   3. Téléphone : passants (o.lite, jamais le joueur) en matériau Phong au lieu de Standard, même texture, mêmes couleurs de vêtements
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# 2 · anticrénelage du rendu avec halo
rep("rt.samples = 4;", "rt.samples = PHONE ? 2 : 4; /* V310.312 */")
# 3 · passants en Phong sur téléphone
rep("    else if (o.lite && /Eye/i.test(name)) m.visible = false;\n  });\n",
    "    else if (o.lite && /Eye/i.test(name)) m.visible = false;\n    if (PHONE && o.lite && m.material && m.material.isMeshStandardMaterial) m.material = hqPhong(m.material); /* V310.312 */\n  });\n")
rep("function hqCloth(sh) {",
    "/* V310.312 : passants sur téléphone · même texture, mêmes couleurs, même découpe des vêtements (hqCloth), éclairage Phong mat au lieu de Standard */\nfunction hqPhong(m0) { const k = m0.roughness != null ? m0.roughness : 0.6; const p = new THREE.MeshPhongMaterial({ name: m0.name, color: m0.color, map: m0.map, normalMap: m0.normalMap, normalScale: m0.normalScale, emissive: m0.emissive, emissiveMap: m0.emissiveMap, alphaMap: m0.alphaMap, side: m0.side, transparent: m0.transparent, opacity: m0.opacity, alphaTest: m0.alphaTest, depthWrite: m0.depthWrite, skinning: m0.skinning, morphTargets: m0.morphTargets, morphNormals: m0.morphNormals, vertexColors: m0.vertexColors, shininess: Math.max(4, 30 * (1 - k)), specular: new THREE.Color(0.04 * (1 - k), 0.04 * (1 - k), 0.04 * (1 - k)) }); p.userData = m0.userData; if (m0.onBeforeCompile) p.onBeforeCompile = m0.onBeforeCompile; return p; }\nfunction hqCloth(sh) {")
rep('const GAME_V = "310.310.1";', 'const GAME_V = "310.312";')
open(p, "w", encoding="utf-8").write(s); print("ok")
