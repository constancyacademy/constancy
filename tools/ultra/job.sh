d=$1; f=$2; to=${3:-200}; n=$(date +%s%N)_$(basename $f); cp $f $d/$n
for i in $(seq $((to*4))); do [ -f $d/$n.done ] && { head -c ${MAX:-3500} $d/$n.done; echo; exit; }; sleep 0.25; done; echo TIMEOUT
