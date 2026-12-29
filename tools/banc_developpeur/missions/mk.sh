#!/bin/bash
# mk.sh source.html page.html
cd /home/user/constancy && sh tests/mkt.sh $1 $2 && python3 - $2 <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); a='window.__T = () => ({'; assert s.count(a)==1
open(p,'w').write(s.replace(a,'window.__EV = (s) => eval(s);\n'+a))
P
