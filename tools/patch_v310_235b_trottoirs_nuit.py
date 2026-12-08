# V310.235b (Thomas, 8/12 17h34 : « les trottoirs sont très lumineux, tout ce qui est blanc, tel que les passages piétons […] le réglage qu'on a corrigé du sable ») · même remède que le sable (V310.195a)
# · trottoirs de la ville, passages piétons, pavés de l'esplanade, béton de l'aéroport : couleur de base un peu plus sourde de jour (-12 %) et assombris avec la nuit (jusqu'à -50 %, teinte froide)
# · le halo rose qui suit le perso et la voiture passe à 35 % sur le trottoir et les passages piétons, comme sur le sable
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "AURA.dimM" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('  walkM_ref = walkM;', '  walkM_ref = walkM; try { AURA.dimM = (AURA.dimM || []).concat([[walkM, 0.88], [curbM, 0.95]]); } catch (e) {} /* V310.235b */')
rep('const lineM = new THREE.MeshLambertMaterial({ color: 0xe9cf7a }); lineM_ref = lineM; const whiteM = new THREE.MeshLambertMaterial({ color: 0xdedbd2 });',
    'const lineM = new THREE.MeshLambertMaterial({ color: 0xe9cf7a }); lineM_ref = lineM; const whiteM = new THREE.MeshLambertMaterial({ color: 0xdedbd2 }); try { AURA.dimM = (AURA.dimM || []).concat([[whiteM, 0.82]]); } catch (e) {} /* V310.235b : passages piétons */')
rep('pave = new THREE.MeshLambertMaterial({ color: 0xd9d2c4, map: imgTex("pave", 30) }),', 'pave = new THREE.MeshLambertMaterial({ color: 0xd9d2c4, map: imgTex("pave", 30) }), _dimE = (() => { try { AURA.dimM = (AURA.dimM || []).concat([[pave, 0.88]]); } catch (e) {} })(),')
rep('const conc = new THREE.MeshLambertMaterial({ color: 0xe6e3dc, emissive: 0x2c2a33, map: imgTex("pave", 40) })', 'const conc = new THREE.MeshLambertMaterial({ color: 0xe6e3dc, emissive: 0x2c2a33, map: imgTex("pave", 40) }), _dimC = (() => { try { AURA.dimM = (AURA.dimM || []).concat([[conc, 0.9]]); } catch (e) {} return 0; })() /* V310.235b (corrigé 238 : erreur de syntaxe) */')
rep('if (o && AURA.light.intensity > 0 && surfAt(o.x, o.z) === "sable") AURA.light.intensity *= 0.35; }',
    'if (o && AURA.light.intensity > 0 && /^(sable|trottoir|dalle|pave|pavé|beton|béton)/.test(surfAt(o.x, o.z) || "")) AURA.light.intensity *= 0.35;\n    if (AURA.dimM) { const nk = typeof nightK === "number" ? nightK : 0; if (AURA.dimK !== Math.round(nk * 50)) { AURA.dimK = Math.round(nk * 50); AURA.dimM.forEach(([m, b]) => { if (!m.userData.c0) m.userData.c0 = m.color.clone(); const c0 = m.userData.c0; m.color.setRGB(c0.r * b * (1 - 0.5 * nk), c0.g * b * (1 - 0.48 * nk), c0.b * b * (1 - 0.42 * nk)); }); } } }')
open(p, "w", encoding="utf-8").write(s); print("235b ok")
