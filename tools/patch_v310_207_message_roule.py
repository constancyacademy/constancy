#!/usr/bin/env python3
"""V310.207 · LE MESSAGE EN ROULANT (file de l'Expert jeu du 7/12 19h07, tâche 2 · plateformes seulement)
Sur les plateformes, après la 1re livraison : plus de sortie de voiture forcée, de fondu, de téléportation,
d'horloge à 21h30 ni de vol du drone. Le message de Thoms passe au talkie pendant que le joueur roule
(« Bravo » + lignes 1, 4 et 7, environ 15 s, « Passer » dès 1 s). La 2e livraison démarre tout de suite,
la carte « Make it yours » descend en haut, compacte (3 looks, « Later »), 8 s, sans bloquer la conduite.
Le taxi passe après la 2e livraison. constancy.fr garde la cinématique complète (mode histoire).
Usage : python3 tools/patch_v310_207_message_roule.py index.html
"""
import json, sys, pathlib

p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
s = p.read_text(encoding="utf-8")

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:90])
    s = s.replace(old, new)

# 1) proloAfterM1 : sur les plateformes, le message part en roulant
rep('P.proloM1 = 1; saveNow(); G.proloWait = performance.now(); /* V310.191 : le message passe avant tout le reste */',
    'P.proloM1 = 1; saveNow(); if (PORTAL) { msgRoule(); return; } /* V310.207 : sur les plateformes, le message passe au talkie en roulant */ G.proloWait = performance.now(); /* V310.191 : le message passe avant tout le reste */')

