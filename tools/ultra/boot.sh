# boot.sh dossier port ... : lance une page par paire
cd /home/user/ultra; export W=${W:-1080} H=${H:-1920}
D=""; while [ $# -gt 1 ]; do d=$1; p=$2; shift 2; rm -rf $d; NODE_PATH=/opt/node-tools/node_modules PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers setsid nohup node d.js /home/user/ultra/$d u.html $p > $d.log 2>&1 & D="$D $d"; sleep 0.5; done
