/* ---------- LV1 · RALENTI CINÉMA (validé par Thomas le 22.12.2026) ----------
   Au sommet d'un vol de plus de 1,2 s et pendant un tonneau, le temps ralentit une demi-seconde, la caméra tourne un peu, le moteur devient grave.
   Seul le temps change : la conduite et les chronos suivent. Au plus une fois toutes les 20 s. Réglage dans le menu Pause (P.ral). */
const LVR = { off: /[?&]lv1=0\b/.test(location.search), url: RAL.off, cd: 0, y: 0, sd: 1, on: 0, done: 0, n: 0, det: 0 };
function lvrGo() { if (LVR.off || LVR.cd > 0 || CV.on === 2 || G.onFoot || !ralGo(0.5, 0.35)) return false; LVR.cd = 20; LVR.on = 1; LVR.n++; LVR.sd = -LVR.sd; stat("ralenti"); return true; }
/* durée totale du vol, prévue au sommet : le temps déjà passé en l'air et la chute jusqu'au sol devant */
function lvrFlight(c) { let t = 0; for (let i = 0; i < 2; i++) { const d = c.v * t, g = GH(c.x + Math.sin(c.vh == null ? c.h : c.vh) * d, c.z + Math.cos(c.vh == null ? c.h : c.vh) * d), H = Math.max(0, c.jy - (isFinite(g) ? g : 0)); t = (c.jv + Math.sqrt(Math.max(0, c.jv * c.jv + 46 * H))) / 23; } return c.air + t; }
function lvrDetune(k) { const d = k < 1 ? -1500 * (1 - k) : 0; if (d === LVR.det) return; LVR.det = d; const c = SND.ctx; if (!c) return; [SND.engS, SND.eng].forEach(n => { if (n && n.detune) n.detune.setTargetAtTime(d, c.currentTime, 0.04); }); }
function lvrTick(dt) { if (LVR.off || !P) return; RAL.off = LVR.url || P.ral === 0; const c = G.car; if (RAL.k === 1 && LVR.cd > 0) LVR.cd -= dt;
  if (!(c.air > 0)) LVR.done = 0; else if (!LVR.done && c.jv < 3.5 && !G.onFoot && !ROLL.on) { LVR.done = 1; if (lvrFlight(c) > 1.2) lvrGo(); }
  if (ROLL.on && ROLL.t > 0.15 && LVR.rl !== ROLL.cnt) { LVR.rl = ROLL.cnt; lvrGo(); }
  if (LVR.on && RAL.t <= 0 && RAL.k === 1) LVR.on = 0;
  /* la caméra tourne en douceur (temps réel), puis revient */
  const e = Math.min(0.05, dt / Math.max(0.05, RAL.k)), to = LVR.on && RAL.t > 0 && !G.fpv ? 0.62 * LVR.sd : 0; LVR.y += (to - LVR.y) * (1 - Math.exp(-e * (to ? 5 : 2.6))); if (!to && Math.abs(LVR.y) < 0.002) LVR.y = 0;
  lvrDetune(LVR.on ? RAL.k : 1); }
function lvrTxt() { return P.ral === 0 ? "Ralenti : Non" : "Ralenti : Oui"; }
function lvrMenu() { const b = $("ralT"); if (b) b.addEventListener("click", () => { P.ral = P.ral === 0 ? 1 : 0; b.querySelector("span").textContent = trText(lvrTxt()); saveNow(); stat("ralenti-" + (P.ral ? "oui" : "non")); }); }
