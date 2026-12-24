#!/bin/bash
# repart de HEAD, repose les scripts neufs du jour, prépare la page d'essai
cd /home/user/wt/n && git checkout -q -- index.html assets/i18n && python3 tools/patch_multijoueur_pont.py index.html && for p in soucoupe resort route_parking peage; do python3 tools/patch_v310_324_$p.py index.html assets/i18n || exit 1; done
cp index.html /home/user/constancy/t_n_src.html; cp assets/i18n/*.json /home/user/constancy/assets/i18n/; cd /home/user/t; bash mk.sh t_n_src.html t_n.html
