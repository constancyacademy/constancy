set -e; cd /home/user/constancy; git fetch -q origin builds; export GIT_INDEX_FILE=/tmp/idx_gx2; rm -f $GIT_INDEX_FILE; git read-tree origin/builds
a() { h=$(git hash-object -w "$1"); git update-index --add --cacheinfo 100644,$h,"$2"; }
a "/tmp/zg/Constancy · GamePix · 310.323.2.zip" "310.323.2/Constancy · GamePix · 310.323.2.zip"; a /tmp/zg/build.zip "310.323.2/gamemonetize/build.zip"
c=$(git commit-tree $(git write-tree) -p origin/builds -m "V310.323.2 : GamePix refait (son coupé et jeu en pause pendant les pubs), GameMonetize complet en build.zip

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01QKV7h59V36KH8krtVLALK4"); git push -q origin $c:refs/heads/builds; echo "builds $c"
