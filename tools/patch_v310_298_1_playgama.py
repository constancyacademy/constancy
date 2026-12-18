# V310.298.1 · Playgama « Ad Shows per Play » 0,00 / 0,30 (coordinateur 18.12 10h22) : une pub interstitielle refusée par le SDK (délai de départ du Bridge) ne bloque plus les 3 minutes suivantes · on retente à la pause suivante (15 s au plus tôt) · mesures du refus
import sys
f = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(f, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)
rep("""pgInter.busy = 1; pgInter.t = Date.now(); let open = 0, fin = 0; stat("pub-pg-inter-demande");""",
"""pgInter.busy = 1; pgInter.t = Date.now(); let open = 0, fin = 0; stat("pub-pg-inter-demande"); if (!pgInter.sup) { pgInter.sup = 1; try { stat("pg-inter-" + (br.advertisement.isInterstitialSupported === false ? "non" : "oui")); } catch (e) {} }""")
rep("""const end = ok => { if (fin) return; fin = 1; pgInter.busy = 0; pgInter.t = Date.now();""",
"""const end = ok => { if (fin) return; fin = 1; pgInter.busy = 0; pgInter.t = open ? Date.now() : Date.now() - 165000; /* V310.298.1 : pub refusée ou vide = on retente à la pause suivante (15 s au plus tôt), pas 3 min plus tard */""")
rep("""else if (st === "failed") end(0); } catch (e) {} };
  br.advertisement.on("interstitial_state_changed", h);""",
"""else if (st === "failed") { if (!open) { const r = window.__pgReady ? (Date.now() - window.__pgReady) / 1000 : -1; stat("pub-pg-inter-refus-" + (r < 0 ? "avant-pret" : r < 30 ? "30s" : r < 60 ? "60s" : r < 120 ? "120s" : "plus")); } end(0); } } catch (e) {} };
  br.advertisement.on("interstitial_state_changed", h);""")
open(f, 'w', encoding='utf8').write(s)
print('ok')
