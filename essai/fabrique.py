# • Développeur · Fluidité · fabrique une page d'essai à partir du jeu d'une version, sans rien y changer d'autre
# python3 essai/fabrique.py <index.html de la version> <nom affiché> <adresse de base des fichiers de la version> <page à écrire> [local]
# Ajouts, et rien d'autre : une règle du navigateur qui interdit tout envoi ailleurs que vers les fichiers du jeu (fermeture de la page comprise), essai.js tout en haut, <base> pour que les fichiers viennent de la version exacte, un accès en lecture aux variables du jeu.
import sys
src, nom, base, out = sys.argv[1:5]; local = len(sys.argv) > 5
s = open(src, encoding='utf-8').read()
h = '<html lang="fr"><head><meta charset="utf-8">'; a = 'window.__W = () => ({'
assert s.count(h) == 1 and s.count(a) == 1
CSP = "default-src 'self' 'unsafe-inline' 'unsafe-eval' data: blob: https://rawcdn.githack.com https://cdnjs.cloudflare.com https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline' https://rawcdn.githack.com https://fonts.googleapis.com; font-src 'self' data: https://rawcdn.githack.com https://fonts.gstatic.com; form-action 'none'; frame-src 'none'; object-src 'none'"
s = s.replace(h, h + '\n<meta http-equiv="Content-Security-Policy" content="' + CSP + '">' + '\n<script src="essai.js" data-v="' + nom + '"></script><base href="' + base + '">')
s = s.replace(a, 'window.__EV = (s) => eval(s);\n' + a)
if local:  # mise au point au cloud : three.js servi sur place
    s = s.replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js', 'node_modules/three/build/three.min.js').replace('https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/', 'node_modules/three/examples/js/')
open(out, 'w', encoding='utf-8').write(s)
