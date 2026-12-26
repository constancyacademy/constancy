#!/usr/bin/env python3
"""V310.324 · Parking souterrain payant (Thomas, 24.12.2026 : « qu'on puisse y rentrer, qu'on puisse s'y garer dans ce fameux parking souterrain qu'on doit payer, un peu comme dans la vraie vie »)
Deux barrières sur la rampe : ticket en entrant, paiement en sortant (10 $ l'heure de jeu, 60 $ au plus, monnaie du jeu seulement). À pied, on passe librement.
Destination GPS « Parking du parc ». Flèches au sol dans le sens de la circulation (à droite).
Témoin : ?peage=0. Usage : python3 tools/patch_v310_324_peage.py index.html [assets/i18n]"""
import sys, os, re, json
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
I = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(f)), "assets/i18n")
s = open(f, encoding="utf-8").read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

if "PKB.on" in s:
    print("déjà posé")
else:
    rep('/* chaque image : ce qui est sous terre n\'est dessiné que près de la rampe ou dedans */', '''/* V310.324 · barrières de la rampe : 0 descend (à droite en entrant), 1 remonte · k : ouverture du bras, de 0 à 1 */
const PKB = { on: !/[?&]peage=0/.test(location.search), x: -79, z: -2586, k: [0, 0], op: [0, 0], t: 0, arm: [], led: [], H: 10, MAX: 60 };
function pkbBuild() { if (!PKB.on || PKB.g) return; const y = pkgRamp(PKB.x, PKB.z), g = PKB.g = new THREE.Group(), P0 = [], C = [], N = [], put = (w, h, d, x, yy, z, c, out) => { const b = new THREE.BoxGeometry(w, h, d).toNonIndexed(), p = b.attributes.position, n = b.attributes.normal, o = out || [P0, C, N]; for (let i = 0; i < p.count; i++) { o[0].push(p.getX(i) + x, p.getY(i) + yy, p.getZ(i) + z); o[1].push(...c); o[2].push(n.getX(i), n.getY(i), n.getZ(i)); } };
  const mesh = ([p, c, n], m) => { const b = new THREE.BufferGeometry(); b.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); b.setAttribute("normal", new THREE.Float32BufferAttribute(n, 3)); b.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); return new THREE.Mesh(b, m); };
  const mat = new THREE.MeshLambertMaterial({ vertexColors: true }), dk = [0.09, 0.08, 0.12], pk = [1, 0.25, 0.64];
  put(3.6, 1.2, 0.72, 0, -0.42, 0, [0.72, 0.7, 0.68]); put(3.64, 0.1, 0.76, 0, 0.14, 0, [0.95, 0.78, 0.2]); /* îlot */
  [1, -1].forEach(s => { put(0.5, 1.35, 0.42, s * 1.25, 0.85, 0, dk); put(0.52, 0.06, 0.44, s * 1.25, 1.55, 0, pk); }); put(0.4, 1.15, 0.5, 0, 0.72, 0, [0.85, 0.85, 0.88]); /* bornes et pied des bras */
  g.add(mesh([P0, C, N], mat)); [-1, 1].forEach((s, i) => { const a = [[], [], []]; for (let q = 0; q < 5; q++) put(0.1, 0.16, 1.02, 0, 0, s * (0.55 + q * 1.02), q % 2 ? [0.95, 0.95, 0.95] : [0.86, 0.07, 0.12], a); const m = mesh(a, mat); m.position.set(s * 0.12, 1.12, s * 0.08); g.add(m); PKB.arm[i] = m; const l = new THREE.Mesh(new THREE.BoxGeometry(0.54, 0.3, 0.3), new THREE.MeshBasicMaterial({ color: 0xff2a3a })); l.position.set(i ? -1.25 : 1.25, 1.2, 0); l.scale.set(1.02, 1, 1.45); g.add(l); PKB.led[i] = l; });
  { const c = document.createElement("canvas"); c.width = 512; c.height = 256; const x = c.getContext("2d"); x.fillStyle = "#120c1c"; x.fillRect(0, 0, 512, 256); x.strokeStyle = "#ff3fa4"; x.lineWidth = 8; x.strokeRect(8, 8, 496, 240); x.fillStyle = "#1769ff"; x.fillRect(28, 38, 150, 180); x.fillStyle = "#fff"; x.textAlign = "center"; x.textBaseline = "middle"; x.font = "900 150px Inter, Arial, sans-serif"; x.fillText("P", 103, 134); x.font = "900 84px Inter, Arial, sans-serif"; x.fillText("$" + PKB.H + "/H", 342, 92); x.fillStyle = "#34e0ff"; x.font = "800 54px Inter, Arial, sans-serif"; x.fillText("MAX $" + PKB.MAX, 342, 180);
    const m = new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c) }); [1, -1].forEach(s => { const b = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 0.85), m); b.position.set(s * 0.08, 2.25, 0); b.rotation.y = s * Math.PI / 2; g.add(b); }); }
  g.position.set(PKB.x, y, PKB.z); g.userData.noSolid = true; scene.add(g); }
const pkbNow = () => (P.day || 1) * 24 + (P.dayT || 0) / (DAY_SECONDS / 24);
function pkbPay() { const lost = P.pk == null, due = lost ? PKB.H : Math.min(PKB.MAX, PKB.H * Math.max(1, Math.ceil(pkbNow() - P.pk))), n = CREATOR ? 0 : Math.min(Math.max(0, Math.floor(P.cash)), due); P.pk = null; P.cash -= n; G.shownCash = P.cash; saveNow(); try { sfx.cash(); } catch (e) {} stat("parking-paye");
  help(lost ? shT(`<b>Ticket perdu : ${n} $.</b> La barrière s'ouvre.`, `<b>Lost ticket: $${n}.</b> The barrier is opening.`) : shT(`<b>Parking payé : ${n} $.</b> Bonne route.`, `<b>Parking paid: $${n}.</b> Safe travels.`), 4); }
function pkbTick(dt) { if (!PKB.on || !PKG.g || !P || !camera) return; if (!PKB.g) pkbBuild(); const cp = camera.position; PKB.g.visible = Math.abs(cp.x - PKB.x) < 130 && Math.abs(cp.z - PKB.z) < 130;
  const c = G.car, drive = G.mode === "play" && !G.onFoot && !G.inside && !G.entering && c && !(G.ride && isPlane(G.ride.kind)), dx = drive ? c.x - PKB.x : 99, in_ = drive && PKG.in && Math.abs(dx) < 8 && Math.abs(c.z - PKB.z) < 7, lane = in_ ? (c.z < PKB.z ? 0 : 1) : -1;
  if (in_ && Math.abs(dx) > 1.5 && !PKB.op[lane] && Math.abs(c.v) < 5 && Math.sin(c.h) * dx < 0) { PKB.t += dt; if (PKB.t > 0.6) { PKB.t = 0; PKB.op[lane] = 1; PKB.sd = Math.sign(dx); if (dx > 0) { P.pk = pkbNow(); saveNow(); try { sfx.ping(); } catch (e) {} stat("parking-ticket"); help(shT(`<b>Ticket pris.</b> ${PKB.H} $ l'heure, ${PKB.MAX} $ au plus. Tu paies en sortant.`, `<b>Ticket taken.</b> $${PKB.H} an hour, $${PKB.MAX} max. You pay on the way out.`), 5); } else pkbPay(); } } else if (!in_ || PKB.op[lane]) PKB.t = 0;
  for (let i = 0; i < 2; i++) { if (PKB.op[i] && (lane !== i || Math.abs(dx) > 5 && Math.sign(dx) !== PKB.sd)) PKB.op[i] = 0; const u = PKB.op[i]; PKB.k[i] = clamp(PKB.k[i] + (u ? 1 : -1) * dt * 1.5, 0, 1); if (PKB.g.visible) { const k = PKB.k[i], e = k * k * (3 - 2 * k); PKB.arm[i].rotation.x = (i ? -1 : 1) * e * 1.42; PKB.led[i].material.color.setHex(u ? 0x2bff7a : 0xff2a3a); } }
  /* descendre de voiture dans le parking : dit où elle est et comment ressortir */
  const pk = G.mode === "play" && G.onFoot && !G.entering && PKG.in && G.parked && G.parked.x < PKG.x1 && G.parked.x > PKG.x0 && Math.abs(G.parked.z - PKB.z) < 26; if (pk && PKB.car !== G.parked) help(shT("<b>Garé au parking du parc.</b> Remonte à pied par la rampe : ta voiture t'attend ici.", "<b>Parked at the park garage.</b> Walk back up the ramp: your car waits for you here."), 5); if (pk) PKB.car = G.parked; else if (drive) PKB.car = null;
  if (P.pk != null && drive && Math.hypot(c.x - PKB.x, c.z - PKB.z) > 400) P.pk = null; }
/* bras fermés et îlot : mêmes murs que le parking */
function pkbWalls(o, q, r) { let h = pkgPush(q, r, PKB.isl || (PKB.isl = [PKB.x - 1.8, PKB.x + 1.8, PKB.z - 0.36, PKB.z + 0.36])); if (o === G.car) { if (PKB.k[0] < 0.6) h |= pkgPush(q, r, PKB.b0 || (PKB.b0 = [PKB.x - 0.1, PKB.x + 0.1, PKG.r0, PKB.z])); if (PKB.k[1] < 0.6) h |= pkgPush(q, r, PKB.b1 || (PKB.b1 = [PKB.x - 0.1, PKB.x + 0.1, PKB.z, PKG.r1])); } return h; }
/* chaque image : ce qui est sous terre n'est dessiné que près de la rampe ou dedans */''')
    rep('for (const b of PKG_W) if (b[4] === inn) hit |= pkgPush(q, r, b);', 'for (const b of PKG_W) if (b[4] === inn) hit |= pkgPush(q, r, b); if (inn && PKB.on && Math.abs(q.x - PKB.x) < 5) hit |= pkbWalls(o, q, r);')
    rep('{ arrow(x, cz + 2, -1); arrow(x + 5, cz - 2, 1); }', '{ const sd = PKB.on ? -1 : 1; arrow(x, cz + 2 * sd, -1); arrow(x + 5, cz - 2 * sd, 1); }')
    rep('function updateMall(dt) { try { pkgTick(); park3DUpdate(dt); } catch (e) {}', 'function updateMall(dt) { try { pkgTick(); park3DUpdate(dt); } catch (e) {} try { pkbTick(dt); } catch (e) { if (!PKB.err) { PKB.err = 1; console.warn("barrières", e); } }')
    rep('color: "#7ee08a" }, tower: {', 'color: "#7ee08a" }, ...(PKB.on && PKG.on ? { parkpark: { name: "Parking du parc", x: () => PKG.xr + 5, z: () => PKB.z - 3, color: "#1769ff" } } : {}), tower: {')
    open(f, "w", encoding="utf-8").write(s); print("posé")

