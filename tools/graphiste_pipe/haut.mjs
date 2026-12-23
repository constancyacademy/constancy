// Triangles au-dessus d'une hauteur (part de la hauteur totale) · usage : node pipe/haut.mjs fichier.glb 0.5
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
await MeshoptDecoder.ready;
const doc = await new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder }).read(process.argv[2]); const f = +process.argv[3];
let y0 = 1e9, y1 = -1e9, T = [];
for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) { const P = p.getAttribute('POSITION'), I = p.getIndices(), n = I ? I.getCount() : P.getCount();
  for (let i = 0; i < n; i += 3) { let y = 0; for (let k = 0; k < 3; k++) { const q = P.getElement(I ? I.getScalar(i + k) : i + k, []); y += q[1] / 3; y0 = Math.min(y0, q[1]); y1 = Math.max(y1, q[1]); } T.push(y); } }
const lim = y0 + f * (y1 - y0); console.log(T.length + ' triangles, dont ' + T.filter(y => y > lim).length + ' au-dessus de ' + f);
