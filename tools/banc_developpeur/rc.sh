#!/bin/bash
# rc.sh <nom> <fichier js> : envoie une commande à la page ouverte et attend la réponse
rm -f /tmp/rep_$1.out; cp "$2" /tmp/rep_$1.tmp; mv /tmp/rep_$1.tmp /tmp/rep_$1.js; for i in $(seq 1 ${3:-500}); do [ -f /tmp/rep_$1.out ] && { cat /tmp/rep_$1.out; echo; exit; }; sleep 0.5; done; echo TEMPS
