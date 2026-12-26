#!/bin/bash
# dcfinir.sh <dossier version> <numéro> <sortie zips> : dc/ = zip Discord décompressé
set -e; D=$1 V=$2 O=$3; T=$(mktemp -d); unzip -q "$O/Constancy · Discord · $V.zip" -d $T; cp -a $T/. $D/dc/
cd $D; diff -rq $T dc | head -3; for f in index.html dc/index.html; do echo "$f $(grep -oE 'GAME_V ?= ?"[0-9.]*"|"310\.[0-9.]*"' $f | sort | uniq -c | head -3 | tr '\n' ' ')"; done
