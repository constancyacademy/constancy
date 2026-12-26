/* ---------- RALENTI · un seul réglage du temps pour le convoyage (PR11) et les cascades (LV1) ----------
   ralGo(secondes réelles, vitesse) : le temps du jeu ralentit en douceur puis revient. Rien n'est dessiné en plus. */
const RAL = { k: 1, t: 0, v: 1, off: /[?&]ralenti=0\b/.test(location.search) };
function ralGo(s, v) { if (RAL.off || G.mode !== "play") return false; RAL.t = s; RAL.v = v; return true; }
function ralDt(dt, n) { if (RAL.t <= 0 && RAL.k === 1) return dt; const e = dt * n; RAL.t -= e; const to = RAL.t > 0 && G.mode === "play" ? RAL.v : 1; RAL.k += (to - RAL.k) * Math.min(1, e * 16); if (to === 1 && RAL.k > 0.985) RAL.k = 1; return dt * RAL.k; }
