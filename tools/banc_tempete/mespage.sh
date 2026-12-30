# page des mesures : les adresses d'envoi sont remplacées par le banc lui-même, rien ne peut partir
cd "$1"; python3 - <<'P'
import re
s=open('t.html').read();s,n=re.subn(r'https://script\.google\.com/macros/s/[\w-]+/exec','http://localhost:8766/zz_ev',s);s,m=re.subn(r'https://gc\.zgo\.at/count\.js','http://localhost:8766/zz_gc.js',s);print(n,m,'script.google' in s,'zgo.at' in s);open('mes.html','w').write(s)
P
