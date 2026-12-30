cd /home/user/constancy && git show b8bb9ed:index.html > /home/user/wt/new/index.html && for q in $(grep -v '^#' tools/liste_v310_326.txt); do python3 tools/$q /home/user/wt/new/index.html || exit 1; done; bash /home/user/w/s/prep.sh /home/user/wt/new
python3 -I - <<'P'
import re
s=open('/home/user/wt/new/index.html').read()
for i,m in enumerate(re.finditer(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S)): open(f'/tmp/w/sc{i}.js','w').write(m.group(1))
P
for f in /tmp/w/sc*.js; do node --check $f 2>&1 | head -4; done
