// Triangles et sommets d'un GLB · usage : node pipe/compte.mjs fichier.glb
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
await MeshoptDecoder.ready;
const doc = await new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder }).read(process.argv[2]);
let t = 0, v = 0, tex = 0; for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) { const I = p.getIndices(), P = p.getAttribute('POSITION'); t += (I ? I.getCount() : P.getCount()) / 3; v += P.getCount(); }
for (const x of doc.getRoot().listTextures()) { const s = x.getSize(); if (s) tex = Math.max(tex, s[0]); }
console.log(t + '\t' + v + '\t' + tex);
