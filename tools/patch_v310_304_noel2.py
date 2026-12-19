# V310.304 : lot B Noël (2e partie) · B2 bonshommes de neige dans les rues, qui partent en poudre quand on les percute · passants en manteau, bonnet et écharpe en décembre
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)

# passants d'hiver : manteau à manches longues, bonnet à pompon, écharpe (tout décembre et jusqu'au 6.1)
OPT = 'const opt = { skin: pick(SKINS), shirt: pick(SHIRTS), pants: pick(PANTS), hair: pick(HAIRS), lite: true, female: Math.random() < .5 }, h = bodyVar(makeHuman(opt));'
rep(OPT, 'const opt = winterLook({ skin: pick(SKINS), shirt: pick(SHIRTS), pants: pick(PANTS), hair: pick(HAIRS), lite: true, female: Math.random() < .5 }), h = bodyVar(makeHuman(opt));', 3)
rep('const ko = { skin: Math.random() < 0.8 ? opt.skin : pick(SKINS), shirt: pick([0xffd23f, 0x3fa9ff, 0xff6b6b, 0x7be08a, 0xff9fd0, 0xffffff]), pants: pick(PANTS), hair: pick(HAIRS), lite: true, female: Math.random() < .5, sleeve: 0.3 }, kh',
    'const ko = winterLook({ skin: Math.random() < 0.8 ? opt.skin : pick(SKINS), shirt: pick([0xffd23f, 0x3fa9ff, 0xff6b6b, 0x7be08a, 0xff9fd0, 0xffffff]), pants: pick(PANTS), hair: pick(HAIRS), lite: true, female: Math.random() < .5, sleeve: 0.3 }, 1), kh')
rep('try { addBag(h, o); } catch (e) {}', 'try { addBag(h, o); } catch (e) {} try { addScarf(h, o); } catch (e) {}')
rep('\nfunction addWatch(h, o) {',
    '\n/* V310.304 (Thomas, idées de Noël : « passants en manteaux, bonnets et écharpes ») */\n'
    'const WINT = { coat: [0x2a2d34, 0x1d2c55, 0x8a6a48, 0x6b1f2a, 0x2f4a3a, 0x5c4a3a, 0xa82a2a, 0x3a3a44], kid: [0xd9332a, 0x2f6fd6, 0xf2c94c, 0x3fd16b, 0xff6fb5], acc: [0xc8102e, 0xeee6d8, 0x1f5a3a, 0x1d2c55, 0xd9a531, 0xff6fb5, 0x8a8f99] };\n'
    'function winterLook(o, kid) { try { if (!xmasDay()) return o; const r = Math.random, pk = a => a[Math.floor(r() * a.length)], ph = typeof PHONE !== "undefined" && PHONE; const w = Object.assign({}, o, { sleeve: 0.97, shorts: false }); if (r() < 0.75) w.shirt = pk(kid ? WINT.kid : WINT.coat); if (r() < (ph ? 0.45 : 0.6)) { w.hat = 3; w.hatC = pk(WINT.acc); } if (r() < (ph ? 0.4 : 0.55)) w.scarf = pk(WINT.acc.filter(c => c !== w.hatC)); return w; } catch (e) { return o; } }\n'
    'function addScarf(h, o) { if (o.scarf == null) return; const nk = bonePos(h, /^neck_01$/); if (!nk) return; const V = (x, y, z) => new THREE.Vector3(x, y, z);\n'
    '  /* une seule pièce : le pan qui tombe devant, puis le tour du cou, fini devant */ const pts = [V(0.06, -0.3, 0.165), V(0.062, -0.2, 0.17), V(0.055, -0.1, 0.15), V(0.07, -0.04, 0.115), V(0.1, -0.015, 0.03), V(0.085, 0.0, -0.06), V(0, 0.005, -0.095), V(-0.085, 0.0, -0.06), V(-0.1, -0.015, 0.03), V(-0.06, -0.035, 0.11), V(0.0, -0.045, 0.128), V(0.05, -0.05, 0.118)];\n'
    '  const geo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 40, 0.03, 8, false), m = new THREE.Mesh(geo, accMat(o.scarf)), g = new THREE.Group(); g.add(m);\n'
    '  const fr = new THREE.Mesh(new THREE.CylinderGeometry(0.032, 0.032, 0.035, 8, 1, true), accMat(new THREE.Color(o.scarf).multiplyScalar(0.8).getHex())); fr.position.copy(pts[0]).add(V(0, -0.015, 0)); g.add(fr); /* franges au bout du pan */\n'
    '  return boneAcc(h, /^neck_01$/, g, V(nk.x, nk.y - 0.02, nk.z)); }\n'
    'function addWatch(h, o) {')

