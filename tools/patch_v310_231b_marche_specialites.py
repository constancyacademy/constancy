# V310.231b (demande de Thomas 8/12 16h34 : « un marché de Noël… et d'autres spécialités qui attireront du monde ») · toujours caché derrière ?marche=1
# · 8 sortes de chalets Tripo (chocolat chaud, pain d'épices, vin chaud, crêpes, marrons chauds, gaufres et churros, raclette, jouets et boules de Noël), chacun avec un client devant (jour et nuit)
# · vapeur sur le vin chaud, les marrons et le chocolat · manège de Noël au bout de l'allée, qui tourne quand on est à moins de 120 m, ampoules la nuit
# · chalet absent → repli sur choco/épices (jamais de trou) · stat marche-noel-vu, marche-noel-<n>sortes
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "MKN" in s and "MKN_KINDS" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('const MKN = { on: /[?&]marche=1\\b/.test(location.search), p: 0, list: [], glow: [], seen: 0 };',
    'const MKN = { on: /[?&]marche=1\\b/.test(location.search), p: 0, list: [], glow: [], seen: 0, steam: [], who: [], man: null };\n'
    'const MKN_KINDS = ["choco", "epices", "vin", "crepes", "marrons", "gaufres", "raclette", "jouets"], MKN_STEAM = /choco|vin|marrons/;')
# place : une sorte par emplacement, client devant, vapeur
rep("const place = () => { if (!src.a || !src.b) return; for (let i = 0; i < slots.length; i++) { const m = (i % 2 ? src.b : src.a).clone(true), z = slots[i]",
    "let left = MKN_KINDS.length + 1; const done = () => { if (--left === 0) place(); };\n"
    "  const place = () => { const ks = MKN_KINDS.filter(k => src[k]); if (!ks.length) return; try { stat(\"marche-noel-\" + ks.length + \"sortes\"); } catch (e) {} for (let i = 0; i < slots.length; i++) { const kk = ks[i % ks.length], m = src[kk].clone(true), z = slots[i]")
rep("scene.add(g); addProp(x, z, 1.7); MKN.list.push(g);",
    "scene.add(g); addProp(x, z, 1.7); MKN.list.push(g); mknLife(kk, x, z);")
rep("    try { stat(\"marche-noel-vu\"); } catch (e) {} };",
    "    if (src.man && slots.length) { const z = Math.min(slots[slots.length - 1] + 13, bC(5) + 84), x = X - 0.5; let bl = false; try { bl = !!collide({ x, z }, 4.2); } catch (e) {} if (!bl) { const g = src.man; g.position.set(x, GH(x, z), z); scene.add(g); addProp(x, z, 4.2); MKN.man = g; for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2, b = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: k % 2 ? 0xffd36e : 0xff6a3d, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); b.scale.set(0.7, 0.7, 1); b.position.set(x + Math.cos(a) * 4, GH(x, z) + 3.6, z + Math.sin(a) * 4); scene.add(b); MKN.glow.push(b); } } }\n"
    "    try { stat(\"marche-noel-vu\"); } catch (e) {} };")
rep('''  prep("assets/3d/noel_chalet_choco.glb", "a", 3.3); prep("assets/3d/noel_chalet_epices.glb", "b", 3.3); }''',
    '''  MKN_KINDS.forEach(k => prep("assets/3d/noel_chalet_" + k + ".glb", k, 3.3)); prep("assets/3d/noel_manege.glb", "man", 6.5); }
function mknLife(k, x, z) { const y0 = GH(x, z);
  if (MKN_STEAM.test(k)) for (let i = 0; i < 3; i++) { const st = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: 0xf4f0ea, transparent: true, opacity: 0, depthWrite: false })); st.userData.ph = i / 3; st.userData.b = [x - 1.3, y0 + 1.25, z]; scene.add(st); MKN.steam.push(st); }
  try { const C = HQ.clips && HQ.clips.m; if (C && MKN.who.length < 10) { const h = bodyVar(makeHuman({ skin: pick(SKINS), hair: pick(HAIRS), lite: true, shirt: pick([0xb3263a, 0x2d5aa8, 0xe8e4dc, 0x3a6b4a, 0x7a4fa0]), pants: 0x1d1d24, female: Math.random() < 0.5 })); const hx = x - 3.1, hz = z + (Math.random() - 0.5) * 1.6; h.position.set(hx, GH(hx, hz), hz); h.rotation.y = Math.PI / 2; scene.add(h); setClip(h, C.Idle_Talking_Loop ? "Idle_Talking_Loop" : "Idle_Loop", 0.8); h.userData.manual = true; MKN.who.push(h); } } catch (e) {} }''')
# src prêt quand tout est arrivé (succès ou échec) · le manège n'est pas cloné
rep("src[key] = w; place(); } catch (e) {} }, undefined, () => {});",
    "src[key] = w; } catch (e) {} done(); }, undefined, () => done());")
# tick : vapeur, manège qui tourne près du joueur, lueurs la nuit
rep("const h = hourNow(), on = h >= 17 || h < 7; MKN.glow.forEach(g => { if (g.visible !== on) g.visible = on; }); }",
    "const h = hourNow(), on = h >= 17 || h < 7; MKN.glow.forEach(g => { if (g.visible !== on) g.visible = on; }); MKN.near = Math.hypot(o.x - (HALF + 17), o.z - bC(5)) < 120; }\n"
    "function mknAnim(dt) { if (!MKN.on || !MKN.near) return; const T = performance.now() / 1000; if (MKN.man) MKN.man.rotation.y += dt * 0.45;\n"
    "  for (const st of MKN.steam) { const u = (T * 0.35 + st.userData.ph) % 1, b = st.userData.b; st.position.set(b[0] + Math.sin(T + u * 6) * 0.12, b[1] + u * 1.6, b[2]); const sc = 0.35 + u * 0.9; st.scale.set(sc, sc, 1); st.material.opacity = 0.4 * Math.sin(u * Math.PI); } }")
rep("try { snowTick(dt); } catch (e) {} /* V310.223a */", "try { snowTick(dt); } catch (e) {} try { mknAnim(dt); } catch (e) {} /* V310.223a, 231b */")
open(p, "w", encoding="utf-8").write(s); print("231b ok")
