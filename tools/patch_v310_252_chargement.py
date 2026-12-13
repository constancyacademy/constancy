# V310.252 · Chargement (Thomas 13/12 16h19 : « à faire maintenant ») · ce qui ne sert pas à la 1re image passe après l'entrée en jeu, rien d'enlevé à l'écran
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:70],c); s=s.replace(a,b)
# 252a · grilles du relief des terres : calculées par petits morceaux APRÈS l'entrée en jeu (avec les terres), plus d'un bloc avant
rep("async function gridsEarly() {",
"""/* V310.252a · même calcul que regGrid, ligne par ligne, en rendant la main (budget de la construction en cours : 120 ms avant le jeu, 30 ms à l'arrêt et 4 ms en conduite dans le jeu) */
async function regGridSliced(R) { if (R.g) return; const st = R.id === "canyon" ? 6 : 8, nx = Math.ceil((R.x1 - R.x0) / st) + 1, nz = Math.ceil((R.z1 - R.z0) / st) + 1, g = new Float32Array(nx * nz);
  for (let j = 0; j < nz; j++) { if (R.g) return; for (let i = 0; i < nx; i++) g[j * nx + i] = regH0(R, R.x0 + i * st, R.z0 + j * st); const w = bwSlice(); if (w) await w; }
  if (!R.g) { R.g = g; R.gs = st; R.gnx = nx; R.gnz = nz; } }
async function gridsEarly() {""")
rep("if (RGNL.ok()) { for (const R of REG) { regGrid(R); await bwSlice(); } /* grilles du relief avant (sans tirage) : le sol se lit vite dès l’entrée en jeu */ RGNL.r",
    "if (RGNL.ok()) { /* V310.252a : les grilles du relief ne bloquent plus le chargement (3 à 4 s sur un téléphone lent) · elles se font avec les terres juste après l'entrée en jeu, le sol se lit en calcul exact d'ici là (mêmes hauteurs) */ RGNL.r")
rep("for (const R of REG) { regGrid(R); await bwSlice(); } try { roadsPrepare();",
    "for (const R of REG) await regGridSliced(R); /* V310.252a */ try { roadsPrepare();")
open(p,'w').write(s)
