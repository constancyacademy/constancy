/* ---------- LV3 · RADIO QU'ON REMARQUE (validée par Thomas le 22.12.2026) ----------
   3e station de nuit « Néon FM » (composée pour le jeu, tools/missions/radio_nuit.py), nom de la station 2 s en montant en voiture,
   flash info de 5 s qui annonce une mission puis la lance. La radio reste éteinte tant que le joueur ne l'allume pas : 0 Mo en plus avant. */
const RDF = { off: /[?&]lv3=0\b/.test(location.search), test: /[?&]flash=1\b/.test(location.search), inC: null, el: null, t: 0, ec: 0, fl: 0, k: "", P: { lofi: "radlofi", drive: "raddrive", nuit: "radnuit" },
  F: { fourgon: "Un fourgon blindé vient d'être attaqué au centre.", rouge: "Un blessé attend les secours en pleine rue.", crew: "Le crew cherche un pilote à défier.", panne: "Une conductrice est en panne et attend de l'aide.", paparazzi: "Des paparazzis traquent le livreur dont tout le monde parle." } };
if (!RDF.off) RADIO.list.push({ k: "nuit", name: "Néon FM", url: "assets/radio_nuit.mp3", len: 38.4 });
function rdfSt() { return RADIO.list[RADIO.i] || null; }
function rdfOut() { if (RDF.el) { RDF.el.remove(); RDF.el = null; } }
/* le nom de la station, 2 s, en montant en voiture */
function rdfName(ic, t, s) { rdfOut(); const lane = MSGL.el || document.getElementById("lane"); if (!lane) return; const d = RDF.el = document.createElement("div"); d.id = "radName"; d.style.cssText = "display:flex;align-items:center;gap:9px;width:max-content;max-width:100%;box-sizing:border-box;padding:6px 14px 6px 9px;border-radius:12px;border:1px solid rgba(255,255,255,.16);background:linear-gradient(180deg,rgba(30,26,40,.93),rgba(12,10,18,.95));color:#f6f3ee;font:700 13px/1.25 Inter,system-ui,sans-serif;pointer-events:none"; d.innerHTML = desSvg(ic, 26) + `<div><div>${t}</div>${s ? `<div style="font-weight:500;font-size:11.5px;opacity:.75">${s}</div>` : ""}</div>`; lane.appendChild(d); RDF.t = s ? 3.5 : 2; }
function rdfDuck() { return (RDF.fl || (APL.el && APL.t > 0) || CINE.on) ? 0.3 : 1; } /* elle se baisse seule pendant un appel, un flash ou une cinématique */
function rdfCar() { return G.mode === "play" && G.started && !G.onFoot && !!carMesh && !G.inside && !!G.ride && (G.ride.kind === "own" || !!(RIDES[G.ride.kind] && RIDES[G.ride.kind].car)); }
function rdfHold() { return !!RDF.fl; }
/* le flash : 5 s, puis sa mission. Il prend la place du tirage au sort des missions de la ville, il n'en ajoute pas pendant leur repos */
function rdfFlash() { const k = ["fourgon", "rouge", "crew", "panne", "paparazzi"][ACT.rot % 5], st = rdfSt(); RDF.fl = 1; RDF.ec = 0; stat("radio-flash-" + k); try { sfx.ping(); } catch (e) {} rdfOut();
  aplSay({ img: "data:image/svg+xml," + encodeURIComponent(desSvg(RDF.P[st.k], 52)), nom: "Flash info", txt: RDF.F[k], s: 5, fin: () => { RDF.fl = 0; if (APL.t > 0) { stat("radio-flash-ferme"); return; } if (!misFree()) return; G.crForce = true; try { actStart(k); } catch (e) {} G.crForce = false; } }); }
function rdfTick(dt) { if (RDF.off || !P) return; if (RDF.el && (RDF.t -= dt) <= 0) rdfOut(); const c = rdfCar(), st = rdfSt(), son = SND.ctx && SND.on;
  if (c !== RDF.inC) { const entre = c && RDF.inC === false; RDF.inC = c; if (!c) rdfOut(); else if (entre && !misJ1() && !APL.el) { if (son && st) rdfName(RDF.P[st.k], "♪ " + st.name); else if (son && !P.radio && (P.radVu || 0) < 2 && (P.deliveries || 0) >= 1) { P.radVu = (P.radVu || 0) + 1; rdfName("radnuit", "Radio · 3 stations", "Touche le bouton radio pour écouter."); } } }
  if (!c || !son || !st) return; RDF.ec += dt; if (RDF.test && RDF.ec > 6 && !RDF.done) { RDF.done = 1; RDF.ec = 1e9; }
  if (RDF.ec > 150 && ((P.day || 1) > 1 || RDF.test) && ACT.cool <= 0 && !APL.el && !lcsHold() && !misJ1() && misFree() && !(PLX.s > 0)) rdfFlash(); }
