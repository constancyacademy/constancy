# V310.300 · personnalisation (ordre de Thomas 17.12 15h15, A9 ; demande de joueur Game Jolt 26.11 « customize cars ») :
# boutique néon · 2 gadgets Voiture : Peinture sur mesure (10 teintes, sur toutes les voitures) et Aileron de course (carbone, couleur caisse, néon)
import sys
f = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(f, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# 1 · catalogue
rep("""  { id: "g11", cat: "me", slot: "eyes",""",
"""  { id: "g21", cat: "car", slot: "wrap", p: 40, ic: "◍", c: "#ff2d95", fr: ["Peinture sur mesure", "10 teintes laquées, du noir profond au rose Constancy. Elle remplace le covering."], en: ["Custom paint", "10 glossy colors, from deep black to Constancy pink. Replaces any wrap."] },
  { id: "g22", cat: "car", slot: "wing", p: 70, ic: "⊤", c: "#c9d2e0", fr: ["Aileron de course", "Carbone, couleur de ta caisse ou néon qui s'allume en roulant."], en: ["Racing wing", "Carbon, body color or neon that lights up as you drive."] },
  { id: "g11", cat: "me", slot: "eyes",""")
rep("""const UNDER_COLS = [0xff2d95, 0x34e0ff, 0xb15cff, -1],""",
"""const PAINT_COLS = [0x040406, 0xf2f2f4, 0xc8101c, 0xff6a10, 0xffc800, 0x62e01a, 0x1050ff, 0x6a2cff, 0xff2d95, 0xaab2bd], PAINT_N = { fr: ["Noir", "Blanc", "Rouge", "Orange", "Jaune", "Vert", "Bleu", "Violet", "Rose", "Argent"], en: ["Black", "White", "Red", "Orange", "Yellow", "Green", "Blue", "Violet", "Pink", "Silver"] }, WING_N = { fr: ["Carbone", "Couleur caisse", "Néon"], en: ["Carbon", "Body color", "Neon"] };
const UNDER_COLS = [0xff2d95, 0x34e0ff, 0xb15cff, -1],""")

# 2 · où ça se pose
rep("""if (id === "g05" || id === "g06") { try { return !!bodyMesh(V.mesh); } catch (e) { return false; } } return true; }""",
"""if (id === "g05" || id === "g06") { try { return !!bodyMesh(V.mesh); } catch (e) { return false; } } if (id === "g21") { if (c !== "car" && c !== "two") return false; try { return !!bodyMesh(V.mesh) || paintMats(V.mesh).length > 0; } catch (e) { return false; } } if (id === "g22") return c === "car"; return true; }
function paintMats(car) { const L = []; car.traverse(o => { if (o.isMesh && !o.userData.gShop && o.material && !Array.isArray(o.material) && !(o.geometry && o.geometry.attributes.color) && /white|lightblue|yellow|body|paint|main|carpaint/i.test(o.material.name || "")) L.push(o); }); return L; } /* V310.300 : voitures à matériaux nommés (trafic) */""")

# 3 · peinture dans le shader des coverings (même programme, une couleur de plus)
rep("""uK: { value: kind === "holo" ? 1 : 0 } }; m.userData.u = U;""",
"""uK: { value: kind === "holo" ? 1 : kind === "paint" ? 2 : 0 }, uPaint: { value: new THREE.Color(1, 1, 1) } }; m.userData.u = U;""")
rep("""uniform float uY1; uniform float uK;")""", """uniform float uY1; uniform float uK; uniform vec3 uPaint;")""")
rep("""  diffuseColor.rgb = mix(diffuseColor.rgb, mix(sun, holo, uK), isB); }""",
"""  vec3 pnt = uPaint * clamp(lr, 0.6, 1.25) * (0.92 + 0.2 * pow(1.0 - abs(f), 4.0)); /* V310.300 : peinture sur mesure, garde les ombres du modèle */
  diffuseColor.rgb = mix(diffuseColor.rgb, uK > 1.5 ? pnt : mix(sun, holo, uK), isB); }""")

# 4 · pose sur la voiture
rep("""  if (id === "g07") { const tex = plateTex(pseudo()),""",
"""  if (id === "g21") { const col = PAINT_COLS[(P && P.gadCol && P.gadCol.g21) || 0] || PAINT_COLS[0], bm = bodyMesh(car); /* V310.300 */
    if (bm) { const orig = bm.material, nm = wrapMaterial(Array.isArray(orig) ? orig[0] : orig, bm.geometry, "paint"); nm.userData.u.uPaint.value.setHex(col); bm.material = nm; GSHOP.wrapMats.push([bm, orig, car]); objs.push({ isWrap: 1, bm, orig }); }
    else paintMats(car).forEach(o => { const orig = o.material, nm = orig.clone(); nm.userData = Object.assign({}, orig.userData, { gShop: 1 }); nm.color.setHex(col); if (nm.shininess !== undefined) nm.shininess = Math.max(nm.shininess || 0, 60); o.material = nm; objs.push({ isWrap: 1, bm: o, orig }); }); }
  if (id === "g22") { const st = (P && P.gadCol && P.gadCol.g22) || 0, cx = (B.min.x + B.max.x) / 2, zr = B.min.z + Lz * 0.11, rc = new THREE.Raycaster(), parts = []; car.updateMatrixWorld(true); car.traverse(o => { if (o.isMesh && !o.userData.gShop && !/wheel/i.test((o.parent && o.parent.name || "") + o.name)) parts.push(o); }); /* V310.300 : aileron posé sur le coffre (rayon vertical) */
    let ys = B.min.y + Hy * 0.62; try { const org = new THREE.Vector3(cx, B.max.y + 1, zr).applyMatrix4(car.matrixWorld), dir = new THREE.Vector3(0, -1, 0).transformDirection(car.matrixWorld); rc.set(org, dir); const H = rc.intersectObjects(parts, false); if (H.length) ys = car.worldToLocal(H[0].point.clone()).y; } catch (e) {}
    const bodyHex = (() => { if (P && P.gadCol && vEnt() && vEnt().on && vEnt().on.wrap === "g21") return PAINT_COLS[P.gadCol.g21 || 0]; const bm = bodyMesh(car); if (bm) { const v = bodyColor(bm.geometry); return new THREE.Color(Math.min(1, v.x), Math.min(1, v.y), Math.min(1, v.z)).getHex(); } return paintOf(car); })();
    const mat = st === 1 ? new THREE.MeshPhongMaterial({ color: bodyHex, shininess: 90, specular: 0x666666 }) : new THREE.MeshPhongMaterial({ color: 0x15151a, shininess: 70, specular: 0x4a4a55 }), W2 = Wx * 0.84, hS = clamp(Hy * 0.1, 0.08, 0.17), g = new THREE.Group(); mat.userData.gShop = 1;
    const blade = new THREE.Mesh(new THREE.BoxGeometry(W2, 0.035, clamp(Lz * 0.075, 0.22, 0.4)), mat); blade.position.y = hS; blade.rotation.x = -0.12; g.add(blade);
    [-1, 1].forEach(sd => { const ep = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.14, clamp(Lz * 0.09, 0.26, 0.46)), mat); ep.position.set(sd * W2 / 2, hS + 0.03, 0); g.add(ep); const sp = new THREE.Mesh(new THREE.BoxGeometry(0.035, hS, 0.09), mat); sp.position.set(sd * W2 * 0.3, hS / 2, 0.02); g.add(sp); });
    let neon = null; if (st === 2) { neon = addM(0xff2d95, 0.9); const ln = new THREE.Mesh(new THREE.BoxGeometry(W2 * 1.01, 0.012, 0.02), neon); ln.position.set(0, hS - 0.02, -clamp(Lz * 0.075, 0.22, 0.4) / 2); g.add(ln); }
    g.position.set(cx, ys, zr); put(g); if (neon) tk.push((t, dt, v) => { neon.opacity = 0.35 + 0.6 * clamp(Math.abs(v || 0) / 12, 0, 1) + Math.sin(t * 3) * 0.05; }); }
  if (id === "g07") { const tex = plateTex(pseudo()),""")

# 5 · choix de couleur dans la fiche
rep(""": id === "g09" ? (LANG === "en" ? SMOKE_N.en : SMOKE_N.fr) : null, ci = (P.gadCol || {})[id] || 0;""",
""": id === "g09" ? (LANG === "en" ? SMOKE_N.en : SMOKE_N.fr) : id === "g21" ? (LANG === "en" ? PAINT_N.en : PAINT_N.fr) : id === "g22" ? (LANG === "en" ? WING_N.en : WING_N.fr) : null, ci = (P.gadCol || {})[id] || 0;""")

# 6 · vitrine : l'aileron se montre de l'arrière
rep("""    if (obj.userData.kind === "me" && /g11|g13|g14/.test(g.id)) {""", """    if (g.id === "g22") cam.z = -cam.z; /* V310.300 */
    if (obj.userData.kind === "me" && /g11|g13|g14/.test(g.id)) {""")

open(f, 'w', encoding='utf8').write(s); print('ok')
