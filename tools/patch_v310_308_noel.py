# V310.308 · Noël poussé (E1 créateur de perso, E2 bois de renne + nez rouge, bonnet offert dans la Boutique néon pour les plateformes)
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# --- listes
rep('const ACC = { hats: ["Aucun", "Casquette", "Casquette à l\'envers", "Bonnet", "Bob", "Bandeau", "Chapeau"],', 'const ACC = { hats: ["Aucun", "Casquette", "Casquette à l\'envers", "Bonnet", "Bob", "Bandeau", "Chapeau", "Bonnet de Père Noël", "Serre-tête bois de renne"], /* V310.308 (E1) : les deux derniers seulement du 1.12 au 6.1 */')
rep('hatC: [0x111114, 0xffffff, 0xff6fb5, 0x22324f, 0xcbb89a, 0x3fd16b, 0xa8471f] };', 'hatC: [0x111114, 0xffffff, 0xff6fb5, 0x22324f, 0xcbb89a, 0x3fd16b, 0xa8471f, 0xc8102e, 0x1f5a3a] };')
rep('tc: [0xffffff, 0x111114, 0xff6fb5, 0x6fb8ff, 0xf6c945, 0x8a8f99, 0x22324f, 0x3fd16b, 0xe8dcc8],', 'tc: [0xffffff, 0x111114, 0xff6fb5, 0x6fb8ff, 0xf6c945, 0x8a8f99, 0x22324f, 0x3fd16b, 0xe8dcc8, 0xc8102e],')
rep('bag: +lk.bg || 0, tall: lk.ht != null ? +lk.ht : 1 };', 'bag: +lk.bg || 0, scarf: +lk.sc ? WINT.acc[+lk.sc - 1] : undefined, tall: lk.ht != null ? +lk.ht : 1 };')
# --- bonnet de Père Noël et serre-tête
rep('''    const br = new THREE.Mesh(new THREE.CylinderGeometry(R * 1.75, R * 1.75, 0.008, 36), M); br.position.set(C.x, C.y + R * 0.08, C.z); br.scale.z = 1.08; g.add(br); }
  return headAcc(h, g); }''', '''    const br = new THREE.Mesh(new THREE.CylinderGeometry(R * 1.75, R * 1.75, 0.008, 36), M); br.position.set(C.x, C.y + R * 0.08, C.z); br.scale.z = 1.08; g.add(br); }
  else if (t === 7) { /* V310.308 (E1) : bonnet de Père Noël, rouge à bord blanc, la pointe retombe en arrière avec son pompon (même principe que le bonnet du Rex) */
    const red = new THREE.MeshLambertMaterial({ color: 0xc8102e, side: THREE.DoubleSide }), wh = new THREE.MeshLambertMaterial({ color: 0xf4f2ec }), H = R * 2.3, by = C.y + R * 0.1, bz = R * 1.5, bdy = R * 1.1;
    const cg = new THREE.CylinderGeometry(R * 0.07, R * 1.07, H, 26, 10, true), pa = cg.attributes.position; for (let k = 0; k < pa.count; k++) { const f = Math.max(0, ((pa.getY(k) + H / 2) / H - 0.3) / 0.7); pa.setZ(k, pa.getZ(k) - f * f * bz * 0.5); pa.setX(k, pa.getX(k) + f * f * R * 1.25); pa.setY(k, pa.getY(k) - f * f * f * bdy); } /* la pointe retombe sur le côté, visible de face */ cg.computeVertexNormals();
    const cone = new THREE.Mesh(cg, red); cone.position.set(C.x, by + H / 2, C.z); cone.scale.z = 1.06; g.add(cone);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(R * 1.06, R * 0.15, 10, 32), wh); rim.rotation.x = Math.PI / 2; rim.scale.set(1, 1.06, 1); rim.position.set(C.x, by + R * 0.05, C.z); g.add(rim);
    const pom = new THREE.Mesh(new THREE.IcosahedronGeometry(R * 0.3, 1), wh); pom.position.set(C.x + R * 1.25, by + H - bdy, C.z - bz * 0.5 * 1.06); g.add(pom); }
  else if (t === 8) { /* V310.308 (E1) : serre-tête bois de renne en peluche */
    const band = new THREE.Mesh(new THREE.TorusGeometry(R * 1.06, 0.0075, 6, 28, Math.PI), accMat(0x2a1d16)); band.position.set(C.x, C.y + R * 0.02, C.z - R * 0.12); band.rotation.x = -0.32; g.add(band);
    const fur = accMat(0x8a5a34), S = R * 1.15;
    [-1, 1].forEach(sd => { const a = new THREE.Group(), V = (x, y, z) => new THREE.Vector3(sd * x * S, y * S, z * S), tube = (pts, r) => { a.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 12, r, 6, false), fur)); const e = new THREE.Mesh(new THREE.SphereGeometry(r, 8, 6), fur); e.position.copy(pts[pts.length - 1]); a.add(e); };
      tube([V(0, 0, 0), V(0.08, 0.32, 0), V(0.22, 0.62, -0.06), V(0.34, 0.82, -0.14)], 0.07 * S); tube([V(0.06, 0.26, 0), V(-0.02, 0.48, 0.08), V(-0.05, 0.62, 0.1)], 0.055 * S); tube([V(0.18, 0.56, -0.05), V(0.18, 0.78, 0.02), V(0.15, 0.9, 0.04)], 0.05 * S);
      a.position.set(sd * R * 1.06 * 0.77, R * 1.06 * 0.64, 0); band.add(a); }); }
  return headAcc(h, g); }''')
