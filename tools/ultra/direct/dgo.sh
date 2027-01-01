# dgo.sh dossier port largeur hauteur options
cd /home/user/ultra; bash dstop.sh $1; rm -rf $1; NODE_PATH=/opt/node-tools/node_modules PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers setsid nohup node dd.js /home/user/ultra/$1 $2 $3 $4 "$5" > $1.log 2>&1 &
