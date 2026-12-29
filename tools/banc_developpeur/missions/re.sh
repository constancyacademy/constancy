#!/bin/bash
# re.sh <page> <patch...> : repart du dernier commit, pose les scripts, fabrique la page d'essai
cd /home/user/constancy && git checkout -q index.html assets/i18n && pg=$1 && shift && for q in "$@"; do python3 tools/patch_v310_325_$q.py index.html assets/i18n || exit 1; done; cd /home/user/t && bash mk.sh index.html $pg
