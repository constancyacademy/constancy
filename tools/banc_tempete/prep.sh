# prep.sh <dossier> <nom page> : page d'essai t.html (three local, accès interne), dans le dossier
cd "$1"; ln -sfn /tmp/w/npm/node_modules node_modules; sh tests/mkt.sh index.html "${2:-t.html}"
python3 - "${2:-t.html}" <<'P'
import sys
p=sys.argv[1];s=open(p).read();k='window.__W = () => ({';assert s.count(k)==1
s=s.replace(k,'window.__L = (q) => eval(q);\n'+k,1);open(p,'w').write(s)
P
