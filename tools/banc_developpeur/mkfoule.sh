# page d'essai de foule.js : bibliothèques en local, accès aux variables, ligne qui pose chaque personnage · mkfoule.sh source sortie
python3 /home/user/t/mkarr.py $1 $2 && python3 - $2 <<'P'
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
a='if (h && !o.player && HUMANS) HUMANS.add(h); return h; }'; assert s.count(a)==1
s=s.replace(a,'if (h && !o.player && HUMANS) { HUMANS.add(h); const q = (new Error().stack || "").split("\\n").slice(2).filter(l => !/at (mk|add|person|humanUpgrade|makeHuman)\\b/.test(l)); h.__li = ((q[0] || "").match(/:(\\d+):\\d+\\)?$/) || [])[1]; } return h; }')
a='const HUP = { n: 0, st: 0 };'; assert s.count(a)==1
s=s.replace(a,'window.__EV = q => eval(q); '+a)
a='async function buildWorld() {'; assert s.count(a)==1; s=s.replace(a,a+' window.__M0 = { t: Math.round(performance.now()), m: Object.keys(MODELS), i: Object.keys(IMG).length };')
if 'const t0 = performance.now(), mx = G.mode' in s: s=s.replace('while (HQW.length && performance.now() - t0 < mx);','while (HQW.length && performance.now() - t0 < mx); window.__bloc = Math.max(window.__bloc || 0, Math.round(performance.now() - t0));')
open(p,'w',encoding='utf-8').write(s)
P
