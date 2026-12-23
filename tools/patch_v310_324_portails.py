#!/usr/bin/env python3
"""Portails Silvergames (sg), GameFlare (gf) et iDev.Games (idev) : sans e-mail, sans lien sortant, comme Kongregate
Usage : python3 tools/patch_v310_324_portails.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if 'gf: { door: "nomail"' in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)

rep('n: "GameDistribution" } /* V310.292 */ };', 'n: "GameDistribution" } /* V310.292 */, sg: { door: "nomail", s: "sg", n: "Silvergames" }, gf: { door: "nomail", s: "gf", n: "GameFlare" }, idev: { door: "nomail", s: "idev", n: "iDev.Games" } /* 23.12.2026 */ };')
rep('itchio: "itch", discord: "dc" };', 'itchio: "itch", discord: "dc", silvergames: "sg", gameflare: "gf", idevgames: "idev" };')
open(f, "w", encoding="utf-8").write(s)
print("posé")
