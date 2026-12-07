#!/bin/sh
# Compression d'un modèle Tripo pour le jeu (t03, 7/12) : < 8 000 triangles, textures 512 px en WebP, meshopt (décodeur déjà chargé par le jeu)
# Usage : sh tools/glb_compresser.sh source.glb sortie.glb [ratio]   (ratio ≈ 7600 / triangles de la source, 0.39 pour les modèles Tripo de ~19 500)
npx gltf-transform optimize "$1" "$2" --compress meshopt --texture-compress webp --texture-size 512 --simplify-ratio "${3:-0.39}" --simplify-error 0.01
