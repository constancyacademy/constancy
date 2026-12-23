// • Graphiste · corps de passant pour téléphone : géométries seules (ni texture, ni squelette, ni matériau), posées par le jeu sur le corps complet.
// Les 3 pièces du fichier d'origine sont gardées sous leur nom de nœud : le corps (visage plus fin que le reste), les yeux, les sourcils.
// node tools/graphiste_corps/geo3.mjs assets/hm.json assets/hm_tel.json 2300 1100 0 300   ·   node tools/graphiste_corps/geo3.mjs assets/hf.json assets/hf_tel.json 2300 1100 0 420
// Arguments : entrée sortie triangles_du_corps triangles_de_la_tête triangles_des_yeux triangles_des_sourcils [part de la hauteur où commence la tête, 0.855]
import { NodeIO, Document, VertexLayout } from '@gltf-transform/core';
import * as F from '@gltf-transform/functions';
import { MeshoptSimplifier } from 'meshoptimizer';
import fs from 'fs';
const [src, dst] = [process.argv[2], process.argv[3]], tB = +process.argv[4], tH = +process.argv[5], tE = +process.argv[6], tS = +process.argv[7], kH = +(process.argv[8] || 0.855);
await MeshoptSimplifier.ready;
const io = new NodeIO(); io.setVertexLayout(VertexLayout.SEPARATE);
const doc = await io.read(src), out = new Document(), buf = out.createBuffer(), scene = out.createScene('Scene'), rep = [];
for (const node of doc.getRoot().listNodes()) { const mesh = node.getMesh(); if (!mesh) continue; if (!tE && /eye(?!brow)/i.test(node.getName())) continue;   /* yeux : cachés sur les passants par le jeu, pas dans le fichier */ const p = mesh.listPrimitives()[0], n0 = p.getIndices().getCount() / 3, v0 = p.getAttribute('POSITION').getCount();
  F.weldPrimitive(p, {});
  const A = s => p.getAttribute(s).getArray(), pos = Float32Array.from(A('POSITION')), nrm = A('NORMAL'), uv = A('TEXCOORD_0'), nv = pos.length / 3;
  let idx = Uint32Array.from(p.getIndices().getArray()); const att = new Float32Array(nv * 5); for (let v = 0; v < nv; v++) att.set([nrm[v * 3], nrm[v * 3 + 1], nrm[v * 3 + 2], uv[v * 2], uv[v * 2 + 1]], v * 5);
  const info = { nom: node.getName(), avant: [n0, v0] };
  if (n0 > 5000) { let y0 = 1e9, y1 = -1e9; for (let i = 1; i < pos.length; i += 3) { y0 = Math.min(y0, pos[i]); y1 = Math.max(y1, pos[i]); }
    const yH = y0 + (y1 - y0) * kH, lockH = new Uint8Array(nv), lockB = new Uint8Array(nv); for (let v = 0; v < nv; v++) { const h = pos[v * 3 + 1] > yH; lockH[v] = h ? 1 : 0; lockB[v] = h ? 0 : 1; }
    const headTris = ix => { let c = 0; for (let t = 0; t < ix.length; t += 3) if (lockH[ix[t]] && lockH[ix[t + 1]] && lockH[ix[t + 2]]) c++; return c; }, h0 = headTris(idx);
    idx = MeshoptSimplifier.simplifyWithAttributes(idx, pos, 3, att, 5, [0.5, 0.5, 0.5, 0.6, 0.6], lockH, (h0 + tB) * 3, 0.05, [])[0];
    const b1 = idx.length / 3 - headTris(idx);
    idx = MeshoptSimplifier.simplifyWithAttributes(idx, pos, 3, att, 5, [0.5, 0.5, 0.5, 1.5, 1.5], lockB, (b1 + tH) * 3, 0.05, [])[0];
    info.tete = [h0, headTris(idx)]; }
  else { const t = /eye(?!brow)/i.test(node.getName()) ? tE : tS; if (t < n0) idx = MeshoptSimplifier.simplifyWithAttributes(idx, pos, 3, att, 5, [0.5, 0.5, 0.5, 1.0, 1.0], null, t * 3, 0.08, [])[0]; }
  const remap = new Int32Array(nv).fill(-1); let k = 0; for (let i = 0; i < idx.length; i++) { if (remap[idx[i]] < 0) remap[idx[i]] = k++; idx[i] = remap[idx[i]]; }
  const q = out.createPrimitive();
  for (const s of ['POSITION', 'NORMAL', 'TEXCOORD_0', 'JOINTS_0', 'WEIGHTS_0']) { const a = p.getAttribute(s), sa = a.getArray(), es = a.getElementSize(), da = new sa.constructor(k * es);
    for (let v = 0; v < nv; v++) if (remap[v] >= 0) for (let c = 0; c < es; c++) da[remap[v] * es + c] = sa[v * es + c];
    q.setAttribute(s, out.createAccessor().setType(a.getType()).setArray(da).setNormalized(a.getNormalized()).setBuffer(buf)); }
  q.setIndices(out.createAccessor().setType('SCALAR').setArray(k < 65536 ? Uint16Array.from(idx) : idx).setBuffer(buf));
  scene.addChild(out.createNode(node.getName()).setMesh(out.createMesh(node.getName()).addPrimitive(q)));
  info.apres = [idx.length / 3, k]; rep.push(info); }
const oio = new NodeIO(); oio.setVertexLayout(VertexLayout.SEPARATE);
const { json, resources } = await oio.writeJSON(out);
const keys = Object.keys(resources); if (keys.length !== 1) throw new Error('un seul tampon attendu');
json.buffers[0].uri = 'data:application/octet-stream;base64,' + Buffer.from(resources[keys[0]]).toString('base64');
json.asset.generator = 'Constancy · corps de passant allégé';
fs.writeFileSync(dst, JSON.stringify(json));
console.log(JSON.stringify({ sortie: dst, octets: fs.statSync(dst).size, total: [rep.reduce((a, r) => a + r.avant[0], 0), rep.reduce((a, r) => a + r.apres[0], 0)], pieces: rep }));
