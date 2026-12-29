#!/usr/bin/env python3
# ROUES2 (fiche 22) : des roues qui tournent rond sur tous les véhicules. Rejouable : python3 tools/patch_graphiste_roues2.py [index.html] · témoin ?roues2=0
import os,sys
ici=os.path.dirname(os.path.abspath(__file__)); f=sys.argv[1] if len(sys.argv)>1 else os.path.join(ici,'..','index.html')
s=open(f,encoding='utf-8').read()
if 'const R2 = {' in s: print('ROUES2 déjà posé'); sys.exit(0)
def rem(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
bloc=open(os.path.join(ici,'graphiste_roues2','roues2.js'),encoding='utf-8').read()
rem('''    if (!by.wheels && (def.vc || by.texCol) && WHEELED.test(key) && key !== "bus") try { const all = [];''','''    if (R2.on && R2.T[key] && !by.wheels && !(R2.T[key].o && R2.T[key].o.sh)) try { const wr2 = R2.coupe(key, def, inner, rot, !!by.texCol || !def.vc); if (wr2) { wrap.userData.wr = wr2; by.r2 = 1; } } catch (e) { console.warn("roues2", key, e); }
    if (!by.r2 && !by.wheels && (def.vc || by.texCol) && WHEELED.test(key) && key !== "bus") try { const all = [];''')
rem('''if (/^(car_(?!.*pickup)|ambulance)/.test(key)) /*''','''if (/^(car_(?!.*pickup)|ambulance)/.test(key) && !(R2.on && R2.n[key])) /*''')
rem('''  const D = ROUE.T[key], M = MODELS[key], H = M && M.proto; if (!H || M.roue) return;''','''  const D = ROUE.T[key], M = MODELS[key], H = M && M.proto, r2 = R2.on && R2.T[key]; if (!H || M.roue) return; if (r2) { const [b, f] = r2.w; D.b = [b[0], b[1], b[5] || b[1], Math.max(0, b[3]), b[4]]; D.f = [f[0], f[1], f[5] || f[1], Math.max(0, f[3]), f[4]]; }''')
rem('''    const P = g.attributes.position.array, W = new Uint8Array(tot * 4), dans =''','''    if (r2) { const g3 = R2.shader(key, g); packNormals(g3); const m = new THREE.Mesh(g3, mat); m.name = L[0].name; m.castShadow = L[0].castShadow; m.receiveShadow = L[0].receiveShadow; lots.push(m); continue; }
    const P = g.attributes.position.array, W = new Uint8Array(tot * 4), dans =''')
rem('''wr = Math.max(wr, (bb.max.y - bb.min.y) / 2); gg.translate(-c.x, -c.y, -c.z);''','''wr = Math.max(wr, (bb.max.y - bb.min.y) / 2); gg.translate(-c.x, -c.y, -c.z); if (R2.on) try { R2.pans(gg, rot, by.wheels); } catch (e) { console.warn("roues2", key, e); }''')
rem('''new THREE.CylinderGeometry(0.0565, 0.0565, 0.022, 20)''','''new THREE.CylinderGeometry(0.0565, 0.0565, 0.022, R2.on ? 48 : 20)''')
rem('''b.rotation.x = k / 5 * Math.PI; w.add(b); } mesh.add(w); }));
  const sc = new THREE.Vector3(); mesh.getWorldScale(sc);''','''b.rotation.x = k / 5 * Math.PI; w.add(b); } mesh.add(w); }));
  const sc = new THREE.Vector3(); mesh.getWorldScale(sc); if (R2.on) { g.updateMatrixWorld(true); const v = new THREE.Vector3(); mesh.children.forEach(w => { if (w.name !== "wheelB") return; const E = R2.bus[w.position.z < 0 ? 0 : 1], x = w.position.x; v.set(0, E[1], E[0]); mesh.worldToLocal(v); w.position.set(x, v.y, v.z); const q = E[1] / (0.0565 * sc.y); w.scale.set(1, q, q); w.userData.r = E[1]; }); }''')
rem('''    spinWheels(carMesh, c.v, -c.s * 0.5, dt);
''','''    if (R2.on) try { R2.sol(carMesh, pitch); } catch (e) {}
    spinWheels(carMesh, c.v, -c.s * 0.5, dt);
''')
rem('''w.position.set(sx * xo, wr, z); w.rotation.y = sx * Math.PI / 2; fx.add(w);''','''w.position.set(sx * xo, wr, z); w.rotation.y = sx * Math.PI / 2; fx.add(w); if (R2.on && R2.n.car_nacre && NACV1) { const E = R2.T.car_nacre.w[1 - wi]; w.position.y = E[1]; w.position.z = E[0]; w.userData.r2a = 1; } /* ROUES2 : anneaux centrés sur les vraies roues */''')
rem('new THREE.TorusGeometry(r, r * 0.22, 8, 18)','new THREE.TorusGeometry(r, r * 0.22, 8, /[?&]roues2=0/.test(location.search) ? 18 : 32)')
a='/* V310.323 · ROUP (R134, suite)'
rem(a,bloc.rstrip('\n')+'\n'+a)
open(f,'w',encoding='utf-8').write(s); print('ROUES2 posé')