# 2) le message au talkie
MR = r'''
/* V310.207 · LE MESSAGE EN ROULANT (Expert jeu, 7/12 19h20 · CrazyGames : −34 % pendant le message, −70 % entre la carte et la 2e livraison) : sur les plateformes, le joueur garde le volant · portrait de Thoms en haut, sous-titre sur 2 lignes, voix radio · « Bravo » + lignes 1, 4 et 7 · « Passer » dès 1 s · la 2e livraison est déjà lancée pendant le message */
const MR = { on: false, src: null, k: 0, skip: false, t0: 0 };
function mrCard() { const d = tkCard(); d.classList.remove("radio"); document.body.classList.remove("tkradio"); d.classList.add("roule"); if (!d.querySelector(".tkp")) { const pp = document.createElement("i"); pp.className = "tkp"; pp.textContent = "T"; d.insertBefore(pp, d.firstChild); } if (!d.querySelector(".tkskip")) { const b = document.createElement("button"); b.type = "button"; b.className = "tkskip"; b.textContent = "Passer"; b.addEventListener("pointerdown", e => { e.stopPropagation(); }); b.addEventListener("click", e => { e.stopPropagation(); mrSkip(); }); d.appendChild(b); } return d; }
function mrLine(txt, o, dur0, cb) { const d = mrCard(); d.querySelector("span").textContent = txt; d.classList.add("on"); document.body.classList.add("tkon"); TALKIE.hideT = 60; const k = ++MR.k, t0 = performance.now(); let done = false;
  const fin = dur => { if (done || k !== MR.k) return; done = true; const el = (performance.now() - t0) / 1000, w = dur ? dur : Math.max(0.2, dur0 - el); MR.tm = setTimeout(() => { if (k === MR.k) cb(); }, (w + 0.45) * 1000); };
  const c = SND.ctx; if (!c || SND.on === false || !o || o.bad) { fin(null); return; } /* voix chargée d'avance (mrPre) : elle part tout de suite, sinon 1,2 s d'attente au plus, puis le sous-titre seul */
  const play = () => { if (k !== MR.k || MR.skip || done) return; try { if (c.state === "suspended") c.resume(); const s = c.createBufferSource(), g = c.createGain(), bp = c.createBiquadFilter(); s.buffer = o.buf; bp.type = "bandpass"; bp.frequency.value = 1700; bp.Q.value = 0.55; g.gain.value = 1.45; s.connect(bp); bp.connect(g); g.connect(c.destination); s.start(); MR.src = s; fin(o.buf.duration); } catch (e) { fin(null); } };
  if (o.buf) { play(); return; } let n = 0; const iv = setInterval(() => { if (o.buf) { clearInterval(iv); play(); } else if (++n >= 12 || o.bad || k !== MR.k) { clearInterval(iv); fin(null); } }, 100); }
function msgRoule() { if (MR.on || !P) return; try { MR.v = ["assets/voix/bravo_mission1.mp3", "assets/voix/prologue_1.mp3", "assets/voix/prologue_4.mp3", "assets/voix/prologue_7.mp3"].map(wClip); } catch (e) { MR.v = [null, null, null, null]; } MR.on = true; MR.skip = false; G.msgOn = 1; G.msgR = 1; let n = 0;
  const go = () => { if (!P) { MR.on = false; G.msgOn = 0; return; } if ((G.mode !== "play" || G.inside || G.entering || document.getElementById("guide")) && ++n < 40) { setTimeout(go, 700); return; }
    stat("prologue-apres-mission"); stat("msg-roule"); P.prologue = true; P.talkie = 1; saveNow(); TALKIE.t = 9999; MR.t0 = performance.now(); talkieCrackle(0.4);
    const V = MR.v, L = [["Bravo pour ta première mission.", V[0], 2.8], [CINE_LINES[0][2], V[1], CINE_LINES[0][1] - CINE_LINES[0][0]], [CINE_LINES[3][2], V[2], CINE_LINES[3][1] - CINE_LINES[3][0]], [CINE_LINES[6][2], V[3], CINE_LINES[6][1] - CINE_LINES[6][0]]];
    const d = mrCard(); d.classList.remove("sk"); setTimeout(() => { if (MR.on) d.classList.add("sk"); }, 1000); let i = 0;
    const next = () => { if (MR.skip) return; if (i >= L.length) { mrEnd(); return; } const [t, u, du] = L[i++]; if (i === 1) stat("bravo-voix"); mrLine(t, u, du, next); };
    next(); };
  setTimeout(go, 900); }
function mrSkip() { if (!MR.on || MR.skip) return; MR.skip = true; MR.k++; clearTimeout(MR.tm); try { if (MR.src) MR.src.stop(); } catch (e) {} stat("msg-roule-passe"); mrEnd(); }
function mrEnd() { if (!MR.on) return; MR.on = false; G.msgOn = 0; MR.src = null; stat("prologue-fin"); if ((PORTAL === "pg" || PORTAL === "gp") && !CREATOR) pgInter.want = { t: performance.now() }; talkieCrackle(0.18);
  const d = TALKIE.card; if (d) d.classList.remove("sk"); TALKIE.hideT = 1.2; TALKIE.t = 70; setTimeout(() => { const c = TALKIE.card; if (c && !MR.on) c.classList.remove("roule"); }, 1800);
  setTimeout(() => { if (G.mode === "play") notify("gold", "<b>Thoms t'a laissé son talkie-walkie.</b> Garde-le sur toi. Il te parlera de temps en temps.", 6); }, 2600); }
'''
rep('const PRADIO = { on: false };', 'const PRADIO = { on: false };' + MR)

# 3) la carte du look attend la fin du message, puis descend en haut, compacte
rep('const busy = CINE.on || (G.proloWait && performance.now() - G.proloWait < 20000) ||',
    'const busy = CINE.on || G.msgOn || (G.proloWait && performance.now() - G.proloWait < 20000) ||')
rep('stat("portail-avatar-vu"); const looks = []; for (let i = 0; i < 4; i++) {',
    'stat("portail-avatar-vu"); const CMP = !!G.msgR; /* V310.207 : carte compacte en haut, 3 looks, 8 s, en roulant */ const looks = []; for (let i = 0; i < (CMP ? 3 : 4); i++) {')
