# V310.269 · Fumée de pneus (Thomas 15/12 10h09 : « on peut proposer tout type de couleur, et un mode multicolore où les couleurs changent au fur et à mesure qu'on avance, aux couleurs de Constancy City »)
# 8 choix : Rose (comme avant), Cyan, Violet, Blanc, Rouge, Vert, Orange, Constancy City (rose → cyan → violet → or, qui défile avec les mètres parcourus)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('const UNDER_COLS = [0xff2d95, 0x34e0ff, 0xb15cff, -1],',
    'const SMOKE_H = [[0.86, 0.1, 0.62], [0.52, 0.04, 0.6], [0.76, 0.05, 0.62], [0, 0, 0.92], [0.99, 0.03, 0.55], [0.36, 0.05, 0.55], [0.07, 0.04, 0.58], null], SMOKE_N = { fr: ["Rose", "Cyan", "Violet", "Blanc", "Rouge", "Vert", "Orange", "Constancy City"], en: ["Pink", "Cyan", "Violet", "White", "Red", "Green", "Orange", "Constancy City"] }, CITY_PAL = [0xff2d95, 0x34e0ff, 0xb15cff, 0xffd23f]; /* V310.269 */ const UNDER_COLS = [0xff2d95, 0x34e0ff, 0xb15cff, -1],')
rep('fr: ["Fumée de pneus colorée", "Nuage rose au freinage et dans les virages serrés."], en: ["Colored tire smoke", "Pink cloud when you brake hard or drift."] }',
    'fr: ["Fumée de pneus colorée", "8 couleurs au choix, ou le mode Constancy City qui change de couleur en roulant."], en: ["Colored tire smoke", "8 colors to pick from, or Constancy City mode that shifts color as you drive."] }')
rep(': id === "g10" ? [shT("Cœur", "Heart"), shT("Éclair", "Bolt")] : null, ci = (P.gadCol || {})[id] || 0;',
    ': id === "g10" ? [shT("Cœur", "Heart"), shT("Éclair", "Bolt")] : id === "g09" ? (LANG === "en" ? SMOKE_N.en : SMOKE_N.fr) : null, ci = (P.gadCol || {})[id] || 0;')
rep('let nx = 0, acc = 0; const wp = new THREE.Vector3();\n    tk.push((t, dt, v, brk, skid) => { acc += dt;',
    'let nx = 0, acc = 0, odo = 0; const wp = new THREE.Vector3(), sci = (P && P.gadCol && P.gadCol.g09) || 0, cc = new THREE.Color(), cc2 = new THREE.Color();\n    tk.push((t, dt, v, brk, skid) => { acc += dt; odo += Math.abs(v || 0) * dt;')
rep('q.s.material.color.setHSL(0.86 + Math.random() * 0.1, 1, 0.62); }',
    'const H = SMOKE_H[sci]; if (H) q.s.material.color.setHSL(H[0] + Math.random() * H[1], H[0] === 0 && H[1] === 0 ? 0 : 1, H[2]); else { const u = odo / 40, i0 = Math.floor(u) % CITY_PAL.length, f = u - Math.floor(u); cc.setHex(CITY_PAL[i0]); cc2.setHex(CITY_PAL[(i0 + 1) % CITY_PAL.length]); q.s.material.color.copy(cc).lerp(cc2, f); } }')
open(dst, "w", encoding="utf-8").write(s); print("ok")
