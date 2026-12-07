#!/usr/bin/env python3
"""V310.204i (Directeur 7/12 6h05, Expert 6h20) : le bandeau « Mission 2 · Change de voiture. » restait en français.
Le gras composé « Mission # · <titre>. » n'est pas une clé. trText découpe maintenant aussi sur « · »
(en plus des fins de phrase) et garde les séparateurs : chaque morceau connu est traduit."""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
a = 'const ps = k.split(/(?<=[.!?:…])\\s+/); let hit = 0; if (ps.length > 1 || /^[:·] /.test(k)) { const o2 = ps.map(q => {'
b = 'const sp = k.split(/((?<=[.!?:…])\\s+|\\s+·\\s+)/), ps = sp.filter((q, i) => !(i & 1)); let hit = 0; if (ps.length > 1 || /^[:·] /.test(k)) { const o2 = sp.map((q, iq) => { if (iq & 1) return q;'
c = 'if (hit) r = t.replace(k, o2.join(" ")); }'
d = 'if (hit) r = t.replace(k, o2.join("")); } /* V310.204i : morceaux séparés par « · » aussi */'
if b not in s:
    assert s.count(a) == 1 and s.count(c) == 1
    s = s.replace(a, b).replace(c, d)
open(p, "w", encoding="utf-8").write(s)
print("204i ok")
