#!/usr/bin/env python3
"""V310.326 · ABRI1, étape R1 de la fiche 23 : après la 1re paie, un chat trempé monte seul dans la voiture, et le lendemain il attend près d'elle (30.12.2026)
Thomas : « On recherche du réconfort, on recherche cet instant, on va prendre du plaisir à jouer et oublier son quotidien. »
· Pose tools/abri/chat_corps.js (le chat, sa démarche) et tools/abri/chat_vie.js (ce qu'il fait) dans le jeu, et l'appelle une fois par image.
· Modèle : assets/3d/chat.glb (40 Ko), le chat roux du jeu avec un squelette (tools/abri/plat.mjs, squelette.py, gltfpack -cc -kn -vp 13).
· mesHit : Laisse passer abri-, tempete-a- et boutique-, une fois par appareil et par étape (gardé sur l'appareil). Les autres étapes : Inchangées.
La paie, son texte et la 2e commande ne sont pas touchés : Le chat lit seulement le nombre de livraisons. ?abri=0 pour comparer.
Usage : python3 tools/patch_v310_326_abri.py index.html · rejouable, remplace le bloc s'il est déjà posé."""
import sys, os, re
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read(); d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "abri")
bloc = "/* <ABRI1> */\n" + "".join(open(os.path.join(d, n), encoding="utf-8").read().rstrip() + "\n" for n in ("chat_corps.js", "chat_vie.js")) + "/* </ABRI1> */\n"
if "/* <ABRI1> */" in s:
    s = re.sub(r"/\* <ABRI1> \*/\n.*?/\* </ABRI1> \*/\n", lambda m: bloc, s, flags=re.S)
else:
    def rep(a, b):
        global s
        assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
    a = "function cmdTick(dt) {"; rep(a, bloc + a)
    a = 'console.warn("colis", e); } } /* V310.321 (LM1) */'; rep(a, a + ' try { ABR.tick(dt); } catch (e) { if (!ABR.err) { ABR.err = 1; console.warn("chat", e); } } /* V310.326 (ABRI1) */')
    rep("|commande[23]-|c[23]-rappel-8s-1$)/.test(name)) return;", "|commande[23]-|c[23]-rappel-8s-1$|abri-|tempete-a-|boutique-)/.test(name)) return;")
    a = "if (S.has(k)) return; S.add(k); fetch(VERIFY_URL + \"?action=ev&e=\" + k"; rep(a, "if (S.has(k)) return; S.add(k); if (/^(abri|tempete-a|boutique)-/.test(k)) { let L = []; try { L = JSON.parse(localStorage.getItem(\"cst-etapes\") || \"[]\"); } catch (e) {} if (L.includes(k)) return; L.push(k); try { localStorage.setItem(\"cst-etapes\", JSON.stringify(L.slice(-80))); } catch (e) {} } /* V310.326 : une fois par appareil */ fetch(VERIFY_URL + \"?action=ev&e=\" + k")
open(f, "w", encoding="utf-8").write(s); print("posé")
