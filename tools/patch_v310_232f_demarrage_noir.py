# V310.232f (Thomas, 8/12 17h37 : « dès que j'allume le jeu, j'ai cette image-là qui est dégueu… On laisse sur du noir, comme c'était le cas au début ») : plus d'image de ville (assets/load/l1.webp) derrière le logo au démarrage, fond noir partout
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('#screen.siteboot{background:linear-gradient(180deg,rgba(11,4,24,.15) 0%,rgba(11,4,24,.4) 45%,rgba(11,4,24,.9) 100%),url(assets/load/l1.webp) center/cover no-repeat,#0b0418!important}', '#screen.siteboot{background:#000!important}')
rep('background:linear-gradient(180deg,rgba(11,4,24,.15) 0%,rgba(11,4,24,.35) 45%,rgba(11,4,24,.92) 100%),url(assets/load/l1.webp) center/cover no-repeat,#0b0418;font-family', 'background:#000;font-family')
rep('b.style.background="linear-gradient(180deg,rgba(11,4,24,.2),rgba(11,4,24,.85)),url(assets/load/l1.webp) center/cover no-repeat,#0b0418";', 'b.style.background="#000";')
assert "assets/load/l1.webp" not in s
open(p, "w", encoding="utf-8").write(s); print("232f ok")
