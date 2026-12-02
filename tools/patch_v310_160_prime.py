# V310.160 (suite du Jour 1) : la prime ×3 du Jour 1 ne s'applique pas pendant les 8 missions de la suite (sans ça, 33 000 à 40 000 $ à l'arrivée à la coupé au lieu d'environ 13 000 $)
import sys
p = sys.argv[1]; s = open(p).read()
a = 'function addCash(n, gift) { if (n > 0 && !gift && coupeGoalOn()) {'
assert s.count(a) == 1
i = s.index(a); j = s.index('\n', i); line = s[i:j]
line = line.replace('coupeGoalOn()', 'j1Prime()')
s = s[:i] + '/* V310.160 : prime ×3 du Jour 1, sauf pendant la suite du Jour 1 */ function j1Prime() { return coupeGoalOn() && !(typeof J1S !== "undefined" && J1S.on && !J1S.done); }\n' + line + s[j:]
open(p, 'w').write(s); print('OK prime', line.count('j1Prime()'))
