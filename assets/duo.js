/* JEU À DEUX · CÔTÉ JOUEUR (prototype)
   Chargé seulement quand l'adresse contient ?duo=<code>. Celui qui joue seul ne télécharge rien et ne calcule rien.
   Chacun reste maître de sa voiture, de son argent et de sa partie : on n'échange que ce qui se voit (position, voiture, tenue, pseudo). */
window.CST_DUO = function (A, code) {
  "use strict";
  const PROTO = 1, HZ = 10, GARDE = 90000, T3 = window.THREE, now = () => performance.now(), clamp = (v, a, b) => v < a ? a : v > b ? b : v, r3 = v => Math.round(v * 1000) / 1000, r2 = v => Math.round(v * 100) / 100;
  const TXT = {
    fr: { att: "En attente de ton ami", ami: "Ton ami", avec: "Avec {n}", rev: "{n} revient…", co: "Connexion…", re: "Reconnexion…", plein: "Cette partie est déjà à deux", parti: "{n} est parti", maj: "Version différente : Rechargez la page tous les deux" },
    en: { att: "Waiting for your friend", ami: "Your friend", avec: "With {n}", rev: "{n} is coming back…", co: "Connecting…", re: "Reconnecting…", plein: "This game already has two players", parti: "{n} left", maj: "Different version: both reload the page" },
    de: { att: "Warten auf deinen Freund", ami: "Dein Freund", avec: "Mit {n}", rev: "{n} kommt zurück…", co: "Verbinden…", re: "Neu verbinden…", plein: "Dieses Spiel ist schon zu zweit", parti: "{n} ist weg", maj: "Andere Version: Ladet beide die Seite neu" },
    es: { att: "Esperando a tu amigo", ami: "Tu amigo", avec: "Con {n}", rev: "{n} está volviendo…", co: "Conectando…", re: "Reconectando…", plein: "Esta partida ya tiene dos jugadores", parti: "{n} se ha ido", maj: "Versión distinta: recargad la página los dos" },
    pt: { att: "Esperando seu amigo", ami: "Seu amigo", avec: "Com {n}", rev: "{n} está voltando…", co: "Conectando…", re: "Reconectando…", plein: "Este jogo já tem dois jogadores", parti: "{n} saiu", maj: "Versão diferente: recarreguem a página" },
    ru: { att: "Ждём твоего друга", ami: "Твой друг", avec: "С игроком {n}", rev: "{n} возвращается…", co: "Подключение…", re: "Переподключение…", plein: "В этой игре уже двое", parti: "{n} вышел", maj: "Разные версии: обновите страницу оба" }
  };
  const dit = (k, n) => ((TXT[A.lang] || TXT.en)[k] || TXT.en[k]).replace("{n}", n || (TXT[A.lang] || TXT.en).ami);

  /* ---------- liaison ---------- */
  const jeton = (() => { const k = "cst-duo-" + code; try { const v = sessionStorage.getItem(k); if (/^[a-z0-9]{16}$/.test(v || "")) return v; } catch (e) {} const b = crypto.getRandomValues(new Uint8Array(16)), v = Array.from(b, x => "abcdefghijklmnopqrstuvwxyz012345"[x & 31]).join(""); try { sessionStorage.setItem(k, v); } catch (e) {} return v; })();
  const L = { ws: null, etat: "co", essais: 0, n: -1, ami: 0, fini: false, env: 0, recu: 0, octE: 0, octR: 0, ping: null, tPing: 0, tVie: 0 };
  function relie() {
    if (L.fini) return; let ws; try { ws = new WebSocket(A.relais + "/s/" + code + "?j=" + jeton); } catch (e) { return replie(); } L.ws = ws;
    const garde = setTimeout(() => { if (ws.readyState === 0) ws.close(); }, 8000);
    ws.onmessage = e => { if (L.ws !== ws || e.data === "pong") return; L.recu++; L.octR += e.data.length; let m; try { m = JSON.parse(e.data); } catch (x) { return; } try { lit(m); } catch (x) { if (!L.err) { L.err = 1; console.warn("duo", x); } } };
    ws.onclose = e => { clearTimeout(garde); if (L.ws !== ws) return; L.ws = null; if (e.code === 4003) { L.fini = true; L.etat = "plein"; } else if (e.code === 4001 || e.code === 1000 && L.fini) { L.fini = true; L.etat = "fin"; } else replie(); pastille(); };
  }
  function replie() { L.etat = L.n < 0 ? "co" : "re"; const d = Math.min(8000, 500 * Math.pow(2, L.essais++)) * (0.7 + Math.random() * 0.6); setTimeout(relie, d); }
  const dire = m => { const w = L.ws; if (!w || w.readyState !== 1 || w.bufferedAmount > 20000) return false; const s = JSON.stringify(m); w.send(s); L.env++; L.octE += s.length; return true; };
  function lit(m) {
    if (m[0] === "e") return R.arrive(m);
    if (m[0] === "s") { L.essais = 0; L.n = m[1].n; L.ami = m[1].ami ? 1 : 0; L.etat = m[1].v === PROTO ? "ok" : "maj"; F.vu = ""; pastille(); }
    else if (m[0] === "a") { L.ami = m[1]; if (m[1] === 1) F.vu = ""; else if (m[1] === 0) R.retire(); else L.tCoupe = now(); pastille(); }
    else if (m[0] === "f") { if (m[1].v !== PROTO) L.etat = "maj"; R.fiche(m[1]); pastille(); }
    else if (m[0] === "?") F.vu = "";
    else if (m[0] === "t") L.ping = Math.round(now() - m[1]);
  }

  /* ---------- ce que j'envoie ---------- */
  const F = { vu: "", t: 0 }, S = { t: 0, d: null };
  function maFiche() { const G = A.G, P = A.P, own = !G.onFoot && G.ride && G.ride.kind === "own", r = { n: P.pseudo || "", auto: P.car, engin: G.onFoot ? "pied" : own ? "own" : String((G.ride && G.ride.kind) || "own"), look: P.look || {} };
    /* place du conducteur : relevée dans ma voiture, déjà réglée par le jeu (siège, taille), l'ami la recopie telle quelle */
    if (own && A.carMesh && A.meMesh && !G.fpv) { const c = A.carMesh, h = A.meMesh, pr = c.userData.parts; if (pr && pr.seatY != null && !(pr.seatChk > 0) && h.userData.clip === "Driving_Loop") { const dx = h.position.x - c.position.x, dz = h.position.z - c.position.z, s = Math.sin(c.rotation.y), k = Math.cos(c.rotation.y); F.siege = [r2(dx * k - dz * s), r2(h.position.y - c.position.y), r2(dx * s + dz * k), r2(h.scale.y)]; F.pour = P.car; } }
    if (F.pour === P.car && F.siege) r.siege = F.siege; return r; }
  function monEtat() { const G = A.G, pied = G.onFoot, o = pied ? A.meMesh : A.carMesh, abs = !o || G.inside || G.mode !== "play" && G.mode !== "card" && G.mode !== "menu" || G.map3d && false; if (!o) return null;
    const c = G.car, u = A.meMesh && A.meMesh.userData, fl = (o.userData && o.userData.brk ? 1 : 0) | (A.nightK > 0.25 ? 2 : 0) | (G.tbOn ? 4 : 0) | (G.mode !== "play" ? 8 : 0);
    return ["e", 0, abs ? 3 : pied ? 1 : G.ride && G.ride.kind !== "own" ? 2 : 0, r2(o.position.x), r2(o.position.y), r2(o.position.z), r3(Math.atan2(Math.sin(o.rotation.y), Math.cos(o.rotation.y))), r3(o.rotation.x), r3(o.rotation.z), r2(pied ? G.me.speed || 0 : c.v || 0), r2(pied ? 0 : c.s || 0), fl, pied && u && u.clip || "", pied && u && u.act ? r2(u.act.timeScale) : 1]; }
  function envoie(t) {
    if (L.ami !== 1 || !A.P || !A.G.started) { if (L.ws && t - L.tVie > 25000) { L.tVie = t; try { if (L.ws.readyState === 1) L.ws.send("ping"); } catch (e) {} } return; }
    if (t - F.t > 500) { F.t = t; const f = maFiche(), s = JSON.stringify(f); if (s !== F.vu && dire(["f", f])) F.vu = s; }
    if (t - L.tPing > 5000) { L.tPing = t; dire(["t", Math.round(t)]); }
    if (t - S.t < 1000 / HZ - 4) return; const e = monEtat(); if (!e) return;
    const pareil = S.d && e.every((v, i) => i < 2 || v === S.d[i]); if (pareil && t - S.t < 1000) return; // immobile : une position par seconde suffit
    e[1] = Math.round(t); if (dire(e)) { S.t = t; S.d = e; }
  }

  /* ---------- ce que je vois de l'ami ---------- */
  const R = {
    b: [], off: null, gigue: 0, f: null, car: null, kCar: "", hum: null, kHum: "", place: null, det: null, x: 0, y: 0, z: 0, h: 0, v: 0, m: 3, vu: 0, op: 1, tag: null, dist: 0,
    fiche(f) { this.f = f; this.nom = f.n || ""; },
    arrive(e) { const t = now(), d = t - e[1]; this.vu = t;
      if (this.off == null || d < this.off || Math.abs(d - this.off) > 5000) { this.off = d; } else this.off += (d - this.off) * 0.002; // l'écart d'horloge suit le trajet le plus court, il remonte doucement si la route change
      this.gigue = Math.max(d - this.off, this.gigue * 0.97);
      const B = this.b, q = B[B.length - 1]; if (q && e[1] <= q[1]) { if (e[1] < q[1] - 4000) B.length = 0; else return; }
      if (q && e[1] - q[1] > 300) { const c = q.slice(); c[1] = e[1] - 1000 / HZ; B.push(c); } // il repart après un arrêt : il était encore là juste avant
      B.push(e); if (B.length > 40) B.splice(0, B.length - 40); },
    /* horloge de lecture : on regarde l'ami avec un léger retard, réglé sur la qualité du réseau. Elle accélère ou ralentit de 8 % au plus, sans jamais sauter, sauf gros écart */
    lecture(t) { const but = t - this.off - clamp(1.5 * 1000 / HZ + this.gigue * 0.8, 140, 420); if (this.lu == null || Math.abs(but - this.lu) > 700) { this.lu = but; this.luT = t; return but; } const d = t - this.luT; this.luT = t; const e = but - this.lu; this.lu += d * (1 + clamp(e / 900, -0.08, 0.08)); return this.lu; },
    pose(t) { const B = this.b; if (!B.length) return null; const r = this.lecture(t); let i = B.length - 1; while (i > 0 && B[i][1] > r) i--;
      const a = B[i], b = B[i + 1], o = this.o || (this.o = {}), mix = (u, v, k) => u + (v - u) * k, ang = (u, v, k) => u + Math.atan2(Math.sin(v - u), Math.cos(v - u)) * k; o.e = a;
      if (!b) { const p = B[i - 1], ex = clamp(r - a[1], 0, 250), dt = p ? a[1] - p[1] : 0, k = p && dt > 0 && dt < 400 && Math.hypot(a[3] - p[3], a[5] - p[5]) < 60 ? ex / dt : 0; o.x = a[3] + (k ? (a[3] - p[3]) * k : 0); o.y = a[4] + (k ? (a[4] - p[4]) * k : 0); o.z = a[5] + (k ? (a[5] - p[5]) * k : 0); o.h = k ? a[6] + Math.atan2(Math.sin(a[6] - p[6]), Math.cos(a[6] - p[6])) * k : a[6]; o.p = a[7]; o.r = a[8]; o.v = a[9]; o.s = a[10]; return o; }
      const dt = b[1] - a[1], k = clamp((r - a[1]) / dt, 0, 1); if (Math.hypot(b[3] - a[3], b[5] - a[5]) > 60) { o.e = b; o.x = b[3]; o.y = b[4]; o.z = b[5]; o.h = b[6]; o.p = b[7]; o.r = b[8]; o.v = b[9]; o.s = b[10]; return o; } // saut (arrivée, changement de lieu)
      const p = i > 0 ? B[i - 1] : a, n = B[i + 2] || b, k2 = k * k, k3 = k2 * k, h1 = 2 * k3 - 3 * k2 + 1, h2 = k3 - 2 * k2 + k, h3 = -2 * k3 + 3 * k2, h4 = k3 - k2, tan = (j, u, w) => w[1] > u[1] ? (w[j] - u[j]) / (w[1] - u[1]) * dt : 0;
      for (const [q, j] of [["x", 3], ["y", 4], ["z", 5]]) { let ta = tan(j, p, b), tb = tan(j, a, n); const lim = Math.abs(b[j] - a[j]) * 3; ta = clamp(ta, -lim, lim); tb = clamp(tb, -lim, lim); o[q] = h1 * a[j] + h2 * ta + h3 * b[j] + h4 * tb; } // courbe passant par les positions reçues : ni saccade ni dépassement
      o.h = ang(a[6], b[6], k); o.p = mix(a[7], b[7], k); o.r = mix(a[8], b[8], k); o.v = mix(a[9], b[9], k); o.s = mix(a[10], b[10], k); return o; },
    construit(m) { const f = this.f; if (!f) return;
      const kc = m === 1 ? this.kCar : f.engin === "pied" ? "own|" + f.auto : f.engin + "|" + f.auto;
      if (kc && kc !== this.kCar) { this.otCar(); this.kCar = kc; const [g, id] = kc.split("|"); let c = null; try { c = g === "own" ? A.makeCar(A.CARS.find(q => q.id === id) || A.CARS[0]) : A.makeRide(g); } catch (e) { console.warn("duo voiture", e); } if (!c) c = A.makeCar(A.CARS[0]); c.userData.duo = 1; c.visible = false; A.scene.add(c); this.car = c; this.feux(c); this.place = null; }
      const kh = JSON.stringify(f.look); if (kh !== this.kHum && A.humainsPrets) { this.otHum(); this.kHum = kh; const lk = f.look; const h = A.makeHuman(Object.assign({}, A.lookOf(lk), { full: true, skin: A.SKIN_TONES[lk.skin] || A.SKIN_TONES[1], female: lk.gender === "femme" })); A.humains.delete(h); h.visible = false; this.s0 = h.scale.y || 1; A.scene.add(h); this.hum = h; this.place = null; } },
    feux(c) { const tex = A.glowTexture(), S3 = (col, sx, sy) => new T3.SpriteMaterial({ map: tex, color: col, transparent: true, opacity: 0, blending: T3.AdditiveBlending, depthWrite: false }), l = (c.userData.len || 4.6) / 2 + 0.05; const av = S3(0xeaf4ff), ar = S3(0xff2a3a); this.fAv = av; this.fAr = ar;
      [-1, 1].forEach(s => { const a = new T3.Sprite(av); a.position.set(s * 0.62, 0.62, l); a.scale.set(1.1, 0.7, 1); const b = new T3.Sprite(ar); b.position.set(s * 0.66, 0.72, -l); b.scale.set(0.95, 0.5, 1); a.renderOrder = b.renderOrder = 6; c.add(a, b); });
      this.fSol = new T3.MeshBasicMaterial({ map: tex, color: 0xfff0d0, transparent: true, opacity: 0, blending: T3.AdditiveBlending, depthWrite: false }); const g = new T3.PlaneGeometry(7, 15); g.rotateX(-Math.PI / 2); const s = new T3.Mesh(g, this.fSol); s.position.set(0, 0.08, 11); s.renderOrder = 2; c.add(s); },
    otCar() { if (this.car) { if (this.hum && this.hum.parent === this.car) A.scene.add(this.hum); A.scene.remove(this.car); this.car = null; } this.kCar = ""; },
    otHum() { if (this.hum && this.hum.parent) this.hum.parent.remove(this.hum); this.hum = null; this.kHum = ""; },
    retire() { this.otCar(); this.otHum(); if (this.tag) { A.scene.remove(this.tag); this.tag = null; } this.b.length = 0; this.off = null; this.lu = null; this.m = 3; this.f = null; },
    etiquette() { const n = this.nom || dit("ami"); if (this.tag && this.tag.userData.n === n) return; if (this.tag) { A.scene.remove(this.tag); this.tag.material.map.dispose(); this.tag.material.dispose(); }
      const c = document.createElement("canvas"); c.width = 256; c.height = 56; const x = c.getContext("2d"); x.font = "800 30px Inter, Arial, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.lineWidth = 7; x.strokeStyle = "rgba(10,6,20,.85)"; x.strokeText(n, 128, 28); x.fillStyle = "#3de0ff"; x.fillText(n, 128, 28);
      const s = new T3.Sprite(new T3.SpriteMaterial({ map: new T3.CanvasTexture(c), transparent: true, depthTest: true, depthWrite: false, fog: false })); s.userData.n = n; s.renderOrder = 7; A.scene.add(s); this.tag = s; },
    affiche(dt, t) { const o = this.f && this.pose(t); const muet = t - this.vu > 6000 && t - this.vu < 1e7, ici = !!o && o.e[2] !== 3 && !muet && L.ami !== 0; this.ici = ici;
      if (o) { this.construit(o.e[2]); this.m = o.e[2]; this.x = o.x; this.y = o.y; this.z = o.z; this.h = o.h; this.v = o.v; }
      const c = this.car, h = this.hum, pied = ici && o.e[2] === 1, roule = ici && !pied; if (c) c.visible = roule || pied && !!this.gare; if (h) h.visible = pied || roule && !!(this.f.siege && this.kCar.startsWith("own"));
      if (this.tag) this.tag.visible = ici; if (!ici) return;
      if (roule && c) { this.gare = 0; c.rotation.order = "YXZ"; c.position.set(o.x, o.y, o.z); c.rotation.set(o.p, o.h, o.r); try { A.spinWheels(c, o.v, -o.s * 0.5, dt); A.brakeLights(c, !!(o.e[11] & 1)); } catch (e) {} const n = o.e[11] & 2 ? 1 : 0; this.fAv.opacity = 0.9 * n; this.fAr.opacity = 0.8 * n; this.fSol.opacity = 0.5 * n; this.gx = o.x; this.gz = o.z;
        if (h && h.visible) { const s = this.f.siege; if (h.parent !== c) c.add(h); h.position.set(s[0], s[1], s[2]); h.rotation.set(0, 0, 0); h.scale.setScalar(s[3]); A.setClip(h, "Driving_Loop", 1, 0.05); } }
      else if (pied && h) { this.gare = c && this.gx != null && Math.hypot(this.gx - o.x, this.gz - o.z) < 400 ? 1 : 0; if (this.fAv) { this.fAv.opacity = this.fAr.opacity = this.fSol.opacity = 0; } if (h.parent !== A.scene) { A.scene.add(h); h.scale.setScalar(this.s0); } h.rotation.order = "YXZ"; h.position.set(o.x, o.y, o.z); h.rotation.set(o.p, o.h, o.r); A.setClip(h, o.e[12] || "Idle_Loop", o.e[13] || 1); }
      this.etiquette(); const cam = A.camera.position, d = Math.hypot(cam.x - o.x, cam.y - o.y, cam.z - o.z), k = clamp(d * 0.075, 1.6, 16); this.tag.position.set(o.x, o.y + (pied ? 2.35 : 2.2) + k * 0.12, o.z); this.tag.scale.set(k, k * 56 / 256, 1); }
  };

  /* deux voitures ne se traversent pas : chacun repousse la sienne, de la moitié du recouvrement */
  function choc() { const G = A.G; if (!R.ici || R.m === 1 || G.onFoot || G.entering || G.inside || !A.carMesh || G.car.alt > 1 || Math.abs(A.carMesh.position.y - R.y) > 2) return; const c = G.car, dx0 = c.x - R.x, dz0 = c.z - R.z; if (dx0 * dx0 + dz0 * dz0 > 60) return; const r = 1.05, l = 1.35, fx = Math.sin(c.h), fz = Math.cos(c.h), gx = Math.sin(R.h), gz = Math.cos(R.h); let px = 0, pz = 0, m = 0;
    for (const a of [l, -l]) for (const b of [l, -l]) { let dx = dx0 + fx * a - gx * b, dz = dz0 + fz * a - gz * b, d = Math.hypot(dx, dz); if (d >= 2 * r) continue; if (d < 0.01) { dx = fz; dz = -fx; d = 1; } const q = 2 * r - d; if (q > m) { m = q; px = dx / d; pz = dz / d; } }
    if (!m) { R.touche = 0; return; } c.x += px * m * 0.55; c.z += pz * m * 0.55; const face = -(fx * px + fz * pz) * Math.sign(c.v || 1), vr = Math.abs(c.v - R.v * Math.cos(c.h - R.h)); if (face > 0.35 && !R.touche && vr > 2) { c.v = R.v * Math.cos(c.h - R.h) * 0.6 + c.v * 0.15; try { A.sfx.bump(); } catch (e) {} } R.touche = 1; }

  /* l'invité arrive près de l'ami, par un flash blanc */
  function rejoint() { const G = A.G; if (L.n !== 1 || R.arrive1 || !R.ici || G.mode !== "play" || G.entering || G.inside || A.reve) return; const o = R.pose(now()); if (!o) return; if (Math.hypot((G.onFoot ? G.me.x : G.car.x) - o.x, (G.onFoot ? G.me.z : G.car.z) - o.z) < 40) { R.arrive1 = 1; return; }
    R.arrive1 = 1; const f = document.createElement("div"); f.style.cssText = "position:fixed;inset:0;background:#fff;z-index:50;pointer-events:none;opacity:1;transition:opacity .9s"; document.body.appendChild(f); setTimeout(() => { f.style.opacity = "0"; }, 260); setTimeout(() => f.remove(), 1300);
    const q = G.onFoot ? G.me : G.car; q.x = o.x - Math.sin(o.h) * 9; q.z = o.z - Math.cos(o.h) * 9; q.h = o.h; q.v = 0; q._lx = q._lz = null; if (G.onFoot) q.lvl = null; else { q.jy = null; q.vh = null; } G.snapCam = true; }

  /* pastille : une ligne, jamais au milieu de l'écran */
  let el = null; function pastille() { if (!el) { el = document.createElement("div"); el.id = "duoP"; el.translate = false; el.style.cssText = "position:fixed;left:50%;top:calc(6px + env(safe-area-inset-top,0px));transform:translateX(-50%);z-index:12;pointer-events:none;padding:4px 11px;border-radius:99px;background:rgba(12,8,24,.72);color:#fff;font:700 12px Inter,Arial,sans-serif;white-space:nowrap;box-shadow:0 0 0 1px rgba(61,224,255,.45)"; document.body.appendChild(el); }
    const n = R.nom || ""; let s = L.etat !== "ok" ? dit(L.etat === "fin" ? "parti" : L.etat, n) : L.ami === 2 ? dit("rev", n || dit("ami")) : L.ami !== 1 ? dit("att") : R.ici ? `${n || dit("ami")} · ${R.dist < 1000 ? Math.round(R.dist / 5) * 5 + " m" : (R.dist / 1000).toFixed(1) + " km"}` : dit("avec", n); if (el.textContent !== s) el.textContent = s; }

  let tP = 0; relie();
  /* onglet en fond : le jeu ne tourne plus, on prévient l'ami une fois par seconde au lieu de figer la voiture sur la route */
  setInterval(() => { const t = now(); if (t - (X.tT || 0) > 1500 && L.ami === 1 && S.d) { const e = S.d.slice(); e[1] = Math.round(t); e[2] = 3; e[9] = 0; if (dire(e)) S.t = t; } }, 1000);
  const X = {
    tick(dt) { const t = now(); X.tT = t; envoie(t); if (L.ami === 2 && t - (L.tCoupe || 0) > GARDE) { L.ami = 0; R.retire(); } R.affiche(dt, t); rejoint(); choc();
      if (t - tP > 250) { tP = t; const q = A.G.onFoot ? A.G.me : A.G.car; R.dist = Math.hypot(q.x - R.x, q.z - R.z); pastille(); } },
    carte(blip) { if (R.ici) blip(R.x, R.z, "#3de0ff", "", 22); },
    quitte() { L.fini = true; dire(["x"]); R.retire(); L.etat = "fin"; pastille(); },
    L, R, S
  }; return X;
};
