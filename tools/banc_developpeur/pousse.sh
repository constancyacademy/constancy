#!/bin/bash
# pousse.sh <dossier sortie> <numéro> <message> : zips sur la branche builds, sans checkout
set -e; O=$1 V=$2; cd /home/user/constancy; git fetch -q origin builds; export GIT_INDEX_FILE=/tmp/idx_$V; rm -f $GIT_INDEX_FILE; git read-tree origin/builds
for f in "$O"/*.zip; do b=$(basename "$f"); h=$(git hash-object -w "$f"); case "$b" in *Poki*) p="poki/Constancy-Poki-V$V.zip";; *) p="$V/$b";; esac; git update-index --add --cacheinfo 100644,$h,"$p"; done
t=$(git write-tree); c=$(git commit-tree $t -p origin/builds -m "$3

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01QKV7h59V36KH8krtVLALK4"); git push -q origin $c:refs/heads/builds; echo "builds $c"
