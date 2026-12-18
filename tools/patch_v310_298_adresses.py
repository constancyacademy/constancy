# V310.298 · plan adresses e-mail de constancy.fr (Marketeur, Thomas laisse le choix à l'expert, 18.12 10h11)
# 1 · plus de mur avant de jouer : adresse demandée après la 1re livraison payée (« Garde ta partie et tes +5 000 $ »), redemandée à la 3e livraison et après le coffre
# 2 · adresse gardée tout de suite, confirmation qui ne bloque plus, clic du mail = fumée de pneus rose offerte (+2 000 $ inchangé), domaine mal tapé corrigé tout seul
# 6 · code « NOEL » sur constancy.fr : fumée de pneus de Noël tout de suite, gardée seulement avec l'adresse, compté par code
import sys
f = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(f, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)

# 2 · la confirmation ne bloque plus jamais le jeu
rep("function emailBlocked() { return !!(!PORTAL && P && P.email && !P.emailOk && !CREATOR && (!NOSTAT || /[?&]verrou=1/.test(location.search))); }",
    "function emailBlocked() { return false; } /* V310.298 (plan adresses, point 2) : l'adresse est gardée tout de suite, la confirmation ne bloque plus jamais le jeu · le clic dans le mail offre la fumée de pneus rose */")

# 1 · plus de mur après le miroir ni au lancement de la partie
rep("if (!P.email && !navigator.webdriver && !CREATOR && !PORTAL) openEmailGate(mirObjectiveGo, 2); else if (emailBlocked()) openConfirmWait(mirObjectiveGo); else mirObjectiveGo(); }",
    "if (!P.email && !CREATOR && !PORTAL) stat(\"mur-saute\"); mirObjectiveGo(); } /* V310.298 (point 1) : on joue d'abord, l'adresse est demandée après la 1re livraison payée */")
rep("  if (P && !P.email && !G.emailGate && !startPlay._go && !navigator.webdriver && !CREATOR && !PORTAL && !P.dream) { openEmailGate(() => { startPlay._go = true; try { startPlay(); } finally { startPlay._go = false; } }); return; } // sauvegarde obligatoire avant de jouer\n",
    "  /* V310.298 (point 1) : plus de sauvegarde obligatoire avant de jouer */\n")
rep("if (G.newDay && !P.email && !CREATOR && !PORTAL && P.emailLater && (P.emailReask || 0) < 3) { P.emailReask = (P.emailReask || 0) + 1; saveNow(); openEmailGate(next); } else next(); });",
    "next(); }); /* V310.298 (point 1) : plus de carte de l'adresse avant de reprendre la partie (redemandée à la 3e livraison et après le coffre) */")

# 1 · le bon moment : juste après la 1re livraison payée, puis à la 3e (si « Plus tard »)
rep("""  if (PORTAL || P.email || P.dream || DREAM.on || CREATOR || G.emailGate || G.mode !== "play" || G.entering || (G.inside && P.emailAsks) || P.emailLater) return;
  P.playS = (P.playS || 0) + dt; const t = P.playS;
  if (P.emailAsks && t > 30) { openEmailGate(); return; }
  if (t < (P.emailNext || (P.acct ? 14 : 120))) return;
  const still = G.onFoot ? (G.me.speed || G.me.v || 0) < 0.6 : Math.abs((G.car && G.car.v) || 0) < 1;
  G.emailStill = still ? (G.emailStill || 0) + dt : 0;
  const afterMission = G.emailAfterMission && t > G.emailAfterMission;
  if (afterMission || G.emailStill > 2.5 || t > (P.emailNext || (P.acct ? 14 : 120)) + (P.acct ? 4 : 45)) { G.emailAfterMission = 0; openEmailGate(); }
}""",
"""  if (PORTAL || P.email || P.dream || DREAM.on || CREATOR || G.emailGate || G.mode !== "play" || G.entering || G.inside || G.race) { G.emT = 0; return; }
  P.playS = (P.playS || 0) + dt; /* V310.298 (point 1) : demandée juste après la 1re livraison payée, puis à la 3e après « Plus tard » */
  const d = P.deliveries || 0, w = d >= 1 && !P.emA1 ? 1 : d >= 3 && !P.emA3 && P.emailLater ? 3 : 0; if (!w) { G.emT = 0; return; }
  if (!G.emT) G.emT = performance.now(); const el = (performance.now() - G.emT) / 1000, still = G.onFoot ? (G.me.speed || G.me.v || 0) < 0.6 : Math.abs((G.car && G.car.v) || 0) < 2;
  if (el < 4.5 || (!still && el < 14)) return; G.emT = 0; if (w === 1) P.emA1 = 1; else P.emA3 = 1; saveNow(); openEmailGate(null, 0, w === 1 ? "livraison1" : "livraison3"); }
function emailReask(ctx) { /* V310.298 (point 1) : après le coffre, une fois par jour, seulement pour qui a dit « Plus tard » */ try { if (PORTAL || CREATOR || !P || P.email || !P.emailLater || G.emailGate || P.emReDay === todayStr()) return; if (G.mode !== "play" || G.inside) { setTimeout(() => emailReask(ctx), 4000); return; } P.emReDay = todayStr(); saveNow(); openEmailGate(null, 0, ctx); } catch (e) {} }""")

