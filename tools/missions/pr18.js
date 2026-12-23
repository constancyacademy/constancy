/* ---------- PR18 · Écran allégé au début du Jour 1 (Thomas, 23.12.2026) ----------
   Rien n'est retiré du jeu : les éléments sont seulement invisibles, les touches du clavier marchent, chacun revient à son tour. */
const M18 = { off: /[?&]pr18=0\b/.test(location.search), on: false, done: false, t: 0, k: 0, next: 0, still: 0,
  L: [["#mainGoal", "#goals"], ["#clock", "#lvlBadge", "#mult"], ["#feedBtn"], ["#radioBtn", "#photoBtn"], ["#shopBtn", "#viewBtn"], ["#mission .k", "#turboBtn"], ["#exitBtn", "#quitBtn"]] };
function m18Css() { if (document.getElementById("m18css")) return; const st = document.createElement("style"); st.id = "m18css";
  st.textContent = M18.L.map((g, i) => g.map(s => "body.m18-" + i + " " + s).join(",") + "{opacity:0!important;visibility:hidden!important;pointer-events:none!important}" + g.map(s => "body.m18in-" + i + " " + s).join(",") + "{animation:m18in .6s ease-out}").join("") + "@keyframes m18in{from{opacity:0}}"; document.head.appendChild(st); }
function m18Show(i) { const b = document.body.classList; if (!b.contains("m18-" + i)) return; b.remove("m18-" + i); b.add("m18in-" + i); setTimeout(() => b.remove("m18in-" + i), 900); }
function m18Tick(dt) { if (M18.done) return; const last = M18.L.length - 1, exit = "m18-" + last;
  if (!M18.on) { if (M18.off || CREATOR || !P || (P.day || 1) !== 1 || (P.deliveries || 0) >= 2 || (P.cars || []).includes("coupe")) { M18.done = true; return; }
    M18.on = true; m18Css(); M18.L.forEach((g, i) => document.body.classList.add("m18-" + i)); stat("ecran-allege"); }
  M18.t += dt;
  /* à pied, une étape à faire à pied, ou 8 s à l'arrêt : MONTER, SORTIR et ABANDONNER sont là tout de suite */
  M18.still = !G.onFoot && Math.abs(G.car.v || 0) < 1 ? M18.still + dt : 0;
  if (!M18.free && ((G.onFoot && !G.entering) || G.r3Goal || (M18.t > 20 && M18.still > 8))) { M18.free = 1; m18Show(last); }
  if ((P.deliveries || 0) < 2 && M18.t < 240 && (P.day || 1) === 1) { M18.next = M18.t + 1.4; return; } /* au plus 4 minutes de jeu */
  if (M18.t < M18.next) return; M18.next = M18.t + 1.2; m18Show(M18.k++); if (M18.k > last) { M18.done = true; stat("ecran-complet"); } }
