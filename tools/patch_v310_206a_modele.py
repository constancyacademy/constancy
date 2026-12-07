# V310.206a (demande de l'Informaticien, 7/12 16h06) : &md (modèle de l'appareil) à chaque envoi pl et ev, en plus de &dv et &os (déjà dans devQ)
# Chrome Android : navigator.userAgentData.getHighEntropyValues(['model']) · sinon le modèle lu dans l'userAgent Android (« ; SM-A536B Build/ ») · iPhone, iPad, ordinateur : vide (le navigateur ne le donne pas)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
a = 'function devQ() { try { return "&dv=" + DEV.dv + "&os=" + DEV.os + (DEV.bot ? "&bot=1" : "") + "&v=" + GAME_V + devPh(); } catch (e) { return ""; } }'
b = ('/* V310.206a (Informaticien) : modèle de l\'appareil (&md) */ (function () { try { DEV.md = ""; const ua = navigator.userAgent || ""; const m = /Android[^;)]*;\\s*([^;)]+?)\\s*(?:Build\\/|\\))/.exec(ua); if (m && !/^(K|wv|Linux|U)$/i.test(m[1].trim())) DEV.md = m[1].trim().slice(0, 40); '
     'if (navigator.userAgentData && navigator.userAgentData.getHighEntropyValues) navigator.userAgentData.getHighEntropyValues(["model"]).then(h => { if (h && h.model) DEV.md = String(h.model).slice(0, 40); }).catch(() => {}); } catch (e) {} })(); '
     'function devQ() { try { return "&dv=" + DEV.dv + "&os=" + DEV.os + (DEV.md ? "&md=" + encodeURIComponent(DEV.md) : "") + (DEV.bot ? "&bot=1" : "") + "&v=" + GAME_V + devPh(); } catch (e) { return ""; } }')
assert s.count(a) == 1, s.count(a)
s = s.replace(a, b); open(p, "w", encoding="utf-8").write(s); print("206a OK")