# carte de l'adresse : contexte, « Plus tard », confirmation qui ne bloque plus
rep("""function openEmailGate(after, step) {
  if (step && DREAM.tap""", """function openEmailGate(after, step, ctx) {
  if (step && DREAM.tap""")
rep("""gateMode(); stat("ecran-email-" + P.emailAsks);""", """gateMode(); stat("ecran-email-" + P.emailAsks); if (ctx) stat("ecran-email-" + ctx); G.emCtx = ctx || "";""")
rep("""    <h2 class="egh">Crée ta <em>sauvegarde</em></h2>`}""",
"""    <h2 class="egh">Crée ta <em>sauvegarde</em></h2>`}${ctx ? `<style>#screen .eg .egh{display:none}</style><h2 class="egh2" style="margin:2px 0 10px;font:800 24px/1.15 Inter,sans-serif;color:#fff;text-align:center">${ctx === "code" ? shT("Garde ta <em style=\\"color:#ff6fbf;font-style:normal\\">fumée de Noël</em>", "Keep your <em style=\\"color:#ff6fbf;font-style:normal\\">Christmas smoke</em>") : shT("Garde ta <em style=\\"color:#ff6fbf;font-style:normal\\">partie</em> et tes +5\\u202f000\\u202f$", "Keep your <em style=\\"color:#ff6fbf;font-style:normal\\">game</em> and your +$5,000")}</h2>` : ""}""")
rep("""    <p class="egmail" style="margin:-2px 0 8px;text-align:center;font:700 13.5px/1.35 Inter,sans-serif;color:#ffd9ec">On t'envoie un e-mail : confirme-le pour jouer.</p>""",
"""    <p class="egmail" style="margin:-2px 0 8px;text-align:center;font:700 13.5px/1.35 Inter,sans-serif;color:#ffd9ec">${shT("Tu continues à jouer tout de suite. Confirme l'e-mail reçu : une fumée de pneus rose t'attend.", "Keep playing right away. Confirm the e-mail you get: a pink tyre smoke is waiting for you.")}</p>""")
rep("""    <button id="emForgot" type="button" class="egalt">J'ai déjà un compte · <b>Me connecter</b></button></div>`, "mail");""",
"""    <button id="emForgot" type="button" class="egalt">J'ai déjà un compte · <b>Me connecter</b></button>${ctx || !step ? `<button id="emLater" type="button" class="eglink" style="display:block;margin:6px auto 0;opacity:.75">${shT("Plus tard", "Later")}</button>` : ""}</div>`, "mail");""")
# point 2 : domaine mal tapé corrigé tout seul avant l'envoi
rep("""  const inp = $("em"), go = () => { const v = emClean(inp.value); if (v !== inp.value) inp.value = v;""",
"""  const inp = $("em"), go = () => { let v = emClean(inp.value); { const p = v.split("@"); if (p.length === 2 && p[1]) { const fx = EM_FIX[p[1]] || emNear(p[1]); if (fx && fx !== p[1]) { v = p[0] + "@" + fx; chk.innerHTML = '<span style="color:#5ef0a0">✓ ' + v + "</span>"; okMail = true; try { stat("mail-correction-auto"); } catch (e) {} } } } /* V310.298 (point 2) : gmial.com → gmail.com, corrigé avant l'envoi */ if (v !== inp.value) inp.value = v;""")
rep("""if (!P.emailBonus) { P.emailBonus = 1; addCash(EMAIL_BONUS, true); } saveNow(); stat("email-ok");""",
"""if (!P.emailBonus) { P.emailBonus = 1; addCash(EMAIL_BONUS, true); } if (G.emCtx) stat("email-ok-" + G.emCtx); if (G.codeSmoke) { smokeKeep(G.codeSmoke); stat("code-" + G.codeSmoke + "-garde"); } saveNow(); stat("email-ok");""")
rep("""notify("gold", "<b>Sauvegarde créée ✓ · +" + fmtSp(EMAIL_BONUS) + "\u202f$.</b>", 4);""",
"""help(shT("<b>Partie gardée ✓ · +" + fmtSp(EMAIL_BONUS) + " $.</b>" + (G.codeSmoke ? " Ta fumée de Noël est à toi." : " Confirme l'e-mail reçu : fumée de pneus rose offerte."), "<b>Game saved ✓ · +$" + fmt(EMAIL_BONUS) + ".</b>" + (G.codeSmoke ? " Your Christmas smoke is yours." : " Confirm the e-mail you get: free pink tyre smoke.")), 6); /* V310.298 : help() (jamais mis en attente) */""")
rep("""  on("emLater", () => { P.emailLater = (P.emailLater || 0) + 1; P.saveAt = G.saveAt = P.saveAt || Date.now(); saveNow(); stat("email-plus-tard");""",
"""  on("emLater", () => { P.emailLater = (P.emailLater || 0) + 1; P.saveAt = G.saveAt = P.saveAt || Date.now(); saveNow(); stat("email-plus-tard"); if (G.emCtx) stat("email-plus-tard-" + G.emCtx);""")

