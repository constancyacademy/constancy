# fin3.sh "v31 a b" : rendu final 1920x1620, 84 images par plan, un plan par travail
cd /root/w/n24; mkdir -p F3; for x in "$@"; do set -- $x; j=$1; shift; (setsid nohup bash -c "for s in $*; do JD=$j python3 v3.py /root/w/n24/F3 \$s:\${N:-84}:1; done" >/tmp/f_$j.log 2>&1 &); done
