# V310.300.2 · refus Testeur 300 : peinture perdue au rechargement (applyDirt clonait le matériau peint : le clone perd le shader, userData copié en JSON → uPaint = nombre)
import sys
f = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(f, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)
rep("""if (!m.isMesh || !m.material || m.userData.noDirt || m.material === DRIVER_M ||""", """if (!m.isMesh || !m.material || m.userData.noDirt || (m.material.userData && m.material.userData.gShop) || m.material === DRIVER_M ||""")
rep("""#endif`); m.userData.shader = s; };
  m.customProgramCacheKey = () => "gwrap";""", """#endif`); Object.defineProperty(m.userData, "shader", { value: s, enumerable: false, writable: true, configurable: true }); /* V310.300.2 : jamais copié en JSON par un clone */ };
  m.customProgramCacheKey = () => "gwrap";""")

# GameMonetize (refus du 18.12 : requêtes vers gc.zgo.at, constancy.goatcounter.com, constancy.fr) : statistiques coupées comme GameSnacks
rep("""window.CONSTANCY_PORTAIL === "gs"; } catch (e) { return""", """window.CONSTANCY_PORTAIL === "gs" || window.CONSTANCY_PORTAIL === "gm"; } catch (e) { return""")
rep("""var zOK=q!=="gs"&&""", """var zOK=q!=="gs"&&q!=="gm"&&""")


# ordinateur : les reflets (cenvScan/cenvApply) recopiaient aussi le matériau peint et le recompilaient sous la même clé « gwrap » → couleur d'origine · les matériaux de la boutique gardent leur propre rendu
rep("""const cl = m => { if (!m || !m.isMeshPhongMaterial || m.envMap || m.userData.cenv) return m;""", """const cl = m => { if (!m || !m.isMeshPhongMaterial || m.envMap || m.userData.cenv || m.userData.gShop) return m;""")
rep("""[].concat(o.material).forEach(m => { if (!m || m.userData.cenv || m.envMap || !m.isMeshPhongMaterial) return;""", """[].concat(o.material).forEach(m => { if (!m || m.userData.cenv || m.userData.gShop || m.envMap || !m.isMeshPhongMaterial) return;""")

open(f, 'w', encoding='utf8').write(s); print('ok')
