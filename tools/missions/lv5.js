/* ---------- LV5 · LA RÉGULARITÉ QUI SE GAGNE (validée par Thomas le 23.12.2026) ----------
   À chaque palier de la série, un détail de plus sur sa voiture, style seulement, gardé une fois gagné : 2 néon rose sous la caisse · 3 fumée rose · 5 plaque cyan · 7 plaque dorée · 14 fumée dorée · 30 or partout.
   Un objet de la boutique porté reste devant. Le 2e jour, la Constancy City est prêtée 10 minutes, puis elle repart toute seule. P.pret = { t : secondes restantes, old : sa voiture, fin } */
const SR = { off: /[?&]lv5=0\b/.test(location.search), test: +((location.search.match(/[?&]serie=(\d+)/) || [])[1] || 0), T: [2, 3, 5, 7, 14, 30], N: { 2: "Néon rose sous ta voiture", 3: "Fumée de pneus rose", 5: "Plaque cyan", 7: "Plaque dorée", 14: "Fumée de pneus dorée", 30: "Tout en or" }, t: 0, el: null, hud: null, next: 40, u: null, sT: 0 };
function srDays() { return SR.off || !P ? 0 : SR.test || Math.max(P.streakDays || 1, P.bestStreak || 0); }
function srTier() { const n = srDays(); let k = 0; SR.T.forEach(q => { if (n >= q) k = q; }); return k; }
function srCadre() { const k = srTier(); return k >= 7 ? [2.5, 1.5, 0.18] : k >= 5 ? [0.1, 1.7, 2.5] : [2.4, 0.12, 0.85]; }
function srLettre() { return srTier() >= 30 ? [2.7, 1.8, 0.4] : [2.6, 2.1, 2.4]; }
function srSmoke() { const k = srTier(); return k >= 14 ? "or" : k >= 3 ? "serie" : null; }
function srRare() { return PHONE && !(G.codeSmoke || (P && P.smoke)); } /* au téléphone, 4 ou 5 bouffées au plus à l'écran */
/* le néon : 1 nappe douce sous la voiture, sauf si la boutique en a déjà posé une */
function srUnder() { const k = srTier(), own = G.ride && G.ride.kind === "own" && !G.onFoot, car = own ? carMesh : null, on = k >= 2 && car && car.parent && !(P.gadOn && P.gadOn.under) && P.car !== "nacre"; if (!on) { if (SR.u) SR.u.visible = false; return; }
  if (!SR.u) { SR.u = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: underTex(), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); SR.u.rotation.x = -Math.PI / 2; SR.u.renderOrder = 3; SR.u.userData.gShop = "serie"; }
  if (SR.u.parent !== car) { const B = carBox(car); car.add(SR.u); SR.u.scale.set((B.max.x - B.min.x) * 1.9, (B.max.z - B.min.z) * 1.4, 1); SR.u.position.set((B.min.x + B.max.x) / 2, B.min.y + 0.05, (B.min.z + B.max.z) / 2); }
  SR.u.visible = true; SR.u.material.color.setHex(k >= 30 ? 0xffc83d : 0xff3ea5); SR.u.material.opacity = 0.35 + 0.4 * nightK; }
