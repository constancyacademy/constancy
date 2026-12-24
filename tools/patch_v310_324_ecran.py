#!/usr/bin/env python3
"""V310.324 · DEF1 · Quatre défauts visibles sur un petit téléphone à l'horizontale (844 x 330)
1. Écran de chargement : la phrase du haut était coupée, la barre écrasée (hauteur 0) et le bouton du son collé au sous-titre. Sous 345 px de haut, tout est resserré pour tenir, et le bouton du son garde 10 px d'air partout.
2. « Loading the city » et « Starting your engine… » : traduits (allemand, espagnol, portugais, russe), français sur le jeu français.
3. Carte du but sous ABANDONNER : sous 345 px de haut, elle garde son titre et son montant, sur une ligne, au-dessus du bouton.
4. Mini-carte et carte dans la salle de sport et le club : centrées sur la porte du lieu, pas sur la mer où l'intérieur est construit.
Usage : python3 tools/patch_v310_324_ecran.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "function mmIci(" in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("#plCap{font:800 clamp(20px,3.4vw,34px) Inter,system-ui,sans-serif;letter-spacing:.01em;text-shadow:0 2px 14px rgba(0,0,0,.7);margin-bottom:22px;max-width:92vw}\"",
    "#plCap{font:800 clamp(20px,3.4vw,34px) Inter,system-ui,sans-serif;letter-spacing:.01em;text-shadow:0 2px 14px rgba(0,0,0,.7);margin-bottom:22px;max-width:92vw}#plSnd{margin-top:10px!important}@media (orientation:landscape) and (max-height:345px){#plLoad>div{flex-shrink:0}#plCap{font-size:22px;margin-bottom:6px}#plLoad>div[style*=Garamond]{font-size:40px!important;line-height:44px}#plLoad>div[style*='width:260px']{margin-top:14px!important}#plLoad>div[style*='margin-top:28px']{margin-top:8px!important}#plLoad>div[style*='margin-top:14px']{margin-top:8px!important}#plSnd{margin:8px auto 0!important;padding:9px 20px!important}}\"")
TR = """({ fr: ["La ville se charge", "Le moteur démarre…"], de: ["Die Stadt wird geladen", "Dein Motor startet…"], es: ["Cargando la ciudad", "Arrancando el motor…"], pt: ["Carregando a cidade", "Ligando o motor…"], ru: ["Город загружается", "Заводим мотор…"] })"""
rep('lb.textContent = "Starting your engine…"', 'lb.textContent = plTxt(1)')
rep('<span class="plL">Loading the city</span>', """<span class="plL">' + plTxt(0) + '</span>""")
rep("function mmHead() {", """/* V310.324 (DEF1) */ function plTxt(i) { const T = """ + TR + """[LANG2 || LANG]; return T ? T[i] : ["Loading the city", "Starting your engine…"][i]; }
function mmIci() { const t = target(), q = m3Me(); return q === t ? t : { x: q.x, z: q.z, h: t.h }; } /* l'intérieur est construit au large : la carte montre la porte du lieu */
function mmHead() {""")
rep("s = W / (R * 2), me = target(), cx = me.x", "s = W / (R * 2), me = mmIci(), cx = me.x")
rep("const o = target(); dot(o.x, o.z, \"#ffffff\", \"\", 9);", "const o = mmIci(); dot(o.x, o.z, \"#ffffff\", \"\", 9);")
rep("""on("mzMe", () => { const o = target();""", """on("mzMe", () => { const o = mmIci();""")
rep("""setMode("map"); const o0 = target(), mtn""", """setMode("map"); const o0 = mmIci(), mtn""")
rep("body.mgx #mainGoal{display:none!important}", "body.mgx #mainGoal{display:none!important} @media (orientation:landscape) and (max-height:345px){#mainGoal{padding-top:4px!important;padding-bottom:4px!important;margin-top:0!important;transform:translateY(-12px);width:max-content;max-width:none;align-self:flex-end;margin-left:auto}#mainGoal .k,#mainGoal .t{display:inline-block!important;white-space:nowrap;margin:0!important;vertical-align:middle}#mainGoal .k{padding-right:8px!important}#mainGoal .t{padding-right:20px}#mainGoal .gauge,#mainGoal .j2l{display:none!important}#mainGoal .mgx{top:1px}}")
open(f, "w", encoding="utf-8").write(s)
print("posé")
