# page.sh sortie scripts... : page fraîche depuis index.html + scripts
cd /home/user/constancy; cp index.html zz_b.src; for s in $@; do python3 tools/$s zz_b.src || exit 1; done; sh /home/user/t/mkp.sh zz_b.src zz_b.html
python3 -c "
import re;s=open('zz_b.html').read();open('/tmp/big.js','w').write(max(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S),key=len))"; node --check /tmp/big.js && echo syntaxe ok
