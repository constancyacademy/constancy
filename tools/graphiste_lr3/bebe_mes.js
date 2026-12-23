const T = window.__T(), W = window.__W(); const out = [];
const v = new THREE.Vector3(), d = new THREE.Vector3(), hb = new THREE.Vector3();
T.peds.forEach((p, i) => { if (!p.baby) return; const h = p.mesh; h.updateMatrixWorld(true); p.baby.getWorldPosition(v); h.getWorldDirection(d);
  let head = null, chest = null; h.traverse(b => { if (b.isBone && !head && /head$/i.test(b.name)) head = b; if (b.isBone && !chest && /spine_?0?3$|chest|spine2$/i.test(b.name)) chest = b; });
  const rel = v.clone().sub(h.position); const f = rel.x * d.x + rel.z * d.z; const s = rel.x * d.z - rel.z * d.x;
  const cy = chest ? chest.getWorldPosition(new THREE.Vector3()).y - h.position.y : null;
  out.push({ i, parent: p.baby.parent && p.baby.parent.name, vis: p.baby.visible, avant: +f.toFixed(2), cote: +s.toFixed(2), haut: +rel.y.toFixed(2), tete: head ? +(head.getWorldPosition(hb).y - h.position.y).toFixed(2) : null, buste: cy === null ? null : +cy.toFixed(2), sy: +h.scale.y.toFixed(2), bones: (function () { let n = 0; h.traverse(b => { if (b.isBone) n++; }); return n; })() }); });
return { phone: typeof T.PHONE !== "undefined" ? T.PHONE : (W.PHONE !== undefined ? W.PHONE : "?"), n: T.peds.length, out };
