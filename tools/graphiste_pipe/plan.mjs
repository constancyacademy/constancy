// Contrôle d'un panneau plat : part de la surface dont la normale s'écarte de l'axe dominant · usage : node pipe/plan.mjs fichier.glb
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const doc = await io.read(process.argv[2]);
let tris = [], bb = [1e9, 1e9, 1e9, -1e9, -1e9, -1e9];
for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) {
  const P = p.getAttribute('POSITION'), I = p.getIndices(), n = I ? I.getCount() : P.getCount(), v = i => P.getElement(I ? I.getScalar(i) : i, []);
  for (let i = 0; i < n; i += 3) { const a = v(i), b = v(i + 1), c = v(i + 2); for (const q of [a, b, c]) for (let k = 0; k < 3; k++) { bb[k] = Math.min(bb[k], q[k]); bb[k + 3] = Math.max(bb[k + 3], q[k]); }
    const e1 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], e2 = [c[0] - a[0], c[1] - a[1], c[2] - a[2]], nx = e1[1] * e2[2] - e1[2] * e2[1], ny = e1[2] * e2[0] - e1[0] * e2[2], nz = e1[0] * e2[1] - e1[1] * e2[0], l = Math.hypot(nx, ny, nz);
    if (l > 0) tris.push([nx / l, ny / l, nz / l, l / 2, (a[1] + b[1] + c[1]) / 3]); }
}
const ax = [0, 0, 0]; for (const t of tris) for (let k = 0; k < 3; k++) ax[k] += Math.abs(t[k]) * t[3];
const d = ax.indexOf(Math.max(...ax)), tot = tris.reduce((s, t) => s + t[3], 0), bins = [2, 5, 10, 20, 45, 80, 91], acc = bins.map(() => 0), cnt = bins.map(() => 0);
for (const t of tris) { const a = Math.acos(Math.min(1, Math.abs(t[d]))) * 180 / Math.PI; const i = bins.findIndex(b => a < b); acc[i] += t[3]; cnt[i]++; }
console.log(process.argv[2].split('/').pop(), 'tri', tris.length, 'axe', 'xyz'[d], 'boîte', bb.map(x => x.toFixed(3)).join(' '));
console.log(bins.map((b, i) => '<' + b + '° : ' + (100 * acc[i] / tot).toFixed(1) + ' % (' + cnt[i] + ')').join(' · '));
