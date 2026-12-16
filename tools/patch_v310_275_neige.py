# V310.275 · LOT 3 · NOËL COMPLET (dates de Thomas, 15/12 17h15 : « Le 22, tout doit être enneigé, absolument tout »)
# · du 20/12 : neige au pied du grand sapin
# · du 22/12 au 6/1 : toute la ville blanche (sol, routes, toits, voitures, arbres, ponts, campagne, Mont, archipel) par la couleur des matériaux
#   dans le shader (faces tournées vers le ciel blanches, façades à peine givrées) : 0 objet ajouté, 0 triangle de plus · rien à l'intérieur des bâtiments
# · traces de pneus grises dans la neige derrière la voiture
# · case de l'Avent du 24 : la Constancy City « Givre » (véhicule exclusif, au garage, à faire livrer depuis la concession)
# · la case de l'Avent suit la date simulée ?date= (tests)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
HOOK = r'''/* V310.275 · NEIGE PARTOUT DU 22/12 AU 6/1 : un seul réglage (SNOW.u) blanchit dans le shader tout ce qui regarde le ciel, sur tous les matériaux éclairés */
const SNOW = { u: { value: 0 }, k: 0, foot: null, day: -1 };
(function () { try { const MP = THREE.Material.prototype, base = MP.onBeforeCompile;
  const inj = function (sh) { if (!(this.isMeshLambertMaterial || this.isMeshPhongMaterial || this.isMeshStandardMaterial) || this.userData.noSnow) return; const v = sh.vertexShader, f = sh.fragmentShader; if (v.indexOf("#include <defaultnormal_vertex>") < 0 || f.indexOf("#include <alphamap_fragment>") < 0 || v.indexOf("vSnowUp") >= 0) return;
    sh.uniforms.uSnow = SNOW.u; sh.vertexShader = "varying float vSnowUp;\n" + v.replace("#include <defaultnormal_vertex>", "#include <defaultnormal_vertex>\n{ vec3 snN = objectNormal;\n#ifdef USE_INSTANCING\nsnN = mat3(instanceMatrix) * snN;\n#endif\nvSnowUp = normalize(mat3(modelMatrix) * snN).y; }");
    sh.fragmentShader = "uniform float uSnow;\nvarying float vSnowUp;\n" + f.replace("#include <alphamap_fragment>", "#include <alphamap_fragment>\nif (uSnow > 0.0) diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.92, 0.94, 0.97), uSnow * (smoothstep(0.35, 0.8, vSnowUp) * 0.9 + 0.06));"); };
  Object.defineProperty(MP, "onBeforeCompile", { configurable: true, get() { const own = this.__obc; return function (sh, r) { if (own) own.call(this, sh, r); try { inj.call(this, sh); } catch (e) {} }; }, set(fn) { this.__obc = fn; } });
  MP.customProgramCacheKey = function () { return (this.__obc || base).toString(); }; } catch (e) { console.warn("neige", e); } })();
function snowTick(dt) { try { const d = typeof xmasDay === "function" ? xmasDay() : 0, on = d >= 22 && d <= 37, inside = !!G.inside;
    const t = on && !inside ? 1 : 0; SNOW.k += (t - SNOW.k) * Math.min(1, dt * (inside ? 8 : 1.5)); if (Math.abs(SNOW.k - t) < 0.002) SNOW.k = t; SNOW.u.value = SNOW.k;
    if (on && !SNOW.st && SNOW.k > 0.5 && G.mode === "play") { SNOW.st = 1; try { stat("noel-ville-blanche"); } catch (e) {} }
    if (d !== SNOW.day || (!SNOW.foot && XM.built)) { SNOW.day = d; if (d >= 20 && d <= 37 && XM.built && !SNOW.foot) { const g = new THREE.CircleGeometry(9, 40); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, new THREE.MeshLambertMaterial({ color: 0xf2f5fa, polygonOffset: true, polygonOffsetFactor: -2 })); m.position.set(XM.X, GH(XM.X, XM.Z) + 0.05, XM.Z); m.name = "neige-sapin"; scene.add(m); SNOW.foot = m; }
      if (SNOW.foot) SNOW.foot.visible = d >= 20 && d <= 37; } } catch (e) {} }
'''
rep('const BUDH = { list: [], t: 0, hid: new Set(), v: new WeakMap(), st: 0 };', HOOK + 'const BUDH = { list: [], t: 0, hid: new Set(), v: new WeakMap(), st: 0 };')
rep('try { cullInst(camera); } catch (e) {} renderer.render(scene, camera); noirTest(); }', 'try { cullInst(camera); } catch (e) {} try { const tn = performance.now(); snowTick(Math.min(0.1, (tn - (SNOW.t0 || tn)) / 1000)); SNOW.t0 = tn; } catch (e) {} renderer.render(scene, camera); noirTest(); }')
# traces de pneus dans la neige
rep('const offT = !onRoad && sp > 2.5 && !(G.ride && RIDES[G.ride.kind] && RIDES[G.ride.kind].boat);', 'const boatT = !!(G.ride && RIDES[G.ride.kind] && RIDES[G.ride.kind].boat), snowT = SNOW.k > 0.5 && sp > 2.5 && !boatT, offT = (!onRoad && sp > 2.5 && !boatT) || snowT; /* V310.275 : traces dans la neige */')
rep('if (SKID.k < 0.25 && !offT) { SKID.last = null; return; }', 'if (SKID.dirt.material.__sn !== (SNOW.k > 0.5)) { const on = SNOW.k > 0.5; SKID.dirt.material.__sn = on; SKID.dirt.material.color.setHex(on ? 0x7e8894 : 0x3a2a18); SKID.dirt.material.opacity = on ? 0.5 : 0.32; }\n  if (SKID.k < 0.25 && !offT) { SKID.last = null; return; }')
rep('gy = offT ? GH(c.x, c.z) + 0.05 : 0.04;', 'gy = offT && !onRoad ? GH(c.x, c.z) + 0.05 : 0.04;')
# case du 24 : vrai véhicule d'hiver
rep('{ id: "nacre",    name: "Constancy City",          price: 1000000, max: 112, color: 0xf4f2ee, statut: 60 }\n];', '{ id: "nacre",    name: "Constancy City",          price: 1000000, max: 112, color: 0xf4f2ee, statut: 60 },\n  { id: "givre",    name: "Constancy City Givre",    price: 0, max: 60, color: 0xd8ecfa, statut: 0, ex: true } /* V310.275 : case de l\'Avent du 24, jamais en vente */\n];')
rep('const CAR_MODEL = { or: "car_or",', 'const CAR_MODEL = { givre: "car_nacre", or: "car_or",')
rep('function advDay() { const d = new Date();', 'function advDay() { const d = nowD();')
rep('<button class="btn" id="advGo" type="button">Ouvrir · +${fmtSp(advGift(n))} $</button><div class="cw">${n < 24 ? "Le 24 : un véhicule d\'hiver" : "Joyeux Noël !"}</div>`',
    '<button class="btn" id="advGo" type="button">Ouvrir · +${fmtSp(advGift(n))} $${n === 24 ? " + Constancy City Givre" : ""}</button><div class="cw">${n < 24 ? "Le 24 : un véhicule d\'hiver" : "Joyeux Noël ! Ton véhicule d\'hiver est au garage."}</div>`')
