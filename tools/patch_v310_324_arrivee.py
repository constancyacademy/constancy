#!/usr/bin/env python3
"""• Développeur, 24.12.2026 · ARRIVEE1 : le bouton « Jouer » arrive plus tôt sur constancy.fr.
· Premier venu sans partie, hors réseau social et hors plateforme : les personnages (2 Mo) se téléchargent après les modèles de la ville, comme pour un venu d'Instagram depuis la V310.33. La limite de 15 s sur les modèles ne change pas : sur réseau lent, plus de modèles arrivent à temps qu'avant.
· Passants des plages, du stade et du marché : s'ils se posent avant l'arrivée des personnages, ils attendent au lieu de manquer (déjà le cas des venus d'un réseau social).
Joueur qui a déjà une partie : rien ne change. Coupure : ?arrivee=0. Usage : python3 tools/patch_v310_324_arrivee.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "ARRV_ON" in s:
    print("déjà posé"); sys.exit(0)
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)
r('const DLD = (() => { try { return SOCIAL_DIRECT(); } catch (e) { return false; } })(); G.directLoad = DLD;',
  'const DLD = (() => { try { return SOCIAL_DIRECT(); } catch (e) { return false; } })(), /* V310.324 (ARRIVEE1) : premier venu sans partie, les personnages après la ville */ ARRV_ON = !DLD && !PORTAL && !CREATOR && !/[?&]arrivee=0/.test(location.search) && !/noreve|autostart/.test(location.search) && (() => { try { return !store.load(); } catch (e) { return false; } })(), HTD = DLD || ARRV_ON; G.directLoad = HTD;')
r('if (DLD) mediaP.then(() => { try { loadHumans()', 'if (HTD) mediaP.then(() => { try { loadHumans()')
r('Promise.all([DLD ? Promise.resolve(false) : loadHumans()', 'Promise.all([HTD ? Promise.resolve(false) : loadHumans()')
r('function addWalkers(path, n, r, o = {}) { if (!HQ.ready || path.length < 2) return;',
  'const HQW = []; /* V310.324 (ARRIVEE1) : ce qui attend les personnages */ function hqWait(f) { HQW.push(f); if (HQW.t) return; let n = 0; HQW.t = setInterval(() => { if (!HQ.ready) { if (++n > 450) { clearInterval(HQW.t); HQW.t = 0; HQW.length = 0; } return; } const q = HQW.shift(); if (q) { try { q(); } catch (e) { console.warn("personnages", e); } } if (!HQW.length) { clearInterval(HQW.t); HQW.t = 0; } }, 400); }\n'
  'function addWalkers(path, n, r, o = {}) { if (path.length < 2) return; if (!HQ.ready) { hqWait(() => addWalkers(path, n, r, o)); return; }')
r('MKN.folk = []; if (!HQ.ready) return; const nS', 'MKN.folk = []; const folk = () => { if (!scene || !MKN.list || !MKN.list.length) return; const nS')
r('/* V310.307 : promeneur au sud ou au nord de l\'entrée de la marina */\n  mknWalk(0); }', '/* V310.307 : promeneur au sud ou au nord de l\'entrée de la marina */\n  mknWalk(0); }; if (HQ.ready) folk(); else hqWait(folk); }')
open(f, "w", encoding="utf-8").write(s)
print("posé")
