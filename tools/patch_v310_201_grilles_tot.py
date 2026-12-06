# V310.201 · LOT 5 « JEU LANCÉ PLUS VITE » · sur les plateformes, les grilles de relief des 6 terres (270 000 calculs de bruit : 2,8 s du chargement
# sur téléphone ×4, 1er poste du profil de V310.199) sont calculées pendant l’attente du téléchargement (de la 1re seconde au début de la
# construction de la ville, le processeur attend surtout le réseau), seulement quand le navigateur n’a rien d’autre à faire (requestIdleCallback :
# les modèles qui arrivent passent toujours avant · 1er essai par morceaux de 12 ms : modèles prêts plus tard, ville différente au départ) · mêmes valeurs, même moment d’usage : si une grille
# n’est pas finie quand la construction commence, elle est terminée comme avant · stat grilles-tot · constancy.fr inchangé
# (V310.200 avait essayé de les calculer APRÈS l’entrée en jeu : écarté, la plage du sud, les campagnes et la mer les lisent avant)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('function regH(R, x, z) {',
    'async function gridsEarly() { const t0 = performance.now(), idle = () => new Promise(ok => { if (window.requestIdleCallback) requestIdleCallback(d => ok(d), { timeout: 2000 }); else setTimeout(() => ok(null), 0); }); let n = 0, d = await idle(); for (const R of REG) { if (R.g) continue; const st = R.id === "canyon" ? 6 : 8, nx = Math.ceil((R.x1 - R.x0) / st) + 1, nz = Math.ceil((R.z1 - R.z0) / st) + 1, g = new Float32Array(nx * nz); let done = true;\n'
    '  for (let j = 0; j < nz; j++) { if (R.g) { done = false; break; } for (let i = 0; i < nx; i++) g[j * nx + i] = regH0(R, R.x0 + i * st, R.z0 + j * st); if (!d || d.timeRemaining() < 3) { d = await idle(); n++; } }\n'
    '  if (done && !R.g) { R.g = g; R.gs = st; R.gnx = nx; R.gnz = nz; } } window.__grillesTot = { ms: Math.round(performance.now() - t0), pauses: n }; try { stat("grilles-tot"); } catch (e) {} } /* V310.201 : grilles du relief pendant l’attente du réseau, mêmes valeurs que regGrid */\n'
    'function regH(R, x, z) {')
rep('  const mediaP = PKH.then(() => loadMedia(DLD));', '  const mediaP = PKH.then(() => loadMedia(DLD)); try { if (RGNL.ok()) PKH.then(() => setTimeout(() => gridsEarly().catch(() => {}), 300)); } catch (e) {} /* V310.201 */')
# 0 TEXTE FRANÇAIS (recette V310.200, Y8) : l’invitation à la course « La ligne droite » restait en français (« Hé. La ligne droite, jusqu’au bout. Tu
# suis ? » : la phrase est entourée de guillemets dans la carte, le dictionnaire la connaît sans) · même cas pour la phrase du contrôle de police
rep('margin-bottom:12px">« ${rv} »</div>', 'margin-bottom:12px">« ${TRX(rv)} »</div>')
rep('notify("blue", `<b>Contrôle de police.</b> « ${l} »`, 5);', 'notify("blue", `<b>Contrôle de police.</b> « ${TRX(l)} »`, 5);')
s = s.replace('const GAME_V = "310.200";', 'const GAME_V = "310.201";')
open(P, 'w', encoding='utf-8').write(s); print('V310.201 appliqué')
