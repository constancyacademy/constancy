// inspection d'un GLB à squelette : os, pose de repos, animations, maillages, textures
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer';
await MeshoptDecoder.ready; await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
const doc = await io.read(process.argv[2]); const root = doc.getRoot();
const f = a => Array.from(a).map(v => +v.toFixed(3)).join(' ');
let tris = 0; for (const m of root.listMeshes()) for (const p of m.listPrimitives()) tris += (p.getIndices() ? p.getIndices().getCount() : p.getAttribute('POSITION').getCount()) / 3;
console.log('maillages', root.listMeshes().length, 'triangles', tris, 'peaux', root.listSkins().length, 'os', root.listSkins()[0] ? root.listSkins()[0].listJoints().length : 0, 'matériaux', root.listMaterials().length);
for (const t of root.listTextures()) console.log('  texture', t.getName(), t.getMimeType(), t.getSize() ? t.getSize().join('x') : '?', (t.getImage().byteLength / 1024 | 0) + ' Ko');
for (const m of root.listMaterials()) console.log('  matériau', m.getName(), 'base', !!m.getBaseColorTexture(), 'normale', !!m.getNormalTexture(), 'mr', !!m.getMetallicRoughnessTexture(), 'métal', m.getMetallicFactor(), 'rug', m.getRoughnessFactor(), 'alpha', m.getAlphaMode());
for (const p of root.listMeshes()[0].listPrimitives()) console.log('  attributs', p.listSemantics().join(' '), 'sommets', p.getAttribute('POSITION').getCount());
const names = ['Hips', 'Spine', 'Spine1', 'Spine2', 'Neck', 'Head', 'LeftShoulder', 'LeftArm', 'LeftForeArm', 'LeftHand', 'RightArm', 'LeftUpLeg', 'LeftLeg', 'LeftFoot'];
const sk = root.listSkins()[0];
if (sk) { const js = sk.listJoints(); console.log('  noms', js.slice(0, 6).map(j => j.getName()).join(' | '), '…');
  for (const n of names) { const j = js.find(j => j.getName().replace(/^mixamorig:?/, '') === n); if (j) console.log('  ', n.padEnd(13), 't', f(j.getTranslation()), '· r', f(j.getRotation()), '· s', f(j.getScale())); }
  let p = js[0].getParentNode && js[0].getParentNode(); const ch = []; while (p) { ch.push(p.getName() + ' t[' + f(p.getTranslation()) + '] r[' + f(p.getRotation()) + '] s[' + f(p.getScale()) + ']'); p = p.getParentNode && p.getParentNode(); } console.log('  parents de la racine :', ch.join(' ← ') || 'aucun'); }
for (const sc of root.listScenes()) for (const n of sc.listChildren()) console.log('  scène →', n.getName(), 't', f(n.getTranslation()), 'r', f(n.getRotation()), 's', f(n.getScale()));
for (const a of root.listAnimations()) { let d = 0, k = 0; for (const s of a.listSamplers()) { const i = s.getInput().getArray(); d = Math.max(d, i[i.length - 1]); k = Math.max(k, i.length); } const paths = {}; for (const c of a.listChannels()) paths[c.getTargetPath()] = (paths[c.getTargetPath()] || 0) + 1; console.log('  anim', JSON.stringify(a.getName()).slice(0, 60), d.toFixed(2) + ' s', 'clés', k, JSON.stringify(paths)); }
