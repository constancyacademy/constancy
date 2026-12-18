# V310.300.1 · refus Testeur 299.1 : la couronne lointaine d'herbe (GFIELD.far) poussait encore sur les dalles pas construites
import sys
f = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(f, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)
rep("""const gk = gfKind(GFIELD.cF, i * 262144 + j, x, z), k = gk[0]; if (!k) continue;""", """const gk = gfKind(GFIELD.cF, i * 262144 + j, x, z), k = gk[0]; if (!k || contPend(x, z)) continue;""")
rep("""setTimeout(() => { GRS.cx = 1e9; GFIELD.cx = 1e9; GFIELD.cool = 0; }, 0);""", """setTimeout(() => { GRS.cx = 1e9; GFIELD.cx = 1e9; GFIELD.cool = 0; GFIELD.fx = 1e9; }, 0);""")
open(f, 'w', encoding='utf8').write(s); print('ok')
