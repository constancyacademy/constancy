# V310.237a · 60 I/S (Thomas, 8/12 18h09 et 18h32 : « je veux du 60 fps ») · mesuré sur son iMac M3 (Chrome, Metal) : 28 i/s, 700 appels de dessin, 24 ms par image dans le rendu
# Cause : le décor fixe est fusionné par matériau, et chaque couleur unie est un matériau à part (218 lots « Lambert uni » visibles au départ)
# Correctif : les matériaux Lambert unis (sans texture, sans lueur, opaques, jamais modifiés ensuite) passent leur couleur dans les sommets et partagent UN matériau · même rendu, beaucoup moins d'appels
# python3 tools/patch_v310_237a_couleurs_sommets.py index.html   (?vcol=0 pour couper)
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.237a" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

VC = r'''
/* V310.237a · couleurs dans les sommets : un seul matériau pour tous les Lambert unis du décor fixe (même rendu, bien moins d'appels de dessin) */
const VCOL = { on: !/[?&]vcol=0/.test(location.search), sh: new Map(), src: new Map(), n: 0 };
function vcolOk(m) { return VCOL.on && m && (m.type === "MeshLambertMaterial" || m.type === "MeshPhongMaterial" && !m.normalMap && !m.bumpMap || m.type === "MeshBasicMaterial") && !m.map && !m.emissiveMap && !m.alphaMap && !m.envMap && !m.lightMap && !m.aoMap && !m.specularMap && !m.transparent && m.opacity === 1 && !m.vertexColors && !m.wireframe && !m.userData.dyn && !m.userData.farK && !m.userData.noVcol && m.visible !== false && (!m.emissive || m.emissive.getHex() === 0) && m.onBeforeCompile === THREE.Material.prototype.onBeforeCompile && !(m.defines && Object.keys(m.defines).length) && !m.clippingPlanes && !vcolDim(m); }
function vcolDim(m) { try { return !!(typeof AURA !== "undefined" && AURA.dimM && AURA.dimM.some(x => x[0] === m)); } catch (e) { return false; } } /* matériaux assombris la nuit (235b) : ils gardent leur matériau */
function vcolMat(m) { const k = m.type + "|" + (m.type === "MeshPhongMaterial" ? m.shininess + "," + m.specular.getHex() + "," + m.reflectivity : "") + "|" + m.side + "|" + (m.flatShading ? 1 : 0) + "|" + (m.fog ? 1 : 0) + "|" + (m.depthWrite ? 1 : 0) + "|" + (m.depthTest ? 1 : 0) + "|" + (m.polygonOffset ? m.polygonOffsetFactor + "," + m.polygonOffsetUnits : 0) + "|" + (m.toneMapped ? 1 : 0); let S = VCOL.sh.get(k);
  if (!S) { const o = { vertexColors: true, side: m.side, fog: m.fog, depthWrite: m.depthWrite, depthTest: m.depthTest, polygonOffset: m.polygonOffset, polygonOffsetFactor: m.polygonOffsetFactor, polygonOffsetUnits: m.polygonOffsetUnits, toneMapped: m.toneMapped }; if (m.type !== "MeshBasicMaterial") o.flatShading = m.flatShading; if (m.type === "MeshPhongMaterial") { o.shininess = m.shininess; o.specular = m.specular.clone(); o.reflectivity = m.reflectivity; } S = m.type === "MeshPhongMaterial" ? new THREE.MeshPhongMaterial(o) : m.type === "MeshBasicMaterial" ? new THREE.MeshBasicMaterial(o) : new THREE.MeshLambertMaterial(o); S.name = "vcol"; S.userData.vcol = 1; VCOL.sh.set(k, S); }
  if (!VCOL.src.has(m)) VCOL.src.set(m, m.color.getHex()); return S; }
function vcolGeo(g, m) { if (g.attributes.color || !g.attributes.position) return false; const n = g.attributes.position.count, a = new Float32Array(n * 3), c = m.color; for (let i = 0; i < n; i++) { a[i * 3] = c.r; a[i * 3 + 1] = c.g; a[i * 3 + 2] = c.b; } g.setAttribute("color", new THREE.BufferAttribute(a, 3)); VCOL.n++; return true; }
window.__VCOL = () => VCOL;
'''
rep("const batches = new Map();", "const batches = new Map();" + VC)
rep("  const g = geo.clone(); g.applyMatrix4(_m);\n", "  const g = geo.clone(); g.applyMatrix4(_m);\n  if (vcolOk(mat) && vcolGeo(g, mat)) mat = vcolMat(mat); /* V310.237a */\n")
rep("if (!star) { addGeo(metal, new THREE.CylinderGeometry(3.3, 3.4, 0.3, 32)", "if (!star) { ringM.userData.noVcol = 1; /* V310.237a : l'éclat du socle change de couleur, il garde son matériau */ addGeo(metal, new THREE.CylinderGeometry(3.3, 3.4, 0.3, 32)")
open(f, "w", encoding="utf-8").write(s); print("V310.237a appliqué", f)
