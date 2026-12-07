# V310.204 · PORTE DISCORD (« dc », demande du Directeur du 6/12 19h20 : Activité Discord, application 1579199184031187005, servie sur constancy.fr/dc/)
# · index.html : portail dc comme CrazyGames (sans e-mail, sans lien, sans achat) · alias « discord »
# · tools/mkportail.py dc : SDK Embedded App 2.5.0 servi depuis le zip (lib/discord-sdk.js, regroupé par esbuild), new DiscordSDK(id) puis ready() sans authorize,
#   polices servies depuis le zip (aucune requête vers Google Fonts), requêtes du script des stats par le proxy de Discord (/gs → script.google.com, /gu → script.googleusercontent.com, /gc → gc.zgo.at)
import sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, 'index.html'); s = open(P, encoding='utf-8').read()
def rep(t, a, b):
    if t.count(a) != 1: sys.exit('ancre (%d) : %s' % (t.count(a), a[:80]))
    return t.replace(a, b)
s = rep(s, 'pg: { door: "nomail", s: "pg", n: "Playgama" } };', 'pg: { door: "nomail", s: "pg", n: "Playgama" }, dc: { door: "nomail", s: "dc", n: "Discord" } /* V310.204 : Activité Discord */ };')
s = rep(s, 'newgrounds: "ng", gamejolt: "gj", itchio: "itch" };', 'newgrounds: "ng", gamejolt: "gj", itchio: "itch", discord: "dc" };')
s = rep(s, 'if(!/^(itch|ng|gj|y8|cg|pk|pg)$/.test(q))return;', 'if(!/^(itch|ng|gj|y8|cg|pk|pg|dc)$/.test(q))return;')
open(P, 'w', encoding='utf-8').write(s)
M = os.path.join(R, 'tools', 'mkportail.py'); m = open(M, encoding='utf-8').read()
if '"dc": "Discord"' not in m:
    m = m.replace('"pg": "Playgama"', '"pg": "Playgama", "dc": "Discord"', 1)
    m = rep(m, 'if por in ("cg", "pg", "y8", "pk", "ng", "gx"):  # V310.203', 'if por in ("cg", "pg", "y8", "pk", "ng", "gx", "dc"):  # V310.203')
    m = rep(m, 'if por in ("cg", "pg", "y8", "pk", "ng"):  # V310.133', 'if por in ("cg", "pg", "y8", "pk", "ng", "dc"):  # V310.133')
    m = rep(m, 'open(d + "/index.html", "w", encoding="utf-8").write(s)\n', '''if por == "dc":  # V310.204 : Activité Discord (application 1579199184031187005) · SDK servi depuis le zip, polices du zip, stats par le proxy de Discord (mappings /gs, /gu, /gc à créer dans le portail développeur)
    s = re.sub(r'<link rel="preconnect" href="https://fonts\\.(googleapis|gstatic)\\.com"[^>]*>\\s*', '', s)
    s, k = re.subn(r'<link rel="stylesheet" href="https://fonts\\.googleapis\\.com/css2[^"]*">', '<link rel="stylesheet" href="assets/fonts/fonts.css">', s); assert k == 1, k
    DC = '<script src="lib/discord-sdk.js"></script>\\n<script>(function(){try{var s=new DiscordSDK("1579199184031187005");window.__dsdk=s;try{discordPatchUrlMappings([{prefix:"/gs",target:"script.google.com"},{prefix:"/gu",target:"script.googleusercontent.com"},{prefix:"/gc",target:"gc.zgo.at"}]);}catch(e){}s.ready().then(function(){window.__dready=1;}).catch(function(){window.__dready=-1;});}catch(e){window.__dready=-2;}})();</script>\\n'
    s = s.replace('<script>window.CONSTANCY_PORTAIL = "dc";</script>', '<script>window.CONSTANCY_PORTAIL = "dc";</script>\\n' + DC, 1); assert "lib/discord-sdk.js" in s and "fonts.googleapis" not in s
open(d + "/index.html", "w", encoding="utf-8").write(s)
''')
    m = rep(m, 'if por == "pg":  # V310.94', 'if por == "dc": shutil.copytree(os.path.join(REPO, "tools", "gx_fonts"), os.path.join(d, "assets", "fonts")); shutil.copy(os.path.join(REPO, "tools", "discord-sdk.js"), os.path.join(d, "lib", "discord-sdk.js"))\nif por == "pg":  # V310.94')
    open(M, 'w', encoding='utf-8').write(m)
print('V310.204d (porte Discord) appliqué')
