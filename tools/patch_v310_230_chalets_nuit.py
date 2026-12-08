# V310.230 (tâche 5 de l'Expert jeu) : chalets de Noël la nuit (18 h - 7 h de jeu) · lueur chaude dans l'ouverture, vapeur qui monte du chocolat chaud, un passant devant chaque chalet · aucune lumière ajoutée (sprites)
import sys, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "chaletNight" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('addProp(x, z, r); SNW.list.push({ g, x, z, r });', 'addProp(x, z, r); SNW.list.push({ g, x, z, r }); if (face) try { chaletNight(g, k, x, z, r); } catch (e) {}')
F = r'''/* V310.230 (expert) : les chalets s'animent le soir */
function chaletNight(g, k, x, z, r) { const N = SNW.night = SNW.night || [], y0 = GH(x, z), fx = Math.sin(g.rotation.y), fz = Math.cos(g.rotation.y), it = { k, items: [], steam: [] };
  const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: 0xffb35a, transparent: true, opacity: 0.85, depthWrite: false, blending: THREE.AdditiveBlending })); glow.scale.set(4.2, 2.6, 1); glow.position.set(x + fx * (r * 0.6), y0 + 1.7, z + fz * (r * 0.6)); scene.add(glow); it.items.push(glow);
  if (/choco/.test(k)) for (let i = 0; i < 4; i++) { const st = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: 0xf4f0ea, transparent: true, opacity: 0, depthWrite: false })); st.userData.ph = i / 4; st.userData.b = [x + fx * (r * 0.75), y0 + 1.25, z + fz * (r * 0.75)]; scene.add(st); it.items.push(st); it.steam.push(st); }
  try { const C = HQ.clips && HQ.clips.m; if (C) { const h = bodyVar(makeHuman({ skin: pick(SKINS), hair: pick(HAIRS), lite: true, shirt: pick([0xb3263a, 0x2d5aa8, 0xe8e4dc, 0x3a6b4a]), pants: 0x1d1d24, female: Math.random() < 0.5 })); const hx = x + fx * (r + 1.4), hz = z + fz * (r + 1.4); h.position.set(hx, GH(hx, hz), hz); h.rotation.y = g.rotation.y + Math.PI; scene.add(h); setClip(h, C.Idle_Talking_Loop ? "Idle_Talking_Loop" : "Idle_Loop", 0.8); h.userData.manual = true; it.items.push(h); it.who = h; } } catch (e) {}
  it.items.forEach(o => { o.visible = false; }); N.push(it); }
function chaletNightTick(dt) { const N = SNW.night; if (!N || !N.length) return; const h = hourNow(), on = h >= 18 || h < 7, T = performance.now() / 1000;
  for (const it of N) { if (it.on !== on) { it.on = on; it.items.forEach(o => { o.visible = on; }); if (on && !SNW.nightSt) { SNW.nightSt = 1; try { stat("chalets-nuit"); } catch (e) {} } }
    if (on) for (const st of it.steam) { const u = (T * 0.35 + st.userData.ph) % 1, b = st.userData.b; st.position.set(b[0] + Math.sin(T + u * 6) * 0.12, b[1] + u * 1.6, b[2]); const sc = 0.35 + u * 0.9; st.scale.set(sc, sc, 1); st.material.opacity = 0.42 * Math.sin(u * Math.PI); } } }
'''
rep('function snowPouf(k) {', F + 'function snowPouf(k) {')
rep('if (!SNW.p) { if (dp < 250) snowLoad(); return; }', 'if (!SNW.p) { if (dp < 250) snowLoad(); return; } try { chaletNightTick(dt); } catch (e) {}')
s, n = re.subn(r'GAME_V = "310\.229"', 'GAME_V = "310.230"', s); assert n >= 1
open(p, "w", encoding="utf-8").write(s); print("230 ok")
