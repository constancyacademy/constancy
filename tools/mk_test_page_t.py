# Page de test locale complète (jamais livrée) : tools/mk_test_page.py (__CAP, three local) + crochet __T de tests/mkt.sh (traffic, cam, renderer, scene…)
# Usage : python3 tools/mk_test_page_t.py index.html /home/claude/work/t/V211t.html
import sys, re, subprocess, os
src, dst = sys.argv[1], sys.argv[2]; here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, "mk_test_page.py"), src, dst], check=True, stdout=subprocess.DEVNULL)
s = open(dst, encoding="utf-8").read(); sh = open(os.path.join(here, "..", "tests", "mkt.sh"), encoding="utf-8").read()
inj = re.search(r"s=s.replace\(a,'(window.__T = .*?)\\n'\+a\)", sh, re.S).group(1)
a = "window.__W = () => ({"; assert s.count(a) == 1; s = s.replace(a, inj + "\n" + a)
open(dst, "w", encoding="utf-8").write(s); print("page de test complète", dst)
