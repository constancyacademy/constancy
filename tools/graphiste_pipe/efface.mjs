// Efface un marquage de la texture de couleur d'un modèle recuit (avant l'emballage final) : dans le rectangle donné, les pixels plus sombres que le seuil prennent la couleur claire médiane du rectangle.
// usage : node pipe/efface.mjs entrée.glb sortie.glb x0 y0 x1 y1 [seuil 200]
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import sharp from 'sharp';
const [inP, outP, x0, y0, x1, y1, seuil = 200] = process.argv.slice(2); const io = new NodeIO().registerExtensions(ALL_EXTENSIONS), doc = await io.read(inP);
const tex = doc.getRoot().listMaterials()[0].getBaseColorTexture(), { data, info } = await sharp(Buffer.from(tex.getImage())).removeAlpha().raw().toBuffer({ resolveWithObject: true });
const lum = i => 0.299 * data[i] + 0.587 * data[i + 1] + 0.114 * data[i + 2], clairs = [];
for (let y = +y0; y <= +y1; y++) for (let x = +x0; x <= +x1; x++) { const i = (y * info.width + x) * 3; if (lum(i) >= +seuil) clairs.push([data[i], data[i + 1], data[i + 2]]); }
const med = c => clairs.map(p => p[c]).sort((a, b) => a - b)[clairs.length >> 1], col = [med(0), med(1), med(2)]; let n = 0;
for (let y = +y0; y <= +y1; y++) for (let x = +x0; x <= +x1; x++) { const i = (y * info.width + x) * 3; if (lum(i) < +seuil) { data[i] = col[0]; data[i + 1] = col[1]; data[i + 2] = col[2]; n++; } }
tex.setImage(await sharp(data, { raw: { width: info.width, height: info.height, channels: 3 } }).png().toBuffer()).setMimeType('image/png'); await io.write(outP, doc); console.log(JSON.stringify({ pixels: n, couleur: col, clairs: clairs.length }));
