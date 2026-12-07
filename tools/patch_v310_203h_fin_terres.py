# V310.203 · FIN DES TERRES SANS BLOC (captures au volant du 7/12 : tâche de 4,2 s quand les terres se terminent, la fusion de tous les lots d'un coup)
# regionsLater : la fusion finale (flushBatches) passe par flushLater (morceaux de 120, une pause bwSlice entre deux, 4 ms par image en roulant) · même fusion, même ordre
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
a = 'RGNL.p = buildRegions(rc).catch(e => console.warn("terres", e)).then(() => { BWS.lim = 0; try { flushBatches(); farFogAll(); } catch (e) { console.warn("terres", e); }'
b = 'RGNL.p = buildRegions(rc).catch(e => console.warn("terres", e)).then(async () => { try { await flushLater(); farFogAll(); } catch (e) { console.warn("terres", e); } BWS.lim = 0; /* V310.203 : fusion finale par morceaux */'
if s.count(a) != 1: sys.exit('ancre regionsLater')
s = s.replace(a, b); open(P, 'w', encoding='utf-8').write(s); print('V310.203h appliqué')
