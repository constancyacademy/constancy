# V310.204 · LE PARC DES DINOSAURES SE CONSTRUIT PAR MORCEAUX (profil du 7/12 : buildJungle 2,2 à 2,5 s d'un bloc au bout de 2 min 30 de jeu)
# buildJungle devient async (zone différée « parc », attendue par runDeferred depuis V310.204e) : pauses bwSlice entre ses grandes étapes et dans ses boucles
# (sol, remblai, 2 600 plantes, fougères de la piste, cascade, dinosaures, enclos, resort, safari, ptérodactyles) · même générateur (rJ), même parc
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
a = s.index('function buildJungle(r) {'); b = s.index('\n}\n', a) + 3; f = s[a:b]
def once(t, x, y):
    if t.count(x) != 1: sys.exit('ancre (%d) : %s' % (t.count(x), x[:70]))
    return t.replace(x, y)
f = once(f, 'function buildJungle(r) {', 'async function buildJungle(r) { /* V310.204 : par morceaux */')
f = once(f, '  for (let k = 0; k < pos.count; k++) {', '  for (let k = 0; k < pos.count; k++) { if ((k & 2047) === 2047) await bwSlice();')
f = once(f, '  for (let k = 0; k < tp.count; k++) {', '  await bwSlice(); for (let k = 0; k < tp.count; k++) { if ((k & 2047) === 2047) await bwSlice();')
f = once(f, '  for (let k = 0; k < 2600; k++) {', '  await bwSlice(); for (let k = 0; k < 2600; k++) { if ((k & 63) === 63) await bwSlice();')
for st in ['  geo.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));', '  dirtRibbon(JTRACK, 8.5);', '  for (let i = 0; i < JTRACK.length - 1; i += 2) {',
           '  { const [gx, gz] = JTRACK[JTRACK.length - 3]', '  { const L = JG.lag, fx = L[0]', '  [[0x6f7a5a, 0, 1.45]', '  const spawnDinos = ',
           '  buildJFence(', '  try { buildResort(); }', '  buildSafari(); buildRangers();', '  const wing = new THREE.MeshLambertMaterial(']:
    f = once(f, '\n' + st, '\n  await bwSlice();' + st[1:])
s = s[:a] + f + s[b:]
open(P, 'w', encoding='utf-8').write(s); print('V310.204f appliqué')
