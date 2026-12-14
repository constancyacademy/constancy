# V310.255 · Gens en cubes → vraies personnes (Thomas 12/12 A6 + MODIFICATION 13.12 « les gens sont encore en cube ») · vrais persos cuits en 5 poses (assets/crowd/*.bin, ~1 500 triangles), montrés à moins de 140 m, ancien mannequin au-delà
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:80],c); s=s.replace(a,b)
rep("const CROWD = { geo: {}, groups: [], uT: { value: 0 } };",
"""const CROWD = { geo: {}, groups: [], uT: { value: 0 }, hq: {}, hqOk: false };
/* V310.255 · vraies personnes pour les foules : 10 silhouettes cuites à partir des vrais persos du jeu (homme et femme × debout, encourage, assis, allongé, nage), ~1 500 triangles chacune, couleurs par partie comme l'ancien mannequin (peau, haut, bas, cheveux) · téléchargées en fond (150 Ko) */
const CROWD_HQ_SC = 0.86; /* même taille que l'ancien mannequin (bancs, tribunes, transats) */
(() => { try { const L = ["stand", "cheer", "sit", "lie", "swim"].flatMap(p => ["m", "f"].map(x => p + "_" + x)); Promise.all(L.map(k => fetch("assets/crowd/" + k + ".bin").then(r => { if (!r.ok) throw new Error(k); return r.arrayBuffer(); }).then(b => [k, b]))).then(R => { for (const [k, b] of R) { const dv = new DataView(b), nv = dv.getUint32(0, true), ni = dv.getUint32(4, true); const pos = new Float32Array(nv * 3); let o = 8; for (let i = 0; i < nv * 3; i++) { pos[i] = dv.getInt16(o, true) / 1000 * CROWD_HQ_SC; o += 2; } const part = new Float32Array(nv); for (let i = 0; i < nv; i++) part[i] = dv.getUint8(o++); o += nv % 2; const idx = new Uint16Array(ni); for (let i = 0; i < ni; i++) { idx[i] = dv.getUint16(o, true); o += 2; } const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("aPart", new THREE.BufferAttribute(part, 1)); g.setIndex(new THREE.BufferAttribute(idx, 1)); g.computeVertexNormals(); CROWD.hq[k] = g; } CROWD.hqOk = true; for (const G0 of CROWD.groups) crowdHQ(G0); }).catch(() => {}); } catch (e) {} })();
function crowdHQ(G0) { if (!CROWD.hqOk || G0.hq || !G0.items || !G0.pose) return; const pose = G0.pose === "cheer" ? "cheer" : G0.pose; if (!CROWD.hq[pose + "_m"]) return; const im0 = G0.im, M = new THREE.Matrix4(), out = [];
  for (const sx of ["m", "f"]) { const ids = []; G0.items.forEach((it, i) => { if ((i % 2 === 0) === (sx === "m")) ids.push(i); }); if (!ids.length) continue; const base = CROWD.hq[pose + "_" + sx], g = new THREE.BufferGeometry(); g.setAttribute("position", base.attributes.position); g.setAttribute("normal", base.attributes.normal); g.setAttribute("aPart", base.attributes.aPart); g.setIndex(base.index);
    const n = ids.length, A = k => new Float32Array(n * k), src = im0.geometry.attributes, top = A(3), bot = A(3), skin = A(3), hair = A(3), ph = A(1); const im = new THREE.InstancedMesh(g, im0.material, n);
    ids.forEach((i, j) => { im0.getMatrixAt(i, M); im.setMatrixAt(j, M); for (const [arr, at] of [[top, src.iTop], [bot, src.iBot], [skin, src.iSkin], [hair, src.iHair]]) { arr[j * 3] = at.getX(i); arr[j * 3 + 1] = at.getY(i); arr[j * 3 + 2] = at.getZ(i); } ph[j] = src.iPh.getX(i); });
    [["iTop", top, 3], ["iBot", bot, 3], ["iSkin", skin, 3], ["iHair", hair, 3], ["iPh", ph, 1]].forEach(([k, arr, sz]) => g.setAttribute(k, new THREE.InstancedBufferAttribute(arr, sz)));
    g.boundingSphere = im0.geometry.boundingSphere.clone(); g.boundingSphere.radius += 2; im.instanceMatrix.needsUpdate = true; im.castShadow = false; im.receiveShadow = false; im.visible = false; scene.add(im); out.push(im); }
  G0.hq = out; }""")
rep("const G0 = { im, cx, cz, r, far: (o.far || 800) * (TOUCH_DEV() ? 0.6 : 1) }; CROWD.groups.push(G0); return G0; }",
    "const G0 = { im, cx, cz, r, far: (o.far || 800) * (TOUCH_DEV() ? 0.6 : 1), items, pose }; CROWD.groups.push(G0); try { crowdHQ(G0); } catch (e) {} return G0; }")
rep("for (const G0 of CROWD.groups) { const v = !ttl && Math.hypot(cp.x - G0.cx, cp.z - G0.cz) < G0.r + G0.far; if (G0.im.visible !== v) G0.im.visible = v; }",
    "for (const G0 of CROWD.groups) { const d = Math.hypot(cp.x - G0.cx, cp.z - G0.cz), v = !ttl && d < G0.r + G0.far, near = v && !!G0.hq && d < G0.r + 140; /* V310.255 : vraies personnes à moins de 140 m */ const lv = v && !near; if (G0.im.visible !== lv) G0.im.visible = lv; if (G0.hq) for (const h of G0.hq) if (h.visible !== near) h.visible = near; }")
s=s.replace('GAME_V = "310.254.1"','GAME_V = "310.255"'); s=s.replace('GAME_V = "310.254"','GAME_V = "310.255"'); assert s.count('GAME_V = "310.255"')==1
open(p,'w',encoding='utf-8').write(s); print("ok")
