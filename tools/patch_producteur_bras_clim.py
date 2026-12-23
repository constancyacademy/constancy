# V310.323 · • Producteur · Un seul bras réaliste, seulement pour appuyer sur la clim (retour de Thomas du 23.12.2026 à 18h14)
#   Modèle : assets/3d/bras_clim.glb (• Graphiste) · un maillage, une matière, en mètres · bout de l'index à l'origine, index vers -Z, dos de la main vers +Y, avant-bras vers +Z.
#   Geste : le bras entre par le bas à droite, l'index se place au-dessus du bouton, appuie, ressort. 2,1 secondes, à chaque retour en vue intérieure. Aucun bras au volant.
#   Fichier absent ou pas encore chargé : aucun bras, la clim s'allume comme avant. Coupure : ?brasclim=0. 1 dessin en plus pendant le geste, 0 ensuite.
# usage : python3 tools/patch_producteur_bras_clim.py index.html   · à passer après tools/patch_producteur_clim.py · rejouable
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const BRC" in s: print("bras clim : déjà en place"); sys.exit(0)
assert "const CLIM_FIXE" in s, "passer d'abord tools/patch_producteur_clim.py"
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:110]); s = s.replace(a, b)
rep("const CLIM_FIXE =", '''const BRC = { on: !/[?&]brasclim=0/.test(location.search), m: null, p: 0, E: new THREE.Vector3(), N: new THREE.Vector3(0, Math.sin(0.9), Math.cos(0.9)), T: new THREE.Vector3(), W: new THREE.Vector3() };
function brcLoad() { if (BRC.p || !BRC.on || !THREE.GLTFLoader) return; BRC.p = 1; new THREE.GLTFLoader().load("assets/3d/bras_clim.glb", g => { try { let me = null; g.scene.updateMatrixWorld(true); g.scene.traverse(o => { if (!me && o.isMesh) me = o; }); if (!me || !ACB.g) return; const geo = me.geometry, m0 = [].concat(me.material)[0]; dqGeo(geo); geo.applyMatrix4(me.matrixWorld);
  const mat = new THREE.MeshPhongMaterial({ color: m0.color ? m0.color.getHex() : 0xffffff, map: m0.map || null, normalMap: m0.normalMap || null, vertexColors: !!geo.attributes.color, specular: 0x1c1512, shininess: 16, fog: false });
  /* le bras passe devant le tableau de bord, mais ses doigts se cachent entre eux : sa profondeur est ramenée tout contre l'objectif */
  mat.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace("#include <project_vertex>", "#include <project_vertex>\\n gl_Position.z = gl_Position.z * 0.02 - gl_Position.w * 0.975;"); }; mat.customProgramCacheKey = () => "brasclim";
  const b = new THREE.Mesh(geo, mat); b.renderOrder = 61; b.frustumCulled = false; b.visible = false; b.userData.keepDraw = 1; ACB.g.add(b); BRC.m = b; } catch (e) { console.warn("bras clim", e); } }, undefined, () => {}); }
/* le geste, en secondes depuis l'entrée en vue intérieure : 0,30 à 0,95 il arrive · 0,95 à 1,05 il appuie · 1,05 à 1,25 il tient · 1,25 à 1,40 il se relève · 1,40 à 2,10 il repart */
function brcTick(age, B) { if (!BRC.on) return; if (!BRC.p) brcLoad(); const m = BRC.m; if (!m) return; if (age < 0.05) BRC.ok = 1; const v = !!BRC.ok && age > 0.3 && age < 2.1 && Math.abs(G.lookYaw || 0) < 0.7; if (m.visible !== v) m.visible = v; if (age >= 2.1) BRC.ok = 0; if (!v) return;
  const S = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); }, a = S((age - 0.3) / 0.65) * (1 - S((age - 1.4) / 0.7)), pr = S((age - 0.95) / 0.1) * (1 - S((age - 1.25) / 0.15)), k = ACB.sc || 1, P0 = ACB.P;
  const T = BRC.T.copy(P0).addScaledVector(BRC.N, (0.036 + 0.045 * (1 - pr) - 0.006 * pr) * k); T.y -= (1 - a) * 0.52; T.x += (1 - a) * 0.1; T.z += (1 - a) * 0.3; T.y += Math.sin(a * Math.PI) * 0.02; m.position.copy(T); m.scale.setScalar(1.15 * k);
  /* coude : fixe par rapport au conducteur, donc l'avant-bras tourne un peu pendant le geste */
  BRC.E.set(0.26 - B[0], -0.44 - B[1] - (1 - a) * 0.3, -0.28 - B[2]); m.up.set(-0.12, 1, 0); m.lookAt(ACB.g.localToWorld(BRC.W.copy(BRC.E))); }
const CLIM_FIXE =''')
rep("ACB.base.position.copy(ACB.P); /* même place", "try { brcTick(age, [cx0, cy0, cz0]); } catch (e) {} ACB.base.position.copy(ACB.P); /* même place")
open(p, "w", encoding="utf-8").write(s); print("bras clim : posé")
