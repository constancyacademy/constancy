# Construit le zip complet d'une plateforme (CrazyGames, Poki, Playgama, Y8…) : python3 tools/mkportail.py index.html <portail> <version>
# Prérequis une fois : cd /tmp && npm pack three@0.128.0 && mkdir -p three128 && tar xzf three-0.128.0.tgz -C three128
# Sortie : /home/claude/work/portails/Constancy · <plateforme> · <version>.zip (index.html à la racine, three.js embarqué, assets/ et icons/ du dépôt)
import sys, os, re, shutil, zipfile
src, por, ver = sys.argv[1], sys.argv[2], sys.argv[3]
NAMES = {"gp": "GamePush", "itch": "itch.io", "ng": "Newgrounds", "gj": "Game Jolt", "y8": "Y8", "cg": "CrazyGames", "pk": "Poki", "pg": "Playgama", "dc": "Discord", "gx": "GamePix", "kg": "Kongregate", "gs": "GameSnacks", "gm": "GameMonetize", "gd": "GameDistribution", "sg": "Silvergames", "gf": "GameFlare", "idev": "iDev.Games"}
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T3 = "/tmp/three128/package"; OUT = os.environ.get("OUT", "/home/claude/work/portails"); os.makedirs(OUT, exist_ok=True)
d = os.path.join(OUT, "build_" + por)
shutil.rmtree(d, ignore_errors=True); os.makedirs(d + "/lib")
s = open(src, encoding="utf-8").read()
# VENTE1 · ce qui n'existe que sur constancy.fr (cases avant de payer, liens obligatoires) part de TOUS les zips, avant le reste
s = re.sub(r"\$\{/\*@SITE\*/[\s\S]*?/\*@FIN-SITE\*/\}", "", s); s = re.sub(r"/\*@SITE\*/[\s\S]*?/\*@SINON:([\s\S]*?):@\*/", lambda m: m.group(1), s)
s = re.sub(r"/\*@SITE-RETOUR\*/[\s\S]*?/\*@FIN-RETOUR\*/", lambda m: open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vente/retour.ancien.js"), encoding="utf-8").read(), s)
assert not re.search(r"payRattrape|@SITE|@SINON|cgv1|retractation|mentions-legales|vente(Liens|Cases|Lier|Ok|Mentions|Pages)", s), "texte de vente de constancy.fr restant"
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
if por in ("cg", "pg", "y8", "pk", "ng", "gx", "dc", "kg", "gs", "gm", "gd", "sg", "gf", "idev"):  # V310.203 : plateformes sans lien = zéro code de paiement dans le zip (GamePix a refusé 2 fois) · chaque bloc /*@ACHAT*/…/*@SANS-ACHAT:<remplaçant>:@*/ posé par tools/patch_sans_achat.py devient son remplaçant · itch, gj et constancy.fr gardent tout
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
    # V310.323.2 (refus GamePix du 15.12, son pendant les pubs) : interrupteur général du son, posé avant tout le reste · contextes audio et balises audio du jeu, jamais les vidéos du SDK
    GXS = """<script>(function(){var R={pub:0,pause:0,son:0},off=0,iv=0,CT=[],ME=[],N=window.AudioContext||window.webkitAudioContext,MP=HTMLMediaElement.prototype,p0=MP.play,z0=MP.pause;
function cut(){return !!(R.pub||R.pause||R.son);}function mien(a){try{if(!(a instanceof HTMLAudioElement))return false;var u=a.currentSrc||a.src;return !u||new URL(u,location.href).origin===location.origin||/^(data|blob):/.test(u);}catch(e){return true;}}
if(N){var r0=N.prototype.resume,s0=N.prototype.suspend;N.prototype.resume=function(){this.__jeu=0;if(cut()&&CT.indexOf(this)>=0)return Promise.resolve();return r0.apply(this,arguments);};N.prototype.suspend=function(){this.__jeu=1;return s0.apply(this,arguments);};
var W=function(o){var c=o?new N(o):new N();CT.push(c);c.addEventListener("statechange",function(){if(cut()&&c.state==="running")s0.call(c).catch(function(){});});if(cut())s0.call(c).catch(function(){});return c;};W.prototype=N.prototype;window.AudioContext=W;if(window.webkitAudioContext)window.webkitAudioContext=W;}
MP.play=function(){if(mien(this)){if(ME.indexOf(this)<0)ME.push(this);if(cut()){this.__gxr=1;return Promise.resolve();}}return p0.apply(this,arguments);};MP.pause=function(){this.__gxr=0;return z0.apply(this,arguments);};
function coupe(){CT.forEach(function(c){if(c.state!=="closed"&&(c.state==="running"||!c.__gxc)){c.__gxc=1;s0.call(c).catch(function(){});}});ME.forEach(function(a){if(!a.paused){a.__gxr=1;z0.call(a);}});}
function rend(){if(cut()||document.hidden)return;CT.forEach(function(c){if(c.__gxc){c.__gxc=0;if(!c.__jeu&&c.state!=="closed")r0.call(c).catch(function(){});}});ME.forEach(function(a){if(a.__gxr){a.__gxr=0;var q=p0.call(a);if(q&&q.catch)q.catch(function(){});}});ME=ME.filter(function(a){return !a.ended;});}
function maj(){if(cut()){if(!off){off=1;iv=setInterval(coupe,100);}coupe();}else if(off){off=0;clearInterval(iv);rend();}}
document.addEventListener("visibilitychange",function(){if(!document.hidden)setTimeout(rend,50);});
window.__gxSon={R:R,coupe:cut,met:function(k,v){R[k]=v?1:0;maj();},etat:function(){return{coupe:cut(),ctx:CT.map(function(c){return c.state;}),jouent:ME.filter(function(a){return !a.paused;}).length};}};})();</script>
"""
    GX = GXS + '<script>window.GamePixConfig = { lifecycle: "manual" };</script>\n<script src="https://integration.gamepix.com/sdk/v3/gamepix.sdk.js"></script>\n'
    s = s.replace('<script>window.CONSTANCY_PORTAIL = "gx";</script>', '<script>window.CONSTANCY_PORTAIL = "gx";</script>\n' + GX, 1); assert "integration.gamepix.com/sdk/v3/gamepix.sdk.js" in s and "fonts.googleapis" not in s
if por == "gp":  # V310.206i : GamePush (Yandex Games, VK Play, OK…) · SDK officiel avant </body> (code d'installation du panneau, projet 34578) · polices servies depuis le zip
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\s*', '', s)
    s, k = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', '<link rel="stylesheet" href="assets/fonts/fonts.css">', s); assert k == 1, k
    GPS = '<script>window.onGPInit = function (gp) { window.__gp = gp; try { if (window.__gpInit) window.__gpInit(gp); } catch (e) {} };\n((s,c,o,r,e)=>{var f=0,p=0,t={},a=r.map(()=>new AbortController),l=u=>{t[u]=1;var d=c.createElement(o);d.async=1;d.src=u+e;d.onerror=()=>{d.remove();n()};var g=c.getElementsByTagName(o)[0];g.parentNode.insertBefore(d,g)},n=()=>{var u=r.find(u=>!t[u]);u&&l(u)},j=u=>{if(f)return;f=1;a.forEach(x=>x.abort());u?l(u):n()},q=()=>{++p>=r.length&&j()};r.forEach((u,i)=>s.fetch(u,{method:"HEAD",signal:a[i].signal}).then(x=>x.ok?j(u):q()).catch(q));s.setTimeout(j,5000)})(window,document,"script",atob("aHR0cHM6Ly9ncy5lcG9uZXNoLmNvbS9zZGsvZ2FtZS1zY29yZS5qcyxodHRwczovL3MzLmdhbWVwdXNoLmNvbS9maWxlcy9ncy9zZGsvZ2FtZS1zY29yZS5qcyxodHRwczovL3MzLWV1LmdhbWVwdXNoLmNvbS9zZGsvZ2FtZS1zY29yZS5qcyxodHRwczovL2dhbWVwdXNoLmNvbS9zZGsvZ2FtZS1zY29yZS5qcw==").split(","),"?projectId=34578&publicToken=9hNIPWHR825hv950bs8xJpxUvhORhGXZ&callback=onGPInit");</script>\n'
    i = s.rfind("</body>"); assert i > 0; s = s[:i] + GPS + s[i:]
if por == "gm":  # V310.248a · GameMonetize : SDK officiel (api.gamemonetize.com/sdk.js) chargé tôt, identifiant du jeu par GM_ID (panneau GameMonetize, après création du jeu)
    GMID = os.environ.get("GM_ID", "GM_GAME_ID")
    GM = """<script>window.SDK_OPTIONS = { gameId: "%s", onEvent: function (a) { try { window.__gmLast = a.name; if (a.name === "SDK_READY") window.__gmReady = 1; if (window.__gmEv) window.__gmEv(a.name); } catch (e) {} } };
(function (a, b, c) { var d = a.getElementsByTagName(b)[0]; a.getElementById(c) || (a = a.createElement(b), a.id = c, a.src = "https://api.gamemonetize.com/sdk.js", d.parentNode.insertBefore(a, d)); })(document, "script", "gamemonetize-sdk");</script>
""" % GMID
    # V310.300.2 (GameMonetize a refusé le 18.12 : aucune requête externe pendant la partie, seul leur SDK) : polices du zip, garde réseau qui ne laisse sortir que *.gamemonetize.com
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\s*', '', s)
    s, k = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', '<link rel="stylesheet" href="assets/fonts/fonts.css">', s); assert k == 1, k
    GMG = """<script>(function(){var loc=function(u){try{var x=new URL(String(u),location.href);return x.origin===location.origin||x.protocol==="data:"||x.protocol==="blob:"||/(^|\\.)gamemonetize\\.(com|co)$/.test(x.hostname);}catch(e){return false;}};
var f=window.fetch;if(f)window.fetch=function(u,o){var url=typeof u==="string"?u:(u&&u.url);if(!loc(url))return Promise.reject(new TypeError("offline"));return f.apply(this,arguments);};
var xo=XMLHttpRequest.prototype.open,xs=XMLHttpRequest.prototype.send;XMLHttpRequest.prototype.open=function(m,u){this.__off=!loc(u);return xo.apply(this,arguments);};XMLHttpRequest.prototype.send=function(){if(this.__off){var me=this;setTimeout(function(){try{me.dispatchEvent(new Event("error"));}catch(e){}},0);return;}return xs.apply(this,arguments);};
try{var sb=navigator.sendBeacon&&navigator.sendBeacon.bind(navigator);navigator.sendBeacon=function(u,d){return loc(u)&&sb?sb(u,d):false;};}catch(e){}var wo=window.open;window.open=function(u){return loc(u)&&wo?wo.apply(window,arguments):null;};
document.addEventListener("click",function(e){var a=e.target&&e.target.closest&&e.target.closest("a[href]");if(a&&!loc(a.getAttribute("href"))){e.preventDefault();e.stopPropagation();}},true);})();</script>
"""
    s = s.replace('<script>window.CONSTANCY_PORTAIL = "gm";</script>', '<script>window.CONSTANCY_PORTAIL = "gm";</script>\n' + GMG + GM, 1); assert "api.gamemonetize.com/sdk.js" in s and "fonts.googleapis" not in s
if por == "gd":  # V310.292 · GameDistribution : SDK officiel (html5.api.gamedistribution.com/main.min.js), identifiant du jeu par GD_ID (tableau de bord développeur GameDistribution, après création du jeu)
    GDID = os.environ.get("GD_ID", "").strip()
    if not re.fullmatch(r"[0-9a-f]{32}", GDID): sys.exit("GD_ID absent ou invalide (32 caractères du tableau de bord GameDistribution) : zip GameDistribution non construit")
    GDS = """<script>window["GD_OPTIONS"] = { gameId: "%s", onEvent: function (a) { try { window.__gmLast = a.name; if (a.name === "SDK_READY") window.__gmReady = 1; if (window.__gmEv) window.__gmEv(a.name); } catch (e) {} } };
(function (d, s, id) { var js, fjs = d.getElementsByTagName(s)[0]; if (d.getElementById(id)) return; js = d.createElement(s); js.id = id; js.src = "https://html5.api.gamedistribution.com/main.min.js"; fjs.parentNode.insertBefore(js, fjs); }(document, "script", "gamedistribution-jssdk"));</script>
""" % GDID
    s = s.replace('<script>window.CONSTANCY_PORTAIL = "gd";</script>', '<script>window.CONSTANCY_PORTAIL = "gd";</script>\n' + GDS, 1); assert "html5.api.gamedistribution.com/main.min.js" in s
if por == "gs":  # V310.223b · GameSnacks (Google) : SDK chargé par leur hôte (window.GameSnacks) · stockage par GameSnacks.storage seulement · aucun appel réseau, aucun lien · polices du zip · chemins en minuscules · jamais « buy » ni « purchase » · game.json
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\s*', '', s)
    s, k = re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', '<link rel="stylesheet" href="assets/fonts/fonts.css">', s); assert k == 1, k
    GSH = """<script>(function(){var GS=function(){return window.GameSnacks;},mem={},mk=function(per){var m={};return{getItem:function(k){k=String(k);if(per){try{var g=GS();if(g&&g.storage){var v=g.storage.getItem(k);if(v!=null)return String(v);}}catch(e){}}return Object.prototype.hasOwnProperty.call(m,k)?m[k]:null;},setItem:function(k,v){k=String(k);v=String(v);m[k]=v;if(per){try{var g=GS();if(g&&g.storage)g.storage.setItem(k,v);}catch(e){}}},removeItem:function(k){k=String(k);delete m[k];if(per){try{var g=GS();if(g&&g.storage)g.storage.removeItem(k);}catch(e){}}},clear:function(){m={};if(per){try{var g=GS();if(g&&g.storage)g.storage.clear();}catch(e){}}},key:function(i){return Object.keys(m)[i]||null;},get length(){return Object.keys(m).length;}};};
try{Object.defineProperty(window,"localStorage",{value:mk(true),configurable:true});}catch(e){}try{Object.defineProperty(window,"sessionStorage",{value:mk(false),configurable:true});}catch(e){}
var loc=function(u){try{var x=new URL(String(u),location.href);return x.origin===location.origin||x.protocol==="data:"||x.protocol==="blob:";}catch(e){return false;}};
var f=window.fetch;if(f)window.fetch=function(u,o){var url=typeof u==="string"?u:(u&&u.url);if(!loc(url))return Promise.reject(new TypeError("offline"));return f.apply(this,arguments);};
var xo=XMLHttpRequest.prototype.open,xs=XMLHttpRequest.prototype.send;XMLHttpRequest.prototype.open=function(m,u){this.__off=!loc(u);return xo.apply(this,arguments);};XMLHttpRequest.prototype.send=function(){if(this.__off){var me=this;setTimeout(function(){try{me.dispatchEvent(new Event("error"));}catch(e){}},0);return;}return xs.apply(this,arguments);};
try{navigator.sendBeacon=function(){return false;};}catch(e){}window.open=function(){return null;};
document.addEventListener("click",function(e){var a=e.target&&e.target.closest&&e.target.closest("a[href]");if(a&&!loc(a.getAttribute("href"))){e.preventDefault();e.stopPropagation();}},true);
var ff=function(){try{var g=GS();if(g&&g.game&&!window.__gsFF){window.__gsFF=1;g.game.firstFrameReady();}}catch(e){}};if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",function(){requestAnimationFrame(ff);});else requestAnimationFrame(ff);})();</script>
"""
    s = s.replace('<script>window.CONSTANCY_PORTAIL = "gs";</script>', '<script>window.CONSTANCY_PORTAIL = "gs";</script>\n' + GSH, 1); assert "__gsFF" in s and "fonts.googleapis" not in s
    for n_ in list(libs):
        if n_ != n_.lower(): os.rename(d + "/lib/" + n_, d + "/lib/" + n_.lower()); s = s.replace('src="lib/' + n_ + '"', 'src="lib/' + n_.lower() + '"')
    BUY = re.compile(r'(?<=[\s"\'>(`])(B|b)(uy|ought|uying)\b(?=[\s"\'<.,!:;?·)`])|\b[Pp]urchas(e[sd]?|ing)\b')
    def nobuy(t): return BUY.sub(lambda m: ({"B": "G", "b": "g", "P": "G", "p": "g"}[m.group(0)[0]] + ({"uy": "et", "ought": "ot", "uying": "etting"}[m.group(2)] if m.group(2) else "et")), t)
    s = nobuy(s)
open(d + "/index.html", "w", encoding="utf-8").write(s)
if os.environ.get("MINI", "1") != "0":  # V310.200 : index.html minifié (−0,2 Mo compressé avant le début du jeu) · MINI=0 pour la version lisible
    import subprocess; env = dict(os.environ); env["NODE_PATH"] = env.get("NODE_PATH", "") + ":/tmp/tz/node_modules:/home/claude/work/node_modules"
    r = subprocess.run(["node", os.path.join(REPO, "tools", "minifie.js"), d + "/index.html", d + "/index.html"], capture_output=True, text=True, env=env); print(r.stdout.strip() or r.stderr.strip()[:200]); assert r.returncode == 0, "minification"
for sub_ in ["assets", "icons"]: shutil.copytree(os.path.join(REPO, sub_), os.path.join(d, sub_))
if por in ("cg", "pg", "y8", "pk", "ng", "dc", "gx", "gp", "gs", "gm", "gd", "sg", "gf", "idev"):  # V310.133 (V310.157 : toutes les plateformes sans e-mail) : textures des modèles et photos allégées (leur outil compte les Mo jusqu'au début du jeu)
    import subprocess; print(subprocess.run([sys.executable, os.path.join(REPO, "tools", "cg_assets.py"), os.path.join(d, "assets")], capture_output=True, text=True, check=True).stdout.strip())
if por in ("gx", "gp", "gs", "gm"): shutil.copytree(os.path.join(REPO, "tools", "gx_fonts"), os.path.join(d, "assets", "fonts"))
if por == "dc": shutil.copytree(os.path.join(REPO, "tools", "gx_fonts"), os.path.join(d, "assets", "fonts")); shutil.copy(os.path.join(REPO, "tools", "discord-sdk.js"), os.path.join(d, "lib", "discord-sdk.js"))
if por == "pg":  # V310.94 : Playgama Bridge v2.4.4 et son fichier de réglages, à côté d'index.html
    for f_ in ["playgama-bridge.js", "playgama-bridge-config.json"]: shutil.copy(os.path.join(REPO, f_), os.path.join(d, f_))
if por == "gs":  # textes traduits sans « buy », images de la vitrine, game.json, contrôles de la plateforme
    import json, glob
    for jf in glob.glob(os.path.join(d, "assets", "i18n", "*.json")):
        t = open(jf, encoding="utf-8").read(); t2 = nobuy(t)
        if t2 != t: open(jf, "w", encoding="utf-8").write(t2)
    for f_ in glob.glob(os.path.join(d, "assets", "fonts", "*")):
        b_ = os.path.basename(f_)
        if b_ != b_.lower(): os.rename(f_, os.path.join(os.path.dirname(f_), b_.lower()))
    shutil.copytree(os.path.join(REPO, "tools", "gs_marketing"), os.path.join(d, "marketing"))
    GJ = {"name": "Constancy", "version": ver.lstrip("V"), "description": "Drive a neon city, deliver orders, chain combos and earn your first supercar. Come back every day: your streak is your score.",
          "genres": ["Racing", "Simulation"], "developer": {"name": "Thoms", "logo": [{"size": {"width": 512, "height": 512}, "src": "marketing/icon-512.jpg"}]},
          "marketingAssets": {"horizontalBanners": [{"size": {"width": 1920, "height": 1080}, "src": "marketing/banner-horizontal.jpg"}], "verticalBanners": [{"size": {"width": 1080, "height": 1920}, "src": "marketing/banner-vertical.jpg"}],
            "screenshots": [{"size": {"width": 1080, "height": 1920}, "src": "marketing/screenshot-%d.jpg" % i} for i in (1, 2, 3)], "gameIcons": [{"size": {"width": 512, "height": 512}, "src": "marketing/icon-512.jpg"}]},
          "entrypoint": "index.html", "files": ["index.html", "lib/**", "assets/**", "icons/**"], "orientation": "Any"}
    assert len(GJ["description"]) <= 150 and 2 <= len(GJ["name"]) <= 25
    json.dump(GJ, open(os.path.join(d, "game.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    bad = []
    for root, _, files in os.walk(d):
        for f in files:
            rp = os.path.relpath(os.path.join(root, f), d)
            if rp != rp.lower() or not re.match(r"^[a-z0-9/._~-]+$", rp): bad.append(rp)
            if os.path.getsize(os.path.join(root, f)) >= 10 * 1024 * 1024: bad.append(rp + " (>= 10 Mio)")
    assert not bad, bad[:10]
    for jf in glob.glob(os.path.join(d, "assets", "i18n", "en.json")) + [d + "/index.html"]:
        t = open(jf, encoding="utf-8").read(); left = re.findall(r'(?<=[\s"\'>(`])[Bb]uy\b(?=[\s"\'<.,!:;?·)`])|\b[Pp]urchase', t); assert not left, (jf, left[:5])
z = os.path.join(OUT, "Constancy · %s · %s.zip" % (NAMES[por], ver))
if os.path.exists(z): os.remove(z)
n = 0
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(d):
        for f in files:
            p = os.path.join(root, f); zf.write(p, os.path.relpath(p, d)); n += 1
print(z, n, "fichiers", round(os.path.getsize(z) / 1e6, 1), "Mo")
