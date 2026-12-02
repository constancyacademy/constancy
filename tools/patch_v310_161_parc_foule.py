# V310.161 · LE PARC DES DINOS PLUS VIVANT (Thomas, 2/12 16h14 : « il faut mettre 6, 5, 7, 8, 10 fois plus de monde, là il y a pas assez de monde »)
# Foules en instances (comme le stade et le centre commercial : un seul dessin par groupe, rien de calculé par image) : environ 110 visiteurs sur la place du centre des visiteurs
# (autour de la fontaine, hors musée et palmiers) et 120 sur les côtés de la grande allée (le milieu reste libre pour passer) · les 14 visiteurs animés existants restent
import sys
p = sys.argv[1]; s = open(p).read()
a = """try { buildAllee(); } catch (e) { console.warn("allée", e); }"""
assert s.count(a) == 1
s = s.replace(a, a + """ try { parkCrowd(); } catch (e) { console.warn("foule du parc", e); }""")
b = """function buildAllee() {"""
assert s.count(b) == 1
s = s.replace(b, """/* V310.161 (Thomas, 2/12 16h14 : « il faut 6 à 10 fois plus de monde dans le parc ») : foules en instances sur la place du centre des visiteurs et le long de la grande allée */
function parkCrowd() { if (LIGHT || !JUNGLE.gate || !JW || !JW.hub) return; const r = mulberry(4242), [hx, hz] = JW.hub, hy = Math.max(1, GH(hx, hz)) + 0.13, plaza = [], allee = [];
  for (let k = 0, n = 0; k < 600 && n < 110; k++) { const a = r() * Math.PI * 2, d = 29.5 + r() * 7; if (Math.cos(a) < -0.2 && Math.abs(Math.sin(a)) < 0.7) continue; const x = hx + Math.cos(a) * d, z = hz + Math.sin(a) * d; plaza.push(crowdPerson(x, hy, z, r() * 6.28, r, { sc: r() < 0.18 ? 0.62 : 1 })); n++; }
  const G0 = JUNGLE.gate, E = JTRACK[JTRACK.length - 1]; if (E) { const dx = E[0] - G0[0], dz = E[1] - G0[1], L = Math.hypot(dx, dz), ux = dx / L, uz = dz / L; for (let k = 0, n = 0; k < 600 && n < 120; k++) { const d = 12 + r() * (L - 22), sd = (r() < 0.5 ? -1 : 1) * (3.2 + r() * 3.6), x = G0[0] + ux * d - uz * sd, z = G0[1] + uz * d + ux * sd; if (isWater(x, z)) continue; allee.push(crowdPerson(x, Math.max(0.3, GH(x, z)) + 0.08, z, Math.atan2(ux, uz) + (r() < 0.5 ? 0 : Math.PI) + (r() - 0.5) * 0.8, r, { sc: r() < 0.18 ? 0.62 : 1 })); n++; } }
  if (plaza.length) crowdGroup("stand", plaza, { amp: 0.04, speed: 1.4, far: 420 }); if (allee.length) crowdGroup("stand", allee, { amp: 0.05, speed: 1.6, far: 420 }); window.__parcFoule = plaza.length + allee.length; }
function buildAllee() {""")
open(p, 'w').write(s); print('OK foule du parc', p)