# 2 · récompense du clic dans le mail : fumée de pneus rose
rep("""function confirmReward() { if (!P || !P.emailOk || P.confirmBonus) return; P.confirmBonus = 1; addCash(CONFIRM_BONUS, true); saveNow(); stat("bonus-confirmation"); try { celebrate(3); } catch (e) {} notify("gold", `<b>Adresse confirmée ✓</b> · <b style="color:var(--cash)">+${fmtSp(CONFIRM_BONUS)}\\u202f$</b>.`, 3.2); }""",
"""function confirmReward() { if (!P || !P.emailOk || P.confirmBonus) return; P.confirmBonus = 1; addCash(CONFIRM_BONUS, true); smokeKeep("rose"); saveNow(); stat("bonus-confirmation"); try { celebrate(3); } catch (e) {} try { smokeBurst("rose"); } catch (e) {} help(shT(`<b>Adresse confirmée ✓</b> · <b style="color:var(--cash)">+${fmtSp(CONFIRM_BONUS)}\\u202f$</b> et la <b>fumée de pneus rose</b> · freine fort pour la voir.`, `<b>Address confirmed ✓</b> · <b style="color:var(--cash)">+$${fmt(CONFIRM_BONUS)}</b> and the <b>pink tyre smoke</b> · brake hard to see it.`), 6); }""")
rep("""notify("gold", "📩 Confirme ton adresse dans l'e-mail <b>« Confirme ton adresse · Constancy »</b> : <b style=\\"color:var(--cash)\\">+$" + fmt(CONFIRM_BONUS) + "</b> et le badge ✓.", 7);""",
"""notify("gold", shT("📩 Confirme ton adresse dans l'e-mail <b>« Confirme ton adresse · Constancy »</b> : <b style=\\"color:var(--cash)\\">+$" + fmt(CONFIRM_BONUS) + "</b> et la fumée de pneus rose.", "📩 Confirm your address in the e-mail <b>“Confirm your address · Constancy”</b>: <b style=\\"color:var(--cash)\\">+$" + fmt(CONFIRM_BONUS) + "</b> and the pink tyre smoke."), 7);""")
rep("""!P.emailOk ? `<button class="tlink" id="confM" type="button" style="display:block;margin:4px auto 0">📩 Confirme ton adresse : +$${fmt(CONFIRM_BONUS)} et le badge ✓</button>` : ""}""",
"""!P.emailOk ? `<button class="tlink" id="confM" type="button" style="display:block;margin:4px auto 0">${shT("📩 Confirme ton adresse : +$" + fmt(CONFIRM_BONUS) + " et la fumée de pneus rose", "📩 Confirm your address: +$" + fmt(CONFIRM_BONUS) + " and the pink tyre smoke")}</button>` : ""}${!PORTAL && !DOOR ? `<button class="tlink" id="codeM" type="button" style="display:block;margin:4px auto 0">${shT("🎁 J'ai un code", "🎁 I have a code")}</button>` : ""}""")
rep("""if (e.target && e.target.id === "saveM") { P.emailLater = 0; G.emailGate = false; if (emailBlocked()) openConfirmWait(); else openEmailGate(); } });""",
"""if (e.target && e.target.id === "saveM") { P.emailLater = 0; G.emailGate = false; if (emailBlocked()) openConfirmWait(); else openEmailGate(); } if (e.target && e.target.id === "codeM") openCodeCard(); });""")

