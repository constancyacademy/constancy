cd /home/user/constancy; sh tests/mkt.sh ${1:-index.html} ${2:-t_a.html}
python3 - ${2:-t_a.html} <<'P'
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read(); a='window.__T = () => ('; assert s.count(a)==1
s=s.replace(a,'window.__EV = (s) => eval(s);\n'+a); open(p,'w',encoding='utf-8').write(s)
P
python3 - ${2:-t_a.html} <<'P'
import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
m=re.findall(r'function noirTest\([^)]*\) \{',s); print('noirTest',m)
for x in m[:1]: s=s.replace(x,x+' return;')
open(p,'w',encoding='utf-8').write(s)
P
