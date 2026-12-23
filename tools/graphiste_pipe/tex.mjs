// extrait la texture de couleur d'un modèle allégé (lecture seule)
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import fs from 'fs';
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const doc = await io.read(process.argv[2]); const t = doc.getRoot().listTextures()[0];
fs.writeFileSync(process.argv[3], Buffer.from(t.getImage())); console.log(t.getMimeType(), t.getSize());
