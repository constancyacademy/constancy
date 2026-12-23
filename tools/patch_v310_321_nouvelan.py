# V310.321 (suite du lot L2 Nouvel An de la V310.320) · base V310.320, GAME_V inchangé
#   N1c (• Testeur 23.12 07h28) : de jour, les chiffres « 2027 » du pied du sapin paraissaient brun bronze (la face du modèle est cuivrée, son dos brun).
#       Le jour, ils portent une texture redorée (même image, couleurs passées par une table or selon la luminance, socle noir gardé) · la nuit, rien ne change (texture du modèle, allumée).
#       Témoin : ?ny27or=0 garde la texture du modèle le jour.
#   PR22 (• Planificateur 23.12) : du 26.12 au 6.1, l'en-tête « Collection de Noël » de la Boutique néon devient « Collection des fêtes » (« Holiday collection »), sans le sapin. Avant le 26.12 rien ne change.
# usage : python3 tools/patch_v310_321_nouvelan.py index.html   (assets/i18n/*.json à côté de index.html, clés ajoutées sans en écraser aucune)
import sys, os, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# ---------- N1c : chiffres 2027 dorés de jour ----------
rep('function ny27Load() { NY3.p = 1; if (!THREE.GLTFLoader) return;',
    '''/* V310.321 (N1c) : la texture des chiffres, redorée pour le jour · chaque point garde sa luminance et prend la couleur or qui lui correspond (table de 256 entrées), le socle noir (luminance sous 0,16) reste tel quel · une fois, au chargement du modèle (6 à 8 ms) */
function ny27Gold(tex) { try { if (/[?&]ny27or=0\\b/.test(location.search)) return null; const im = tex && tex.image, w = im && im.width, h = im && im.height; if (!(w > 0 && h > 0)) return null; const cv = document.createElement("canvas"); cv.width = w; cv.height = h; const g = cv.getContext("2d", { willReadFrequently: true }); g.drawImage(im, 0, 0, w, h); const D = g.getImageData(0, 0, w, h), d = D.data;
    const RP = [[0, 0.20, 0.15, 0.03], [0.25, 0.50, 0.40, 0.10], [0.45, 0.80, 0.65, 0.18], [0.65, 0.95, 0.80, 0.30], [0.85, 1, 0.93, 0.55], [1, 1, 0.98, 0.80]], LR = new Uint8Array(256), LG = new Uint8Array(256), LB = new Uint8Array(256), LK = new Uint16Array(256);
    for (let L = 0; L < 256; L++) { const x = Math.pow(L / 255, 0.8); let a = RP[0], b = RP[RP.length - 1]; for (let q = 0; q < RP.length - 1; q++) if (x >= RP[q][0] && x <= RP[q + 1][0]) { a = RP[q]; b = RP[q + 1]; break; } const u = b[0] > a[0] ? clamp((x - a[0]) / (b[0] - a[0]), 0, 1) : 0; LR[L] = Math.round(255 * (a[1] + (b[1] - a[1]) * u)); LG[L] = Math.round(255 * (a[2] + (b[2] - a[2]) * u)); LB[L] = Math.round(255 * (a[3] + (b[3] - a[3]) * u)); const k = clamp((L / 255 - 0.16) / 0.12, 0, 1); LK[L] = Math.round(256 * k * k * (3 - 2 * k)); }
    for (let i = 0; i < d.length; i += 4) { const r = d[i], v = d[i + 1], b = d[i + 2], L = (77 * r + 150 * v + 29 * b) >> 8, k = LK[L]; d[i] = r + (((LR[L] - r) * k) >> 8); d[i + 1] = v + (((LG[L] - v) * k) >> 8); d[i + 2] = b + (((LB[L] - b) * k) >> 8); }
    g.putImageData(D, 0, 0); const t = new THREE.CanvasTexture(cv); t.flipY = tex.flipY; t.encoding = tex.encoding; t.wrapS = tex.wrapS; t.wrapT = tex.wrapT; t.anisotropy = tex.anisotropy; t.minFilter = tex.minFilter; t.magFilter = tex.magFilter; t.generateMipmaps = tex.generateMipmaps; t.needsUpdate = true; return t; } catch (e) { return null; } }
function ny27Load() { NY3.p = 1; if (!THREE.GLTFLoader) return;''')
rep('s = new THREE.Mesh(geo, mt); s.name = "nouvelan_2027"; s.scale.setScalar(k);',
    's = new THREE.Mesh(geo, mt); s.name = "nouvelan_2027"; s.scale.setScalar(k); NY3.m0 = me.material.map; NY3.mg = ny27Gold(NY3.m0); /* V310.321 (N1c) */')
rep('if (NY3.s.visible) NY3.s.material.emissiveIntensity = XM.lit ? 0.9 + 0.08 * Math.sin(T * 2.2) : 0.45; /* allumés de 18 h à 7 h, dorés le jour */',
    'if (NY3.s.visible) { const m27 = NY3.s.material, t27 = XM.lit || !NY3.mg ? NY3.m0 : NY3.mg; if (t27 && m27.map !== t27) m27.map = m27.emissiveMap = t27; /* V310.321 (N1c) : texture redorée le jour, celle du modèle la nuit */ m27.emissiveIntensity = XM.lit ? 0.9 + 0.08 * Math.sin(T * 2.2) : 0.45; } /* allumés de 18 h à 7 h, dorés le jour */')

# ---------- PR22 : en-tête de la Boutique néon du 26.12 au 6.1 ----------
rep('<span>🎄</span> ${shT("Collection de Noël", "Christmas collection")}',
    '${nyOn() ? shT("Collection des fêtes", "Holiday collection") /* V310.321 (PR22) : du 26.12 au 6.1, sans le sapin */ : "<span>🎄</span> " + shT("Collection de Noël", "Christmas collection")}')

open(p, "w", encoding="utf-8").write(s)

# ---------- dictionnaires (la boutique donne son texte en anglais, les 4 autres langues le traduisent) ----------
X = {
 "de": {"Holiday collection": "Festtagskollektion"},
 "es": {"Holiday collection": "Colección de fiestas"},
 "pt": {"Holiday collection": "Coleção de festas"},
 "ru": {"Holiday collection": "Праздничная коллекция"},
}
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
def add(name, kv):
    f = os.path.join(d, name + ".json")
    if not os.path.exists(f): return
    raw = open(f, encoding="utf-8").read(); j = json.loads(raw); new = {k: v for k, v in kv.items() if k not in j}
    if not new: return
    body = raw.rstrip(); assert body.endswith("}")
    multi = "\n" in body.strip()[1:-1]
    extra = ("," + ("\n " if multi else " ")).join(json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) for k, v in new.items())
    body = body[:-1].rstrip() + ("," + ("\n " if multi else " ")) + extra + ("\n}" if multi else "}")
    json.loads(body); open(f, "w", encoding="utf-8").write(body)
if os.path.isdir(d):
    for l, kv in X.items(): add(l, kv)
print("ok")
