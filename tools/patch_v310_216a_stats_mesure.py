# V310.216a · Informaticien (8/12 5h43) : les stats de mesure n'arrivaient jamais dans « Entonnoir · données » (elles ne partaient que vers le compteur de visites)
# fps-…, fps3m-…, fps15-…, budget-…, pg-pause-…, pg-ready-…, construction-ralentie partent aussi en action=ev (une fois par partie et par nom),
# nom nettoyé pour le script (a-z, 0-9, tiret, 40 caractères : « pr0.75 » devient « pr075 ») · plateformes comprises
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "funnelHit(name); plHit(name); } catch (e) { setTimeout(() => stat(name), 500); } }"
assert s.count(a) == 1
s = s.replace(a, "funnelHit(name); plHit(name); mesHit(name); } catch (e) { setTimeout(() => stat(name), 500); } }\nfunction mesHit(name) { try { if (!VERIFY_URL || !/^(fps|budget-|pg-pause-|pg-ready-|construction-ralentie)/.test(name)) return; const k = String(name).toLowerCase().replace(/[^a-z0-9-]/g, \"\").slice(0, 40), S = mesHit.s || (mesHit.s = new Set()); if (S.has(k)) return; S.add(k); fetch(VERIFY_URL + \"?action=ev&e=\" + k + \"&s=\" + encodeURIComponent(SRC || \"direct\") + devQ(), { mode: \"no-cors\", keepalive: true, cache: \"no-store\" }).catch(() => {}); } catch (e) {} } /* V310.216a */")
open(p, "w", encoding="utf-8").write(s); print("216a ok")
