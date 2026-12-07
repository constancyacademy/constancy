# V310.206l (porte conduite ROUGE avec 206b, VERTE sans) : les solides des zones ne se calculent plus pendant la construction.
# Avant : chaque addGeo d'une zone en construction (async, donc aussi tout ce qui se construit en même temps) mesurait le pied de la géométrie,
# et la fin de chaque zone parcourait tous ses objets (milliers d'instances, distance aux routes) d'un seul bloc.
# Maintenant : on note seulement (file SOLC.q), et un petit ouvrier traite la file 3 ms toutes les 60 ms (12 ms à l'arrêt ou à pied).
# Et en ville, la voiture ne teste plus les boîtes du sud (comme 205) : seul le piéton heurte les voitures garées.
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
rep("if (SOLC && SOLC.st.length) { try { solGeo(geo, x, y, z, ry, sx, sy, sz, rx, rz); } catch (e) {}",
    "if (SOLC && SOLC.st.length) { try { SOLC.q.push([0, geo, x, y, z, ry, sx, sy, sz, rx, rz, SOLC.st[SOLC.st.length - 1]]); solKick(); } catch (e) {}")
rep("var SOLC = { st: [], n: 0, by: {}, done: new WeakSet(), cand: [] };",
    "var SOLC = { st: [], n: 0, by: {}, done: new WeakSet(), cand: [], q: [], qi: 0, on: 0 }; /* V310.206l : file traitée par petits morceaux */\n"
    "function solKick() { if (SOLC.on) return; SOLC.on = 1; setTimeout(solWork, 60); }\n"
    "function solWork() { const t0 = performance.now(); let still = 1; try { still = (typeof G === \"undefined\") || G.onFoot || G.mode !== \"play\" || Math.abs((G.car && G.car.v) || 0) < 2; } catch (e) {} const B = still ? 12 : 3;\n"
    "  while (SOLC.qi < SOLC.q.length && performance.now() - t0 < B) { const e = SOLC.q[SOLC.qi]; SOLC.q[SOLC.qi++] = null; SOLC.st.push(e[e.length - 1]); try { if (e[0] === 0) solGeo(e[1], e[2], e[3], e[4], e[5], e[6], e[7], e[8], e[9], e[10]); else solObj(e[1]); } catch (er) {} SOLC.st.pop(); }\n"
    "  if (SOLC.qi >= SOLC.q.length) { SOLC.q.length = 0; SOLC.qi = 0; SOLC.on = 0; window.__solDone = (window.__solDone || 0) + 1; } else setTimeout(solWork, 60); }")
rep("const end = () => { try { for (const o of scene.children) if (!before.has(o)) solObj(o); } catch (e) { console.warn(\"solides\", name, e); }",
    "const end = () => { try { for (const o of scene.children) if (!before.has(o)) SOLC.q.push([1, o, name]); solKick(); } catch (e) { console.warn(\"solides\", name, e); }")
rep("function pushSudBoxes(o) { if (!SUDB.map.size) return false;",
    "function pushSudBoxes(o) { if (!SUDB.map.size) return false; if (o === G.car && Math.abs(o.x) < HALF + 20 && Math.abs(o.z) < HALF + 20) return false; /* V310.206l : dans le carré de la ville, la voiture ne teste pas ces boîtes (comme 205) */")
open(p, "w", encoding="utf-8").write(s); print("206l OK")
