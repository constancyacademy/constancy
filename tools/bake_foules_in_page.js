// exécuté dans la page (après SimplifyModifier) : renvoie { "<pose>_<m|f>": base64 } et des infos
window.__bakeCrowd = async (opts) => {
  const T = window.__TG(), THREE = T.THREE, out = {}, info = {};
  const POSES = opts.poses || { stand: ['Idle_Loop', 1.0], cheer: ['Cheering', 0.7], sit: ['Sitting_Idle_Loop', 1.0], lie: ['Laying_On_Back', 1.0], swim: ['Swim_Idle_Loop', 1.0] };
  const TARGET = opts.target || 1800;
  const v = new THREE.Vector3();
  for (const sex of ['m', 'f']) for (const pose of Object.keys(POSES)) {
    const [clip, tt] = POSES[pose];
    const h = T.makeHuman({ lite: true, female: sex === 'f', shirt: 0xff0000, pants: 0x0000ff, skin: 0xd9a47e, hair: 0x222222, hairStyle: sex === 'f' ? 'long' : 'buzzed' });
    try { T.HUMANS.delete(h); } catch (e) {}
    const okc = T.setClip(h, clip, 1); const u = h.userData; if (u.act) { u.act.time = tt; u.act.setEffectiveWeight(1); } u.mixer.update(0); u.mixer.update(0.0001); h.updateMatrixWorld(true);
    const tris = [[], [], [], []]; // par partie : liste de positions (x,y,z) non indexées
    h.traverse(m => { if (!m.isMesh || !m.visible) return; const mn = (m.material && m.material.name) || ''; if (m.material && m.material.isMeshBasicMaterial) return; if (/Eye/i.test(mn)) return;
      const g = m.geometry, P = g.attributes.position, idx = g.index; const body = /Superhero/i.test(mn), hair = /Hair/i.test(mn) || !body;
      const W = []; for (let i = 0; i < P.count; i++) { if (m.isSkinnedMesh) { m.boneTransform(i, v); v.applyMatrix4(m.matrixWorld); } else { v.fromBufferAttribute(P, i).applyMatrix4(m.matrixWorld); } W.push(v.x, v.y, v.z); }
      const part = i => { if (hair) return 3; const y = P.getY(i), ax = Math.abs(P.getX(i)); if (y < 0.095) return 2; if (y < 0.985 && ax < 0.36) return 2; if (y >= 0.985 && y < 1.5 && ax < 0.43) return 1; return 0; };
      const n = idx ? idx.count : P.count; for (let k = 0; k < n; k += 3) { const a = idx ? idx.getX(k) : k, b = idx ? idx.getX(k + 1) : k + 1, c = idx ? idx.getX(k + 2) : k + 2; const pa = part(a), pb = part(b), pc = part(c); const pt = (pa === pb || pa === pc) ? pa : pb; for (const q of [a, b, c]) tris[pt].push(W[q * 3], W[q * 3 + 1], W[q * 3 + 2]); } });
    const total = tris.reduce((s, L) => s + L.length / 9, 0), mod = new THREE.SimplifyModifier(), geos = [];
    for (let pt = 0; pt < 4; pt++) { const L = tris[pt]; if (!L.length) continue; let g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(L, 3)); g = THREE.BufferGeometryUtils.mergeVertices(g, 1e-5); const nt = L.length / 9, want = Math.max(24, Math.round(TARGET * nt / total)); const vtx = g.attributes.position.count; const rem = Math.max(0, Math.floor(vtx * (1 - want / nt))); let s = g; try { if (rem > 0) s = mod.modify(g, rem); } catch (e) { s = g; } if (!s.index) s = THREE.BufferGeometryUtils.mergeVertices(s, 1e-5); s.deleteAttribute && s.deleteAttribute('normal'); s.deleteAttribute && s.deleteAttribute('uv'); const nv = s.attributes.position.count; s.setAttribute('aPart', new THREE.Float32BufferAttribute(new Float32Array(nv).fill(pt), 1)); geos.push(s); }
    let G = THREE.BufferGeometryUtils.mergeBufferGeometries(geos.map(g => { const q = new THREE.BufferGeometry(); q.setAttribute('position', g.attributes.position); q.setAttribute('aPart', g.attributes.aPart); q.setIndex(g.index); return q; }));
    // orientation et calage sur l'ancien mannequin
    G.computeBoundingBox(); let B = G.boundingBox;
    const cen = pt => { const P = G.attributes.position, A = G.attributes.aPart; let x = 0, y = 0, z = 0, n = 0; for (let i = 0; i < P.count; i++) if (A.getX(i) === pt) { x += P.getX(i); y += P.getY(i); z += P.getZ(i); n++; } return n ? new THREE.Vector3(x / n, y / n, z / n) : null; };
    if (pose === 'lie') { const hd = cen(3) || cen(0), ft = cen(2); if (hd && ft) { const ang = Math.atan2(hd.x - ft.x, hd.z - ft.z); G.rotateY(Math.PI - ang); } }
    G.computeBoundingBox(); B = G.boundingBox; const cx = (B.min.x + B.max.x) / 2, cz = (B.min.z + B.max.z) / 2;
    if (pose === 'swim') { const hd = cen(3); G.translate(-cx, hd ? 0.36 - (B.max.y) + 0.0 : -B.min.y, -cz); }
    else G.translate(pose === 'lie' ? -cx : 0, -B.min.y + (pose === 'lie' ? 0.02 : 0), pose === 'lie' ? -cz : 0);
    G.computeBoundingBox(); B = G.boundingBox;
    // binaire : nv, ni, pos int16 (mm), part uint8, index uint16
    const P = G.attributes.position, A = G.attributes.aPart, I = G.index, nv = P.count, ni = I.count;
    const pad = (nv % 2); const buf = new ArrayBuffer(8 + nv * 6 + nv + pad + ni * 2), dv = new DataView(buf); dv.setUint32(0, nv, true); dv.setUint32(4, ni, true);
    let o = 8; for (let i = 0; i < nv; i++) { dv.setInt16(o, Math.round(P.getX(i) * 1000), true); dv.setInt16(o + 2, Math.round(P.getY(i) * 1000), true); dv.setInt16(o + 4, Math.round(P.getZ(i) * 1000), true); o += 6; }
    for (let i = 0; i < nv; i++) dv.setUint8(o++, A.getX(i)); o += pad; for (let i = 0; i < ni; i++) { dv.setUint16(o, I.getX(i), true); o += 2; }
    let bin = ''; const by = new Uint8Array(buf); for (let i = 0; i < by.length; i++) bin += String.fromCharCode(by[i]); out[pose + '_' + sex] = btoa(bin);
    info[pose + '_' + sex] = { clip: okc, avant: Math.round(total), apres: ni / 3, octets: by.length, bbox: [B.min.toArray().map(x => +x.toFixed(2)), B.max.toArray().map(x => +x.toFixed(2))] };
    try { h.traverse(m => { if (m.geometry && m.geometry !== undefined && m.isMesh && !m.isSkinnedMesh) {} }); } catch (e) {}
  }
  return { out, info };
};
