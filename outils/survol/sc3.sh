# sc3.sh <dossier> "v31 a:1 b:1" … puis planche
cd /root/w/n24; o=$1; shift; mkdir -p $o; for x in "$@"; do set -- $x; j=$1; shift; (JD=$j W=960 H=810 setsid nohup python3 v3.py /root/w/n24/$o $* >/tmp/r_$j.log 2>&1 &); done