# --- passants de Noël : quelques bonnets de Père Noël
rep('if (r() < (ph ? 0.45 : 0.6)) { w.hat = 3; w.hatC = pk(WINT.acc); }', 'if (r() < (ph ? 0.45 : 0.6)) { w.hat = r() < 0.2 ? 7 : 3; w.hatC = pk(WINT.acc); } /* V310.308 : 1 bonnet sur 5 est un bonnet de Père Noël */')
# --- hasard du créateur : jamais les choix de Noël
rep('L.hat = ch(0.3) ? 1 + r(ACC.hats.length - 1) : 0; L.htc = r(ACC.hatC.length);', 'L.hat = ch(0.3) ? 1 + r(6) : 0; L.htc = r(7); L.sc = 0;')
rep('L.tc = r(AV.tc.length);', 'L.tc = r(9);')
# --- créateur : options cachées hors saison, ruban, écharpe, look de Noël
rep('  const dd = (attr, opts, cur) => {', '''  const XW = xmasDay() > 0, XMS = `<small class="avxm">Édition limitée · jusqu'au 6 janv.</small>`, SCN = ["Rouge Noël", "Blanc neige", "Vert sapin", "Marine", "Doré", "Rose", "Gris"]; /* V310.308 (E1) : choix de Noël du 1.12 au 6.1, gardés ensuite par qui les porte */
  const dd = (attr, opts, cur) => {''')
