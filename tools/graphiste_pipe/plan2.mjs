// Normales de sommet des triangles de la face avant d'un panneau plat · usage : node pipe/plan2.mjs fichier.glb
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const doc = await io.read(process.argv[2]); const out = [];
for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) {
  const P = p.getAttribute('POSITION'), N = p.getAttribute('NORMAL'), I = p.getIndices(), n = I.getCount();
  for (let i = 0; i < n; i += 3) { const id = [0, 1, 2].map(k => I.getScalar(i + k)), [a, b, c] = id.map(j => P.getElement(j, [])), nn = id.map(j => N.getElement(j, []));
    const e1 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], e2 = [c[0] - a[0], c[1] - a[1], c[2] - a[2]], nx = e1[1] * e2[2] - e1[2] * e2[1], ny = e1[2] * e2[0] - e1[0] * e2[2], nz = e1[0] * e2[1] - e1[1] * e2[0], l = Math.hypot(nx, ny, nz);
    if (l > 0 && nz / l > 0.999) { const dev = nn.map(q => { const L = Math.hypot(q[0], q[1], q[2]); return Math.acos(Math.min(1, q[2] / L)) * 180 / Math.PI; }); out.push([l / 2, Math.max(...dev), (a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3]); } }
}
out.sort((x, y) => y[0] - x[0]); const tot = out.reduce((s, t) => s + t[0], 0);
console.log('triangles de face', out.length, 'surface', tot.toFixed(3));
for (const t of out.slice(0, 14)) console.log('aire', (100 * t[0] / tot).toFixed(1) + ' %', 'écart max des normales', t[1].toFixed(1) + '°', 'centre', t[2].toFixed(2), t[3].toFixed(2));