# B2 · bonshommes de neige dans les rues : copies des 3 bonshommes Tripo, sur les coins de trottoir, non solides, en poudre au choc, revenus 45 s plus tard hors de vue
rep('\nfunction snowFree(',
    '\n/* V310.304 (Thomas, idées de Noël : « des bonshommes de neige dans la ville, qui partent en poudre quand on les percute ») */\n'
    'const SNC = { p: 0, src: [], list: [], fx: [], lx: null, lz: null, st: 0 };\n'
    'function sncLoad() { SNC.p = 1; if (!THREE.GLTFLoader || SNW.off) return; const L = new THREE.GLTFLoader();\n'
    '  SNW_DEF.slice(0, 3).forEach(([k, a, h], n) => L.load("assets/3d/" + k + ".glb", gl => { try { const m = gl.scene; m.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(m), hh = bb.max.y - bb.min.y; if (!(hh > 0.01)) return; const c = bb.getCenter(new THREE.Vector3()), sc = h / hh; m.position.set(-c.x, -bb.min.y, -c.z);\n'
    '    m.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = false; [].concat(o.material).forEach(mt => { if (mt && mt.map && mt.emissive) { mt.emissive = new THREE.Color(0x3a3a44); mt.emissiveMap = mt.map; mt.needsUpdate = true; } }); } });\n'
    '    SNC.src[n] = { m, sc, r: clamp(0.42 * Math.max(bb.max.x - bb.min.x, bb.max.z - bb.min.z) * sc, 0.5, 0.95) }; if (SNC.src.filter(Boolean).length === 3) sncPlace(); } catch (e) {} }, undefined, () => {})); }\n'
    'function sncPlace() { const N = PHONE ? 12 : 20, sp = []; for (let i = 0; i < NB; i++) for (let j = 0; j < NB; j++) { if ((i * 5 + j * 3) % 7 || j === RIVER_J) continue; const x = (i + j) % 2 ? bMin(i) + 1.7 : bMax(i) - 1.7, z = (i * j) % 2 ? bMin(j) + 1.7 : bMax(j) - 1.7; if (Math.hypot(x - XM.X, z - XM.Z) < 45) continue; let bl = false; try { bl = !!collide({ x, z }, 1.1); } catch (e) {} if (bl || !snowFree(x, z, 1.1)) continue; sp.push([x, z]); }\n'
    '  for (let k = 0; k < sp.length && SNC.list.length < N; k++) { const [x, z] = sp[k], S = SNC.src[k % 3], g = new THREE.Group(), m = S.m.clone(true); g.add(m); g.scale.setScalar(S.sc * (0.9 + (k % 4) * 0.06)); g.position.set(x, GH(x, z), z); g.rotation.y = Math.atan2(-x, -z) + (k % 5 - 2) * 0.35; g.visible = false; scene.add(g); SNC.list.push({ g, x, z, r: S.r, dead: 0 }); }\n'
    '  if (SNC.list.length) stat("bonhommes-ville"); }\n'
    'function sncBurst(q, o, spd) { const N = 260, pos = new Float32Array(N * 3), vel = new Float32Array(N * 3), y0 = q.g.position.y, H = 1.8 * q.g.scale.y / (SNC.src[0].sc || 1); const fx = Math.sin(o.h || 0), fz = Math.cos(o.h || 0), cv = Math.min(spd, 25) * 0.45;\n'
    '  for (let i = 0; i < N; i++) { const a = Math.random() * Math.PI * 2, rr = Math.random() * 0.45; pos[i * 3] = q.x + Math.cos(a) * rr; pos[i * 3 + 1] = y0 + Math.random() * Math.min(H, 2); pos[i * 3 + 2] = q.z + Math.sin(a) * rr; const sv = 1.5 + Math.random() * 4; vel[i * 3] = Math.cos(a) * sv + fx * cv * Math.random(); vel[i * 3 + 1] = 1.5 + Math.random() * 5.5; vel[i * 3 + 2] = Math.sin(a) * sv + fz * cv * Math.random(); }\n'
    '  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); const pm = new THREE.PointsMaterial({ color: 0xffffff, map: XM.snow ? XM.snow.material.map : null, size: 0.6, transparent: true, opacity: 1, depthWrite: false }), pt = new THREE.Points(geo, pm); pt.frustumCulled = false; scene.add(pt);\n'
    '  const puffs = [], cm = new THREE.MeshLambertMaterial({ color: 0xffffff, emissive: 0x6a6a74 }), cg = new THREE.IcosahedronGeometry(0.16, 1), chunks = []; for (let k = 0; k < 7; k++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: XM.snow ? XM.snow.material.map : glowTexture(), color: 0xffffff, transparent: true, opacity: 1, depthWrite: false })); s.position.set(q.x + (Math.random() - 0.5) * 1.2 + fx * k * 0.35, y0 + 0.4 + (k % 4) * 0.4, q.z + (Math.random() - 0.5) * 1.2 + fz * k * 0.35); scene.add(s); puffs.push(s); } for (let k = 0; k < 9; k++) { const c = new THREE.Mesh(cg, cm), a = Math.random() * 6.28, sv = 2 + Math.random() * 3; c.scale.setScalar(0.6 + Math.random() * 1.1); c.position.set(q.x, y0 + 0.4 + Math.random() * 1.2, q.z); c.userData.v = [Math.cos(a) * sv + fx * cv * 0.6, 2.5 + Math.random() * 3.5, Math.sin(a) * sv + fz * cv * 0.6]; scene.add(c); chunks.push(c); }\n'
    '  SNC.fx.push({ pt, vel, puffs, chunks, cg, cm, t: 0, y0: y0 - 0.05 }); try { snowPouf(Math.max(0.6, spd / 10)); } catch (e) {} if (!SNC.st) { SNC.st = 1; stat("bonhomme-poudre"); } }\n'
    'function sncFxTick(dt) { for (let n = SNC.fx.length - 1; n >= 0; n--) { const f = SNC.fx[n]; f.t += dt; const P = f.pt.geometry.attributes.position, A = P.array, V = f.vel, k = Math.pow(0.35, dt);\n'
    '    for (let i = 0; i < V.length; i += 3) { V[i] *= k; V[i + 2] *= k; V[i + 1] -= 9 * dt; A[i] += V[i] * dt; A[i + 1] += V[i + 1] * dt; A[i + 2] += V[i + 2] * dt; if (A[i + 1] < f.y0) { A[i + 1] = f.y0; V[i + 1] = 0; V[i] *= 0.5; V[i + 2] *= 0.5; } } P.needsUpdate = true;\n'
    '    f.pt.material.opacity = clamp((2.6 - f.t) / 0.9, 0, 1); f.puffs.forEach((s, i) => { const u = f.t / 2, sc = 1.8 + Math.sqrt(u) * (3.5 + (i % 3) * 0.8); s.scale.set(sc, sc * 0.85, 1); s.position.y += dt * 0.45; s.material.opacity = 0.95 * clamp(1 - u, 0, 1); }); f.chunks.forEach(c => { const v = c.userData.v; v[1] -= 9 * dt; c.position.x += v[0] * dt; c.position.y += v[1] * dt; c.position.z += v[2] * dt; if (c.position.y < f.y0 + 0.08) { c.position.y = f.y0 + 0.08; v[0] *= 0.6; v[2] *= 0.6; v[1] = Math.abs(v[1]) > 1.5 ? -v[1] * 0.25 : 0; c.scale.multiplyScalar(Math.pow(0.5, dt)); } });\n'
    '    if (f.t > 2.6) { scene.remove(f.pt); f.pt.geometry.dispose(); f.pt.material.dispose(); f.puffs.forEach(s => { scene.remove(s); s.material.dispose(); }); f.chunks.forEach(c => scene.remove(c)); f.cg.dispose(); f.cm.dispose(); SNC.fx.splice(n, 1); } } }\n'
    'function sncTick(dt) { if (SNW.off) return; if (!SNC.p) { sncLoad(); return; } sncFxTick(dt); const o = G.onFoot ? G.me : G.car; if (!o || !camera || !SNC.list.length) return; const cp = camera.position, now = performance.now();\n'
    '  const spd = SNC.lx == null || !(dt > 0) ? 0 : Math.hypot(o.x - SNC.lx, o.z - SNC.lz) / dt; SNC.lx = o.x; SNC.lz = o.z; const rad = G.onFoot ? 0.55 : 2.3;\n'
    '  for (const q of SNC.list) { const dc = Math.hypot(cp.x - q.x, cp.z - q.z); if (q.dead) { if (now - q.dead > 45000 && dc > 120) q.dead = 0; else { if (q.g.visible) q.g.visible = false; continue; } }\n'
    '    const v = dc < 260; if (q.g.visible !== v) q.g.visible = v; if (!v) continue; if (spd > 2.5 && spd < 90 && Math.hypot(o.x - q.x, o.z - q.z) < q.r + rad) { q.dead = now; q.g.visible = false; sncBurst(q, o, spd); } } }\n'
    'function snowFree(')
rep('try { snowTick(dt); } catch (e) {} /* V310.223a */', 'try { snowTick(dt); } catch (e) {} /* V310.223a */ try { sncTick(dt); } catch (e) {} /* V310.304 */')
open(p, "w", encoding="utf-8").write(s)
print("ok")
