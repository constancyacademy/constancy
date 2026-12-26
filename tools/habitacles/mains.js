/* ---------- • Graphiste, 24.12.2026 · BRAS1 : des mains réalistes tiennent le volant et tournent avec lui (oui de Thomas du 23.12 à 22h04) ----------
   Un seul modèle (176 Ko, chargé à la première vue du siège), une main et son miroir : 2 dessins. Coupure : ?mains=0 */
const MNS = { on: !/[?&]mains=0/.test(location.search), p: 0, g: null, w: null, h: [], k: 1, off: 0, t: 0, age: 99, R: { citadine: [0.198, 0.42], suv: [0.185, 0.3], minuit: [0.184, 0.12] } };
function mnsMat(map, normalMap) {
  /* transparent : dessinées après le bouton A/C, qui ne passe plus devant la main droite */
  const mat = new THREE.MeshPhongMaterial({ color: 0xffffff, map, normalMap, specular: 0x1c1512, shininess: 16, fog: false, side: THREE.DoubleSide, transparent: true, depthWrite: true }); mat.normalScale.set(1.5, 1.5); mat.userData.noSnow = true;
  mat.onBeforeCompile = sh => { sh.uniforms.uNtH = MNS.u; sh.vertexShader = sh.vertexShader.replace("#include <project_vertex>", "#include <project_vertex>\n gl_Position.z = -0.1 * gl_Position.w - 0.045; /* même profondeur que l'habitacle */"); const a0 = "vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse";
    /* la lumière magenta de la ville garde sa force et perd 92 % de sa teinte, sinon la peau vire au rouge */
    sh.fragmentShader = "uniform float uNtH;\n" + sh.fragmentShader.replace(a0, "vec3 bcD = max(diffuseColor.rgb, vec3(0.02)), bcL = (reflectedLight.directDiffuse + reflectedLight.indirectDiffuse) / bcD; float bcY = dot(bcL, vec3(0.34, 0.46, 0.2)); reflectedLight.directDiffuse = bcD * mix(bcL, vec3(bcY), 0.92) * uNtH; reflectedLight.indirectDiffuse = vec3(0.0);\n " + a0); }; mat.customProgramCacheKey = () => "mainsHab1"; return mat; }
function mnsLoad() { if (MNS.p || !THREE.GLTFLoader) return; MNS.p = 1; new THREE.GLTFLoader().load("assets/3d/mains_volant.glb", gl => { try { let me = null; gl.scene.updateMatrixWorld(true); gl.scene.traverse(o => { if (!me && o.isMesh) me = o; }); if (!me) return; const d = me.geometry, m0 = [].concat(me.material)[0]; dqGeo(d); d.applyMatrix4(me.matrixWorld);
  [m0.map, m0.normalMap].forEach(t => { if (t) { t.encoding = THREE.LinearEncoding; t.anisotropy = 4; t.needsUpdate = true; } });
  const mat = mnsMat(m0.map, m0.normalMap || null);
  const l = d.clone(), p = l.attributes.position, n = l.attributes.normal, ix = l.index.array; for (let i = 0; i < p.count; i++) { p.setX(i, -p.getX(i)); n.setX(i, -n.getX(i)); } for (let i = 0; i < ix.length; i += 3) { const t = ix[i]; ix[i] = ix[i + 1]; ix[i + 1] = t; }
  const g = new THREE.Group(), w = new THREE.Group(); g.add(w); [d, l].forEach(q => { const o = new THREE.Mesh(q, mat), e = new THREE.Group(); o.frustumCulled = false; o.renderOrder = 62; o.userData.keepDraw = 1; o.castShadow = false; e.add(o); w.add(e); MNS.h.push(e); }); g.userData.noSnow = true; g.visible = false; MNS.g = g; MNS.w = w; scene.add(g); } catch (e) { MNS.on = false; console.warn("mains", e); } }, undefined, () => {}); }
MNS.u = { value: 1 };
/* H : l'habitacle affiché · rot : angle du volant · day : 0 la nuit, 1 le jour */
function mnsTick(H, rot, day, dt) { if (!MNS.on) return; if (!H) { if (MNS.g) MNS.g.visible = false; return; } if (!MNS.p) mnsLoad(); const g = MNS.g; if (!g) return; g.visible = true; g.position.copy(H.position); g.quaternion.copy(H.quaternion);
  const U = H.userData, W = U.C.pose.w, [R, a0] = MNS.R[U.id] || [0.176, 0.36], ang = camera.aspect < 1 && U.id !== "minuit" ? 0.72 : a0; /* téléphone à la verticale : les mains plus haut sur la jante, sinon elles sortent de l'écran */ MNS.w.position.set(W[0][0], W[0][1], W[0][2]); MNS.w.rotation.set(-W[1], 0, 0); MNS.u.value = 1.1 - 0.1 * day;
  /* au-delà d'un quart de tour, les mains s'arrêtent et la jante glisse dedans */
  const S = 0.8 * Math.tanh(rot * 0.75 / 0.8), av = S * 0.27;
  /* clim : la main droite lâche le volant pendant que le bras va au bouton */
  const a = MNS.age, want = BRC.on && BRC.ok && a > 0.05 && a < 2.05 ? 1 : 0; MNS.off = habC(MNS.off + (want ? 1 : -1) * Math.min(dt, 0.05) / 0.28, 0, 1); const f = habS(0, 1, MNS.off);
  MNS.h.forEach((q, i) => { const s = i ? -1 : 1, b = (i ? Math.PI - ang : ang) + S; q.position.set(Math.cos(b) * R, Math.sin(b) * R, 0); q.rotation.z = s * ang + av + (S - av) * 0.5; if (!i) { q.visible = f < 0.99; q.position.x += 0.06 * f; q.position.y -= 0.34 * f; q.position.z += 0.16 * f; } }); }
