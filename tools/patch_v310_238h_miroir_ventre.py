# V310.238h (Thomas, 8/12 20h32, capture du miroir en 237 : « toujours pas obèse ») · causes : le reflet du miroir était fait sans le ventre du perso de départ (pas de fatParts), le torse élargi aux épaules faisait un V de bodybuilder, et le ventre était centré sur la colonne (il ressortait autant dans le dos)
# · reflet du départ = même corps que le perso de départ · ventre en avant (vu de profil) · torse, hanches, cuisses et bras épaissis sans V · réglage choisi sur 4 silhouettes rendues homme et femme, face et profil · le résultat final (appui sur le miroir) reste musclé
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.238h" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('const lh = lookHuman(L); if (L.tryC) lh.costumeId = L.tryC;', 'const lh = lookHuman(L); if (L.tryC) lh.costumeId = L.tryC; if (!goal) lh.player = true; /* V310.238h : le reflet du départ a le ventre du perso de départ */')
rep('ud.fatParts = [mk(-0.04, 0.03, 0.235, 0.215, 0.2, b1), mk(0.13, 0.03, 0.2, 0.125, 0.125, b3)];', 'ud.fatParts = [mk(-0.02, 0.1, 0.235, 0.215, 0.2, b1), mk(0.14, 0.08, 0.2, 0.13, 0.14, b3)]; /* V310.238h : ventre en avant */')
rep('m.scale.copy(m.userData.s0).multiplyScalar(0.55 + (i ? 0.8 : 1.15) * fat); }); /* V310.139 : vrai ventre au départ */', 'm.scale.copy(m.userData.s0).multiplyScalar((i ? 0.75 : 1) * (0.55 + 0.57 * fat)); }); /* V310.139 : vrai ventre au départ · V310.238h : réglé en captures */')
rep('const arm = (P.muscle === "bras" ? 0.8 + kk * 0.45 : 0.86 + tone * 0.12) + fat * 0.04,', 'const arm = (P.muscle === "bras" ? 0.8 + kk * 0.45 : 0.86 + tone * 0.12) + fat * 0.22 /* V310.238h */,')
rep('const leg = (P.muscle === "jambes" ? 0.92 + kk * 0.28 : 0.92 + tone * 0.08) + fat * 0.23, hip = (P.muscle === "fessiers" ? 0.95 + kk * 0.25 : 0.95) + fat * 0.5;', 'const leg = (P.muscle === "jambes" ? 0.92 + kk * 0.28 : 0.92 + tone * 0.08) + fat * 0.26, hip = (P.muscle === "fessiers" ? 0.95 + kk * 0.25 : 0.95) + fat * 0.37; /* V310.238h */')
rep('u.torso.scale.set(chest + fat * 0.45, 1, chest + fat * 0.95) /* V310.238f */', 'u.torso.scale.set(chest + fat * 0.18, 1, chest + fat * 0.29) /* V310.238h : plus de V aux épaules */')
rep('if (u.belly) u.belly.scale.set(1 + fat * 0.75, 1 + fat * 0.06, 1 + fat * 1.25);', 'if (u.belly) u.belly.scale.set(1 + fat * 0.35, 1, 1 + fat * 0.35); /* V310.238h */')
rep('g.add(body(makeHuman(lookHuman(L)), 0)); return g; }, W, H, { face: 1, a })', 'g.add(body(makeHuman(Object.assign(lookHuman(L), { player: true })), 0)); return g; }, W, H, { face: 1, a }) /* V310.238h */')
rep('const h = body(makeHuman(lookHuman(L)), 0); h.rotation.y = a;', 'const h = body(makeHuman(Object.assign(lookHuman(L), { player: true })), 0); h.rotation.y = a; /* V310.238h : la fiche « Crée ton perso » (plateformes) montre aussi le ventre du départ */')
open(f, "w", encoding="utf-8").write(s); print("V310.238h appliqué", f)
