#!/usr/bin/env python3
# FILE · L1i · En mode créateur, plus rien ne reste verrouillé (paliers d'objectif, objets et déguisements de la collection)
# Usage : python3 tools/patch_file_createur.py index.html
# Demande : Thomas, Gameplay · Jour 1 (7.12) à 1:51, en mode créateur, devant les paliers : « même en tant que développeur
# je peux même pas débloquer ça… je peux même pas profiter de mon propre truc ». L'écran titre promet « Mode créateur · tout débloqué ».
# Avant : En mode créateur, seul le 1er palier de l'objectif se choisissait, et les objets de « Ma collection »
# (talkies, jumelles, déguisements) restaient verrouillés.
# Après : En mode créateur, tous les paliers se choisissent et tous les objets s'équipent. Rien ne change en partie normale
# (le mode créateur ne s'ouvre qu'avec les 10 touchers sur le logo). Aucune notification « objet débloqué » en plus.
# Témoin : ?l1i=0 remet les verrous. 0 dessin, 0 texte neuf.
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "FILE · L1i" in s:
    print("L1i : déjà posé"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 1. Collection : en mode créateur tout s'équipe (l'affichage et l'objet porté, pas les notifications ni le compte du bilan)
rep('function collCond(it) { const [k, v] = it.u;',
    r'function collOkC(it) { return (CREATOR && !/[?&]l1i=0\b/.test(location.search)) || collOk(it); } /* FILE · L1i (Thomas, Gameplay · Jour 1, 1:51 : « même en tant que développeur je peux même pas débloquer ça ») : en mode créateur, tout s' + "'" + r'équipe et tous les paliers se choisissent · ?l1i=0 remet les verrous */' + '\n'
    'function collCond(it) { const [k, v] = it.u;')
rep('return it && collOk(it) ? it : COLL[cat][0]; }', 'return it && collOkC(it) ? it : COLL[cat][0]; }')
rep('<div class="cgrid">${L.map(it => { const ok = collOk(it), on = eq.id === it.id;', '<div class="cgrid">${L.map(it => { const ok = collOkC(it), on = eq.id === it.id;')

# 2. Paliers de l'objectif : en mode créateur, tous se choisissent
rep('''<div class="choices">${list.map((t, i) => `<button class="choice ${i ? "locked" : ""}" data-i="${i}" type="button" ${i ? "disabled" : ""}><b>${t.l}</b>${i ? `<span class="lock">Verrouillé · atteins le palier d'avant</span>` :''',
    r'''<div class="choices">${list.map((t, i) => `<button class="choice ${i && !(CREATOR && !/[?&]l1i=0\b/.test(location.search)) ? "locked" : ""}" data-i="${i}" type="button" ${i && !(CREATOR && !/[?&]l1i=0\b/.test(location.search)) ? "disabled" : ""}><b>${t.l}</b>${i ? (CREATOR && !/[?&]l1i=0\b/.test(location.search) ? "" : `<span class="lock">Verrouillé · atteins le palier d'avant</span>`) :''')

open(p, "w", encoding="utf-8").write(s)
print("L1i : posé (4 remplacements) · témoin ?l1i=0")