rep('''const pic = (L, i) => { let src = ""; try { src = snapshot(''',
    '''const pic = (L, i) => { if (CMP) return `<button type="button" data-lk="${i}" style="flex:1;min-width:0;height:92px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.16);border-radius:12px;padding:2px;cursor:pointer"><span style="display:block;color:#fff;font-size:11px;opacity:.6;padding-top:36px">Look ${i + 1}</span></button>`; let src = ""; try { src = snapshot(''')
rep('''d.innerHTML = `<div style="font:800 18px Inter,system-ui,sans-serif">Make it yours</div>''',
    '''if (CMP) d.style.cssText = "position:fixed;left:50%;top:calc(8px + env(safe-area-inset-top));transform:translateX(-50%);z-index:99970;width:min(330px,calc(100vw - 24px));background:rgba(12,6,28,.9);border:1px solid rgba(255,255,255,.18);border-radius:16px;padding:8px 10px 6px;color:#fff;font-family:Inter,system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.45);text-align:center"; d.innerHTML = CMP ? `<div style="display:flex;align-items:baseline;justify-content:space-between;gap:8px;margin-bottom:6px"><span style="font:800 14px Inter,system-ui,sans-serif">Make it yours</span><button type="button" data-lk="x" style="background:none;border:0;color:rgba(255,255,255,.75);font:600 12px Inter,system-ui,sans-serif;cursor:pointer;padding:2px 4px">Later</button></div><div style="display:flex;gap:6px">${looks.map(pic).join("")}</div>` : `<div style="font:800 18px Inter,system-ui,sans-serif">Make it yours</div>''')
rep('''bar.style.cssText = "height:3px;margin:8px auto 0;width:100%;background:#ff2d95;border-radius:2px;transition:width 12s linear";''',
    '''bar.style.cssText = "height:3px;margin:" + (CMP ? 6 : 8) + "px auto 0;width:100%;background:#ff2d95;border-radius:2px;transition:width " + (CMP ? 8 : 12) + "s linear";''')
rep('''setTimeout(() => { if (d.isConnected && !d.dataset.t) { stat("portail-avatar-ignore"); d.style.transition = "opacity .4s"; d.style.opacity = "0"; setTimeout(() => d.remove(), 420); } }, 12000);''',
    '''setTimeout(() => { if (d.isConnected && !d.dataset.t) { stat("portail-avatar-ignore"); d.style.transition = "opacity .4s"; d.style.opacity = "0"; setTimeout(() => d.remove(), 420); } }, CMP ? 8000 : 12000); if (CMP) { const fill = i => { if (!d.isConnected || i >= looks.length) return; const L = looks[i], b = d.querySelector(`[data-lk="${i}"]`); let src = ""; try { src = snapshot("lk-" + i + "-" + JSON.stringify(L), () => { const h = makeHuman(lookHuman(L)); const g = new THREE.Group(); g.add(h); return g; }, 110, 140, 0.9); } catch (e) {} if (b && src) b.innerHTML = `<img src="${src}" style="height:84px;max-width:100%;display:block;margin:0 auto;border-radius:9px">`; setTimeout(() => fill(i + 1), 160); }; setTimeout(() => fill(0), 120); } /* V310.207 : vignettes une par une, jamais un bloc en roulant */''')

# 3b) la carte compacte ne retient plus rien : ni la suite du Jour 1, ni les livraisons
rep('P.lookCard = 1; saveNow(); G.lookWait = 1;', 'P.lookCard = 1; saveNow(); G.lookWait = G.msgR ? 0 : 1; /* V310.207 : en roulant, rien n\'attend la carte */')
rep('document.querySelector(".chestc, #lookCard")', 'document.querySelector(".chestc, #lookCard:not(.cmp)")')
rep('if (document.querySelector("#guide,#lookCard,.chestc,#pkTitle,#plLoad,#r3Ban,#txBar', 'if (document.querySelector("#guide,#lookCard:not(.cmp),.chestc,#pkTitle,#plLoad,#r3Ban,#txBar')
rep('d.id = "lookCard"; d.style.cssText', 'd.id = "lookCard"; if (CMP) d.className = "cmp"; d.style.cssText')

