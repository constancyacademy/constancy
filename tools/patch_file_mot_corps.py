#!/usr/bin/env python3
# V310.323 · L1f point e : au Jour 1, « T'inquiète, ton corps va changer » ne retarde plus l'annonce de la commande suivante, il attend un vrai moment calme · python3 tools/patch_file_mot_corps.py index.html
# Témoin : ?motcorps=0
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "motcorps=0" in s: print("L1f e : déjà posé"); sys.exit(0)
a = '(P.deliveries || 0) < 1 || CREATOR) return; P.bodyMsg = 1;'; c = s.count(a); assert c == 1, c
s = s.replace(a, '(P.deliveries || 0) < 1 || CREATOR) return; if (PORTAL && (P.day || 1) === 1 && !/[?&]motcorps=0\\b/.test(location.search) && (sbBusy() || l0bSeq() || L0B.q.length)) return; /* V310.323 · L1f e : la commande suivante s\'annonce d\'abord */ P.bodyMsg = 1;')
open(p, "w", encoding="utf-8").write(s); print("L1f e : posé (1 remplacement) · témoin ?motcorps=0")
