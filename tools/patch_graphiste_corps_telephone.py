#!/usr/bin/env python3
# • Graphiste · corps de passant pour téléphone (23.12.2026)
# Sur appareil tactile, les passants et figurants (squelette à 25 os, hqLite) prennent un corps de 3 400 triangles au lieu de 12 600
# et des sourcils de 300 ou 420 triangles au lieu de 984 ou 1 480. Le visage garde plus de triangles que le reste du corps.
# Le joueur, Thomas, le miroir et les aperçus gardent le corps complet.
# Fichiers de géométrie seule : assets/hm_tel.json et assets/hf_tel.json (moins de 200 Ko chacun, mêmes UV, mêmes os, même matériau).
# Refaits par tools/graphiste_corps/geo3.mjs (node, @gltf-transform/core, @gltf-transform/functions, meshoptimizer).
# Témoins : ?corpstel=0 coupe · ?corpstel=1 force (ordinateur). Un fichier absent ou illisible : le corps complet reste, sans erreur.
# Usage : python3 tools/patch_graphiste_corps_telephone.py index.html      (rejouable, indépendant de mes autres scripts)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
if 'function hqTelGeo(' in s: print('déjà posé'); sys.exit(0)
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)
# 1 · chargement : deux fichiers de plus, en parallèle des autres, à la fin de la liste (les rangs existants ne bougent pas)
rep('lt("assets/skin_m_dark.jpg"), lt("assets/skin_f_dark.jpg")]).then(res => {',
    'lt("assets/skin_m_dark.jpg"), lt("assets/skin_f_dark.jpg"), hqTelLoad(ld)]).then(res => { HQ.tel = res[keys.length + 2] || null;')
# 2 · le squelette allégé prend la géométrie allégée pour le corps (les petites pièces du visage ne changent pas)
rep('const g = o.geometry.clone(), si = g.attributes.skinIndex; for (let v = 0; v < si.array.length; v++) si.array[v] = map[si.array[v]];',
    'const g = hqTelGeo(f, o), si = g.attributes.skinIndex; for (let v = 0; v < si.array.length; v++) si.array[v] = map[si.array[v]];')
# 3 · les fonctions
rep('function hqLite(f) {', '''/* • Graphiste · corps de passant pour téléphone (23.12.2026) : sur appareil tactile, les passants et figurants (squelette à 25 os) prennent un corps de 3 400 triangles
   au lieu de 12 600 (visage gardé plus fin) et des sourcils de 300 ou 420 triangles au lieu de 984 ou 1 480. Le joueur, Thomas, le miroir et les aperçus gardent le corps complet.
   Géométrie seule (moins de 200 Ko par fichier), mêmes UV, mêmes os, même matériau, même volume de tri hors champ. Une pièce est remplacée par celle du même nom. Témoins : ?corpstel=0 coupe, ?corpstel=1 force (ordinateur). Fichier absent : le corps complet reste. */
const HQ_TEL = { m: "assets/hm_tel.json", f: "assets/hf_tel.json" };
function hqTelOn() { try { const q = new URLSearchParams(location.search).get("corpstel"); return q === "1" || (q !== "0" && typeof PHONE !== "undefined" && !!PHONE); } catch (e) { return false; } }
function hqTelLoad(ld) { if (!hqTelOn()) return Promise.resolve(null);
  const one = u => ld(u).then(gl => { const r = {}; gl.scene.traverse(q => { if (q.isMesh && q.name && q.geometry && q.geometry.index && q.geometry.attributes.skinIndex && q.geometry.attributes.skinWeight) r[q.name] = q.geometry; }); return r; }).catch(() => null);
  return Promise.all([one(HQ_TEL.m), one(HQ_TEL.f)]).then(r => ({ m: r[0], f: r[1] })); }
function hqTelGeo(f, o) { const src = o.geometry, T = HQ.tel && HQ.tel[f ? "f" : "m"], t = T && T[o.name]; if (!t || !src.attributes.position || t.attributes.position.count >= src.attributes.position.count) return src.clone();
  const g = t.clone(); if (src.boundingSphere) g.boundingSphere = src.boundingSphere.clone(); if (src.boundingBox) g.boundingBox = src.boundingBox.clone(); return g; }
function hqLite(f) {''')
open(p, 'w', encoding='utf-8').write(s); print('posé')
