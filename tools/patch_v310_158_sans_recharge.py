# V310.158 (Thomas, 2/12 16h06) : sur ordinateur, « Nouvelle partie » et « Partie retrouvée » (connexion par adresse) ne rechargent plus la page.
# Le rechargement avait été mis pour libérer la mémoire des iPhone (V310.35, V310.49) : il reste sur téléphone, plus sur ordinateur.
import sys
p = sys.argv[1]; s = open(p).read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)

# fonction commune, juste avant confirmNew
rep("""function confirmNew() {""", """/* V310.158 (Thomas, 2/12 16h06 : « quand on met Nouvelle partie, le jeu redémarre, même chose avec Partie retrouvée, sur ordi c'est pas normal ») · sur ordinateur, on repart SANS recharger la page : la partie en cours est rangée comme au retour au menu, puis l'étape suivante part tout de suite · le téléphone garde le rechargement (mémoire des iPhone, V310.35 et V310.49) */
function restartInPlace(kind, next) { if (PHONE) return false;
  try { try { if (MIR.on || document.body.classList.contains("mir3d")) mirrorEnd(); } catch (e) {} G.started = false; G.emailGate = false; try { removePolice(); } catch (e) {} if (G.mission && G.mission.agent) scene.remove(G.mission.agent.mesh); G.mission = null; try { destBeacon.visible = false; } catch (e) {} if (meMesh) meMesh.visible = false; G.gpsDest = null;
    try { document.querySelectorAll(".notif,#lookCard,#guide").forEach(el => el.remove()); } catch (e) {} P = null; try { hideScreen(); } catch (e) {} titleScreen(); { const q = document.getElementById("quick"); if (q) delete q.dataset.go; }
    stat(kind + "-sans-recharge"); setTimeout(() => { try { next(); } catch (e) { console.warn("reprise", e); location.reload(); } }, 60); return true; } catch (e) { console.warn("sans recharge", e); return false; } }
function newGameNow() { const q = document.getElementById("quick"); if (q && G.mode === "title") q.click(); }
function confirmNew() {""")

# « Nouvelle partie » de l'accueil
rep("""  on("yes", () => { store.clear(); stat("nouvelle-partie-recharge"); try { sessionStorage.setItem("cst-after", "new"); } catch (e) {} location.reload(); }); on("no", titleScreen);
}""", """  on("yes", () => { store.clear(); if (restartInPlace("nouvelle-partie", newGameNow)) return; stat("nouvelle-partie-recharge"); try { sessionStorage.setItem("cst-after", "new"); } catch (e) {} location.reload(); }); on("no", titleScreen);
}""")

# « Recommencer de zéro » du menu en jeu
rep("""on("no", stopMenu), on("yes", () => { store.clear(); stat("nouvelle-partie-recharge"); try { sessionStorage.setItem("cst-after", "new"); } catch (e) {} location.reload(); })));""",
    """on("no", stopMenu), on("yes", () => { store.clear(); if (restartInPlace("nouvelle-partie-menu", newGameNow)) return; stat("nouvelle-partie-recharge"); try { sessionStorage.setItem("cst-after", "new"); } catch (e) {} location.reload(); })));""")

# « Changer de compte » : l'écran de connexion s'ouvre sans recharger
rep("""on("yes", () => { store.clear(); stat("autre-compte-recharge"); try { sessionStorage.setItem("cst-after", "login"); } catch (e) {} location.reload(); });""",
    """on("yes", () => { store.clear(); if (restartInPlace("autre-compte", () => { audioInit(); openLogin(null); })) return; stat("autre-compte-recharge"); try { sessionStorage.setItem("cst-after", "login"); } catch (e) {} location.reload(); });""")

# « Partie retrouvée » après le rêve : sur ordinateur, même chemin qu'avant le rêve (accueil puis « Continuer »), sans recharger
rep("""b.textContent = "✓ Partie retrouvée"; if (G.dreamPlayed) {""", """b.textContent = "✓ Partie retrouvée"; if (G.dreamPlayed && PHONE) { /* V310.158 : sur ordinateur, plus de rechargement (chemin du dessous) */""")

# le chemin « Partie retrouvée » sans rechargement range aussi le miroir (sinon la caméra restait dans la pièce du miroir, écran mauve)
rep("""G.emailGate = false; G.started = false; G.mission = null; P = null; try { hideScreen(); } catch (e) {} titleScreen(); const c = $("cont"); if (c) c.click(); }, 600); return; } }""",
    """G.emailGate = false; G.started = false; G.mission = null; P = null; try { if (MIR.on || document.body.classList.contains("mir3d")) mirrorEnd(); } catch (e) {} /* V310.158 */ try { hideScreen(); } catch (e) {} titleScreen(); const c = $("cont"); if (c) c.click(); }, 600); return; } }""")

open(p, 'w').write(s); print('OK sans recharge', p)
