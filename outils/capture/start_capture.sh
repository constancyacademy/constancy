#!/bin/bash
python3 /root/cap/mk.py
P=$(ps -C node -o pid=,args= | grep capd.js | awk '{print $1}'); [ -n "$P" ] && kill -9 $P; pkill -f chrome-headless-shell; sleep 1; rm -f /root/jobs/*
cd /root/cap; VD=/root/vendor NODE_PATH=$(npm root -g) setsid nohup node capd.js /root/jobs > /root/cap/log.txt 2>&1 &
