# V310.204 · LA CAMPAGNE SE CONSTRUIT PAR MORCEAUX (porte conduite V2 du 7/12 : buildCountryside + flushBatches = 3,7 s d'un bloc dans la 1re minute,
# la campagne étant à moins de 700 m du départ, elle n'attend pas)
# · buildCountryside devient async : une pause bwSlice entre ses grandes étapes (sol, chemins, palmiers, vergers, marquage, arbres, fermes, village,
#   station, éoliennes, étang, camions) et dans ses grandes boucles (sommets du sol, 2 600 arbres) · 4 ms par image quand le joueur roule
# · zones différées (runDeferred) : une zone async est attendue, puis ses lots sont fusionnés par morceaux (flushLater) au lieu d'un flushBatches d'un bloc
# Même générateur (rC, à elle seule), mêmes objets, même ordre : même campagne.
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
a = s.index('function buildCountryside(r) {'); b = s.index('\n}\n', a) + 3; f = s[a:b]
def once(t, x, y):
    if t.count(x) != 1: sys.exit('ancre (%d) : %s' % (t.count(x), x[:70]))
    return t.replace(x, y)
f = once(f, 'function buildCountryside(r) {', 'async function buildCountryside(r) { /* V310.204 : par morceaux */')
f = once(f, '  for (let k = 0; k < pos.count; k++) {\n', '  for (let k = 0; k < pos.count; k++) { if ((k & 2047) === 2047) await bwSlice();\n')
f = once(f, '  for (let k = 0; k < 2600; k++) {', '  await bwSlice(); for (let k = 0; k < 2600; k++) { if ((k & 63) === 63) await bwSlice();')
f = once(f, '  for (let i = 0; i < NAT.length - 1; i += 2) {', '  await bwSlice(); for (let i = 0; i < NAT.length - 1; i += 2) { if ((i & 15) === 14) await bwSlice();')
for st in ['  geo.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));', '  PATHS.forEach(P => dirtRibbon(P, 5));', '  for (let i = 2; i < NAT.length - 1; i += 5) {',
           '  [[230, -820, 120, 70, 0.3],', '  [[330, -700, 0.3],', '  { const paveM = new THREE.MeshLambertMaterial(', '  { const x = 128, z = -868, h = csH(x, z);',
           '  [[-420, -760], [-360, -700],', '  { const x = 210, z = -1080, wm =', '  { const tk = makeCar({ id: "trafic", color: 0x8a2a24 }']:
    f = once(f, '\n' + st, '\n  await bwSlice();' + st[1:])
s = s[:a] + f + s[b:]
x = 'const t0 = performance.now(); try { it[1](); flushBatches(); farFogAll(); } catch (e) { console.warn("zone différée", it[0], e); } try { cullChunks.big = null; CSM.list = null; } catch (e) {} try { GRS.cx = 1e9; } catch (e) {} DEFER.t.push(it[0] + ":" + Math.round(performance.now() - t0)); setTimeout(step, gap); };'
y = 'const t0 = performance.now(); let pr = null; try { pr = it[1](); } catch (e) { console.warn("zone différée", it[0], e); } Promise.resolve(pr).catch(e => console.warn("zone différée", it[0], e)).then(() => pr && pr.then ? flushLater() : flushBatches()).catch(() => {}).then(() => { try { farFogAll(); } catch (e) {} try { cullChunks.big = null; CSM.list = null; } catch (e) {} try { GRS.cx = 1e9; } catch (e) {} DEFER.t.push(it[0] + ":" + Math.round(performance.now() - t0)); setTimeout(step, gap); }); }; /* V310.204 : zone async attendue, fusion par morceaux */'
s = once(s, x, y)
open(P, 'w', encoding='utf-8').write(s); print('V310.204e appliqué')