rep('P.advent = P.advent || {}; P.advent[n] = 1; addCash(advGift(n), true); saveNow();', 'P.advent = P.advent || {}; P.advent[n] = 1; addCash(advGift(n), true); if (n === 24 && !(P.cars || []).includes("givre")) { P.cars.push("givre"); stat("avent-givre"); setTimeout(() => { try { notify("gold", "🎄 <b>Constancy City Givre</b> : ton véhicule d\'hiver est au garage. Fais-la livrer depuis la Concession.", 9); } catch (e) {} }, 1800); } saveNow();')
# jamais en vente : vitrine, concessions, prochaine voiture
rep('CARS.slice(1).forEach((c, k) => {', 'CARS.slice(1).filter(c => !c.ex).forEach((c, k) => {')
rep('const nxt = CARS.find(c => !P.cars.includes(c.id));', 'const nxt = CARS.find(c => !c.ex && !P.cars.includes(c.id));')
rep('<h3 style="margin-top:10px">Voitures</h3>` + CARS.map(c => {', '<h3 style="margin-top:10px">Voitures</h3>` + CARS.filter(c => !c.ex || P.cars.includes(c.id)).map(c => {')
rep('${CARS.map(c => { const own = P.cars.includes(c.id), cur = P.car === c.id; return `<div class="shop-item">', '${CARS.filter(c => !c.ex || P.cars.includes(c.id)).map(c => { const own = P.cars.includes(c.id), cur = P.car === c.id; return `<div class="shop-item">')
rep('CARS.forEach(c => { if (!P.cars.includes(c.id)) P.cars.push(c.id); });', 'CARS.forEach(c => { if (!c.ex && !P.cars.includes(c.id)) P.cars.push(c.id); });')
rep('WX.target = wxTarget();', 'WX.target = SNOW.k > 0.5 ? 0 : wxTarget(); /* V310.275 : pas de pluie sur la ville enneigée */')
open(dst, "w", encoding="utf-8").write(s); print("ok")
