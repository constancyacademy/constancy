# V310.264 · Réserve 2 de l'Expert (sauvegarde Joueur8886) : au retour sur un compte, on lit la sauvegarde en ligne AVANT d'envoyer la sienne · si celle en ligne est plus avancée (plus d'argent gagné, plus de livraisons ou un jour de plus), on ne l'écrase jamais : on la reprend (la page repart avec elle, comme à la connexion)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
rep("function cloudPush(force) { // sauvegarde en ligne : au plus une fois par minute\n  if (!VERIFY_URL || !P || !P.email || !P.pwH || navigator.webdriver) return;",
    """function cloudPush(force) { // sauvegarde en ligne : au plus une fois par minute
  if (!VERIFY_URL || !P || !P.email || !P.pwH || navigator.webdriver) return;
  if (G.cloudChk !== 2) { if (G.cloudChk === 1) return; G.cloudChk = 1; /* V310.264 : la 1re fois de la session, on lit d'abord la partie en ligne */
    fetch(VERIFY_URL + "?action=load&email=" + encodeURIComponent(P.email) + "&h=" + P.pwH + "&t=" + Date.now(), { cache: "no-store" }).then(r => r.json()).then(async j => { let d = null; if (j && j.ok && j.data) { try { d = JSON.parse(await unpackSave(j.data)); } catch (e) {} }
      const sc = q => (q.earned || 0) + (q.deliveries || 0) * 500 + ((q.day || 1) - 1) * 5000;
      if (d && typeof d === "object" && P && (sc(d) > sc(P) + 600 || (d.day || 1) > (P.day || 1))) { stat("sauvegarde-serveur-plus-avancee"); d.email = P.email; d.pwH = P.pwH; G.cloudChk = 3; try { localStorage.setItem(SAVE_KEY, JSON.stringify(d)); sessionStorage.setItem("cst-reprise", "1"); } catch (e) {} help("<b>Ta partie la plus avancée est en ligne.</b> On la reprend.", 3); setTimeout(() => location.reload(), 1600); return; }
      G.cloudChk = 2; cloudPush(true); }).catch(() => { G.cloudChk = 2; cloudPush(true); }); return; }""")
# saveNow ne doit plus rien écrire une fois la partie en ligne reprise (la page va repartir)
import re
m=re.search(r'function saveNow\(\) \{', s); assert m
s=s.replace('function saveNow() {', 'function saveNow() { if (G && G.cloudChk === 3) return; /* V310.264 */', 1)
m=re.search(r'GAME_V = "(310\.[\d.]+)"',s); s=s.replace(m.group(0),'GAME_V = "310.264"',1)
open(p,'w').write(s); print("ok")
