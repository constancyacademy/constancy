// déplacement des hanches au sol pendant un clip (unités du modèle), pour chaque clip du fichier
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer';
await MeshoptDecoder.ready; await MeshoptEncoder.ready; const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
for (const f of process.argv.slice(2)) { const doc = await io.read(f); const o = [];
  for (const a of doc.getRoot().listAnimations()) for (const c of a.listChannels()) { if (c.getTargetPath() !== 'translation' || !/Hips$/.test(c.getTargetNode().getName())) continue; const out = c.getSampler().getOutput(), n = out.getCount(), e = [], p0 = []; out.getElement(0, p0); let dmax = 0, ymin = 1e9, ymax = -1e9; for (let k = 0; k < n; k++) { out.getElement(k, e); dmax = Math.max(dmax, Math.hypot(e[0] - p0[0], e[2] - p0[2])); ymin = Math.min(ymin, e[1]); ymax = Math.max(ymax, e[1]); } out.getElement(n - 1, e);
    o.push(`${a.getName().slice(0, 14)} : sol max ${dmax.toFixed(3)}, fin ${Math.hypot(e[0] - p0[0], e[2] - p0[2]).toFixed(3)}, y ${ymin.toFixed(3)}→${ymax.toFixed(3)}`); }
  console.log(f.split('/').pop(), '·', o.join(' · ')); }
