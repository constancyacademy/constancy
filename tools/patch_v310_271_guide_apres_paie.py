# V310.271 · constancy.fr : le guide de 8 pages ne coupe plus la 1re livraison (Expert jeu 15/12 3h40, vu 4 fois sur 5 sur ?s=tt : « 1/8 · Admire la ville » s'ouvrait juste après « J'ai confirmé », jeu en pause, mission perdue pendant 8 pages)
# Rien n'est retiré : tant que le joueur n'a pas encore été payé une première fois, le guide attend (comme sur les plateformes, l'histoire démarre tout de suite) · il s'ouvre 10,5 s après la 1re paie (code déjà là) · le menu « Guide » marche toujours · stat guide-reporte-apres-paie
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('  P.guideSeen = 1; try { saveNow(); } catch (e) {}\n  const fine = window.matchMedia && matchMedia("(pointer:fine)").matches;',
    '  if (!force && !PORTAL && (P.deliveries || 0) === 0) { try { stat("guide-reporte-apres-paie"); } catch (e) {} if (storyStep() && !G.mission) setTimeout(() => { try { if (G.mode === "play" && !G.mission) storyStart(); } catch (e) {} }, 700); return; } /* V310.271 : la 1re paie d\'abord, le guide après */\n  P.guideSeen = 1; try { saveNow(); } catch (e) {}\n  const fine = window.matchMedia && matchMedia("(pointer:fine)").matches;')
open(dst, "w", encoding="utf-8").write(s); print("ok")