rep('${opts.map((o, i) => `<button type="button" class="avchip avddo${cur === i ? " sel" : ""}', '${opts.map((o, i) => o.hide && cur !== i ? "" : `<button type="button" class="avchip avddo${cur === i ? " sel" : ""}')
rep('<span>${o.t}</span></button>`).join("")}</div></div>`; };', '<span>${o.t}${o.xm ? XMS : ""}</span></button>`).join("")}</div></div>`; };')
rep('row("Couleur", ddC("tc", AV.tc, L.tc))', 'row("Couleur", dd("tc", AV.tc.map((c, i) => ({ t: i === 9 ? "Rouge Noël" : COLN(c), c, hide: i === 9 && !XW, xm: i === 9 })), L.tc))')
rep('accessoires: row("Couvre-chef", sel("hat", ACC.hats, +L.hat || 0)) + ((+L.hat || 0) ? row("Couleur", ddC("htc", ACC.hatC, +L.htc || 0)) : "")', 'accessoires: (XW ? `<button type="button" class="avxmb" id="avXmas"><i>🎅</i><span><b>Look de Noël</b>${XMS}</span></button>` : "") + row("Couvre-chef", dd("hat", ACC.hats.map((t, i) => ({ t, hide: i >= 7 && !XW, xm: i >= 7 })), +L.hat || 0)) + ((+L.hat || 0) && +L.hat < 7 ? row("Couleur", dd("htc", ACC.hatC.map((c, i) => ({ t: i === 7 ? "Rouge Noël" : i === 8 ? "Vert sapin" : COLN(c), c, hide: i >= 7 && !XW, xm: i >= 7 })), +L.htc || 0)) : "") + (XW || +L.sc ? row("Écharpe", dd("sc", [{ t: "Aucune" }].concat(WINT.acc.map((c, i) => ({ t: SCN[i], c, xm: !i }))), +L.sc || 0)) : "")')
rep('bg: v => L.bg = +v };', 'bg: v => L.bg = +v, sc: v => L.sc = +v };')
rep('ch: "c", t: "c",', 'ch: "c", sc: "c", t: "c",')
rep('  on("avZoom", () => { createAvatar._fz = face ? 0 : 1; redo(); });', '  on("avZoom", () => { createAvatar._fz = face ? 0 : 1; redo(); });\n  on("avXmas", () => { L.hat = 7; L.sc = 1; L.tc = 9; L.tryC = undefined; MIR.foc = "b"; createAvatar._fz = 0; stat("look-noel"); try { navigator.vibrate && navigator.vibrate(14); } catch (e) {} redo(); }); /* V310.308 (E1) : bonnet de Père Noël + écharpe rouge + haut rouge en un geste */')
rep('.av3 .avchip.lock{opacity:.78}', '.av3 .avxm{display:block;font:600 10px/1.25 Inter,sans-serif;color:#ffd68c;letter-spacing:.02em;margin-top:2px}.av3 .avxmb{display:flex;align-items:center;gap:12px;width:100%;margin:0 0 10px;padding:9px 14px;border-radius:12px;border:1px solid rgba(255,110,110,.55);background:linear-gradient(135deg,rgba(200,16,46,.38),rgba(31,90,58,.32));color:#fff;font:700 14px Inter,sans-serif;text-align:left;cursor:pointer}.av3 .avxmb i{font-style:normal;font-size:22px}.av3 .avxmb span{display:flex;flex-direction:column}.gcard .gxm{display:block;font:600 9.5px/1.2 Inter,sans-serif;color:#ffd68c;margin-top:2px}.av3 .avchip.lock{opacity:.78}')
# --- E2 + bonnet pour tous : Boutique néon, offerts du 1.12 au 6.1
rep('const GADGETS = [\n', '''const GADGETS = [
  { id: "g23", cat: "car", slot: "top", p: 0, xmas: 1, ic: "🦌", c: "#c8102e", fr: ["Bois de renne et nez rouge", "Cadeau de Noël : des bois en peluche sur le toit et un nez rouge qui brille devant."], en: ["Reindeer antlers and red nose", "Christmas gift: plush antlers on the roof and a glowing red nose up front."] }, /* V310.308 (E2) */
  { id: "g24", cat: "me", slot: "hat", p: 0, xmas: 1, ic: "🎅", c: "#c8102e", fr: ["Bonnet de Père Noël", "Cadeau de Noël : le bonnet rouge à pompon, sur ta tête partout en ville."], en: ["Santa hat", "Christmas gift: the red pom-pom hat, on your head all over town."] },
''')
rep('const c = V.cls; if (id === "g02"', 'const c = V.cls; if (id === "g23") return c === "car"; if (id === "g02"')
rep('const list = tab === "mine" ? GADGETS.filter(g => gOwned(g.id)) : GADGETS.filter(g => g.cat === tab);', 'const list = tab === "mine" ? GADGETS.filter(g => gOwned(g.id)) : GADGETS.filter(g => g.cat === tab && (!g.xmas || xmasDay() || gOwned(g.id)));')
rep('<i>${g.ic}</i><b>${gName(g)}</b><span>', '<i>${g.ic}</i><b>${gName(g)}</b>${g.xmas ? `<small class="gxm">${shT("Édition limitée · jusqu\'au 6 janv.", "Limited edition · until Jan 6")}</small>` : ""}<span>')
rep(': own ? (on ? shT("Équipé", "Equipped") : shT("À toi", "Owned")) : "◆ " + g.p + gEur(g.p)}</span></button>`; }', ': own ? (on ? shT("Équipé", "Equipped") : shT("À toi", "Owned")) : g.xmas ? shT("Offert · Noël", "Free · Christmas") : "◆ " + g.p + gEur(g.p)}</span></button>`; }')
rep('${can ? shT("Acheter", "Buy") + " · ◆ " + g.p + gEur(g.p) : ', '${can ? (g.xmas ? shT("Le récupérer · gratuit", "Claim it · free") : shT("Acheter", "Buy") + " · ◆ " + g.p + gEur(g.p)) : ')
rep('obj.userData.kind === "me" && /g11|g13|g14/.test(g.id)', 'obj.userData.kind === "me" && /g11|g13|g14|g24/.test(g.id)')
rep('  if (id === "g13") { const lk = (P && P.look) || look,', '  if (id === "g24") { const lk = (P && P.look) || look, o = Object.assign({}, lookHuman(lk), { hat: 7 }); newKids(h, () => addHat(h, o)).forEach(k => tag(k)); } /* V310.308 */\n  if (id === "g13") { const lk = (P && P.look) || look,')
rep('  if (id === "g22") { const st = (P && P.gadCol && P.gadCol.g22) || 0,', '''  if (id === "g23") { /* V310.308 (E2) : bois de renne en peluche sur le toit + nez rouge qui brille, posés par rayon sur la carrosserie */ const cx = (B.min.x + B.max.x) / 2, zc = (B.min.z + B.max.z) / 2 + Lz * 0.03, rc = new THREE.Raycaster(), parts = []; car.updateMatrixWorld(true); car.traverse(o => { if (o.isMesh && !o.userData.gShop && !/wheel/i.test((o.parent && o.parent.name || "") + o.name)) parts.push(o); });
    const hit = (ox, oy, oz, dx, dy, dz) => { try { const org = new THREE.Vector3(ox, oy, oz).applyMatrix4(car.matrixWorld), dir = new THREE.Vector3(dx, dy, dz).transformDirection(car.matrixWorld); rc.set(org, dir); const H = rc.intersectObjects(parts, false); return H.length ? car.worldToLocal(H[0].point.clone()) : null; } catch (e) { return null; } };
    const S = clamp(Wx * 0.3, 0.32, 0.62), fur = new THREE.MeshLambertMaterial({ color: 0x8a5a34 }), clip = new THREE.MeshLambertMaterial({ color: 0x1a1a1e });
    [-1, 1].forEach(sd => { const x0 = cx + sd * Wx * 0.2, hp = hit(x0, B.max.y + 1, zc, 0, -1, 0), y0 = hp ? hp.y : B.max.y - 0.02, a = new THREE.Group(), V = (x, y, z) => new THREE.Vector3(sd * x * S, y * S, z * S), tube = (pts, r) => { a.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 14, r, 7, false), fur)); const e = new THREE.Mesh(new THREE.SphereGeometry(r, 8, 6), fur); e.position.copy(pts[pts.length - 1]); a.add(e); };
      tube([V(0, 0, 0), V(0.06, 0.3, 0), V(0.2, 0.6, -0.06), V(0.34, 0.8, -0.16)], 0.06 * S); tube([V(0.05, 0.24, 0), V(-0.03, 0.46, 0.07), V(-0.06, 0.6, 0.09)], 0.045 * S); tube([V(0.17, 0.54, -0.05), V(0.18, 0.76, 0.01), V(0.15, 0.88, 0.03)], 0.042 * S);
      const c = new THREE.Mesh(new THREE.CylinderGeometry(0.07 * S, 0.09 * S, 0.08 * S, 10), clip); c.position.y = 0.02 * S; a.add(c); a.position.set(x0, y0, zc); put(a); });
    const fy = B.min.y + Hy * 0.4, fp = hit(cx, fy, B.max.z + 1, 0, 0, -1), nr = clamp(Wx * 0.085, 0.08, 0.15), nm = new THREE.MeshPhongMaterial({ color: 0xff1a22, emissive: 0x7a0008, shininess: 90, specular: 0xffffff }), nose = put(new THREE.Mesh(new THREE.SphereGeometry(nr, 18, 14), nm));
    nose.position.set(cx, fp ? fp.y : fy, (fp ? fp.z : B.max.z) + nr * 0.55);
    tk.push(t => { const k = typeof nightK === "number" ? nightK : 0; nm.emissive.setRGB(0.48 + 0.4 * k * (0.75 + 0.25 * Math.sin(t * 3)), 0, 0.03); }); }
  if (id === "g22") { const st = (P && P.gadCol && P.gadCol.g22) || 0,''')
