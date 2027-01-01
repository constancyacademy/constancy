/* • Constancy™ · Ultra en direct · posé avant le jeu : aucun son, aucune donnée envoyée, tirage fixe, page active même dans un onglet caché */
(function () {
  window.__MR = Math.random; let s = 20261228; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  window.__rP = performance.now.bind(performance);
  /* mémoire du navigateur remplacée par une mémoire de passage : la page part toujours de zéro, une partie déjà commencée à la même adresse n'est ni lue ni modifiée */
  { const S = Storage.prototype, M = new Map(), m = o => { let q = M.get(o); if (!q) M.set(o, q = new Map()); return q; }; /* compteurs de rechargement du jeu gardés à part, sinon il pourrait se recharger sans fin */ const G0 = S.getItem, S0 = S.setItem, ses = window.sessionStorage, CR = ["cyGlR", "cst-relance"]; S.getItem = function (k) { if (this === ses && CR.includes(k)) return G0.call(this, "ultra-" + k); const v = m(this).get(String(k)); return v === undefined ? null : v; }; S.setItem = function (k, v) { if (this === ses && CR.includes(k)) { S0.call(this, "ultra-" + k, String(v)); return; } m(this).set(String(k), String(v)); }; S.removeItem = function (k) { m(this).delete(String(k)); }; S.clear = function () { m(this).clear(); }; S.key = function (i) { return [...m(this).keys()][i] || null; }; Object.defineProperty(S, "length", { configurable: true, get() { return m(this).size; } }); }
  /* son coupé à la source, avant toute lecture */
  for (const k of ["AudioContext", "webkitAudioContext"]) { const A = window[k]; if (!A) continue; const B = class extends A { get destination() { if (!this.__mu) { this.__mu = this.createGain(); this.__mu.gain.value = 0; Object.defineProperty(this.__mu.gain, "value", { get: () => 0, set: () => {} }); this.__mu.connect(super.destination); } return this.__mu; } }; window[k] = B; }
  { const p = HTMLMediaElement.prototype, f = p.play; p.play = function () { this.muted = true; return f.call(this); }; } if (window.speechSynthesis) window.speechSynthesis.speak = () => {};
  /* rien ne sort vers un autre site, sauf three.js */
  const ici = u => { try { const q = new URL(u && u.url || u, location.href); return q.origin === location.origin || q.protocol === "blob:" || q.protocol === "data:" || /(^|\.)(cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net|gstatic\.com|googleapis\.com)$/.test(q.hostname) && !/forms/.test(q.pathname); } catch (e) { return false; } };
  const F = window.fetch.bind(window); window.fetch = (u, o) => ici(u) ? F(u, o) : Promise.reject(new TypeError("essai Ultra : envoi coupé")); navigator.sendBeacon = () => true;
  { const O = XMLHttpRequest.prototype.open; XMLHttpRequest.prototype.open = function (m, u) { if (!ici(u)) throw new Error("essai Ultra : envoi coupé"); return O.apply(this, arguments); }; }
  window.WebSocket = class { constructor() { this.readyState = 3; } send() {} close() {} addEventListener() {} };
  /* images : navigateur si l'onglet est visible, minuterie à part sinon · pause possible pour le banc */
  const R = window.requestAnimationFrame.bind(window), Q = new Map(); let id = 1, pause = false; window.__pauseJeu = v => { pause = v; };
  /* pas fixe (essais au cloud seulement) : window.__pasFixe(33.3) fait avancer le jeu d'un pas égal à chaque image, quel que soit le temps de dessin */
  let pas = 0, vt = 0, off = 0; performance.now = () => pas ? vt : window.__rP() + off; window.__pasFixe = m => { if (m && !pas) vt = performance.now(); if (!m && pas) off = vt - window.__rP(); pas = m || 0; };
  const joue = () => { if (pause || !Q.size) return; if (pas) vt += pas; const L = [...Q.values()]; Q.clear(); const t = performance.now(); for (const f of L) { try { f(t); } catch (e) { console.error("LOG image", e.message, e.stack); } } };
  let dem = false; const vis = () => { if (document.hidden) { dem = false; return; } dem = true; R(() => { joue(); vis(); }); }; vis(); document.addEventListener("visibilitychange", () => { if (!document.hidden && !dem) vis(); });
  try { const w = new Worker(URL.createObjectURL(new Blob(["setInterval(() => postMessage(0), 16);"], { type: "text/javascript" }))); w.onmessage = () => { if (document.hidden) joue(); }; } catch (e) {}
  window.requestAnimationFrame = f => { Q.set(++id, f); return id; }; window.cancelAnimationFrame = i => { Q.delete(i); };
})();