FR = {"Parking du parc": "Park garage"}
T = {  # anglais : de, es, pt, ru
 "Park garage": ("Parkhaus im Park", "Parking del parque", "Estacionamento do parque", "Парковка парка"),
 "Ticket taken.": ("Ticket gezogen.", "Ticket recogido.", "Ticket retirado.", "Талон получен."),
 "$# an hour, $# max. You pay on the way out.": ("$# pro Stunde, höchstens $#. Du zahlst bei der Ausfahrt.", "$# por hora, $# como máximo. Pagas al salir.", "$# por hora, no máximo $#. Você paga na saída.", "$# в час, не больше $#. Оплата на выезде."),
 "Lost ticket: $#.": ("Ticket verloren: $#.", "Ticket perdido: $#.", "Ticket perdido: $#.", "Талон потерян: $#."),
 "The barrier is opening.": ("Die Schranke öffnet sich.", "La barrera se abre.", "A cancela está abrindo.", "Шлагбаум открывается."),
 "Parking paid: $#.": ("Parken bezahlt: $#.", "Parking pagado: $#.", "Estacionamento pago: $#.", "Парковка оплачена: $#."),
 "Safe travels.": ("Gute Fahrt.", "Buen viaje.", "Boa viagem.", "Счастливого пути."),
 "Parked at the park garage.": ("Im Parkhaus des Parks geparkt.", "Aparcado en el parking del parque.", "Estacionado no parque.", "Машина на парковке парка."),
 "Walk back up the ramp: your car waits for you here.": ("Geh zu Fuß die Rampe hoch: Dein Auto wartet hier.", "Sube a pie por la rampa: tu coche te espera aquí.", "Suba a rampa a pé: seu carro espera aqui.", "Поднимись по рампе пешком: машина ждёт здесь."),
}
for i, lg in enumerate(["en", "de", "es", "pt", "ru"]):
    p = os.path.join(I, lg + ".json")
    if not os.path.exists(p): continue
    raw = open(p, encoding="utf-8").read(); d = json.loads(raw); k = 0
    for a, b in (FR.items() if lg == "en" else [(a, v[i - 1]) for a, v in T.items()]):
        if a not in d: d[a] = b; k += 1
    if k:
        m = re.match(r"\{\n( +)", raw); open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=len(m.group(1))) if m else json.dumps(d, ensure_ascii=False, separators=(",", ":")))
    print(lg, k)
