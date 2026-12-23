#!/bin/bash
# repart du lien solide d88b9d98 et pose tous les lots de la 2e version
export PYTHONDONTWRITEBYTECODE=1
cd /home/user/constancy; git checkout -q d88b9d98 -- index.html assets/i18n
bash /home/user/t/lot2.sh > /tmp/lot2.log 2>&1 || { tail -15 /tmp/lot2.log; exit 1; }
grep -v '^==' /tmp/lot2.log | cut -c1-120
{ git show d88b9d98:tools/liste_v310_323.txt; grep -v '^patch_physique_murs' /home/user/t/lot2.txt; } > tools/liste_v310_323.txt
bash /home/user/t/mk.sh index.html t_neuf.html
python3 - <<'P'
import re,subprocess
s=open('index.html',encoding='utf-8').read(); bad=0
for k,m in enumerate(re.finditer(r'<script(?![^>]*src)([^>]*)>(.*?)</script>',s,re.S)):
    if 'json' in m[1]: continue
    f=f'/tmp/s{k}.js'; open(f,'w').write(m[2]); r=subprocess.run(['node','--check',f],capture_output=True,text=True); bad|=r.returncode
    if r.returncode: print(k,r.stderr[:300])
print('syntaxe', 'KO' if bad else 'ok', len(s))
P
