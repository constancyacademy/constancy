cd /home/user/conduite; git checkout -q index.html; for q in "$@"; do python3 tools/patch_v310_325_$q.py index.html || exit 1; done; bash /tmp/s/copie.sh zz_t.html
