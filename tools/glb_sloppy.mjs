// Réduit un GLB Tripo très dense (millions de triangles) à N triangles avec meshoptimizer simplifySloppy (garde les UV : indices sur les sommets d'origine)
// usage : node tools/glb_sloppy.mjs in.glb out.glb 8000
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptSimplifier } from 'meshoptimizer';
import { weld, prune, dedup, unweld } from '@gltf-transform/functions';
const [, , inp, out, tgtS, errS] = process.argv; const TGT = +tgtS || 8000, ERR = +errS || 0.05;
await MeshoptSimplifier.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
const doc = await io.read(inp);
let total = 0; const prims = [];
for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) { const ix = p.getIndices(); const n = ix ? ix.getCount() / 3 : p.getAttribute('POSITION').getCount() / 3; total += n; prims.push([p, n]); }
for (const [p, n] of prims) {
  const pos = p.getAttribute('POSITION'); let ix = p.getIndices();
  if (!ix) { const a = new Uint32Array(pos.getCount()); for (let i = 0; i < a.length; i++) a[i] = i; ix = doc.createAccessor().setType('SCALAR').setArray(a); p.setIndices(ix); }
  const idx = Uint32Array.from(ix.getArray()), P = Float32Array.from(pos.getArray());
  const want = Math.max(36, Math.round(TGT * n / total) * 3);
  const res = MeshoptSimplifier.simplifySloppy(idx, P, 3, null, want, ERR);
  const r = Array.isArray(res) ? res[0] : res;
  ix.setArray(r.length < 3 ? idx.slice(0, 3) : new Uint32Array(r));
}
await doc.transform(prune(), dedup());
// compacte : ne garde que les sommets utilisés
for (const [p] of prims) {
  const ix = p.getIndices(), a = ix.getArray(), map = new Map(), order = [];
  const ni = new Uint32Array(a.length); for (let i = 0; i < a.length; i++) { let v = map.get(a[i]); if (v === undefined) { v = order.length; map.set(a[i], v); order.push(a[i]); } ni[i] = v; }
  for (const sem of p.listSemantics()) { const at = p.getAttribute(sem), es = at.getElementSize(), src = at.getArray(), C = src.constructor, dst = new C(order.length * es); for (let k = 0; k < order.length; k++) for (let e = 0; e < es; e++) dst[k * es + e] = src[order[k] * es + e]; const na = doc.createAccessor().setType(at.getType()).setArray(dst).setNormalized(at.getNormalized()).setBuffer(at.getBuffer()); p.setAttribute(sem, na); }
  ix.setArray(ni);
}
await doc.transform(prune());
await io.write(out, doc);
let t2 = 0; for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) t2 += p.getIndices().getCount() / 3;
console.log(inp, total, '→', t2);
