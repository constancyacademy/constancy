cd /home/user/constancy; git fetch -q; git show origin/parc-agrandi-323:tools/parc_agrandi.js > tools/parc_agrandi.js; git show origin/parc-agrandi-323:tools/patch_parc_agrandi.py > tools/patch_parc_agrandi.py
python3 - <<'P'
p='tools/patch_parc_agrandi.py'; s=open(p).read()
a="rep('function grassBlocked(x, z) { if (pkgHole(x, z, 1.2)) return true;', 'function grassBlocked(x, z) { if (pkgHole(x, z, 1.2)) return true; if (pk2Rd(x, z) < 4.6) return true; /* V310.323 */')"
assert s.count(a)==1
open(p,'w').write(s.replace(a,"rep('if (pkgHole(x, z, 1.2)) return true; if (padMask(x, z) > 0.02) return true;', 'if (pkgHole(x, z, 1.2)) return true; if (pk2Rd(x, z) < 4.6) return true; /* V310.323 */ if (padMask(x, z) > 0.02) return true;')"))
P