/* le prêt de la Constancy City */
function srDue() { return !SR.off && !!P && !CREATOR && !P.pret && !(P.cars || []).includes("nacre"); }
function srTxt() { return srDue() && (P.streakDays || 1) === 1 ? `<div class="cr">La Constancy City est à toi pendant 10 minutes</div>` : ""; }
function srHold() { return !!SR.el; }
function srOut() { if (SR.el) { SR.el.remove(); SR.el = null; } }
function srOffer() { misCss(); const lane = MSGL.el || document.getElementById("lane"); if (!lane) return; const d = SR.el = document.createElement("button"); d.id = "srGo"; d.type = "button"; d.style.cssText = "display:flex;align-items:center;gap:10px;width:100%;max-width:340px;box-sizing:border-box;padding:9px 13px;border-radius:14px;border:1px solid rgba(255,200,61,.6);background:linear-gradient(180deg,rgba(46,36,16,.95),rgba(16,12,8,.96));color:#f6f3ee;font:500 12.5px/1.3 Inter,system-ui,sans-serif;text-align:left;cursor:pointer;pointer-events:auto";
  d.innerHTML = `<div style="flex:1"><b style="display:block;font-size:13.5px;color:#ffc83d">La Constancy City est à toi</b><span>10 minutes, parce que tu es revenu.</span></div><b style="flex:none;padding:7px 11px;border-radius:10px;background:#ffc83d;color:#17120a">Prendre le volant</b>`;
  d.addEventListener("pointerdown", e => e.stopPropagation()); d.addEventListener("click", e => { e.stopPropagation(); srTake(); }); lane.appendChild(d); SR.t = 12; stat("pret-propose"); try { sfx.ping(); } catch (e) {} }
function srTake() { srOut(); if (!srDue() || G.onFoot || !G.ride || G.ride.kind !== "own") return; P.pret = { t: 600, old: P.car }; P.car = "nacre"; setCar("nacre"); saveNow(); stat("pret-pris"); try { sfx.win(); } catch (e) {} }
function srBack() { const R = P.pret; R.t = 0; R.fin = 1; if (SR.hud) { SR.hud.remove(); SR.hud = null; } if (P.car === "nacre" && !(P.cars || []).includes("nacre")) { P.car = R.old || "citadine"; setCar(P.car); help("<b>Les 10 minutes sont passées.</b> Reviens chaque jour, elle finira par être à toi.", 6); } saveNow(); stat("pret-rendu"); }
function srPret(dt) { const R = P.pret; if (!R || R.fin) return; if ((P.cars || []).includes("nacre") || P.car !== "nacre") { srBack(); return; } const own = G.ride && G.ride.kind === "own" && !G.onFoot && carMesh; if (G.mode === "play") R.t -= dt;
  if (R.t <= 0) { if (own && !G.entering && !CINE.on && (R.t < -60 || (!G.mission && !ACT.on && !(PLX.s > 0)))) srBack(); if (SR.hud) SR.hud.lastChild.textContent = "0:00"; return; }
  if (!SR.hud || !SR.hud.isConnected) { const lane = MSGL.el || document.getElementById("lane"); if (!lane) return; const d = SR.hud = document.createElement("div"); d.id = "srHud"; d.style.cssText = "display:flex;gap:8px;width:max-content;padding:5px 11px;border-radius:10px;border:1px solid rgba(255,200,61,.5);background:rgba(16,12,8,.92);color:#ffc83d;font:700 12px/1.2 Inter,system-ui,sans-serif;pointer-events:none"; d.innerHTML = "<span>Constancy City</span><span></span>"; lane.insertBefore(d, lane.firstChild); }
  const s = Math.ceil(R.t), x = Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); if (SR.hud.lastChild.textContent !== x) SR.hud.lastChild.textContent = x; if ((SR.sT += dt) > 20) { SR.sT = 0; saveNow(); } }
function srTick(dt) { if (SR.off || !P || !G.started) return; srUnder(); srPret(dt); if (SR.el && ((SR.t -= dt) <= 0 || G.onFoot || G.mission || ACT.on)) { srOut(); SR.next = 180; }
  if (G.mode !== "play" || misJ1()) return; if ((SR.next -= dt) > 0) return; SR.next = 1; const k = srTier();
  if (k && (P.srVu || 0) < k && !G.onFoot && !APL.el) { P.srVu = k; saveNow(); stat("serie-palier-" + k); notify("gold", `<b>${k} jours d'affilée</b> · <span>${SR.N[k]}</span>`, 6); SR.next = 12; return; }
  if (srDue() && (srDays() >= 2 || (P.playDates || []).length >= 2) && !SR.el && !APL.el && !lcsHold() && !rdfHold() && misFree() && G.ride.kind === "own" && !(PLX.s > 0)) srOffer(); }
