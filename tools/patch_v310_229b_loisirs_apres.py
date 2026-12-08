# V310.229b (piste 4 de l'entrée en jeu : passants et lieux de loisirs) : sur les plateformes, les lieux vivants loin du départ (agrès, guinguettes, feux de camp, vie de la plage, vie de la campagne, motocross, golf) se construisent après l'entrée en jeu, dans une zone différée « loisirs » (au premier arrêt) · −0,5 s mesuré avant l'entrée
import sys, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "LOIS" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
LZ = 'const LOIS = DEFER.on && PORTAL && !CREATOR, LOISQ = []; /* V310.229b */ '
rep('await bwSlice(); buildExercisers(); await bwSlice(); buildGuinguettes(); await bwSlice(); buildStuntPark(); await bwSlice(); buildCampfires(); await bwSlice();',
    'await bwSlice(); ' + LZ + 'if (LOIS) LOISQ.push(buildExercisers, buildGuinguettes, buildCampfires); else { buildExercisers(); await bwSlice(); buildGuinguettes(); } await bwSlice(); buildStuntPark(); await bwSlice(); if (!LOIS) buildCampfires(); await bwSlice();')
rep('await bwSlice(); buildBeachLife(); await bwSlice();', 'await bwSlice(); if (LOIS) LOISQ.push(buildBeachLife); else buildBeachLife(); await bwSlice();')
rep('await bwSlice(); buildCountryLife(); await bwSlice(); try { buildMotocross(); } catch (e) { console.warn("motocross", e); } await bwSlice(); try { buildGolf(); } catch (e) { console.warn("',
    'await bwSlice(); if (LOIS) { LOISQ.push(buildCountryLife, buildMotocross, buildGolf); DEFER.q.push(["loisirs", () => { for (const f of LOISQ) { try { f(); } catch (e) { console.warn("loisirs", f.name, e); } } }]); } else { buildCountryLife(); await bwSlice(); try { buildMotocross(); } catch (e) { console.warn("motocross", e); } } await bwSlice(); if (!LOIS) try { buildGolf(); } catch (e) { console.warn("')
open(p, "w", encoding="utf-8").write(s); print("229b ok")
