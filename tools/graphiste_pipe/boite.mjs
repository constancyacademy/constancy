// boîte englobante et centre de chaque modèle allégé (lecture seule)
import { NodeIO, getBounds } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
for (const f of process.argv.slice(2)) {
  try { const doc = await io.read(f); const b = getBounds(doc.getRoot().listScenes()[0]);
    const r = v => v.map(x => x.toFixed(3)).join(' ');
    let tri = 0; for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) tri += (p.getIndices() ? p.getIndices().getCount() : p.getAttribute('POSITION').getCount()) / 3;
    console.log(f.split('/').pop().padEnd(16), 'min', r(b.min), '| max', r(b.max), '| taille', r(b.max.map((x, i) => x - b.min[i])), '| tri', tri, '| mats', doc.getRoot().listMaterials().length, '| prims', doc.getRoot().listMeshes().reduce((n, m) => n + m.listPrimitives().length, 0));
  } catch (e) { console.log(f, 'erreur', e.message); }
}
