# V310.322 · • Producteur · Carte : une seule bande fine, plus de vue 2D (demande de Thomas du 23.12.2026 à 17h36)
#   · La vue 2D et son bouton disparaissent : la carte s'ouvre toujours en 3D, même pour un joueur qui avait gardé la 2D en mémoire
#   · Le titre et le grand encadré disparaissent : une bande horizontale d'environ 50 px en bas, « Ma position » · les lieux qui défilent · « Fermer »
#   · Les lieux défilent au doigt, à la molette et en glissant à la souris · toucher le lieu déjà choisi efface la destination
#   · Il ne reste que « Ma position » et « Fermer » (demande du 23.12) : + − ⟲ ⟳ et « Noms » s'en vont partout, la carte s'ouvre sans les noms · doigts, molette et clic droit font le zoom et la rotation · l'aide du haut s'efface après 6 s
#   · m3Close et la caméra après « Fermer » ne sont pas touchés (• Réalisateur) · textes : tous déjà traduits, aucun ajout
#   Coupure : ?carte2=0 rend l'encadré et la vue 2D d'avant. Aucun travail par image.
# usage : python3 tools/patch_producteur_carte.py index.html   · rejouable · ne touche ni GAME_V ni tools/build_all.sh
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "const MAP2_ON" in s:   # déjà posée : une version d'avant (f5931303 ou e896c2a) gardait « Noms » et les boutons du zoom, on les retire
    AV, AP = 'if (TOUCH_DEV()) ["m3in", "m3out", "m3rl", "m3rr"].forEach(k => { $(k).style.display = "none"; }); ', 'tools.style.display = "none"; M3L.on = false; '
    n = s.count(AV); assert n <= 1, n
    if n: s = s.replace(AV + '$("m3nm").classList.add("w"); ', AP).replace(AV, AP).replace("#m3tools #m3nm.w{width:auto;min-width:46px;padding:0 10px;align-self:flex-end}", ""); open(p, "w", encoding="utf-8").write(s); print("carte : « Noms » et boutons retirés")
    else: print("carte : déjà en place")
    sys.exit(0)
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:110]); s = s.replace(a, b)

rep('.bj1{display:inline-block;', '''#screen.map3d:has(.m3v2){padding-bottom:calc(8px + env(safe-area-inset-bottom,0px));padding-left:max(8px,env(safe-area-inset-left,0px));padding-right:max(8px,env(safe-area-inset-right,0px));overflow:hidden}#screen.map3d .m3s.m3v2{flex-direction:row;align-items:center;gap:6px;width:auto;max-width:min(1080px,100%);min-width:0;padding:5px;border-radius:999px;background:linear-gradient(180deg,rgba(26,12,38,.66),rgba(10,6,18,.8));box-shadow:0 1px 0 rgba(255,255,255,.12) inset,0 8px 24px rgba(0,0,0,.45);touch-action:none}
#screen.map3d .m3v2 .btn{flex:none;width:auto;min-width:0;min-height:40px;margin:0;padding:0 14px;border-radius:999px;font-size:12.5px;line-height:1.1;white-space:nowrap}#screen.map3d .m3v2 .m3c{flex:1 1 auto;min-width:0;padding:0 10px;touch-action:pan-x;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12px,#000 calc(100% - 22px),transparent);mask-image:linear-gradient(90deg,transparent,#000 12px,#000 calc(100% - 22px),transparent)}#screen.map3d .m3v2 .chip{min-height:40px;padding:0 13px;white-space:nowrap;touch-action:pan-x;-webkit-user-select:none;user-select:none}
@media (max-width:480px){#screen.map3d .m3v2 .btn{padding:0 11px;font-size:12px}#screen.map3d .m3v2 .m3c{gap:5px}#screen.map3d .m3v2 .chip{padding:0 11px}}#m3hint{transition:opacity .8s}#m3hint.off{opacity:0}
.bj1{display:inline-block;''')

rep('function m3Want() {', '''const MAP2_ON = !/[?&]carte2=0/.test(location.search); /* • Producteur, 23.12 (Thomas : « la vue 2D, je veux qu'on l'enlève… réduire ça en format horizontal ») */
function m3Want() { if (MAP2_ON) return true;''')

a = '''  show(`<div class="m3s"><div class="m3h"><b>Constancy City</b>'''
rep(a, '''  if (MAP2_ON) show(`<div class="m3s m3v2"><button class="btn alt" id="m3me" type="button">Ma position</button><div class="m3c">${chips}</div><button class="btn" id="close" data-focus type="button">Fermer</button></div>`, "map3d"); else
''' + a)
rep('''  const zoom = k => { M3.dW = clamp((M3.dW || M3.d) * k''', '''  if (MAP2_ON) { tools.style.display = "none"; M3L.on = false; setTimeout(() => hint.classList.add("off"), 6000); m3Strip(document.querySelector("#screen .m3c")); }
  const zoom = k => { M3.dW = clamp((M3.dW || M3.d) * k''')
rep('''  document.querySelectorAll("#screen .gpsd").forEach(bt => bt.addEventListener("click", () => { G.gpsDest = bt.dataset.d || null;''',
    '''  document.querySelectorAll("#screen .gpsd").forEach(bt => bt.addEventListener("click", () => { if (MAP2_ON && G.gpsDest === bt.dataset.d) { G.gpsDest = null; G.gpsUser = 0; bt.classList.remove("on"); return; } G.gpsDest = bt.dataset.d || null;''')
rep('function openMap3D() {\n', '''/* la bande des lieux : le lieu choisi est visible à l'ouverture · au doigt elle défile toute seule, à la souris elle suit la molette et le glisser (sans choisir un lieu par erreur) */
function m3Strip(c) { if (!c) return; const on = c.querySelector(".on"); if (on) c.scrollLeft = on.offsetLeft - c.offsetLeft - (c.clientWidth - on.offsetWidth) / 2;
  c.addEventListener("wheel", e => { e.preventDefault(); c.scrollLeft += Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY; }, { passive: false });
  let d = null, mv = 0; c.addEventListener("pointerdown", e => { mv = 0; d = e.pointerType === "mouse" && e.button === 0 ? { x: e.clientX, s: c.scrollLeft } : null; }); c.addEventListener("pointermove", e => { if (!d) return; if (!e.buttons) { d = null; return; } mv = Math.max(mv, Math.abs(e.clientX - d.x)); if (mv > 5) c.scrollLeft = d.s - (e.clientX - d.x); }); c.addEventListener("pointerleave", () => { d = null; }); c.addEventListener("click", e => { d = null; if (mv > 5) { e.stopPropagation(); e.preventDefault(); } mv = 0; }, true); }
function openMap3D() {
''')
open(p, "w", encoding="utf-8").write(s); print("carte : posée")
