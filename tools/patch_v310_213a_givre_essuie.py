# V310.213a · Noël lot 1, idée 3 : en vue conducteur, de décembre au 6/1, pare-brise givré au démarrage (se dégage en 4 s) et essuie-glaces
# qui balaient la neige (2 passages au démarrage, puis toutes les 9 s tant qu'il neige) · seulement dans l'habitacle dessiné (pas l'avion, pas le char) · stat noel-givre
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "function cockpitTheme() {"
assert s.count(a) == 1
s = s.replace(a, """const XWS = { g: null, fr: null, w: [], t: 0, on: false, f0: 0, sw: 0 };
function xmasCock(dt) { try { if (XM.off || !XM.day || XM.day < 1 || !cockpit) return; if (!XWS.g) { const g = new THREE.Group(); g.position.set(0, -0.69, -1.36); cockpit.add(g); XWS.g = g;
      const fr = document.createElement("div"); fr.id = "xFrost"; fr.style.cssText = "position:fixed;inset:0;pointer-events:none;z-index:2;opacity:0;background:radial-gradient(ellipse 70% 60% at 50% 42%,rgba(225,238,250,.08) 0%,rgba(228,240,252,.42) 62%,rgba(240,248,255,.85) 100%),repeating-radial-gradient(circle at 30% 40%,rgba(255,255,255,.10) 0 2px,rgba(255,255,255,0) 2px 7px)"; document.body.appendChild(fr); XWS.fr = fr;
      const wm = new THREE.MeshBasicMaterial({ color: 0x0a0a0c }); [-0.55, 0.2].forEach(px => { const pv = new THREE.Group(); pv.position.set(px, -0.03, 0); const arm = new THREE.Mesh(new THREE.BoxGeometry(0.008, 0.58, 0.008), wm); arm.position.y = 0.29; pv.add(arm); const bl = new THREE.Mesh(new THREE.BoxGeometry(0.014, 0.54, 0.012), wm); bl.position.set(0.012, 0.32, 0.006); pv.add(bl); pv.rotation.set(-0.5, 0, -1.45); g.add(pv); XWS.w.push(pv); }); }
    if (performance.now() - (XWS.last || 0) > 4000) XWS.on = false; XWS.last = performance.now();
    if (!XWS.on) { XWS.on = true; XWS.f0 = performance.now(); XWS.sw = 2; XWS.t = 0; if (!XWS.st) { XWS.st = 1; stat("noel-givre"); } }
    const age = (performance.now() - XWS.f0) / 1000; { const o = Math.max(0, 0.9 * Math.min(1, (4.5 - age) / 3)); if (Math.abs(o - (XWS.fo || 0)) > 0.02 || (o === 0 && XWS.fo)) { XWS.fo = o; XWS.fr.style.opacity = o.toFixed(2); } if (o > 0) { clearTimeout(XWS.to); XWS.to = setTimeout(() => { XWS.fr.style.opacity = 0; XWS.fo = 0; }, 1500); } }
    const snowing = !!(XM.snow && XM.snow.visible); XWS.t += dt; if (XWS.sw <= 0 && snowing && XWS.t > 9) { XWS.sw = 1; XWS.t = 0; }
    let ph = 0; if (XWS.sw > 0) { XWS.ph = (XWS.ph || 0) + dt / 1.1; if (XWS.ph >= 1) { XWS.ph = 0; XWS.sw--; XWS.t = 0; } ph = Math.sin((XWS.ph || 0) * Math.PI); }
    XWS.w.forEach(pv => { pv.rotation.z = -1.45 + ph * 1.55; }); } catch (e) {} } /* V310.213a */
""" + a)
b = "if (cockpit.visible) { drawGauge(Math.abs(c.v) * 4.2); drawNav(dt);"
assert s.count(b) == 1
s = s.replace(b, b + " xmasCock(dt);")
open(p, "w", encoding="utf-8").write(s); print("213a ok")
