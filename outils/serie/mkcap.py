# mkcap.py <ancien index.html> <ancien index_cap.html> <nouveau dossier du jeu> : reporte la page de capture d'une version du jeu à la suivante
# (arbres et palmiers en nombre, lecteurs de window.__W, crochet __PRE). S'arrête si un des repères a disparu du nouveau jeu.
import sys,re
old,cap,d=sys.argv[1:4]
o=open(old,encoding='utf8').read(); c=open(cap,encoding='utf8').read(); n=open(d+'/index.html',encoding='utf8').read()
A='window.__W = () => ({ '
i=c.index('window.__SETCM = m =>'); j=c.index(' SHUT, WALKERS',i) if ' SHUT, WALKERS' in c[i:] else c.index('SHUT, WALKERS',i)
tete=c[i:j].rstrip()+' '
def R(a,b,k=1):
    global n
    assert n.count(a)>=1,'REPERE ABSENT : '+a[:70]
    n=n.replace(a,b) if k==0 else n.replace(a,b,k)
R('m, LIGHT ? 90 : 220);','m, 2600);'); R('const R = LIGHT ? 85 : 135, dirty','const R = window.__TR || (LIGHT ? 85 : 135), dirty'); R('if (n >= (LIGHT ? 90 : 220)) continue;','if (n >= 2600) continue;')
m=re.search(r'PALMX\.N = \(typeof PHONE[^;]*;',n); assert m,'PALMX.N'; n=n.replace(m.group(0),'PALMX.N = 2600;',1)
R('R = was.has(k) ? (PALMX.R || 80) + 15 : (PALMX.R || 80);','R0 = window.__TR || PALMX.R || 80, R = was.has(k) ? R0 + 15 : R0;')
m=re.search(r'const SNC = \{[^\n]*?\};',n); assert m,'SNC'; n=n.replace(m.group(0),m.group(0)+' window.__SNC9 = () => ({ SNC, sncBurst });',1)
R(A,tete)
R('\n  renderFrame();\n','\n  try { window.__PRE && window.__PRE(); } catch (e) { console.log("LOG PRE "+e.message); } renderFrame();\n')
for x in sys.argv[4:]:
    if 'get %s('%x not in tete and not re.search(r'[ ,{]%s[,: ]'%x,n[n.index(tete)+len(tete):n.index(tete)+len(tete)+9000]): n=n.replace(tete,tete+'get %s(){try{return %s;}catch(e){return undefined;}},'%(x,x),1); print('ajout',x)
open(d+'/index_cap.html','w',encoding='utf8').write(n); print('ok',len(n))
