#!/bin/bash
# lots de la 2e version, posés sur l'index du lien solide · $1 = index à modifier
cd /home/user/constancy
while read -r l; do [ -z "$l" ] && continue; echo "== $l"; set -- $l; python3 tools/$1 "${T:-index.html}" ${@:2} || { echo "ECHEC $1"; exit 1; }; done < /home/user/t/lot2.txt
