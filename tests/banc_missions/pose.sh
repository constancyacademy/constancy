#!/bin/sh
# pose.sh pr14 pr13 ... : page d'essai posée sur assemblage-323
cd /home/user/constancy; rm -rf /home/user/t/w; mkdir -p /home/user/t/w; git show ${BASE:-origin/lot-323}:index.html > /home/user/t/w/index.html; git checkout -q ${BASE:-origin/lot-323} -- assets/i18n
for x in "$@"; do python3 tools/patch_missions_$x.py /home/user/t/w/index.html assets/i18n || exit 1; done
python3 /home/user/t/mk.py /home/user/t/w/index.html t-mis.html
