import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const doc = await io.read(process.argv[2]);
for (const a of doc.getRoot().listAnimations()) { let t = 0; for (const s of a.listSamplers()) { const i = s.getInput(); t = Math.max(t, i.getMax([])[0]); } console.log(a.getName().slice(0, 70).padEnd(72), t.toFixed(2) + ' s', a.listChannels().length + ' pistes'); }
