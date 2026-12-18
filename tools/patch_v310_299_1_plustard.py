# V310.299.1 · refus Testeur de la 298 : sur iPhone (390 × 664, 375 × 553), « Plus tard » de la carte de l'adresse était sous le bas de l'écran
# → « Plus tard » remonte juste sous « Créer ma sauvegarde » et sa phrase, plus lisible · petits écrans : texte des bêtas masqué
import sys
f = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(f, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)
L = """${ctx || !step ? `<button id="emLater" type="button" class="eglink" style="display:block;margin:6px auto 0;opacity:.75">${shT("Plus tard", "Later")}</button>` : ""}"""
rep(L + "</div>`, \"mail\");", "</div>`, \"mail\");")
rep('    <button id="emPwOpen" type="button" class="eglink"',
"""    ${ctx || !step ? `<button id="emLater" type="button" class="eglink" style="display:block;margin:-2px auto 8px;padding:8px 22px;font:600 15px Inter,sans-serif;color:#fff;opacity:.85;text-decoration:underline;text-underline-offset:3px">${shT("Plus tard", "Later")}</button>` : ""}
    <button id="emPwOpen" type="button" class="eglink\"""")
rep(""".eg .egfoot{opacity:.7;margin:0;text-align:center;font-size:12px}""",
""".eg .egfoot{opacity:.7;margin:0;text-align:center;font-size:12px}@media (max-height:740px){.eg .egfoot{display:none}#screen .eg .kicker{margin-bottom:6px}#screen .eg .egbig{padding:8px 12px!important;margin:4px 0 6px!important;font-size:18px!important}#screen .eg .egbig span{font-size:12.5px!important;margin-top:2px!important}#screen .eg .egh2{font-size:20px!important;margin:0 0 6px!important}#screen .eg .egf{margin-bottom:6px!important}#screen .eg .egopt{margin:0 0 2px!important;font-size:12.5px!important}#screen .eg #emErr{min-height:0!important}#screen .eg .egmail{font-size:12.5px!important;margin:-4px 0 2px!important}}""")
open(f, 'w', encoding='utf8').write(s); print('ok')
