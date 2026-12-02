# V310.162 · parkings du Constancy Park (Thomas 2/12 16h14 : « des parkings, des voitures… effet waouh ») :
# de part et d'autre de l'Allée des Géants, au-delà des torches et de la foule, 2 rangées de places de chaque côté (bitume, lignes blanches, voitures garées 3D comme au Mall),
# lampadaires néon rose et cyan · places posées seulement sur terre ferme libre (pas d'eau, pas d'arbre, pas d'objet), voitures solides
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
CODE = r'''/* V310.162 · parkings du Constancy Park (Thomas 2/12 16h14 : « des parkings, des voitures, l'effet waouh ») : 2 rangées de places de chaque côté de l'Allée des Géants, vraies voitures 3D comme au Mall, lampadaires néon */
function parkLots() { if (!ALLEE.g0 || !ALLEE.u || typeof park3DAdd !== "function") return; const [gx, gz] = ALLEE.g0, [ux, uz] = ALLEE.u, [ox, oz] = ALLEE.o, E = JTRACK[JTRACK.length - 1], L = Math.hypot(E[0] - gx, E[1] - gz), r = mulberry(9162);
  const tar = new THREE.MeshLambertMaterial({ color: 0x2c2c31 }), line = new THREE.MeshBasicMaterial({ color: 0xe9e9e9 }), pole = new THREE.MeshLambertMaterial({ color: 0x25252b }), pink = new THREE.MeshBasicMaterial({ color: 0xff3fa4 }), cyan = new THREE.MeshBasicMaterial({ color: 0x34e0ff });
  const near = (x, z, rr) => { for (let a = Math.floor((x - rr - 6) / 16); a <= Math.floor((x + rr + 6) / 16); a++) for (let b = Math.floor((z - rr - 6) / 16); b <= Math.floor((z + rr + 6) / 16); b++) { const l = PROPC.get(a + "," + b); if (l) for (const e of l) if (Math.hypot(e[0] - x, e[1] - z) < rr + e[2]) return true; } return false; };
  const free = (x, z) => { if (isWater(x, z) || GH(x, z) < 0.4) return false; for (const [dx, dz] of [[0, 0], [1.3, 2.4], [-1.3, 2.4], [1.3, -2.4], [-1.3, -2.4]]) { const qx = x + dx, qz = z + dz; if (isWater(qx, qz)) return false; } if (near(x, z, 2.6)) return false; if (REX && REX.c && Math.hypot(x - REX.c[0], z - REX.c[1]) < REX.R + 12) return false; if (JUNGLE.fence && JUNGLE.fence.some(f => Math.hypot(x - f[0], z - f[1]) < f[2] + 6)) return false; if (JW.hub && Math.hypot(x - JW.hub[0], z - JW.hub[1]) < JW.hub[2] + 8) return false; try { if (roadDist(x, z) < 6) return false; } catch (e) {} return true; };
  const hd = Math.atan2(ux, uz); let n = 0, lamps = 0;
  [-1, 1].forEach(sd => [16.5, 27.5].forEach((off, row) => { for (let d = 10, k = 0; d < L - 6; d += 2.8, k++) { const x = gx + ux * d + ox * sd * off, z = gz + uz * d + oz * sd * off; if (!free(x, z)) continue; const y = GH(x, z);
      addGeo(tar, new THREE.BoxGeometry(5.4, 0.1, 2.8), x, y + 0.05, z, hd); addGeo(line, new THREE.BoxGeometry(5, 0.02, 0.12), x + ux * 1.38, y + 0.11, z + uz * 1.38, hd);
      if (r() < 0.86) { park3DAdd(x, y + 0.08, z, hd + Math.PI / 2 + (sd * (row ? 1 : -1) > 0 ? Math.PI : 0), r(), "parc"); n++; }
      if (k % 6 === 3) { const lx = x + ox * sd * (row ? 3.2 : -3.2), lz = z + oz * sd * (row ? 3.2 : -3.2); if (!isWater(lx, lz)) { const ly = GH(lx, lz); addGeo(pole, new THREE.CylinderGeometry(0.14, 0.2, 7, 6), lx, ly + 3.5, lz); addGeo((lamps % 2) ? cyan : pink, new THREE.BoxGeometry(0.3, 2.6, 0.3), lx, ly + 5.4, lz, hd);
        const g = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: (lamps % 2) ? 0x34e0ff : 0xff3fa4, transparent: true, opacity: 0.75, blending: THREE.AdditiveBlending, depthWrite: false })); g.position.set(lx, ly + 7.3, lz); g.scale.set(3.2, 3.2, 1); scene.add(g); addProp(lx, lz, 0.4); lamps++; } } } }));
  if (n) (typeof MODELS_P !== "undefined" && MODELS_P ? MODELS_P : Promise.resolve()).then(() => { try { const P3 = PARK3D.G.parc; if (P3) { P3.grp = "std"; buildParkGrp(P3); } } catch (e) { console.warn("parking du parc", e); } });
  window.__parcParking = { places: n, lampadaires: lamps }; }
'''
rep("function buildAllee() {", CODE + "function buildAllee() {")
rep("""try { parkCrowd(); } catch (e) { console.warn("foule du parc", e); }""", """try { parkCrowd(); } catch (e) { console.warn("foule du parc", e); } try { parkLots(); } catch (e) { console.warn("parking du parc", e); }""")
open(p, 'w').write(s); print('OK parking parc', p)
