#!/bin/bash
# tout.sh <page> : repart de telephone-325 (2748484) et rejoue les scripts des missions, dans l'ordre
cd /home/user/constancy && for f in index.html assets/i18n/{en,de,es,pt,ru}.json; do git show 2748484:$f > $f; done
for q in fil convoi cine mentor propose arret; do python3 tools/patch_v310_325_$q.py index.html assets/i18n || exit 1; done
cd /home/user/t && bash mk.sh index.html $1
