cd /home/user/ultra; d=$1; port=$2; shift 2
export W=1080 H=1920
if [ $port != 0 ]; then rm -rf $d; NODE_PATH=/opt/node-tools/node_modules PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers setsid nohup node d.js /home/user/ultra/$d u.html $port > $d.log 2>&1 & for i in $(seq 200); do [ -f $d/READY ] && break; sleep 1; done; fi
for x in "$@"; do echo "== $x"; ./job.sh $d $x.js 200; done
