# V310.272 · NOËL À LA DATE (Directeur 14/12 21h15 et Expert 15/12 : « ce qui dépend de la date s'allume seul, jamais avant · test avec une date simulée »)
# · ?date=AAAA-MM-JJTHH:MM:SS : date simulée pour les tests (tout ce qui lit la date de Noël passe par nowD())
# · Marché de Noël au port : visible tout seul à partir du 20/12 (avant : seulement avec ?marche=1)
# · Feux d'artifice de Noël (nuit du 24 au 25/12, de 23h59 à 0h20) et du Nouvel An (31/12 23h59 → 1/1 0h20, avec le compte à rebours 10 … 1 en grand) : bouquet sur toute la ville, partout où l'on est, heure réelle du joueur
# Rien ne change avant ces dates. La neige qui tombe depuis le 1/12 (V310.204, déjà en ligne) n'est pas touchée.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('function xmasDay() { const q = /[?&]noel=(\\d+)/.exec(location.search); if (q) return +q[1]; const d = new Date();',
    'const SIMD = (() => { try { const q = /[?&]date=([0-9T:\\-]+)/.exec(location.search); if (!q) return 0; const t = new Date(q[1]).getTime(); return isFinite(t) ? t - Date.now() : 0; } catch (e) { return 0; } })(); function nowD() { return new Date(Date.now() + SIMD); } /* V310.272 : date simulée pour les tests */\nfunction xmasDay() { const q = /[?&]noel=(\\d+)/.exec(location.search); if (q) return +q[1]; const d = nowD();')
rep('const MKN = { on: /[?&]marche=1\\b/.test(location.search),', 'const MKN = { on: /[?&]marche=1\\b/.test(location.search) || (() => { try { const d = nowD(); return (d.getMonth() === 11 && d.getDate() >= 20) || (d.getMonth() === 0 && d.getDate() <= 6); } catch (e) { return false; } })(), /* V310.272 : seul à partir du 20/12 */')
rep('function updateFireworks(dt) {\n  if (!FW.pts) return;', '''function fwNewYear() { const d = nowD(), m = d.getMonth(), j = d.getDate(), h = d.getHours(), mi = d.getMinutes(), sec = d.getSeconds(); if (m === 11 && (j === 24 || j === 31) && h === 23 && mi === 59) return { k: j === 24 ? "noel" : "an", cd: 60 - sec }; if ((m === 11 && j === 25) || (m === 0 && j === 1)) { if (h === 0 && mi < 20) return { k: m === 11 ? "noel" : "an", cd: 0 }; } return null; } /* V310.272 */
function fwDateTick(dt) { if (!P || !G.started || G.mode === "title") return; const f = fwNewYear(); if (!f) { FW.dk = null; if (FW.bigSet) { FW.bigSet = 0; window.__fwBig = 0; } return; } if (f.cd > 0) { if (f.cd <= 10 && f.k === "an") { const n = Math.ceil(f.cd); if (FW.cdShown !== n) { FW.cdShown = n; try { ldCount(String(n), true); } catch (e) {} } } return; }
  if (FW.dk !== f.k) { FW.dk = f.k; try { ldCount(f.k === "an" ? "BONNE ANNÉE !" : "JOYEUX NOËL !", false); setTimeout(() => { try { ldCount(null); } catch (e) {} }, 3500); } catch (e) {} try { notify("gold", f.k === "an" ? "<b>Bonne année, Constancy City.</b> Le feu d'artifice est pour toi." : "<b>Joyeux Noël, Constancy City.</b> Lève les yeux.", 8); } catch (e) {} try { stat("fw-" + f.k); } catch (e) {} }
  if (!window.__fwBig) FW.bigSet = 1; window.__fwBig = 1; FW.party = Math.max(FW.party || 0, 2); }
function updateFireworks(dt) {
  if (!FW.pts) return; try { fwDateTick(dt); } catch (e) {}''')
open(dst, "w", encoding="utf-8").write(s); print("ok")
