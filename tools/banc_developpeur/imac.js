/* • Développeur · Banc du coût par poste, vrai ordinateur (27.12.2026) · à charger depuis ads.txt du même commit :
   (0,eval)(await(await fetch('tools/banc_developpeur/imac.js')).text()); __charge('?nostat=1&lang=en&noreve=1&portail=y8')
   puis await __pret() · await __pose(4,150,Math.PI,1380) · await __mes()
   Mémoire du navigateur jamais lue ni écrite, aucune statistique envoyée, son coupé, qualité automatique gelée. */
function INJ325() {
  const mem = Object.create(null), S = { getItem: k => k in mem ? mem[k] : null, setItem: (k, v) => { mem[k] = String(v); }, removeItem: k => { delete mem[k]; }, clear: () => { for (const k in mem) delete mem[k]; }, key: i => Object.keys(mem)[i] ?? null, get length() { return Object.keys(mem).length; } };
  Object.defineProperty(window, "localStorage", { value: S, configurable: true });
  const bad = /script\.google|goatcounter|google-analytics|workers\.dev/, F = window.fetch.bind(window); window.fetch = (u, o) => bad.test(String(u && u.url || u)) ? Promise.reject(new Error("coupé")) : F(u, o); navigator.sendBeacon = () => true;
  window.__virtOn = !/[?&]auto=1/.test(location.search); window.__ERR = []; addEventListener("error", e => { if (e.message) window.__ERR.push(e.message.slice(0, 80)); });
  AudioContext.prototype.resume = () => Promise.resolve(); const P = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { this.muted = true; return P.call(this); }; try { speechSynthesis.speak = () => {}; } catch (e) {}
  AudioScheduledSourceNode.prototype.start = function () {}; AudioScheduledSourceNode.prototype.stop = function () {}; AudioBufferSourceNode.prototype.start = function () {};
  const RAF = window.requestAnimationFrame.bind(window), W = window.__W8 = ms => new Promise(r => setTimeout(r, ms)); window.__gel = null; window.__FD = []; { let l = 0; RAF(function k(t) { if (l) window.__FD.push([t - l, window.__fr || 0]); if (window.__FD.length > 6000) window.__FD.splice(0, 3000); l = t; window.__fr = 0; RAF(k); }); }
  window.requestAnimationFrame = f => { if (window.__gel) { window.__gel.push(f); return 0; } return RAF(t => { const a = performance.now(); try { f(t); } finally { window.__fr = (window.__fr || 0) + performance.now() - a; } }); };
  window.__pret = async (n = 25) => { for (let k = 0; k < n; k++) { await W(1000); try { const G = window.__E("G"), c = document.getElementById("cont"); if (c && c.getClientRects().length && !window.__c1) { window.__c1 = 1; c.click(); } const w = document.getElementById("wgo"); if (w) w.click(); if (G.mode === "play") return "en jeu " + k; const B = [...document.querySelectorAll("button,.btn")].filter(e => e.getClientRects().length && /play|start|continue|skip|let.s go|drive|next|enter/i.test(e.textContent) && !/phone|computer|account/i.test(e.textContent)); if (B[0] && k % 3 === 0) B[0].click(); } catch (e) {} } return "pas prêt " + window.__E("G.mode"); };
  window.__pose = async (x, z, h, t, pr) => { const E = window.__E; E(`(()=>{const g=document.getElementById('guide');if(g)g.remove();G.mode='play';G.mission=null;G.offerT=1e9;P.day=3;P.dayT=${t};P.cars=CARS.map(c=>c.id);if(G.onFoot){G.inside=false;finishEnter({own:true});}if(!window.__pc){window.__pc=1;P.car='gt';setCar('gt');}G.fpv=false;G.camView=0;G.viewK=1;FXR.on=true;const PF=loop.pf||(loop.pf={});PF.pr=${pr || "PR_MAX()"};PF.cap=9;renderer.setPixelRatio(PF.pr);fxSize();SUNSH.cut=false;runDeferred('all',0);return 1})()`); clearInterval(window.__iv); window.__iv = setInterval(() => { const c = E("G.car"); c.x = x; c.z = z; c.h = h; c.v = 0; }, 15); await W(12000); const c = E("renderer.domElement"); return [c.width, c.height, "nuit " + E("nightK.toFixed(2)"), "ombres " + E("SUNSH.act") + " coupées " + E("SUNSH.cut"), "éch " + E("FXR.comp.renderTarget1.samples"), E("renderer.info.render.calls"), E("renderer.info.render.triangles"), document.visibilityState].join(" · "); };
  const px = new Uint8Array(4);
  window.__t = (K = 8) => { const E = window.__E, C = E("FXR.comp"), gl = E("renderer").getContext(), t = performance.now(); let js = 0; for (let i = 0; i < K; i++) C.render(0.016); js = performance.now() - t; gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); return [(performance.now() - t) / K, js / K]; };
  const med = a => a.sort((x, y) => x - y)[a.length >> 1];
  window.__cmp = async (nom, on, off, n = 5, K = 8) => { const E = window.__E, A = [], B = [], a = [], b = []; for (let i = 0; i < n; i++) { E(off); window.__t(2); let r = window.__t(K); A.push(r[0]); a.push(r[1]); E(on); window.__t(2); r = window.__t(K); B.push(r[0]); b.push(r[1]); await W(30); } E(off); return nom + " : " + med(A).toFixed(2) + " → " + med(B).toFixed(2) + " ms (" + (100 * (med(B) / med(A) - 1)).toFixed(0) + " %, calcul " + med(a).toFixed(1) + " → " + med(b).toFixed(1) + ")"; };
  window.__gele = v => { if (v) window.__gel = []; else { const L = window.__gel || []; window.__gel = null; L.forEach(f => window.requestAnimationFrame(f)); } };
  const RC = "scene.traverse(o=>{const M=o.material;if(M)(Array.isArray(M)?M:[M]).forEach(m=>{m.needsUpdate=true})})", tr = f => `(()=>{window.__h=[];scene.traverse(o=>{if(o.material&&!o.isLight&&o.layers.mask===1&&(${f})(o)){o.layers.mask=0;__h.push(o)}});return 1})()`, re = "((window.__h||[]).forEach(o=>o.layers.mask=1),window.__h=[],1)";
  window.__POSTES = {
    "témoin": ["1", "1"],
    "carte d'ombre vide non lue": ["(sun.shadow.radius=-1,1)", "(sun.shadow.radius=1,1)"],
    "halo coupé": ["(FXR.bloom.enabled=false,GR.pass.enabled=true,1)", "(FXR.bloom.enabled=true,GR.pass.enabled=false,1)"],
    "lissage 2": ["(msaaSet(2),1)", "(msaaSet(4),1)"],
    "définition / 2": ["(renderer.setPixelRatio(PR_MAX()/2),fxSize(),1)", "(renderer.setPixelRatio(PR_MAX()),fxSize(),1)"],
    "sans transparents": [tr("o=>[].concat(o.material)[0].transparent"), re],
    "sans rien (ciel seul)": [tr("o=>o!==sky"), re],
    "sans ciel": [tr("o=>o===sky"), re],
    "sans mer": [tr("o=>o===sea"), re],
    "matières simples": ["(window.__mb=window.__mb||new THREE.MeshBasicMaterial({color:0x888888}),scene.overrideMaterial=__mb,1)", "(scene.overrideMaterial=null,1)"]
  };
  window.__mes = async (L, n, K) => { window.__gele(1); await W(60); const o = []; try { for (const k of L || Object.keys(window.__POSTES)) { try { o.push(await window.__cmp(k, window.__POSTES[k][0], window.__POSTES[k][1], n, K)); } catch (e) { o.push(k + " ERREUR " + e.message); } } } finally { window.__gele(0); } return o.join("\n"); };
  window.__lum0 = async () => { const E = window.__E, U = `(window.__c0=window.__c0||[THREE.ShaderChunk.lights_lambert_vertex,THREE.ShaderChunk.lights_fragment_begin],1)`; E(U); return 1; };
  /* images par seconde réelles sur s secondes */
  window.__ips = async (s = 6) => { window.__FD.length = 0; await W(s * 1000); const L = window.__FD, T = L.reduce((a, f) => a + f[0], 0), J = L.map(f => f[1]).sort((a, b) => a - b); return (1000 * L.length / T).toFixed(1) + " i/s, calcul " + J[J.length >> 1].toFixed(1) + " ms, plus longue " + Math.max(...L.map(f => f[0])).toFixed(0); };
}
window.__charge = async params => { let h = await (await fetch("index.html")).text(); history.replaceState(0, "", location.pathname.replace(/[^/]*$/, "index.html") + params); h = h.replace("window.__W = () => ({", "window.__E=s=>eval(s);window.__W = () => ({"); const s = "<script>(" + INJ325 + ")()<\/script>", i = h.search(/<head[^>]*>/i), j = h.indexOf(">", i) + 1; document.open(); document.write(h.slice(0, j) + s + h.slice(j)); document.close(); };
