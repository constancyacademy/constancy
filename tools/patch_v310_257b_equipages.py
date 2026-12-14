# V310.257 (partie 2) · Des gens sur les yachts (apéro à l'avant, filles à l'arrière) et un skipper à la barre des voiliers en bois (MODIFICATION 13.12) · mêmes vraies personnes que les foules (V310.255), une seule image par bateau
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
rep("function crowdHQ(G0) {", """/* V310.258 · équipages : places trouvées une fois par modèle en lançant des rayons sur le pont (on ne pose personne dans le vide ni sur un toit) */
const BCREW = { spots: {}, mat: null, wait: [] };
const BCREW_DEF = { yacht_lux: [[0.36, -0.06, "f", "sit", 1], [0.36, 0.07, "m", "stand", 1], [0.30, 0, "f", "cheer", 1], [-0.42, -0.05, "f", "stand", 0], [-0.42, 0.06, "f", "cheer", 0]], yacht: [[0.30, 0, "f", "stand", 1], [0.25, 0.08, "m", "sit", 1], [-0.40, 0, "f", "cheer", 0]], sailboat: [[-0.30, 0, "m", "stand", 0]] };
function crewSpots(key) { if (BCREW.spots[key]) return BCREW.spots[key]; const M = MODELS[key]; if (!M || !M.proto) return null; const pr = M.proto; pr.updateMatrixWorld(true); const B = new THREE.Box3().setFromObject(pr), L = B.max.z - B.min.z, W = B.max.x - B.min.x, H = B.max.y - B.min.y, rc = new THREE.Raycaster(), out = [];
  for (const [u, v, sx, pose, open] of BCREW_DEF[key] || []) { const x = (B.min.x + B.max.x) / 2 + v * W, z = (B.min.z + B.max.z) / 2 + u * L; rc.set(new THREE.Vector3(x, B.max.y + 5, z), new THREE.Vector3(0, -1, 0)); const hits = rc.intersectObject(pr, true).filter(h => h.face && Math.abs(h.face.normal.y) > 0.5 && h.point.y > B.min.y + Math.min(H * 0.15, L * 0.04)); if (!hits.length) continue; const h = open ? hits[0] : hits[hits.length - 1]; out.push([x, h.point.y + 0.02, z, sx, pose, u > 0 ? Math.PI : 0]); }
  return (BCREW.spots[key] = out); }
function boatCrew(g, key) { try { if (!BCREW_DEF[key]) return; if (!CROWD.hqOk) { BCREW.wait.push([g, key]); return; } const S = crewSpots(key); if (!S || !S.length || g.userData.crew) return; BCREW.mat = BCREW.mat || crowdMat(0.02, 1.2); const k = (MODELS[key].size ? 1 : 1);
    for (const [x, y, z, sx, pose, ry] of S) { const base = CROWD.hq[pose + "_" + sx]; if (!base) continue; const geo = new THREE.BufferGeometry(); geo.setAttribute("position", base.attributes.position); geo.setAttribute("normal", base.attributes.normal); geo.setAttribute("aPart", base.attributes.aPart); geo.setIndex(base.index);
      const c = new THREE.Color(), r = Math.random, pk = a => a[Math.floor(r() * a.length)], col = h => { c.setHex(h); return [c.r, c.g, c.b]; }; [["iTop", col(sx === "f" ? pk([0xffffff, 0xff5fa8, 0xf2c94c, 0x34e0ff, 0xe9e2d6]) : pk([0xffffff, 0x111114, 0x2f6fd6, 0xe9e2d6])), 3], ["iBot", col(sx === "f" ? pk([0xffffff, 0xff5fa8, 0x111114]) : pk([0xe8e2d6, 0x22324f, 0x111114])), 3], ["iSkin", col(pk(SKINS)), 3], ["iHair", col(pk(CROWD_HAIR)), 3], ["iPh", [r() * 6.28], 1]].forEach(([n, a, sz]) => geo.setAttribute(n, new THREE.InstancedBufferAttribute(new Float32Array(a), sz)));
      const im = new THREE.InstancedMesh(geo, BCREW.mat, 1); im.setMatrixAt(0, new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), ry + (r() - 0.5) * 0.8), new THREE.Vector3(1, 1, 1))); im.frustumCulled = false; im.castShadow = false; im.receiveShadow = false; g.add(im); }
    g.userData.crew = 1; } catch (e) {} }
function crowdHQ(G0) {""")
# les équipages en attente montent à bord dès que les silhouettes sont arrivées
rep("CROWD.hqOk = true; for (const G0 of CROWD.groups) crowdHQ(G0);", "CROWD.hqOk = true; for (const G0 of CROWD.groups) crowdHQ(G0); BCREW.wait.splice(0).forEach(([g, k]) => boatCrew(g, k));")
rep("g.userData.key = key; if (key === \"bus\" && MODEL_DEFS.bus.vc) busWheels(g);", "g.userData.key = key; if (key === \"bus\" && MODEL_DEFS.bus.vc) busWheels(g); if (key === \"yacht_lux\" || key === \"yacht\" || key === \"sailboat\") boatCrew(g, key); /* V310.258 */")
pass
open(p,'w').write(s); print("ok")