# re-demande après le coffre
rep("""setTimeout(() => { d.classList.remove("in"); setTimeout(() => d.remove(), 700); }, 9500); } /* V310.204 : 3 s de plus */""",
"""setTimeout(() => { d.classList.remove("in"); setTimeout(() => d.remove(), 700); }, 9500); setTimeout(() => emailReask("coffre"), 10500); } /* V310.204 : 3 s de plus */""")
rep("""stat("coffre-j2-ouvert"); stat("j2-coffre-ouvert"); saveNow();""", """stat("coffre-j2-ouvert"); stat("j2-coffre-ouvert"); saveNow(); setTimeout(() => emailReask("coffre"), 4500);""")

rep("""const verify = async () => { const v = emClean($("em").value), n = ++chkN;""", """const verify = async () => { if (!$("em")) return; const v = emClean($("em").value), n = ++chkN; /* V310.298 : plus d'erreur si la carte est déjà fermée */""")
# 6 · code cadeau + fumée de pneus
rep("// profondeur d'eau sous la voiture (0 = sable sec, 1 = l'eau atteint le moteur)",
"""/* V310.298 · fumée de pneus offerte : rose (adresse confirmée) · Noël rouge et blanche (code NOEL) · quand la voiture dérape, freine fort ou patine */
const TSMK = { pool: [], i: 0 }, GIFT_CODES = { NOEL: "noel" };
function smokeKind() { return (G.codeSmoke) || (P && P.smoke) || null; }
function smokeKeep(k) { if (!P) return; P.smokes = P.smokes || []; if (!P.smokes.includes(k)) P.smokes.push(k); P.smoke = k; }
function smokePuff(x, y, z, kind, big) { if (!TSMK.tex) { const c = document.createElement("canvas"); c.width = c.height = 64; const g = c.getContext("2d"), gr = g.createRadialGradient(32, 32, 2, 32, 32, 31); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(0.5, "rgba(255,255,255,.55)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); TSMK.tex = new THREE.CanvasTexture(c); }
  const N = PHONE ? 26 : 44; let s = TSMK.pool[TSMK.i]; if (!s) { s = new THREE.Sprite(new THREE.SpriteMaterial({ map: TSMK.tex, transparent: true, depthWrite: false, opacity: 0 })); s.renderOrder = 4; scene.add(s); TSMK.pool[TSMK.i] = s; } TSMK.i = (TSMK.i + 1) % N;
  s.material.color.setHex(kind === "noel" ? (Math.random() < 0.68 ? 0xff1430 : 0xfff4f4) : 0xff4fae); s.position.set(x, y, z); s.userData.sm = { age: 0, L: 1.0 + Math.random() * 0.7, s0: big ? 1.5 : 0.85, vx: (Math.random() - 0.5) * 1.1, vy: 0.45 + Math.random() * 0.7, vz: (Math.random() - 0.5) * 1.1 }; s.visible = true; }
function smokeTick(dt) { for (const s of TSMK.pool) { const u = s.userData.sm; if (!s.visible || !u) continue; u.age += dt; if (u.age >= u.L) { s.visible = false; continue; } const k = u.age / u.L; s.position.x += u.vx * dt; s.position.y += u.vy * dt; s.position.z += u.vz * dt; const sc = u.s0 * (1 + 2.4 * k); s.scale.set(sc, sc, 1); s.material.opacity = 0.8 * (1 - k) * Math.min(1, u.age * 8); } }
function smokeBurst(kind) { const o = target(); if (!o) return; const y = (G.onFoot ? 0 : (carMesh ? carMesh.position.y : 0)) + 0.4; for (let q = 0; q < (PHONE ? 16 : 26); q++) { const a = q / 8 * Math.PI, r = 1.6 + Math.random() * 1.2; smokePuff(o.x + Math.cos(a) * r, y + Math.random() * 0.6, o.z + Math.sin(a) * r, kind, true); } }
function openCodeCard() { stat("code-carte-vue"); setMode("menu"); show(`<div class="panel eg"><div class="kicker avk"><i></i>${shT("Code cadeau", "Gift code")}</div><h2 class="egh">${shT("Entre ton <em>code</em>", "Enter your <em>code</em>")}</h2>
    <div class="egf"><input id="gcIn" class="eginp" type="text" maxlength="16" autocapitalize="characters" autocomplete="off" spellcheck="false" placeholder="NOEL" data-focus style="text-transform:uppercase;text-align:center;letter-spacing:.12em"></div><div id="gcErr" class="note" style="color:#ff6b8a;min-height:16px;margin:0"></div>
    <button class="btn egbtn" id="gcGo" type="button">${shT("Valider", "Redeem")}</button><button id="gcBack" type="button" class="eglink" style="display:block;margin:8px auto 0">${shT("Retour", "Back")}</button></div>`, "mail");
  const go = () => { const r = applyCode($("gcIn").value); if (r === "bad") { $("gcErr").textContent = shT("Ce code n'existe pas.", "This code doesn't exist."); stat("code-inconnu"); return; } resume(); setTimeout(() => codeAfter(r), 400); };
  on("gcGo", go); $("gcIn").addEventListener("keydown", e => { if (e.key === "Enter") go(); }); on("gcBack", () => openMenu()); }
function applyCode(v) { const c = String(v || "").normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").replace(/[^A-Za-z0-9]/g, "").toUpperCase(), k = GIFT_CODES[c]; if (!k) return "bad"; stat("code-" + k); if (P && P.email) { smokeKeep(k); saveNow(); return "kept"; } G.codeSmoke = k; return "temp"; }
function codeAfter(r) { const k = smokeKind(); try { smokeBurst(k); celebrate(2); } catch (e) {}
  if (r === "kept") { help(shT("🎁 <b>Fumée de pneus de Noël</b> débloquée et gardée ✓ · freine fort pour la voir.", "🎁 <b>Christmas tyre smoke</b> unlocked and saved ✓ · brake hard to see it."), 6); return; }
  help(shT("🎁 <b>Fumée de pneus de Noël</b> débloquée · freine fort pour la voir. Pour la garder, garde ta partie.", "🎁 <b>Christmas tyre smoke</b> unlocked · brake hard to see it. Save your game to keep it."), 6); setTimeout(() => { if (P && !P.email && G.mode === "play" && !G.emailGate) openEmailGate(null, 0, "code"); }, 9000); }
// profondeur d'eau sous la voiture (0 = sable sec, 1 = l'eau atteint le moteur)""")
rep("""  if (SKID.k < 0.25 && !offT) { SKID.last = null; return; }
  const INS = SKID.k < 0.25""", """  { const sk = SKID.k > 0.3 && !boatT ? smokeKind() : null; if (sk && Math.random() < (PHONE ? 0.45 : 0.7)) { const fx0 = Math.sin(c.h), fz0 = Math.cos(c.h), y0 = (carMesh ? carMesh.position.y : 0) + 0.3, o = Math.random() < 0.5 ? -0.8 : 0.8; smokePuff(c.x - fx0 * 1.5 + fz0 * o, y0, c.z - fz0 * 1.5 - fx0 * o, sk, false); } } /* V310.298 : fumée de pneus offerte */
  if (SKID.k < 0.25 && !offT) { SKID.last = null; return; }
  const INS = SKID.k < 0.25""")
rep("updateRoads(dt); updateGrass(dt); updatePOI(dt);", "updateRoads(dt); updateGrass(dt); try { smokeTick(dt); } catch (e) {} updatePOI(dt);")
# code dans le lien (constancy.fr/?code=NOEL), appliqué à l'entrée en jeu
rep("""  /* V310.298 (point 1) : plus de sauvegarde obligatoire avant de jouer */\n""",
"""  /* V310.298 (point 1) : plus de sauvegarde obligatoire avant de jouer */
  if (!PORTAL && !CREATOR && !G.codeUrl) { G.codeUrl = 1; try { const cq = (location.search.match(/[?&]code=([^&#]+)/) || [])[1]; if (cq) { const r = applyCode(decodeURIComponent(cq)); if (r !== "bad") { stat("code-lien"); setTimeout(() => codeAfter(r), 6000); } } } catch (e) {} } /* V310.298 (point 6) : constancy.fr/?code=NOEL */\n""")
open(f, 'w', encoding='utf8').write(s)
print('ok')
