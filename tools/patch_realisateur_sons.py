# • Réalisateur · V310.322 · Sons des intérieurs, voix du démarrage, chocs, chargement sous la neige (Thomas, 23.12 15h58 et 16h01)
# Usage : python3 tools/patch_realisateur_sons.py index.html
# Deux insertions, aucune ligne existante modifiée. Témoins : ?dedans=0 (sons des intérieurs), ?voix2=0 (voix), ?choc=0 (chocs), ?flocons=0 (chargement).
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
A = "function updateSound() {"; H = '<div id="screen"></div>'
assert "RSON" not in s, "déjà posé"
for x in (A, H): assert s.count(x) == 1, (x, s.count(x))
CSS = r'''<style id="floCss">/* V310.322 (Thomas, 23.12 16h01 : « le chargement du jeu, au début de la ville, n'était même pas sur la neige ») · RSON : flocons sur les écrans de chargement, animés par le navigateur seul (transform), du 20 décembre au 6 janvier comme la neige de la ville · témoin ?flocons=0 */
@keyframes floT{to{transform:translate3d(0,260px,0)}}
html.flo #screen.siteboot::before,html.flo #screen:has(.panel.boot)::before,html.flo .dveil::before,html.flo #plLoad::after,html.flo #boot0::before{content:"";position:absolute;left:0;right:0;top:-260px;bottom:0;pointer-events:none;z-index:-1;background-image:radial-gradient(circle at 34px 52px,rgba(255,255,255,.95) 0 2px,transparent 3px),radial-gradient(circle at 148px 18px,rgba(255,255,255,.7) 0 1.4px,transparent 2.4px),radial-gradient(circle at 214px 128px,rgba(255,255,255,.9) 0 2.4px,transparent 3.6px),radial-gradient(circle at 88px 176px,rgba(255,255,255,.6) 0 1.3px,transparent 2.3px),radial-gradient(circle at 176px 226px,rgba(255,255,255,.8) 0 1.8px,transparent 2.8px),radial-gradient(circle at 16px 232px,rgba(255,255,255,.55) 0 1.2px,transparent 2.2px);background-size:260px 260px;animation:floT 7s linear infinite;will-change:transform}
html.flo #screen.siteboot,html.flo #screen:has(.panel.boot){overflow:hidden}html.flo .dveil{overflow:hidden}html.flo #plLoad{overflow:hidden}
html.flo #screen.siteboot::after,html.flo #screen:has(.panel.boot)::after,html.flo .dveil::after{content:"";position:absolute;left:-12%;right:-12%;bottom:-5vh;height:13vh;pointer-events:none;z-index:-1;background:radial-gradient(ellipse 78% 100% at 24% 100%,#eef2fb 0 58%,transparent 60%),radial-gradient(ellipse 88% 84% at 78% 100%,#d9e0f2 0 58%,transparent 60%)}
</style><script>try{(function(){var d=new Date(),m=d.getMonth(),j=d.getDate();if(((m===11&&j>=20)||(m===0&&j<=6))&&!/[?&](flocons|neige)=0/.test(location.search))document.documentElement.classList.add("flo");})()}catch(e){}</script>
'''
JS = r'''/* V310.322 (Thomas, 23.12 15h58 : « on entend le bruit de la ville quand on est dans l'appart », « il y avait pas la voix Réveille-toi » · 16h01 : « on fonce dans une voiture, il n'y a pas de bruit de choc, pas les détails ») · RSON : sons des intérieurs, voix par le moteur audio, chocs entre voitures · posé par-dessus les fonctions d'origine · témoins ?dedans=0, ?voix2=0, ?choc=0 */
const RSON = { q: location.search, vx: {}, choc: null, j: null, t: 0 };
/* 1. dedans : ni ville, ni klaxons, ni feux d'artifice à plein volume · la fenêtre ouverte de l'appartement laisse passer un filet de ville */
if (!/[?&]dedans=0/.test(RSON.q)) {
  const us = updateSound; updateSound = function () { us(); if (!G.inside || !SND.ctx) return; const t = SND.ctx.currentTime; if (G.inside !== true && G.inside !== "gym") loopVol("gymamb", 0, t, 0.3); loopVol("city", G.inside === "home" ? 0.03 * HOME.open : 0, t, 0.25); };
  const hw = updateHomeWindow; updateHomeWindow = function (dt) { const L = SND.loops, c = L && L.city; if (!c) { hw(dt); return; } L.city = null; try { hw(dt); } finally { L.city = c; } };
  const bf = boomFW; boomFW = function (v, d) { bf(G.inside ? v * 0.12 : v, G.inside ? Math.max(d, 460) : d); };
  const mute = f => function (...a) { if (!G.inside) return f.apply(this, a); };
  horn = mute(horn); carPass = mute(carPass); bark = mute(bark); meow = mute(meow); chirp = mute(chirp); crickets = mute(crickets); farSiren = mute(farSiren); screech = mute(screech); whistle = mute(whistle); starSound = mute(starSound); leaves = mute(leaves); coo = mute(coo);
}
/* 2. « Réveille-toi » : sur le site, le rêve part après la construction de la ville, trop loin du toucher, et l'iPhone bloque les voix · elles passent par le moteur audio du jeu, déjà débloqué par le toucher (même remède que le talkie, V310.9) · l'ancien lecteur reste en secours */
if (!/[?&]voix2=0/.test(RSON.q)) {
  const sd = startDream; startDream = function () { sd(); const c = SND.ctx; if (!c) return;
    ["reveil_appel", "reveil_fin", "reveil"].forEach(f => { const old = DREAM.vox && DREAM.vox[f], o = { muted: false, volume: 1, currentTime: 0, src: null, buf: RSON.vx[f] || null };
      if (!o.buf) fetch("assets/voix/" + f + ".mp3" + ASSET_V).then(r => r.ok ? r.arrayBuffer() : null).then(b => { if (b) c.decodeAudioData(b, d => { o.buf = RSON.vx[f] = d; }, () => {}); }).catch(() => {});
      o.pause = () => { try { if (o.src) o.src.stop(); } catch (e) {} o.src = null; if (old) try { old.pause(); } catch (e) {} };
      o.play = () => { if (!o.buf) return old ? (old.muted = false, old.volume = o.volume, old.play()) : Promise.resolve(); try { if (c.state !== "running") c.resume(); } catch (e) {} o.pause(); const s = c.createBufferSource(), g = c.createGain(); s.buffer = o.buf; g.gain.value = o.volume; s.connect(g); g.connect(c.destination); s.start(); o.src = s; try { stat("voix-" + f); } catch (e) {} return Promise.resolve(); };
      if (DREAM.vox) DREAM.vox[f] = o; }); };
}
/* 3. choc entre voitures : tôle, plastique et verre calculés une seule fois (aucun fichier, aucun son extérieur), surtout entre 250 et 4 000 Hz pour s'entendre sur un haut-parleur de téléphone · secousse, éclats, l'autre voiture encaisse et s'arrête un instant */
function chocBuild(sr, rnd) { const n = Math.floor(sr * 1.15), d = new Float32Array(n), T = 6.2832 / sr;
  for (let m = 0; m < 24; m++) { const f = 190 * Math.pow(1.158, m) * (0.94 + rnd() * 0.12), w = f * T, a = 0.26 / (1 + m * 0.07) * (0.5 + rnd()), k = Math.exp(-(9 + m * 1.1 + rnd() * 8) / sr), c2 = 2 * Math.cos(w) * k, k2 = k * k, i0 = Math.floor(rnd() * 0.03 * sr); let y1 = Math.sin(w) * a, y2 = 0; for (let i = i0; i < n; i++) { const y = c2 * y1 - k2 * y2; d[i] += y1; y2 = y1; y1 = y; } }
  const burst = (s, len, amp, lo, hi) => { const i0 = Math.floor(s * sr), L = Math.floor(len * sr), A = Math.min(1, hi * T), B = Math.min(1, lo * T); let l = 0, h = 0; for (let i = 0; i < L && i0 + i < n; i++) { const x = rnd() * 2 - 1; l += (x - l) * A; h += (l - h) * B; const e = Math.min(1, i / (0.0012 * sr)) * Math.exp(-5 * i / L); d[i0 + i] += (l - h) * e * amp; } };
  burst(0, 0.09, 2.6, 150, 5000); burst(0.004, 0.32, 1.7, 220, 2600); for (let q = 0; q < 13; q++) burst(0.03 + rnd() * 0.3, 0.02 + rnd() * 0.05, 0.5 + rnd() * 0.9, 400 + rnd() * 500, 2200 + rnd() * 2600);
  for (let q = 0; q < 20; q++) burst(0.08 + Math.pow(rnd(), 1.5) * 0.85, 0.008 + rnd() * 0.02, 0.22 + rnd() * 0.45, 3200, 9000);
  for (let i = 0; i < 0.22 * sr; i++) { const u = i / sr; d[i] += 0.55 * Math.sin(6.2832 * (150 * u - 190 * u * u)) * Math.exp(-u * 17); }
  let mx = 0; for (let i = 0; i < n; i++) { d[i] = Math.tanh(d[i] * 0.9); mx = Math.max(mx, Math.abs(d[i])); } const f0 = Math.floor(0.12 * sr); for (let i = 0; i < n; i++) d[i] *= 0.95 / mx * (i > n - f0 ? (n - i) / f0 : 1); return d; }
if (!/[?&]choc=0/.test(RSON.q)) {
  const cr = crash; crash = function (k) { const c = SND.ctx; if (!RSON.choc) { cr(k); return; } if (!G.started && !DREAM.on) return; if (!c || !SND.on) return; const now = performance.now(); if (now - (SND.lastCrash || 0) < 320) return; SND.lastCrash = now; k = clamp(k, 0.08, 1);
    const s = c.createBufferSource(), g = c.createGain(), f = c.createBiquadFilter(); s.buffer = RSON.choc[Math.random() < 0.5 ? 0 : 1]; s.playbackRate.value = 1.22 - 0.34 * k + (Math.random() - 0.5) * 0.08; f.type = "lowpass"; f.frequency.value = 1300 + 5600 * k; g.gain.value = 0.3 + 0.62 * Math.pow(k, 0.8); s.connect(f); f.connect(g); g.connect(c.destination); s.start(); };
  const eclats = (x, y, z, k) => { if (!FX.pts || !FX.g) return; const u = FX.mat.uniforms.col.value, c0 = u.getHex(), n = Math.round(8 + 18 * k), sn = SNOW.k > 0.5; for (let q = 0; q < n; q++) { const a = Math.random() * 6.283, sp = 1.5 + Math.random() * 5 * k, m = q % 6; u.setHex(m === 0 ? 0xffa033 : m === 1 ? 0xff3b30 : m < 4 || !sn ? 0xdff3ff : 0xffffff); emitDust(x + Math.cos(a) * 0.3, y + Math.random() * 0.4, z + Math.sin(a) * 0.3, Math.cos(a) * sp, Math.sin(a) * sp, m > 3 && sn ? 0.7 : 0.16); FX.v[FX.i * 3 + 1] = 1.5 + Math.random() * 3.5 * k; FX.g[FX.i] = 9; } u.setHex(c0); };
  const cb = carBump; carBump = function (x, z, h, hw, hl, rad) { const c = G.car, v0 = c.v || 0, b0 = G.bumps || 0, hit = cb(x, z, h, hw, hl, rad); if (!hit) return hit; const av = Math.abs(v0), now = performance.now();
    if ((G.bumps || 0) === b0) { if (av > 2.2 && av <= 6 && Math.abs(c.v) < av * 0.75) crash(av / 40); return hit; } if (now - RSON.t < 450) return hit; RSON.t = now;
    const k = clamp(av / 26, 0.2, 1), sg = Math.sign(v0) || 1, fx = Math.sin(c.h) * sg, fz = Math.cos(c.h) * sg; shakeAdd(0.35 + 0.7 * k); eclats(c.x + fx * 2.1, (c.jy || 0) + 0.65, c.z + fz * 2.1, k); try { navigator.vibrate && navigator.vibrate(Math.round(25 + 50 * k)); } catch (e) {}
    const a = traffic.find(o => o.x === x && o.z === z && o.mesh); if (a && !a.racer && !a.frozen) { if (RSON.j) RSON.j.a.mesh.rotation.z = RSON.j.z0; const s = Math.sin(a.h) * fz - Math.cos(a.h) * fx; RSON.j = { a, t: 0, k, fx, fz, s, z0: a.mesh.rotation.z }; a.speed = 0; if (k > 0.3) setTimeout(() => { try { horn(0.09); } catch (e) {} }, 500); }
    return hit; };
  const uk = updateSound; updateSound = function () { uk(); const c = SND.ctx; if (c && !RSON.choc && G.started) { RSON.choc = [0, 1].map(() => { const d = chocBuild(c.sampleRate, Math.random), b = c.createBuffer(1, d.length, c.sampleRate); b.getChannelData(0).set(d); return b; }); }
    const J = RSON.j, n = performance.now(), dt = Math.min(0.1, (n - (RSON.n || n)) / 1000); RSON.n = n; if (!J) return; J.t += dt; const m = J.a.mesh, u = J.t; if (u >= 1.7 || J.a.gone) { m.rotation.z = J.z0; RSON.j = null; return; } if (u < 1.2) J.a.speed = 0; const e = Math.min(1, u / 0.09), r = u < 1 ? 1 : (1.7 - u) / 0.7, o = 0.42 * J.k * e * r * r * (3 - 2 * r); m.position.x += J.fx * o; m.position.z += J.fz * o; m.rotation.y += J.s * 0.16 * J.k * e * r; m.rotation.z = J.z0 + J.s * 0.075 * J.k * Math.cos(u * 17) * Math.exp(-u * 3.6); };
}
'''
s = s.replace(H, CSS + H).replace(A, JS + A)
open(p, "w", encoding="utf-8").write(s); print("ok, sons, voix, chocs et flocons posés")