# 4) la 2e livraison démarre tout de suite, le taxi passe après
rep('if (n === 0 && (G.lookWait || document.getElementById("lookCard"))) { G.j1Arm = performance.now() - 2500; return true; }',
    'if (n === 0 && !G.msgR && (G.lookWait || document.getElementById("lookCard"))) { G.j1Arm = performance.now() - 2500; return true; } /* V310.207 : en roulant, la carte ne retient plus la 2e livraison */')
rep('if (n === 0 && !G.j1TxDone && !(P.tx && P.tx.day === P.day)) {',
    'if (n === (G.msgR ? (MR.on ? -1 : 1) : 0) && !G.j1TxDone && !(P.tx && P.tx.day === P.day)) { /* V310.207 : le taxi après la 2e livraison, jamais pendant le message */')
rep('G.j1TxTry = (G.j1TxTry || 0) + 1; if (G.j1TxTry < 20)', 'G.j1TxTry = (G.j1TxTry || 0) + 1; if (G.j1TxTry < (G.msgR ? 6 : 20))')

# 5) style du talkie en roulant
CSS = '#talkie .tkp{display:none}#talkie.roule{pointer-events:none;max-width:min(86vw,400px)}#talkie.roule .tkp{display:flex;align-items:center;justify-content:center;flex:none;width:38px;height:38px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#3a2140,#120814);border:2px solid #ff2d95;box-shadow:0 0 12px rgba(255,45,149,.55);font:800 18px "EB Garamond",Georgia,serif;font-style:normal;color:#f4f1ea}#talkie.roule .ti{display:none}#talkie.roule span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}#talkie .tkskip{display:none}#talkie.roule.sk .tkskip{display:block;pointer-events:auto;flex:none;align-self:center;margin-left:4px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:10px;color:#f4f1ea;font:700 12px Inter,system-ui,sans-serif;padding:7px 10px;cursor:pointer}'
rep('#talkie.neon{box-shadow:0 0 0 1px #ff2d95,0 0 22px rgba(255,45,149,.55)}',
    '#talkie.neon{box-shadow:0 0 0 1px #ff2d95,0 0 22px rgba(255,45,149,.55)}' + CSS)

# 6) version
rep('GAME_V = "310.206"', 'GAME_V = "310.207"')
p.write_text(s, encoding="utf-8")

# 7) textes manquants (anglais et 2e langue)
base = p.parent / "assets" / "i18n"
add = {"en": {"Attends.": "Wait.", "Canal #": "Channel #"},
       "es": {"Wait.": "Espera.", "Channel #": "Canal #"},
       "pt": {"Wait.": "Espera.", "Channel #": "Canal #"},
       "de": {"Wait.": "Warte.", "Channel #": "Kanal #"},
       "ru": {"Wait.": "Подожди.", "Channel #": "Канал #"}}
for l, kv in add.items():
    f = base / f"{l}.json"
    t = f.read_text(encoding="utf-8"); d = json.loads(t)
    new = {k: v for k, v in kv.items() if k not in d}
    if not new: continue
    if t.startswith("{\n "):
        ins = "".join(" " + json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) + ",\n" for k, v in new.items())
        t = "{\n" + ins + t[2:]
    else:
        assert t.startswith("{")
        ins = "".join(json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) + "," for k, v in new.items())
        t = "{" + ins + t[1:]
    d2 = json.loads(t); assert all(d2[k] == v for k, v in new.items())
    f.write_text(t, encoding="utf-8")
print("OK V310.207")
