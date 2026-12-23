#!/usr/bin/env python3
# FILE · I9 + R141 · Le GPS suit les vraies routes hors du centre (aéroport, Constancy Sud, Port-Est, désert)
# Usage : python3 tools/patch_file_gps_routes.py index.html
# Demandes : Thomas, 21.12 (il n'a pas trouvé l'aéroport) et 19.11 (« Il faut quand même mettre le GPS, qu'on soit à pied ou en voiture »).
# Avant : Hors du centre, le trait partait tout droit du dernier carrefour jusqu'à l'aéroport, par-dessus la mer et les immeubles,
# et depuis l'avenue de l'Aéroport il renvoyait le joueur vers la ville.
# Après : Plus court chemin sur les routes du jeu (RDS_DEF et carrefours du centre), à pied comme en voiture, trait au sol et mini-carte.
# Dans le centre, rien ne change (gridRoute). Témoin : ?gpsroutes=0. 0 dessin de plus, 0 texte neuf.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "FILE · I9" in s:
    print("I9 : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

NET = r'''/* FILE · I9 (Thomas, 21.12 : l'aéroport introuvable) : hors du centre, le GPS prend le plus court chemin sur les vraies routes (RDS_DEF) au lieu de tirer tout droit par-dessus la mer · ?gpsroutes=0 remet l'ancien trait */
const GNET = { on: !/[?&]gpsroutes=0\b/.test(location.search), n: null, a: null, s: null, key: "", path: null };
function gnetBuild() { const N = [], A = [], S = [], node = (x, z, r, y) => { N.push([x, z, r, y]); A.push([]); return N.length - 1; }, link = (a, b, seg) => { const d = Math.hypot(N[a][0] - N[b][0], N[a][1] - N[b][1]); A[a].push([b, d]); A[b].push([a, d]); if (seg) S.push([a, b]); };
  for (let i = 0; i <= NB; i++) for (let j = 0; j <= NB; j++) { const k = node(rc(i), rc(j), -1, 0); if (j) link(k - 1, k, 0); if (i) link(k - NB - 1, k, 0); }
  const g0 = N.length, wet = (a, b) => { for (let q = 0; q <= 4; q++) { const x = a[0] + (b[0] - a[0]) * q / 4, z = a[1] + (b[1] - a[1]) * q / 4; if (isWater(x, z) && roadH(x, z) == null) return true; } return false; };
  RDS_DEF.forEach((D, r) => { let q = -1; crPts(D.K, 24).forEach(([x, z]) => { const k = node(x, z, r, roadH(x, z) || 0); if (q >= 0 && !wet(N[q], N[k])) link(q, k, 1); q = k; }); }); /* un bout de route prévu sur l'eau, jamais construit, ne compte pas */
  DECK_DEFS.forEach((D, r) => { const h = D.K.map(p => [p[2] || 0, 0]), H = crPts(D.K, 24), n = H.length, y = i => { const [x, z] = H[i], [, bi] = nearPoly(D.K, x, z), j = Math.min(D.K.length - 2, Math.floor(bi)), f = bi - j; return h[j][0] + (h[j + 1][0] - h[j][0]) * f; }; let q = -1; H.forEach(([x, z], i) => { const k = node(x, z, 100 + r, y(i)); if (q >= 0) link(q, k, 1); q = k; }); }); /* ponts et voies suspendues */
  const deg = A.map(q => q.length); for (let a = g0; a < N.length; a++) { if (!deg[a]) continue; const end = deg[a] === 1, pont = N[a][2] >= 100; if (pont && !end) continue; /* un pont a des barrières : on y entre par un bout, ou par le bout d'une bretelle */ let bd = end ? 60 : 22, bk = -1; for (let b = 0; b < N.length; b++) { if (!deg[b] || N[b][2] === N[a][2] || (N[b][2] >= 100 && deg[b] > 1 && !pont) || Math.abs(N[b][3] - N[a][3]) > 2.5 || (b < g0 && !end)) continue; const d = Math.hypot(N[a][0] - N[b][0], N[a][1] - N[b][1]); if (d < bd) { bd = d; bk = b; } } if (bk >= 0) link(a, bk, 0); } /* carrefours : même hauteur, à moins de 22 m, ou 60 m au bout d'une route */
  GNET.n = N; GNET.a = A; GNET.s = S; }
function gnetSeg(x, z, y) { let bd = 1e9, bs = null, bt = 0; for (const e of GNET.s) { const a = GNET.n[e[0]], b = GNET.n[e[1]], vx = b[0] - a[0], vz = b[1] - a[1], t = clamp(((x - a[0]) * vx + (z - a[1]) * vz) / (vx * vx + vz * vz || 1), 0, 1), d = Math.hypot(a[0] + vx * t - x, a[1] + vz * t - z) + (y != null && Math.abs(a[3] + (b[3] - a[3]) * t - y) > 5.5 ? 300 : 0); if (d < bd) { bd = d; bs = e; bt = t; } } return { d: bd, e: bs, t: bt }; }
function gnetPath(from, to) { /* Dijkstra : from et to = [[nœud, distance d'approche], …] */ const N = GNET.n.length, D = new Float64Array(N).fill(1e12), Q = new Int32Array(N).fill(-1), done = new Uint8Array(N); from.forEach(([k, d]) => { D[k] = d; });
  for (;;) { let u = -1, m = 1e12; for (let k = 0; k < N; k++) if (!done[k] && D[k] < m) { m = D[k]; u = k; } if (u < 0) break; done[u] = 1; for (const [v, w] of GNET.a[u]) if (m + w < D[v]) { D[v] = m + w; Q[v] = u; } }
  let e = -1, m = 1e11; to.forEach(([k, d]) => { if (D[k] + d < m) { m = D[k] + d; e = k; } }); if (e < 0) return null; const out = []; while (e >= 0) { out.push(e); e = Q[e]; } return out.reverse(); }
function netRoute(o, t) { if (!GNET.on || !RDX.ready || !DK.ready) return gridRoute(o, t);
  try { const city = p => { const m = Math.max(Math.abs(p.x), Math.abs(p.z)); if (m <= HALF) return true; if (m >= SHORE + 20) return false; if (!GNET.n) gnetBuild(); return gnetSeg(p.x, p.z).d > 16; }, oc = city(o), tc = city(t); if (oc && tc) return gridRoute(o, t); /* sur le pont à la sortie du centre, on est déjà sur la route */
    if (!GNET.n) gnetBuild(); const my = G.onFoot ? meMesh : carMesh, oy = o === target() && my ? my.position.y : null, N = GNET.n, at = (p, c) => { if (c) return { k: [[nearRoad(p.x) * (NB + 1) + nearRoad(p.z), 0]], id: "c" + nearRoad(p.x) + "," + nearRoad(p.z) }; const g = gnetSeg(p.x, p.z, p === o && oy != null ? oy : GH(p.x, p.z) || 0); if (!g.e || g.d > 320) return null; const a = N[g.e[0]], b = N[g.e[1]], L = Math.hypot(b[0] - a[0], b[1] - a[1]); return { k: [[g.e[0], g.t * L], [g.e[1], (1 - g.t) * L]], id: g.e.join("-"), p: [a[0] + (b[0] - a[0]) * g.t, a[1] + (b[1] - a[1]) * g.t] }; };
    const A = at(o, oc), B = at(t, tc); if (!A || !B) return gridRoute(o, t); if (B.p && Math.hypot(o.x - t.x, o.z - t.z) <= Math.hypot(B.p[0] - t.x, B.p[1] - t.z) + 2) return [[o.x, o.z], [t.x, t.z]]; /* sorti de la route pour les derniers mètres : tout droit, jamais demi-tour */ const key = A.id + ">" + B.id; if (GNET.key !== key) { GNET.key = key; GNET.path = A.id === B.id ? [] : gnetPath(A.k, B.k); } const W = GNET.path; if (!W) return gridRoute(o, t);
    let i = 0, j = W.length; if (oc) while (i < j && N[W[i]][2] < 0) i++; if (tc) while (j > i && N[W[j - 1]][2] < 0) j--;
    const mid = W.slice(i, j).map(k => [N[k][0], N[k][1]]), xz = k => ({ x: N[k][0], z: N[k][1] });
    const head = oc && i > 0 ? gridRoute(o, xz(W[i - 1])) : [[o.x, o.z]].concat(A.p ? [A.p] : []), tail = tc && j < W.length ? gridRoute(xz(W[j]), t) : (B.p ? [B.p] : []).concat([[t.x, t.z]]);
    return head.concat(mid, tail); } catch (e) { GNET.on = false; console.warn("gps", e); return gridRoute(o, t); } }
'''
rep('function gridRoute(o, t) {', NET + 'function gridRoute(o, t) {')
rep('const r1 = gridRoute(o, entry);', 'const r1 = netRoute(o, entry);')
rep('const r2 = gridRoute(entry, t);', 'const r2 = netRoute(entry, t);')
rep('return { pts: gridRoute(o, t), color: t.color };', 'return { pts: netRoute(o, t), color: t.color };')
open(p, "w", encoding="utf-8").write(s)
print("I9 : posé (4 remplacements) · témoin ?gpsroutes=0")
