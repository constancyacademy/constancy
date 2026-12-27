# copie d'essai avec accès aux variables internes : window.__E("expression")
cd ${D:-/home/user/conduite}; python3 - "$1" <<'P'
import sys
s=open('index.html').read();a='const AIDC = { t0: 0';assert s.count(a)==1
open(sys.argv[1],'w').write(s.replace(a,'window.__E = x => eval(x); '+a))
P
