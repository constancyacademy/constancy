# Construit le zip complet d'une plateforme (CrazyGames, Poki, Playgama, Y8…) : python3 tools/mkportail.py index.html <portail> <version>
# Prérequis une fois : cd /tmp && npm pack three@0.128.0 && mkdir -p three128 && tar xzf three-0.128.0.tgz -C three128
# Sortie : /home/claude/work/portails/Constancy · <plateforme> · <version>.zip (index.html à la racine, three.js embarqué, assets/ et icons/ du dépôt)
import sys, os, re, shutil, zipfile
src, por, ver = sys.argv[1], sys.argv[2], sys.argv[3]
NAMES = {"gp": "GamePush", "itch": "itch.io", "ng": "Newgrounds", "gj": "Game Jolt", "y8": "Y8", "cg": "CrazyGames", "pk": "Poki", "pg": "Playgama", "dc": "Discord", "gx": "GamePix", "kg": "Kongregate"}
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T3 = "/tmp/three128/package"; OUT = os.environ.get("OUT", "/home/claude/work/portails"); os.makedirs(OUT, exist_ok=True)
d = os.path.join(OUT, "build_" + por)
shutil.rmtree(d, ignore_errors=True); os.makedirs(d + "/lib")
s = open(src, encoding="utf-8").read()
libs = []
def sub(m):
    url = m.group(1); name = url.rsplit("/", 1)[1]
    if "cdnjs" in url: path = T3 + "/build/three.min.js"
    else: path = T3 + "/" + url.split("three@0.128.0/")[1]
    shutil.copy(path, d + "/lib/" + name); libs.append(name); return 'src="lib/' + name + '"'
s = re.sub(r'src="(https://(?:cdnjs\.cloudflare\.com/ajax/libs/three\.js/r128|cdn\.jsdelivr\.net/npm/three@0\.128\.0)/[^"]+)"', sub, s)
assert len(libs) == 12, libs
s = re.sub(r'<link rel="manifest"[^>]*>\s*', '', s)
s = s.replace("<head>", '<head>\n<script>window.CONSTANCY_PORTAIL = "%s";</script>' % por, 1)
assert 'window.CONSTANCY_PORTAIL = "%s"' % por in s
# V310.88 : le jeu est en anglais sur toutes les plateformes, l'en-tête aussi (description, og, lang)
s = s.replace('<html lang="fr">', '<html lang="en">', 1)
s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Constancy: the city where your consistency is the score. Free to play in your browser.">', s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="The city where your consistency is the score.">', s, count=1)
assert '<html lang="en">' in s and "Free to play" in s
if por in ("cg", "pg", "y8", "pk", "ng", "gx", "dc", "kg"):  # V310.203 : plateformes sans lien = zéro code de paiement dans le zip (GamePix a refusé 2 fois) · chaque bloc /*@ACHAT*/…/*@SANS-ACHAT:<remplaçant>:@*/ posé par tools/patch_sans_achat.py devient son remplaçant · itch, gj et constancy.fr gardent tout
    n_ = s.count("/*@ACHAT*/"); assert n_ >= 5, "balises ACHAT absentes : lancer tools/patch_sans_achat.py index.html"
    s = re.sub(r"/\*@ACHAT\*/[\s\S]*?/\*@SANS-ACHAT:([\s\S]*?):@\*/", lambda m: m.group(1), s)
    assert "/*@ACHAT*/" not in s and not re.search(r"paypal|SHOP_PAY|buyPack|Secure payment|client-id|NEON_EUR", s, re.I), "code de paiement restant"
else:
    s = re.sub(r"/\*@SANS-ACHAT:[\s\S]*?:@\*/", "", s).replace("/*@ACHAT*/", "")
if por == "y8":  # V310.153 : SDK Y8 officiel (portail Y8 › Constancy › SDK Initialization, relevé par la BUSINESS le 2/12 12h20), chargé depuis leur CDN, jamais copié dans le zip
    Y8 = """<script src="https://cdn.y8.com/minimal-sdk/2-0/y8.min.js" async></script>
<script>
let y8Sdk;
window.addEventListener("y8sdk.ready", function () {
  y8Sdk = y8.sdk(); window.__y8Sdk = y8Sdk;
  const appConfig = { appId: '6b071a8aa1da3cb00baadcd6', autoLogin: true };
  const adConfig = { gameId: '295639', preloadAdBreaks: 'on', sound: 'on', onReady: () => { window.__y8Ready = 1; } };
  y8Sdk.init(appConfig, adConfig);
  y8Sdk.onAuth((user, error) => {});
}, { once: true });
if (window.y8 && window.y8.emitReadyEvent) { window.y8.emitReadyEvent(); }
</script>
"""
    s = s.replace('<script>window.CONSTANCY_PORTAIL = "y8";</script>', '<script>window.CONSTANCY_PORTAIL = "y8";</script>\n' + Y8, 1); assert "cdn.y8.com/minimal-sdk/2-0/y8.min.js" in s and "295639" in s
if por == "dc":  # V310.204 : Activité Discord (application 1579199184031187005) · SDK servi depuis le zip, polices du zip, stats par le proxy de Discord (mappings /gs, /gu, /gc à créer dans le portail développeur)
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\s*', '', s)
    s, k = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', '<link rel="stylesheet" href="assets/fonts/fonts.css">', s); assert k == 1, k
    DC = '<script src="lib/discord-sdk.js"></script>\n<script>(function(){try{var s=new DiscordSDK("1579199184031187005");window.__dsdk=s;try{discordPatchUrlMappings([{prefix:"/gs",target:"script.google.com"},{prefix:"/gu",target:"script.googleusercontent.com"},{prefix:"/gc",target:"gc.zgo.at"}]);}catch(e){}s.ready().then(function(){window.__dready=1;}).catch(function(){window.__dready=-1;});}catch(e){window.__dready=-2;}})();</script>\n'
    s = s.replace('<script>window.CONSTANCY_PORTAIL = "dc";</script>', '<script>window.CONSTANCY_PORTAIL = "dc";</script>\n' + DC, 1); assert "lib/discord-sdk.js" in s and "fonts.googleapis" not in s
