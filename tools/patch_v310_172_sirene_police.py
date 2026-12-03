# V310.172 · tâche 9c de l'expert jeu (MODIFICATION, « sirène de police ») : la voiture de police du trafic, une fois prise par le joueur, a sa sirène et ses gyrophares
# comme l'ambulance (touche H ou bouton SIRÈNE) · barre rouge et bleue posée à la hauteur du toit de la voiture de police (mesurée sur son modèle), moteur de voiture gardé
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('amb: !!(n.r.amb || (n.r.mesh && n.r.mesh.userData.patrol === "ambulance")) };',
    'amb: !!(n.r.amb || (n.r.mesh && /^(ambulance|car_police)$/.test(n.r.mesh.userData.patrol || ""))), police: !!(n.r.mesh && n.r.mesh.userData.patrol === "car_police") }; /* V310.172 : la police a sa sirène */')
rep('G.ride.snd = G.ride.amb ? "ambu" : sf.f;', 'G.ride.snd = G.ride.amb && !G.ride.police ? "ambu" : sf.f;')
rep('if (G.ride.amb) { if (!carMesh.userData.ambL) ambLights(carMesh); help("<b>Ambulance</b> : appuie sur <b>SIRÈNE</b> (touche H) pour allumer la sirène et les gyrophares.", 6); }',
    'if (G.ride.amb) { if (!carMesh.userData.ambL) ambLights(carMesh); help(G.ride.police ? "<b>Police</b> : appuie sur <b>SIRÈNE</b> (touche H) pour allumer la sirène et les gyrophares." : "<b>Ambulance</b> : appuie sur <b>SIRÈNE</b> (touche H) pour allumer la sirène et les gyrophares.", 6); try { stat(G.ride.police ? "police-prise" : "ambulance-prise"); } catch (e) {} }')
rep('function ambLights(mesh) { const hy = MODELS.ambulance ? MODELS.ambulance.size.y : 2.8,',
    'function ambLights(mesh) { const pk = mesh.userData && mesh.userData.patrol === "car_police" ? "car_police" : "ambulance", hy = MODELS[pk] ? MODELS[pk].size.y : (pk === "car_police" ? 1.5 : 2.8), zz = pk === "car_police" ? -0.15 : 0.6, /* V310.172 : barre posée sur le toit de la voiture de police aussi */')
rep('b.position.set(x, hy + 0.08, 0.6); mesh.add(b); }); mesh.userData.ambL = { red, blue }; }', 'b.position.set(x, hy + 0.08, zz); mesh.add(b); }); mesh.userData.ambL = { red, blue }; }')
open(p, "w", encoding="utf-8").write(s); print("OK sirène police", p)
