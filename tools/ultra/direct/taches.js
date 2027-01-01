/* fabriqué par fabrique.py à partir des scripts de la vidéo V5 */
window.__UJ = {};
window.__UJ.init = async (p) => {
const r = await p.evaluate(async () => { const W = window.__W(), T = window.__T(), o = {}; W.G.mode = 'play'; 
 W.G.started = true; if (W.P) { W.P.day = 5; W.P.nightStart = 0; W.P.dayT = 840; } window.__wx = 0.85; W.WX.rain = 0.85; W.WX.wet = 1;
 o.mode = W.G.mode; o.foot = W.G.onFoot; o.car = W.G.car && [W.G.car.x, W.G.car.z, W.G.car.h, W.G.car.id]; o.ride = W.G.ride; o.cars = W.CARS && W.CARS.map(c => c.id + ':' + c.name); o.isGL2 = T.renderer.capabilities.isWebGL2; o.lamps = W.lampPos && W.lampPos.length; o.snow = W.SNOW && W.SNOW.k;
 try { if (W.G.onFoot) { T.finishEnter({ own: true }); } } catch (e) { o.e = e.message; } o.foot2 = W.G.onFoot; return o; });
return r;

};
window.__UJ.graine = async (p) => {
// façades : la liste complète des fenêtres en relief et le même tirage des pièces, à chaque ouverture
// (le jeu les décide selon l'ordre d'arrivée des photos, donc au hasard d'une page à l'autre)
return await p.evaluate(async () => { const W = window.__W(), L = W.LR2, o = []; L.ok = 1;
 for (let i = 0; i < W.winMats.length; i++) { const m = W.winMats[i]; for (let k = 0; k < 100 && m.map && !m.map.image; k++) await new Promise(r => setTimeout(r, 200));
  const key = m.map && W.lr2Key(m.map.image), d = L.def[key]; let a = m.userData.lr2 ? 1 : 0;
  if (!a && d && !(i < 12 && key === 'gen')) { delete m.userData.lr2x; a = W.lr2Add(m, d) ? 2 : 0; }
  if (a) { const v = m.userData.lr2.uL2M.value; o.push(i + ':' + key + ':' + a + ':' + v.w); v.w = 37 + (v.w % 1); } else o.push(i + ':' + key + ':0'); }
 return o.join(' ') + ' pc' + L.pc; });

};
window.__UJ.route = async (p) => {
// installe window.__ROUTE(x, z, v) : place la voiture, dégage la voie, conduit à vitesse constante
return await p.evaluate(() => { window.__ROUTE = (o) => { const W = window.__W(), T = window.__T(), G = W.G; G.mission = null; W.P.dayT = 840; W.P.car = 'hyper'; if (!W.carMesh) T.finishEnter({ own: true }); if (window.__cid !== 'hyper') { W.setCar('hyper'); window.__cid = 'hyper'; } G.car.x = o.x; G.car.z = o.z; G.car.h = 0; G.car.v = o.v; G.onFoot = false; G.snapCam = true;
   const tr = T.traffic; for (let i = tr.length - 1; i >= 0; i--) { const q = tr[i]; const same = Math.abs(q.x - o.x) < 2.2 && q.z > o.z - 40 && q.z < o.z + 420; if (same) { q.mesh.visible = false; q.mesh.position.set(9000, -50, 9000); tr.splice(i, 1); } }
   window.__auto = () => ({ fwd: G.car.v < o.v ? 0.6 : 0, side: 0, brake: 0 }); }; return 1; });

};
window.__UJ.prep = async (p) => {
return await p.evaluate(() => { const W = window.__W(), T = window.__T(), UL = window.__ULTRA, S = T.scene;
 window.__ROUTE({ x: -4, z: -260, v: 15 }); W.carMesh.traverse(m => { if (m.isMesh) [].concat(m.material).forEach(x => { if (x.isMeshPhongMaterial) UL.carMats.add(x); }); }); UL.both = []; S.traverse(o => { if (o.name === 'hypeBillets') UL.both.push(o); }); if (window.__FW) UL.both.push(window.__FW.pts);
 UL.hide = [W.WETR.mesh, W.WX.lines, W.CARL.beam]; const vol = [];
 S.traverse(o => { if (o.name === 'volutes') UL.hide.push(o); }); W.WX.nextThunder = 1e12; W.WX.flash = 0; S.traverse(o => { if (o.isPoints && o.material.size === 0.16) UL.hide.push(o); }); UL.pls = []; S.traverse(o => { if (o.isPointLight) { if (Math.abs(o.intensity) > 5) o.intensity = 0.75; UL.pls.push(o); } }); S.traverse(o => { if (o.material === W.lampPoolMat || o.material === W.lampGlowMat) UL.hide.push(o); const m = o.material; if (o.isPoints && m.type === 'ShaderMaterial' && /attribute float psize/.test(m.vertexShader)) UL.hide.push(o); if (m && m.type === 'ShaderMaterial' && /sampler2D sheet;/.test(m.fragmentShader)) { m.userData.uuGain = 0.12; vol.push(o.name); } });
 for (const [k, g] of [['head', 2.2], ['tail', 2.5], ['blink', 4]]) if (W.CARL[k] && W.CARL[k].material) W.CARL[k].material.userData.uuGain = g;
 W.carMesh.traverse(o => { if (o.isMesh && o.material.type === 'ShaderMaterial') o.material.userData.uuGain = 0.8; else if (o.material && o.material.blending === 2) o.material.userData.uuGain = 3; }); W.skyMat.userData.uuGain = 0.42;
 UL.oncoming = (cx, cz, fx, fz) => (T.traffic || []).filter(t => t.mesh && t.mesh.visible).map(t => { const d = [t.x - cx, t.z - cz]; return { id: t, x: t.x, z: t.z, dx: Math.sin(t.h), dz: Math.cos(t.h), f: d[0] * fx + d[1] * fz, r: Math.hypot(d[0], d[1]) }; }).filter(o => o.f > 0 && o.r < 130 && o.dx * fx + o.dz * fz < 0.3).sort((a, b) => a.r - b.r);
 return { vol, hide: UL.hide.length, clouds: S.children.filter(c => c.isMesh && c.material.type === 'ShaderMaterial').map(c => [c.name, c.position.y | 0, c.renderOrder, c.material.fragmentShader.slice(0, 60)].join('|')) }; });

};
window.__UJ.beams = async (p) => {
return await p.evaluate(() => { const S = window.__T().scene, UL = window.__ULTRA; const o = []; /* feux tricolores : disque plat du halo masqué, la lentille brille et le rendu Ultra fait le halo */ S.traverse(m => { if (m.isInstancedMesh && m.geometry.type === "CircleGeometry" && m.geometry.parameters) { const r = m.geometry.parameters.radius; if (r === 0.4 && UL.hide.indexOf(m) < 0) { UL.hide.push(m); o.push('halos des feux'); } if (r === 0.16) m.material.userData.uuGain = 2.6; } }); window.__W().carMesh.traverse(m => { if (m.isSprite) m.material.userData.uuGain = 0.7; }); S.traverse(m => { if (m.material && m.material.type === "ShaderMaterial" && /sampler2D sheet;/.test(m.material.fragmentShader) && UL.hide.indexOf(m) < 0) { UL.hide.push(m); o.push("nuages dessinés"); } }); /* flèches violettes et papiers posés sur la route */ S.traverse(m => { if (m.isInstancedMesh && UL.hide.indexOf(m) < 0 && ((m.geometry.type === "ShapeGeometry" && m.material.color && m.material.color.getHexString() === "9b5cff") || (m.count === 34 && m.geometry.type === "PlaneGeometry" && m.material.type === "MeshLambertMaterial"))) { UL.hide.push(m); o.push("décor de route " + m.count); } }); S.traverse(m => { if (m.isPoints && m.material.type === "PointsMaterial" && [0.45, 0.55, 0.9].indexOf(m.material.size) >= 0 && m.geometry.attributes.position.count < 80 && UL.hide.indexOf(m) < 0) UL.hide.push(m); }); S.traverse(m => { if ((m.name === "menace" || (m.isPoints && m.material.size === 7)) && UL.hide.indexOf(m) < 0) UL.hide.push(m); }); S.traverse(m => { if (!m.isMesh || !m.material || m.material.blending !== 2 || !m.geometry) return; const g = m.geometry; if (!g.boundingBox) g.computeBoundingBox(); const h = g.boundingBox.max.y - g.boundingBox.min.y; if (h * Math.abs(m.scale.y) > 40 && /Cone|Cylinder/.test(g.type)) { UL.hide.push(m); const v = m.getWorldPosition(m.position.clone()); o.push([g.type, h | 0, m.material.type, m.material.opacity, v.x | 0, v.z | 0, m.visible].join(' ')); } }); return o; });

};
window.__UJ.clear = async (p) => {
return await p.evaluate(() => { const T = window.__T(), W = window.__W(), c = W.G.car, tr = T.traffic; let n = 0; for (let i = tr.length - 1; i >= 0; i--) { const q = tr[i]; if (Math.abs(q.x - c.x) < 13 && q.z - c.z > -40 && q.z - c.z < 260) { q.mesh.visible = false; q.mesh.position.set(9000, -50, 9000); tr.splice(i, 1); n++; } } let h = 0; const P = {}; for (const q of W.peds) { const m = q.mesh; if (!m) continue; const dx = m.position.x - c.x, dz = m.position.z - c.z; if (Math.abs(dx) < 6 && dz > -25 && dz < 90) { q.i = 0; q.j = 0; if (q.lead) { q.lead.i = 0; q.lead.j = 0; } m.visible = false; m.position.set(9000, -50, 9000); h++; } } T.scene.children.forEach(m => { if (m.visible && m.userData && m.userData.torso && m.userData.lL && Math.abs(m.position.x - c.x) < 6 && m.position.z - c.z > -25 && m.position.z - c.z < 90) { m.position.set(9000, -50, 9000); m.visible = false; h++; } }); /* transformateur en panne (événement du jeu) : le poteau et ses étincelles sortent du champ */ let e = 0; T.scene.children.forEach(m => { if (m.type !== 'Group' || !m.visible || Math.abs(m.position.x - c.x) > 16) return; let k = 0; m.children.forEach(q => { if (q.isMesh && q.material && q.material.color && q.material.color.getHex() === 0x1b1b1e && q.position.y > 7 && q.position.y < 9 && /Cylinder/.test(q.geometry.type)) k = 1; }); if (k) { m.visible = false; m.position.y = -200; e++; } }); return [n, tr.length, c.z, h, e]; });

};
window.__UJ.recar = async (p) => {
return await p.evaluate(() => { { const P = window.__W().P; if (P.dmgs) for (const k in P.dmgs) P.dmgs[k].length = 0; } window.__cid = null; window.__ROUTE(window.__SB); return 1; });

};
window.__UJ.carq = async (p) => {
return await p.evaluate(() => { const W = window.__W(); let n = 0, v = 0; W.carMesh.traverse(m => { if (m.isMesh) { n++; v += m.geometry.attributes.position.count; } }); return [n, v]; });

};
window.__UJ.rueA = async (p) => {
await p.addScriptTag({ path: 'rue.js' });
return await p.evaluate(async () => { const R = window.__RUE; R.trees([-242,-212,-196,-180,-152,-136,-100,-84].reduce((a,z)=>a.concat([{x:8.95,z,s:1},{x:-8.95,z:z+4,s:1.05}]),[])); const nf = await R.props(R.row(-248,-70,1,7).concat(R.row(-248,-70,-1,7))); const res = await R.go(R.crowd(-250,-60,[-1,1],7), [{m:'c7',x:3.7,z:-152,v:-12},{m:'c6',x:-3.9,z:-205,v:15},{m:'c3',x:6.9,z:-236,h:Math.PI},{m:'c1',x:6.9,z:-204,h:Math.PI},{m:'c2',x:6.9,z:-190,h:Math.PI},{m:'c4',x:6.9,z:-148,h:Math.PI},{m:'c1',x:-6.95,z:-205,h:0},{m:'c3',x:-6.95,z:-188,h:0},{m:'c7',x:-6.95,z:-140,h:0}]); return [nf].concat(res); });

};
window.__UJ.libre = async (p) => {
return await p.evaluate(() => { const T = window.__T(), W = window.__W(), v = new THREE.Vector3(), tr = T.traffic; const net = all => { const c = W.G.car; let n = 0; for (let i = tr.length - 1; i >= 0; i--) { const q = tr[i], dx = q.x - c.x, dz = q.z - c.z, d = Math.hypot(dx, dz), par = Math.abs(Math.sin(q.h)) < 0.4; if (dz > -60 && dz < 230 && Math.abs(dx) < 70 && (!par || Math.abs(dx) < 4.5) && (all || d > 45)) { q.mesh.visible = false; q.mesh.position.set(9000, -50, 9000); tr.splice(i, 1); n++; } } const PD = W.peds; for (const q of PD) { const m = q.mesh; if (!m) continue; const dx = m.position.x - c.x, dz = m.position.z - c.z; if (Math.abs(dx) < 4.6 && dz > -6 && dz < 60) { q.i = 0; q.j = 0; if (q.lead) { q.lead.i = 0; q.lead.j = 0; } m.visible = false; } } return n; }; const n = net(true); { const R = T.renderer; R.setPixelRatio(1); R.setSize(window.__UW, window.__UH, false); if (!R.__fixe) { R.__fixe = 1; R.setPixelRatio = () => {}; R.setSize = () => {}; } } const gene = () => { const c = W.G.car; let k = 0; T.scene.children.forEach(m => { if (m.visible && m.userData && m.userData.torso && m.userData.lL && Math.abs(m.position.x - c.x) < 4.8 && m.position.z - c.z > -8 && m.position.z - c.z < 70) { m.position.set(9000, -50, 9000); m.visible = false; k++; return; } if (!m.visible || m === W.carMesh || !m.userData || !m.userData.isCar || tr.some(q => q.mesh === m)) return; const dx = m.position.x - c.x, dz = m.position.z - c.z; if (Math.abs(dx) < 9 && dz > -30 && dz < 130) { m.position.set(9000, -50, 9000); m.visible = false; k++; } }); return k; }; const ng = gene(); const F0 = window.__FRAME; window.__FRAME = s => { net(false); gene(); const r = F0(s); { const w = []; W.carMesh.traverse(q => { if (/^wheel[FB]$/.test(q.name) && q.userData.rr) { v.setFromMatrixPosition(q.matrixWorld); const by = v.y - q.userData.rr * v.clone().setFromMatrixScale(q.matrixWorld).y; const x = v.x, z = v.z; v.project(T.cam); const cy = (0.5 - v.y / 2) * 1920, cx = (v.x / 2 + 0.5) * 1080; v.set(x, by, z).project(T.cam); w.push([+(by * 1000).toFixed(1), +cx.toFixed(1), +cy.toFixed(1), +((0.5 - v.y / 2) * 1920).toFixed(1), +q.rotation.x.toFixed(4)]); } }); r.w = w; } return r; }; const c = W.G.car, o = []; T.scene.children.forEach(m => { if (!m.visible || m === W.carMesh || !m.userData || !m.userData.isCar || tr.some(q => q.mesh === m)) return; v.setFromMatrixPosition(m.matrixWorld); if (Math.abs(v.x - c.x) < 9 && v.z - c.z > -5 && v.z - c.z < 125) o.push([v.x.toFixed(1), v.z.toFixed(1)]); }); return { retirees: n, gene: ng, genantes: o }; });
};