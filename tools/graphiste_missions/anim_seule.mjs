// • Graphiste · un fichier de gestes seuls (os et clips, sans maillage) : node anim_seule.mjs entree.glb sortie.glb "clip1,clip2"
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer'; import { prune, dedup, resample } from '@gltf-transform/functions';
await MeshoptDecoder.ready; await MeshoptEncoder.ready; const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
const [, , e, s, c] = process.argv, d = await io.read(e), r = d.getRoot(), k = c.split(',');
r.listAnimations().forEach(a => { if (!k.includes(a.getName())) { a.listChannels().forEach(x => x.dispose()); a.listSamplers().forEach(x => x.dispose()); a.dispose(); } });
r.listNodes().forEach(n => { n.setMesh(null); n.setSkin(null); }); r.listMeshes().forEach(m => m.dispose()); r.listSkins().forEach(m => m.dispose()); r.listMaterials().forEach(m => m.dispose()); r.listTextures().forEach(m => m.dispose());
await d.transform(prune({ keepLeaves: true })); await io.write(s, d); console.log(s, (await import('fs')).statSync(s).size, r.listAnimations().map(a => a.getName()).join(' '));