if por == "gx":  # GamePix (4/12) : leur SDK v3 avant le jeu, cycle manuel · polices servies depuis le zip (aucune requête externe hors leur SDK)
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\s*', '', s)
    s, k = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', '<link rel="stylesheet" href="assets/fonts/fonts.css">', s); assert k == 1, k
    GX = '<script>window.GamePixConfig = { lifecycle: "manual" };</script>\n<script src="https://integration.gamepix.com/sdk/v3/gamepix.sdk.js"></script>\n'
    s = s.replace('<script>window.CONSTANCY_PORTAIL = "gx";</script>', '<script>window.CONSTANCY_PORTAIL = "gx";</script>\n' + GX, 1); assert "integration.gamepix.com/sdk/v3/gamepix.sdk.js" in s and "fonts.googleapis" not in s
if por == "gp":  # V310.206i : GamePush (Yandex Games, VK Play, OK…) · SDK officiel avant </body> (code d'installation du panneau, projet 34578) · polices servies depuis le zip
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\s*', '', s)
    s, k = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', '<link rel="stylesheet" href="assets/fonts/fonts.css">', s); assert k == 1, k
    GPS = '<script>window.onGPInit = function (gp) { window.__gp = gp; try { if (window.__gpInit) window.__gpInit(gp); } catch (e) {} };\n((s,c,o,r,e)=>{var f=0,p=0,t={},a=r.map(()=>new AbortController),l=u=>{t[u]=1;var d=c.createElement(o);d.async=1;d.src=u+e;d.onerror=()=>{d.remove();n()};var g=c.getElementsByTagName(o)[0];g.parentNode.insertBefore(d,g)},n=()=>{var u=r.find(u=>!t[u]);u&&l(u)},j=u=>{if(f)return;f=1;a.forEach(x=>x.abort());u?l(u):n()},q=()=>{++p>=r.length&&j()};r.forEach((u,i)=>s.fetch(u,{method:"HEAD",signal:a[i].signal}).then(x=>x.ok?j(u):q()).catch(q));s.setTimeout(j,5000)})(window,document,"script",atob("aHR0cHM6Ly9ncy5lcG9uZXNoLmNvbS9zZGsvZ2FtZS1zY29yZS5qcyxodHRwczovL3MzLmdhbWVwdXNoLmNvbS9maWxlcy9ncy9zZGsvZ2FtZS1zY29yZS5qcyxodHRwczovL3MzLWV1LmdhbWVwdXNoLmNvbS9zZGsvZ2FtZS1zY29yZS5qcyxodHRwczovL2dhbWVwdXNoLmNvbS9zZGsvZ2FtZS1zY29yZS5qcw==").split(","),"?projectId=34578&publicToken=9hNIPWHR825hv950bs8xJpxUvhORhGXZ&callback=onGPInit");</script>\n'
    i = s.rfind("</body>"); assert i > 0; s = s[:i] + GPS + s[i:]
open(d + "/index.html", "w", encoding="utf-8").write(s)
if os.environ.get("MINI", "1") != "0":  # V310.200 : index.html minifié (−0,2 Mo compressé avant le début du jeu) · MINI=0 pour la version lisible
    import subprocess; env = dict(os.environ); env["NODE_PATH"] = env.get("NODE_PATH", "") + ":/tmp/tz/node_modules:/home/claude/work/node_modules"
    r = subprocess.run(["node", os.path.join(REPO, "tools", "minifie.js"), d + "/index.html", d + "/index.html"], capture_output=True, text=True, env=env); print(r.stdout.strip() or r.stderr.strip()[:200]); assert r.returncode == 0, "minification"
for sub_ in ["assets", "icons"]: shutil.copytree(os.path.join(REPO, sub_), os.path.join(d, sub_))
if por in ("cg", "pg", "y8", "pk", "ng", "dc", "gx", "gp"):  # V310.133 (V310.157 : toutes les plateformes sans e-mail) : textures des modèles et photos allégées (leur outil compte les Mo jusqu'au début du jeu)
    import subprocess; print(subprocess.run([sys.executable, os.path.join(REPO, "tools", "cg_assets.py"), os.path.join(d, "assets")], capture_output=True, text=True, check=True).stdout.strip())
if por in ("gx", "gp"): shutil.copytree(os.path.join(REPO, "tools", "gx_fonts"), os.path.join(d, "assets", "fonts"))
if por == "dc": shutil.copytree(os.path.join(REPO, "tools", "gx_fonts"), os.path.join(d, "assets", "fonts")); shutil.copy(os.path.join(REPO, "tools", "discord-sdk.js"), os.path.join(d, "lib", "discord-sdk.js"))
if por == "pg":  # V310.94 : Playgama Bridge v2.4.4 et son fichier de réglages, à côté d'index.html
    for f_ in ["playgama-bridge.js", "playgama-bridge-config.json"]: shutil.copy(os.path.join(REPO, f_), os.path.join(d, f_))
z = os.path.join(OUT, "Constancy · %s · %s.zip" % (NAMES[por], ver))
if os.path.exists(z): os.remove(z)
n = 0
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(d):
        for f in files:
            p = os.path.join(root, f); zf.write(p, os.path.relpath(p, d)); n += 1
print(z, n, "fichiers", round(os.path.getsize(z) / 1e6, 1), "Mo")
