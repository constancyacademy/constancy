# V310.166 · tâche 9a de l'expert jeu (MODIFICATION, « les voitures se traversent ») : une voiture du trafic bloquée plus de 5 s ne passe plus « en fantôme » à travers celle de devant
# quand le joueur peut la voir (à moins de 90 m de la caméra) : elle attend que la voie se libère, comme un vrai bouchon · loin du joueur, le déblocage d'avant reste (personne ne le voit)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('if (a.speed < 0.4 && a.yieldTo) { a.waitT = (a.waitT || 0) + dt; if (a.waitT > 5) { a.ghost = 1.6; a.waitT = 0; } } else a.waitT = 0;',
    'if (a.speed < 0.4 && a.yieldTo) { a.waitT = (a.waitT || 0) + dt; if (a.waitT > 5) { if (Math.hypot(a.x - camera.position.x, a.z - camera.position.z) > 90) { a.ghost = 1.6; a.waitT = 0; } else { a.waitT = 4; window.__trafAttente = (window.__trafAttente || 0) + 1; } } } else a.waitT = 0; /* V310.166 : plus de traversée sous les yeux du joueur */')
open(p, "w", encoding="utf-8").write(s); print("OK trafic", p)