rep('  const o = target(), d = Math.hypot(o.x - GARAGE.x, o.z - GARAGE.z), slow = G.onFoot || Math.abs(G.car.v) < 4;\n', '''  const o = target(), d = Math.hypot(o.x - GARAGE.x, o.z - GARAGE.z), slow = G.onFoot || Math.abs(G.car.v) < 4;
  if (d < 14 && !GARAGE.xm && xmasDay()) { GARAGE.xm = 1; try { if (!gOwned("g23") || !gOwned("g24")) { help(shT("<b>Cadeau de Noël au garage</b> · Bois de renne et nez rouge pour ta voiture, bonnet de Père Noël pour toi : offerts dans la Boutique néon.", "<b>Christmas gift at the garage</b> · Reindeer antlers and a red nose for your car, a Santa hat for you: free in the Neon shop."), 6); stat("noel-garage-cadeau"); } } catch (e) {} } /* V310.308 (E2) */
''')
rep('  return boneAcc(h, /^neck_01$/, g, V(nk.x, nk.y - 0.02, nk.z)); }\nfunction addWatch', '  if (o.player) g.scale.set(1.3, 1.08, 1.5); /* V310.308 (E1) : le perso du joueur est plus large (surpoids du départ), l\'écharpe ne disparaît plus dans le haut */\n  return boneAcc(h, /^neck_01$/, g, V(nk.x, nk.y - 0.02, nk.z)); }\nfunction addWatch')
E4 = [('  { id: "g24", cat: "me", slot: "hat", p: 0, xmas: 1,', '  { id: "g25", cat: "me", slot: "jacket", p: 0, excl: 1, ic: "❄", c: "#c8102e", fr: ["Pull de Noël exclusif", "Pour qui a pulvérisé les bonshommes de neige de toute la ville. Jamais vendu."], en: ["Exclusive Christmas sweater", "For whoever smashed every snowman in the city. Never sold."] }, /* V310.308 (E4) */\n  { id: "g24", cat: "me", slot: "hat", p: 0, xmas: 1,'), ('GADGETS.filter(g => g.cat === tab && (!g.xmas || xmasDay() || gOwned(g.id)));', 'GADGETS.filter(g => g.cat === tab && (!g.xmas || xmasDay() || gOwned(g.id)) && (!g.excl || gOwned(g.id)));'), ('  if (id === "g12") { const m = humanMat(h);', '  if (id === "g25") { const m = humanMat(h); if (m) { const u = m.userData.u, keep = { c: u.cShirt.value.clone(), cut: u.cCut.value.clone() }; if (u.cPrint) keep.p = u.cPrint.value.clone(); u.cCut.value.x = 0.92; u.cCut.value.z = 0; objs.push({ isJacket: 1, u, keep }); const r = new THREE.Color(0xb3121f), w = new THREE.Color(0xf4f2ec); [[u.cShirt, r], [u.cPrint, w]].forEach(([q, c]) => { if (!q) return; const v = q.value; if (v.isColor) v.copy(c); else v.set(c.r, c.g, c.b); }); } } /* V310.308 (E4) : pull rouge à manches longues, motif blanc sur la poitrine */\n  if (id === "g12") { const m = humanMat(h);'), ('if (spd > 2.5 && spd < 90 && Math.hypot(o.x - q.x, o.z - q.z) < q.r + rad) { q.dead = now; q.g.visible = false; sncBurst(q, o, spd); } } }', 'if (spd > 2.5 && spd < 90 && Math.hypot(o.x - q.x, o.z - q.z) < q.r + rad) { q.dead = now; q.g.visible = false; sncBurst(q, o, spd); try { sncGot(SNC.list.indexOf(q)); } catch (e) {} } } }\n/* V310.308 (E4) : les bonshommes de rue se collectionnent · tous pulvérisés = pull de Noël exclusif (jamais vendu), porté aussitôt */\nfunction sncGot(i) { if (!P || i < 0 || !SNC.list.length) return; const L = P.sncG = P.sncG || []; if (L.includes(i)) return; L.push(i); const N = SNC.list.length, n = Math.min(L.length, N); shopInit(); if (n >= N && !gOwned("g25")) { P.gad.push("g25"); P.gadOn.jacket = "g25"; GSHOP.dirtyMe = true; saveNow(); help(shT(`<b>Les ${N} bonshommes de neige !</b> Ton pull de Noël exclusif est débloqué et tu le portes. Il n\'est jamais vendu.`, `<b>All ${N} snowmen!</b> Your exclusive Christmas sweater is unlocked and you\'re wearing it. It\'s never sold.`), 7); try { celebrate(3); sfx.win(); } catch (e) {} stat("noel-bonshommes-tous"); return; } saveNow(); help(`<b>☃ ${n}/${N}</b> ` + shT("Bonshommes de neige pulvérisés. Tous = un pull de Noël exclusif.", "Snowmen smashed. All of them = an exclusive Christmas sweater."), 3); if (n === 1) stat("noel-bonhomme-1"); }')]
for a, b in E4: rep(a, b)
open(p, "w", encoding="utf-8").write(s)
T = [
 ("Bonnet de Père Noël", "Santa hat", "Weihnachtsmütze", "Gorro de Papá Noel", "Gorro de Papai Noel", "Шапка Деда Мороза"),
 ("Serre-tête bois de renne", "Reindeer antler headband", "Rentiergeweih-Haarreif", "Diadema de astas de reno", "Tiara de chifres de rena", "Ободок с оленьими рогами"),
 ("Écharpe", "Scarf", "Schal", "Bufanda", "Cachecol", "Шарф"),
 ("Look de Noël", "Christmas look", "Weihnachtslook", "Look navideño", "Visual de Natal", "Новогодний образ"),
 ("Édition limitée · jusqu'au # janv.", "Limited edition · until Jan #", "Limitierte Edition · bis #. Jan.", "Edición limitada · hasta el # de ene.", "Edição limitada · até # de jan.", "Ограниченная серия · до # янв."),
 ("Rouge Noël", "Christmas red", "Weihnachtsrot", "Rojo navideño", "Vermelho natalino", "Рождественский красный"),
 ("Vert sapin", "Pine green", "Tannengrün", "Verde abeto", "Verde pinheiro", "Хвойный зелёный"),
 ("Blanc neige", "Snow white", "Schneeweiß", "Blanco nieve", "Branco neve", "Белоснежный"),
]
if len(sys.argv) > 2:
    for d in sys.argv[2:]:
        for li, lg in enumerate(["en", "de", "es", "pt", "ru"]):
            f = os.path.join(d, lg + ".json")
            if not os.path.exists(f): continue
            raw = open(f, encoding="utf-8").read(); J = json.loads(raw); n = 0
            for row in T:
                k, v = (row[0], row[1]) if lg == "en" else (row[1], row[1 + li])
                if J.get(k) != v: J[k] = v; n += 1
            out = json.dumps(J, ensure_ascii=False, separators=(",", ":")) if raw.count("\n") < 3 else json.dumps(J, ensure_ascii=False, indent=1, separators=(",", ": "))
            open(f, "w", encoding="utf-8").write(out)
            print(f, n)
print("ok")
