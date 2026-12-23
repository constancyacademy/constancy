#!/usr/bin/env python3
# LV1 · Ralenti cinéma (validé par Thomas le 22.12.2026 à 19h49) : Au sommet d'un vol de plus de 1,2 s et pendant un tonneau.
#   Seul le temps change. Au plus une fois toutes les 20 s, réglage « Ralenti : Oui / Non » dans le menu Pause. ?lv1=0 = coupé, ?ralenti=0 = coupé aussi pour le convoyage.
#   À poser après PR11, qui apporte le réglage du temps (tools/missions/ralenti.js).
# usage : python3 tools/patch_missions_lv1.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("LV1", "const LVR =", [
    ("  dt = ralDt(dt, n6); /* ralenti */", "  dt = ralDt(dt, n6); /* ralenti (PR11, LV1) */"),
    ("const h = (foot ? o.h : G.car.h) + (G.lookYaw || 0), back = ", "const h = (foot ? o.h : G.car.h) + (G.lookYaw || 0) + LVR.y /* LV1 */, back = "),
    ("""      <button class="pm-t" id="guideT" type="button">""", """      ${LVR.off ? "" : `<button class="pm-t" id="ralT" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9.5 2.5h5"/></svg><span>${lvrTxt()}</span></button>`}
      <button class="pm-t" id="guideT" type="button">"""),
    ("""  on("sndT", () => { $("soundBtn").click(); const b = $("sndT");""", """  lvrMenu(); /* LV1 */
  on("sndT", () => { $("soundBtn").click(); const b = $("sndT");"""),
], js="lv1.js", tics="try { lvrTick(dt); } catch (e) {}", cles={
    "Ralenti : Oui": ("Slow motion: On", "Zeitlupe: An", "Cámara lenta: Sí", "Câmera lenta: Sim", "Замедление: Вкл."),
    "Ralenti : Non": ("Slow motion: Off", "Zeitlupe: Aus", "Cámara lenta: No", "Câmera lenta: Não", "Замедление: Выкл."),
})
