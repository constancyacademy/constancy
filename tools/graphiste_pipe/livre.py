import glob
# Livraison : copie les modèles allégés dans le Contexte (noms à la syntaxe), assemble les planches par famille et écrit le document vivant.
import os, re, shutil, subprocess, sys, datetime
T = '/home/user/t'; CTX = '/mnt/project-files/'
DST = CTX + '• Jeu · Modèles 3D allégés [Tripo]/'; RAW = CTX + '• Jeu · Modèles 3D bruts [Tripo]/'; CAP = CTX + '• Jeu · Captures/'; DOC = CTX + '• Documents/• Graphiste · Modèles 3D.txt'
rows = {}; order = []
for l in open(f'{T}/pipe/modeles.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    c = l.rstrip('\n').split('\t'); rows[c[0]] = c; order.append(c[0])
mes = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(f'{T}/opt/final/mesures_tout.tsv', encoding='utf-8')}
FILE = {}  # clé → lot de la file du • Planificateur
for lot, ks in {'L2': 'arch balloons disco n2027 garland horn conehat cannon2 glasses2 glasses cannon tophat tophat2', 'L6': 'clock stage trophy', 'LM1': 'fragile plant coolbag tvbox bouquet pizza cake aquarium',
                'LM3': 'armored lightbar bundle cashbag stretcher battery', 'LM4': 'tanker lavarock meteor slab cart sheet bincrush sign volcano1 volcano2', 'LM5': 'treadmill dumbbells squat bench',
                'LM6': 'cashpile blimp', 'LM7': 'biplane stand stuntbus ramp firering', 'LM8': 'terrace schoolbus leaftruck egg', 'LM9': 'gbougies bbougies', 'D4 et LM3': 'velo', 'LV': 'barricade heli', 'L4': 'tower gantry doghat catbeanie signair signgreen pedsignal', 'L7': 'parachute wreck', 'L8': 'igloo iceboat iceramp cones startarch icehut',
                'D2': 'chickens calf sheep pig fence scarecrow windmill silo barn', 'D3': 'coaster carousel gate',
                'LG6': 'bin news meter dumpster planter ac cooling fwindow fac fawning fneon fescape fbalcony fshop rtank rboard fsignr fsignb rdish rchimney flamp fflower fshutter fscaff phone mailbox bikes roadwork cafe rpergola fneonf fneonp fneonc fneoni', 'LG7': 'sedan taxi truck truck2 taxi2 wagon muscle bus police coupe minivan hatch pickup suv'}.items():
    for k in ks.split(): FILE[k] = lot
ETAT = {'glasses': 'Écarté : Se lit « 20O7 », remplacé par « Lunettes 2027 bis »', 'cannon': 'Écarté : Ressemble à une lunette sur trépied, remplacé par « Canon à confettis bis »',
        'taxi': 'Écarté : Emblème de calandre trop proche d\'une vraie marque, remplacé par « Taxi sans emblème »', 'truck': 'Écarté : Emblème de calandre, remplacé par « Camion de livraison blanc »',
        'tophat': 'Écarté : Paillettes en pointes, trou sous le ruban, remplacé par « Haut-de-forme pailleté bis »',
        'fneon': 'Écarté : Cadre abîmé par une tache blanche, remplacé par les enseignes du 23.12.2026', 'fneonc': 'Écarté : Disque du panneau abîmé dans le modèle brut',
        'fsignr': 'Prêt · Panneau vide, non retenu pour l\'avenue du départ (fait « écran éteint » de jour)', 'fsignb': 'Prêt · Panneau vide, non retenu pour l\'avenue du départ (fait « écran éteint » de jour)',
        'fneonf': 'Prêt · Posé dans la proposition LG6 de l\'avenue du départ', 'fneonp': 'Prêt · Posé dans la proposition LG6 de l\'avenue du départ', 'fneoni': 'Prêt · Posé dans la proposition LG6 de l\'avenue du départ', 'fawning': 'Prêt · Posé dans la proposition LG6 de l\'avenue du départ', 'silo': 'Prêt · Refait au tour (cylindre propre, tôle ondulée dans la texture)', 'disco': 'Prêt · Refaite au tour le 23.12 (boule bien ronde, 912 triangles)', 'cooling': 'Prêt · Cuve refaite au tour le 23.12, châssis allégé à part', 'rboard': 'Prêt · Face plane sans reflets ondulés (arêtes vives, 23.12)', 'egg': 'Prêt · Refait le 23.12 (l\'œuf sortait en caillou à facettes : Il est refait au tour sur son axe, le nid est allégé à part)', 'volcano1': 'À refaire : Tas de roches trop plat', 'volcano2': 'À refaire : Tas de roches trop plat'}
for k in 'truck2 taxi2 wagon muscle bus police coupe minivan hatch pickup suv sedan armored tanker schoolbus leaftruck stuntbus'.split(): ETAT[k] = 'Prêt · Calandre à contrôler (emblème générique à effacer avant le jeu)'
for k in 'barn windmill fence pig sheep'.split(): ETAT[k] = 'En réserve : Existe déjà en 3D dans le jeu, ne remplace rien sans le oui de Thomas'
def cree(k):  # date de création, lue dans le nom du fichier brut
    m = re.search(r'\[(\d\d\.\d\d\.\d{4})\]', os.path.realpath(f'{T}/raw/{k}.glb')); return m.group(1) if m else '22.12.2026'
os.makedirs(DST, exist_ok=True)
fam = lambda k: rows[k][8].split(' · ')[0]
FAMS = ['Nouvel An', "Fin d'année", 'Véhicule', 'Deux-roues', 'Mission', 'Salle', 'Monde', 'Dinosaure', 'Mobilier', 'Décor', 'Façade', 'Toit', 'Glace', 'Campagne']
keys = sorted([k for k in order if k in mes], key=lambda k: (FAMS.index(fam(k)) if fam(k) in FAMS else 99, order.index(k)))
ok = [k for k in keys if not ETAT.get(k, 'Prêt').startswith(('Écarté', 'À refaire'))]
# 1) copie des allégés prêts
want = set()
for k in ok:
    n = f'• {rows[k][8]} [Allégé].glb'; want.add(n); shutil.copyfile(f'{T}/opt/final/{k}.glb', DST + n)
TOUS = [l.rstrip('\n').split('\t') for l in open(f'{T}/w6/persos.tsv', encoding='utf-8') if l.strip()]; PDATE = {c[0]: (c[3] if len(c) > 3 else '22.12.2026') for c in TOUS}; TOUS = [tuple(c[:3]) for c in TOUS]
LM3K = ('cyclist', 'driver'); PERS = [c for c in TOUS if not c[0].startswith('eleve') and c[0] not in LM3K]; ELE = [c for c in TOUS if c[0].startswith('eleve')]; P3 = [c for c in TOUS if c[0] in LM3K]; PM = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(f'{T}/w6/p/mesures.tsv', encoding='utf-8') if l.strip()}
for k, rawn, nom in TOUS:  # personnages à squelette : allégés et animés par pipe/geste.mjs
    n = f'• Personnage · {nom} [Allégé].glb'; want.add(n); shutil.copyfile(f'{T}/w6/p/{k}.glb', DST + n)
LEG = [l.rstrip('\n').split('\t') for l in open(f'{T}/w6/leger2/mesures.tsv', encoding='utf-8') if l.strip()] if os.path.exists(f'{T}/w6/leger2/mesures.tsv') else []
for k, nom, tr, oc, zp in LEG:  # version légère des clients de LM1 et des élèves (3 000 triangles, couleur seule 256 px) : même nom, « [Léger] »
    shutil.copyfile(f'{T}/w6/leger2/{k}.glb', DST + f'• Personnage · {nom} [Léger].glb')
LEGE = [x for x in LEG if x[0].startswith('eleve')]; LEG3 = {x[0]: x for x in LEG if x[0] in LM3K}; LEG = [x for x in LEG if not x[0].startswith('eleve') and x[0] not in LM3K]
# bébé Rex (son propre squelette, w7/rex_rig.mjs) et accessoires tenus en main (vraie taille, origine à la prise, pipe/prop_norm.py)
AUTRES = [(f'{T}/w7/out/bebe_rex.glb', '• Dinosaure · Bébé Rex [Allégé].glb'), (f'{T}/w8/camera.glb', '• Accessoire · Appareil photo [Allégé].glb'), (f'{T}/w8/nozzle.glb', '• Accessoire · Lance du pompier [Allégé].glb')]
for src, n in AUTRES:
    if os.path.exists(src): want.add(n); shutil.copyfile(src, DST + n)
CARTE = '/mnt/project-files/• Jeu · Carte d\'appel [LM9]/'
POR = [l.rstrip('\n').split('\t') for l in open(f'{T}/w6/portrait/mesures.tsv', encoding='utf-8') if l.strip()] if os.path.exists(f'{T}/w6/portrait/mesures.tsv') else []
for k, nom, col, oc in POR:  # portraits de la carte d'appel : buste de face, fond uni, à côté du personnage
    os.makedirs(CARTE, exist_ok=True); shutil.copyfile(f'{T}/w6/portrait/out/{k}_384_q88.webp', CARTE + f'• Portrait · {nom} [384 px].webp')
for f in sorted(glob.glob(f'{T}/carte/*.svg')): shutil.copyfile(f, CARTE + os.path.basename(f))  # colis et timbres en traits simples
for f in os.listdir(DST):
    if f.endswith(' [Allégé].glb') and f not in want: os.remove(DST + f)  # une version écartée ne reste pas à côté des prêtes · les « [Refait] » (clients) ne sont jamais touchés
# 2) planches par groupes
groups = [('1 · Nouvel An et fin d\'année', [k for k in ok if fam(k) in ('Nouvel An', "Fin d'année")]), ('2 · Véhicules', [k for k in ok if fam(k) == 'Véhicule']),
          ('3 · Missions', [k for k in ok if fam(k) == 'Mission']), ('4 · Salle, monde, mobilier', [k for k in ok if fam(k) in ('Salle', 'Monde', 'Dinosaure', 'Mobilier', 'Décor')]),
          ('5 · Façades et toits', [k for k in ok if fam(k) in ('Façade', 'Toit')]), ('6 · Glace et campagne', [k for k in ok if fam(k) in ('Glace', 'Campagne')])]
planches = []
for name, ks in groups:
    for i in range(0, len(ks), 12):
        part = ks[i:i + 12]; suf = '' if len(ks) <= 12 else f' · {i // 12 + 1}'
        out = f'{CAP}• Graphiste · Planche avant et après [{name}{suf}].jpg'
        if not os.environ.get('SANS_PLANCHES'): subprocess.run([f'{T}/venv/bin/python', '-I', f'{T}/pipe/grid.py', f'{T}/opt/final/mesures_tout.tsv', f'{T}/pipe/modeles.tsv', out] + part, check=True)   # SANS_PLANCHES=1 : les planches avant et après restent telles quelles (aucun objet n'a changé)
        planches.append(out)
for f in os.listdir(CAP):
    if f.startswith('• Graphiste · Planche avant et après [') and CAP + f not in planches: os.remove(CAP + f)
# 3) document vivant
now = sys.argv[1] if len(sys.argv) > 1 else ''
ko = lambda o: f'{int(o) / 1000:.0f} Ko'; vg = lambda x: f'{x:.1f}'.replace('.', ','); sp = lambda n: f'{int(n):,}'.replace(',', ' ')
L = []
L += ['• GRAPHISTE · MODÈLES 3D [TRIPO]', '━━━━━━━━━━━━━━━━━━━━━━━━━━━━', f'Document vivant du fil • Graphiste. Dernière mise à jour : {now}.', '',
      'EN BREF', f'· {len([f for f in os.listdir(RAW) if f.endswith(".glb")])} modèles bruts générés et gardés (plan Max actif, créés le 22.12 et le 23.12.2026, date dans le nom de chaque fichier, tous privés).',
      f'· {len(ok)} modèles allégés prêts : {sum(int(mes[k][5]) for k in ok) / 1e6:.0f} Mo bruts → {vg(sum(int(mes[k][6]) for k in ok) / 1e6)} Mo, soit {sum(int(mes[k][6]) for k in ok) / len(ok) / 1000:.0f} Ko en moyenne.',
      f'· {len(keys) - len(ok)} écartés ou à refaire (gardés bruts, absents du dossier des allégés) · {len([k for k in ok if ETAT.get(k, "").startswith("En réserve")])} en réserve (doublons de ce que le jeu a déjà).',
      f'· {len(PERS)} personnages allégés et animés : {sum(int(PM[k][4]) for k, _, _ in PERS) / 1e6:.0f} Mo bruts → {vg(sum(int(PM[k][5]) for k, _, _ in PERS) / 1e6)} Mo, soit {sum(int(PM[k][5]) for k, _, _ in PERS) / len(PERS) / 1000:.0f} Ko en moyenne, 8 à 11 gestes chacun (5 gestes de client, pouce levé, attente, marche et les gestes de leur rôle).',
      f'· {len(LEG)} clients de LM1 aussi en version légère : {sum(int(x[3]) for x in LEG) / len(LEG) / 1000:.0f} Ko en moyenne (3 000 triangles, 1 texture de 256 px).',
      f'· {len(ELE)} élèves du bus (LM8), 12 gestes chacun, debout et assis : {sum(int(PM[k][5]) for k, _, _ in ELE) / len(ELE) / 1000:.0f} Ko en moyenne, et {sum(int(x[3]) for x in LEGE) / max(1, len(LEGE)) / 1000:.0f} Ko en version légère.',
      f'· {len(P3)} personnages de LM3, le blessé à vélo ({PM["cyclist"][6].split()[0]} gestes, assis et allongé) et la conductrice en panne ({PM["driver"][6].split()[0]} gestes) : {" et ".join(ko(PM[k][5]) for k, _, _ in P3)}, {" et ".join(ko(LEG3[k][3]) for k, _, _ in P3)} en version légère.',
      f'· Bébé Rex (LM8) : {os.path.getsize(T + "/w7/out/bebe_rex.glb") / 1000:.0f} Ko, son propre squelette de 17 os, 5 gestes.',
      f'· 2 accessoires tenus en main : Appareil photo ({os.path.getsize(T + "/w8/camera.glb") / 1000:.0f} Ko, LM3) et lance du pompier ({os.path.getsize(T + "/w8/nozzle.glb") / 1000:.0f} Ko, LM4), avec leur pose dans la main.',
      '· Dessins au trait pour l\'interface, sans texte : 5 timbres et le colis (LM9), 3 médailles et 5 trophées (LM2), 16 pictos et trophées (jauge du colis LM1, événements LM4, police LV2, radios LV3).',
      '· 4 clients de la livraison refaits (taille, pieds au sol, 6 gestes) : Proposition à part, voir plus bas.', '· Aucun modèle n\'est encore posé dans le jeu. Rien n\'entre dans une version sans le • Développeur, le ✅ du • Testeur et le oui de Thomas.', '',
      'OÙ SONT LES FICHIERS', '· Bruts, Mac : Téléchargements › • B2 · Constancy™ › • Modèles 3D · Tripo [Bruts]', '· Bruts, Contexte : /mnt/project-files/• Jeu · Modèles 3D bruts [Tripo]/ (copie identique, md5 contrôlés par le • Ménage)',
      '· Allégés, Contexte : /mnt/project-files/• Jeu · Modèles 3D allégés [Tripo]/ (« • Famille · Nom [Allégé].glb », et « • Personnage · Client N … [Refait].glb » pour les 4 clients)', '· Planches avant et après : /mnt/project-files/• Jeu · Captures/• Graphiste · Planche avant et après [...].jpg', '· Planches des personnages : /mnt/project-files/• Jeu · Captures/• Graphiste · Personnages et leurs gestes [Avant et après · 1].jpg et [Avant et après · 2].jpg', '· Planche des gestes de mission : /mnt/project-files/• Jeu · Captures/• Graphiste · Gestes de mission [Par rôle].jpg', '· Planche de LM8 : /mnt/project-files/• Jeu · Captures/• Graphiste · Élèves du bus et bébé Rex [LM8].jpg', '· Planche des accessoires : /mnt/project-files/• Jeu · Captures/• Graphiste · Accessoires tenus en main [LM3 et LM4].jpg', '',
      'RÈGLES SUIVIES', '· Licence : Seuls les modèles créés avec le plan Max actif (depuis le 22.12.2026) entrent dans le jeu. Rien de la période gratuite. La date de création de chaque modèle est dans la liste.', '· Aucune vraie marque, aucun logo, aucun texte français. Le mot « POLICE » de la barrière est le seul texte.',
      '· Règle du • Planificateur : Moins de 300 Ko, moins de 8 000 triangles (1 500 si vu de loin), texture 512 px (1 024 px pour les véhicules et les grands décors), instancié si répété, chargé à moins de 250 m.',
      '· Règle du • Producteur : Modèles posés un par un au banc « petite machine », jamais en masse avant G6.', '',
      'FORMAT DES ALLÉGÉS (identique aux modèles déjà dans le jeu, dossier assets/3d)', '· GLB à un seul maillage et une seule matière : 1 dessin par modèle.', '· Compression meshopt + quantification + texture WebP (EXT_meshopt_compression, KHR_mesh_quantization, EXT_texture_webp) : Le décodeur du jeu (V310.13) les lit déjà.',
      '· Une seule texture de couleur. Les reflets (or, argent, chrome, facettes) et le petit relief sont cuits dedans : Aucune texture de relief ni de métal, donc aucun coût de plus à l\'affichage.',
      '· Matière : metalness 0, roughness 0,8. Compatible avec le chargement actuel (new THREE.GLTFLoader().load, comme SNW_DEF) et avec prepModel.', '· Repère : Base posée à y = 0, centré en x et z, plus grande dimension = 1. La hauteur réelle se règle à la pose (comme h dans SNW_DEF).', '',
      'RECETTE (outils dans /home/user/t/pipe du fil, éphémères, à recréer depuis ce texte si besoin)', '1. Soudure des sommets, lissage léger si besoin, simplification meshopt jusqu\'au nombre de triangles visé, normales recalculées.',
      '2. Nouveau dépliage UV (xatlas), puis couleur recuite depuis le modèle brut (1,5 à 3 millions de points, contrôle du côté de la surface pour les coques fines).', '3. Options : Relief du brut cuit dans la couleur, reflets de studio cuits sur les parties métalliques, métal uniforme pour les ballons.',
      '   Faces plates pour le mobilier et les objets à panneaux (47 modèles recuits le 23.12.2026) : Seules les grandes zones planes prennent leur normale exacte, les parties rondes ou bosselées restent lisses. Panneaux, vitres, cadrans et cartons sans dégradé en éventail. Arêtes vives partout pour les 5 objets faits seulement de panneaux (carton de télé, boîtes à pizza, panneaux de direction, panneau d\'affichage). Projection de dehors le long de la normale pour le tricot et le feuillage (la couleur vue de l\'extérieur, pas celle des creux).',
      '   Objet rond refait au tour (silo) : Le profil est relevé sur le brut, le cylindre est propre et la tôle ondulée part dans la texture (384 triangles au lieu de 2 000 froissés).',
      '   Objet lisse sur un socle touffu (œuf dans son nid) : La simplification donnait presque tout aux brindilles. Le haut est refait au tour sur son propre axe, même penché, et le reste est allégé à part.',
      '4. Emballage : WebP qualité 62 à 76, quantification 14 / 8 / 12 bits, meshopt.', '',
      'À SAVOIR POUR LA POSE', '· Chiffres « 2027 » : Les ampoules peuvent briller la nuit avec emissiveMap = map et une couleur d\'émission chaude (comme les bonshommes de neige). Un masque d\'émission des seules ampoules est possible sur demande.',
      '· Arche de ballons : 7 986 triangles et 245 Ko. Une arche faite dans le code (sphères instanciées) serait plus légère si elle est répétée, à voir avec le • Développeur.', '· Grappe de ballons : 3 tailles = 3 échelles du même modèle.',
      '· Véhicules : 8 000 triangles et 1 024 px, roues solidaires de la caisse (pas de roues qui tournent). Version lointaine à 1 500 triangles à produire avant tout usage dans le trafic (LG7).',
      '· Façades et toits (LG6) : Dos plat, à plaquer contre un mur. Une première pose est proposée sur la branche graphiste-rendu (drapeau ?lg6=1, coupé par défaut) : 78 stores en relief et 3 enseignes néon sur l\'avenue du départ, en 5 séries instanciées, chargés après l\'entrée en jeu. +5 dessins par image, 147 Ko (versions à texture 256 px, fichiers assets/3d/lg6_*.glb de la branche). Planche : « • Jeu · Captures/• Graphiste · Avenue du départ avant et après [LG6 · Proposition].jpg ». Détail : Section LG6 de « • Documents/• Graphiste · Rendu.txt ». Rien ne se pose en masse avant la fluidité.',
      '· Enseignes néon : Aucun texte, aucune marque. Figure sur la face avant (+z). Le tube brille la nuit avec emissiveMap = map. Pour une enseigne en drapeau lisible dans les deux sens : Deux exemplaires dos à dos.', '',
      'CLIENTS DE LA LIVRAISON [Refait] (proposition, touche à du validé : Attend le oui de Thomas)',
      '· Défauts du jeu actuel, signalés et non corrigés dans le code : Le client mesure 0,86 m et flotte à 0,89 m du sol (boîte mal lue sur des positions quantifiées), et son geste greet_01 avance puis revient d\'un coup à chaque boucle.',
      '· Les 4 fichiers refaits donnent 1,75 m et pieds au sol sans changer une ligne de code. 6 gestes : greet_big (grand signe, joué par défaut), jump (saut de joie), take_box (prend le colis, à jouer une fois), dance, defeat, greet_01 d\'origine.',
      '· 871 Ko au lieu de 926 Ko pour les 4, mêmes triangles et mêmes textures. Fichiers : branche graphiste-rendu, tools/graphiste_clients/, outil de report des gestes tools/graphiste_geste.mjs.',
      '· Planche : /mnt/project-files/• Jeu · Captures/• Graphiste · Clients de la livraison [Avant et après].jpg', '',
      f'LISTE DES MODÈLES ({len(keys)})', 'Nom · Lot de la file · Créé le · Triangles brut → allégé · Poids brut → allégé · Texture · État']
cur = None
for k in keys:
    f = fam(k)
    if f != cur: L += ['', f.upper()]; cur = f
    m = mes[k]; L.append(f'· {rows[k][8]} · {FILE.get(k, "hors file")} · {cree(k)} · {sp(m[1])} → {sp(m[2])} · {vg(int(m[5]) / 1e6)} Mo → {ko(m[6])} · {m[4]} px · {ETAT.get(k, "Prêt")}')
L += ['· Mission · Aquarium (première version) · LM1 · brut gardé · Écarté : Meuble en bois cassé, remplacé par « Aquarium sans meuble »', '',
      f'PERSONNAGES [Allégé] ({len(PERS)}, créés le 22.12.2026)',
      '· Format : Celui des clients déjà dans le jeu (assets/3d/client1.glb). Un maillage, 7 500 triangles, squelette de 65 os (mixamorig), 3 textures WebP de 512 px (couleur, relief, rugosité), compression meshopt.',
      '· Taille : Positions en nombres flottants à la vraie taille, hauteur de 0 à 1. Le code actuel (clwLoad) leur donne 1,75 m, pieds au sol, sans rien changer.',
      '· 5 gestes de client reportés depuis le chef cuisinier, 12 images par seconde, 23 pistes : greet_big (grand signe, 3,6 s, en premier donc joué par défaut), jump (saut de joie, 1,3 s), take_box (prend le colis, 2,6 s, à jouer une fois), dance (4,8 s), defeat (dépit, 4,4 s).',
      '· Gestes repris des passants du jeu (assets/anims.json et assets/anims_mixamo.json, les mouvements des piétons, aucun crédit Tripo), en boucle, sur place, pieds au sol : idle (attente, 2,5 s) et walk (marche, 1,33 s) pour tous · talk (parle avec les mains, 2,9 s) pour le responsable et la répartitrice · run (course, 0,93 s) et push (pousse le brancard, 2,67 s) pour les soignants · run pour le pompier · drive (assise au volant, les deux mains sur le volant) et sit (assise, mains sur les genoux) pour Mamie Josette, la mamie du rodéo de LM8.',
      '· Gestes de rôle créés dans Tripo le 23.12.2026 sur le chef cuisinier (14 gestes par texte, 280 crédits, et des gestes prédéfinis gratuits), puis reportés sur chaque rôle :',
      '    thumb (pouce levé, 3,4 s, à jouer une fois, doigts de la main droite animés) pour tous',
      '    watch (regarde sa montre, 2,7 s, à jouer une fois) pour les 4 clients de LM1',
      '    photo (lève l\'appareil et photographie, 5 s, en boucle) pour le touriste et le photographe',
      '    talkie (parle au talkie, main devant la bouche, 2,6 s, en boucle) et wait (attend debout, mains sur les hanches, 6 s, en boucle) pour le responsable et la répartitrice',
      '    start (lève le bras puis l\'abat pour donner le départ, 2,8 s, à jouer une fois) et arms (bras croisés, 4 s, en boucle) pour les 3 membres du crew',
      '    hose (jambes écartées, tient la lance à deux mains devant lui, 4,4 s, en boucle : Geste refait le 23.12.2026 à 08h pour la lance tenue en main) pour le pompier',
      '    stop (bras levé, paume en avant, 3,4 s, à jouer une fois) et write (écrit la contravention, 4 s, en boucle) pour le policier',
      '· Accessoires : La lance et l\'appareil photo sont livrés avec leur pose dans la main (section ACCESSOIRES TENUS EN MAIN). Talkie et carnet : En formes simples, par le code. Le touriste et le photographe portent aussi un appareil sur la poitrine : Il fait partie de leur modèle, il ne monte pas avec les mains.',
      '· Source des gestes : « • Personnage · Chef cuisinier avec 32 gestes [23.12.2026].glb » dans les bruts.',
      '· Outil : pipe/geste.mjs (sur la branche graphiste-rendu : tools/graphiste_geste.mjs), options --doigts 0 --tris 7500 --tex 512. Une seconde par personnage. Les os de bout (sans sommet) n\'ont plus de piste : 23 pistes par geste au lieu de 26.',
      f'· Poids : {vg(sum(int(PM[k][5]) for k, _, _ in PERS) / 1e6)} Mo pour les 15. Ils ne tiennent pas tous dans le zip Poki (marge d\'environ 440 Ko) : À charger après l\'entrée en jeu. Version légère livrée pour les 4 clients de LM1 (section suivante), sur demande pour les autres.',
      '· File du • Planificateur : Touriste, mariée, chef cuisinier et grand-père (4 clients de LM1) · Soignante, soignant, 3 membres du crew et photographe (LM3) · Mamie Josette et pompier (« Au feu ! », LM4) · Responsable et répartitrice du Dépôt (LM9, deux propositions pour le personnage qui appelle) · Policier à pied (LV).']
L += ['Nom · Triangles brut → allégé · Poids brut → allégé · Gestes'] + [f'· {nom} · {sp(PM[k][2])} → {sp(PM[k][3])} · {vg(int(PM[k][4]) / 1e6)} Mo → {ko(PM[k][5])} · {PM[k][7] if len(PM[k]) > 7 else PM[k][6]}' for k, _, nom in PERS]
REX = T + '/w7/out/bebe_rex.glb'; CAMF = T + '/w8/camera.glb'; NOZ = T + '/w8/nozzle.glb'; LGE = {x[0]: x for x in LEGE}
if P3:
    L += ['', f'BLESSÉ À VÉLO ET CONDUCTRICE EN PANNE [LM3] ({len(P3)}, créés le 23.12.2026)',
          '· Missions « Code rouge » (le blessé) et « La panne » (la conductrice). Fichiers : « • Personnage · Cycliste blessé [Allégé].glb », « • Personnage · Conductrice en panne [Allégé].glb » et leur version « [Léger].glb ». Planche : /mnt/project-files/• Jeu · Captures/• Graphiste · Blessé à vélo et conductrice en panne [LM3 et LM9].jpg',
          '· Format : Celui des autres personnages (7 500 triangles, squelette mixamorig, 3 textures WebP de 512 px), hauteur de 0 à 1. Version « [Léger] » : 3 000 triangles, 1 texture de couleur de 256 px, mêmes os et mêmes gestes.',
          '· Tous deux gardent les gestes communs : greet_big, jump, take_box, dance, defeat, thumb, idle, walk.',
          '· Le blessé, 5 gestes de mission, 12 images par seconde :',
          '    sit_hurt (assis par terre, jambes repliées, il se tient la jambe à deux mains et se balance de douleur, 4,2 s, en boucle : Geste créé par texte dans Tripo sur le cycliste, 20 crédits)',
          '    sit_wave (assis, il lève les deux bras et fait de grands signes, 3,6 s, en boucle : À l\'approche de l\'ambulance)',
          '    sit_thumb (assis, il lève le pouce droit, l\'autre main sur la hanche, 3,4 s, à jouer une fois)',
          '    lie (allongé sur le dos, bras le long du corps, il respire, 2,5 s, en boucle : Pour le brancard)',
          '    lie_thumb (allongé, il lève le bras droit, pouce levé, 3,4 s, à jouer une fois)',
          '· Assis : Les 3 gestes gardent les mêmes hanches et les mêmes jambes, ils s\'enchaînent sans qu\'il bouge. Hanches à 0,11 fois sa hauteur (19 cm pour 1,75 m), à l\'aplomb de sa place debout : Il se pose tel quel sur le trottoir.',
          '· Allongé : Tête vers −z, pieds vers +z, visage vers le haut, hanches au-dessus de l\'origine, point le plus bas du dos à la hauteur 0. Sur le brancard : Le monter à la hauteur du matelas et le tourner dans l\'axe du brancard. Bassin à plat, jambes droites et immobiles, genou gauche à peine relevé : Rien ne passe sous le matelas.',
          f'· Son vélo : Il n\'est pas dans son fichier. Le code pose « • Deux-roues · Vélo de ville [Allégé].glb » ({ko(mes["velo"][6])}) couché près de lui. Réglage de la planche, pour un blessé de 1,75 m tourné vers +z : Vélo de 1,75 m de long, tourné de 84° autour de son axe long (couché sur le flanc) puis de 34° à plat, centre à la position (−1,0 · 0,3 · −0,35) en mètres.',
          '· La conductrice, 2 gestes de mission en plus de greet_big (grand signe à l\'approche) et de thumb (pouce levé quand le moteur repart) :',
          '    phone (au téléphone, main à l\'oreille, 4 s, en boucle : Geste des passants du jeu, aucun crédit)',
          '    cold (elle grelotte, bras serrés sur la poitrine, 4,4 s, en boucle : Geste en plus, créé par texte dans Tripo sur elle, 20 crédits, pour l\'attente sous la neige)',
          '· Fabrication : pipe/geste.mjs (branche : tools/graphiste_geste.mjs). --garde renomme et recoupe un geste créé sur le personnage lui-même · --mix pose le haut du corps d\'un geste debout sur la pose assise (sit_wave, sit_thumb) · --couche joue un geste allongé sur le dos (lie, lie_thumb). Recette : tools/graphiste_gestes_role.sh.',
          'Nom · Triangles brut → allégé · Poids brut → allégé · Poids léger · Gestes'] + [f'· {nom} · {sp(PM[k][2])} → {sp(PM[k][3])} · {vg(int(PM[k][4]) / 1e6)} Mo → {ko(PM[k][5])} · {ko(LEG3[k][3]) if k in LEG3 else "sans"} · {PM[k][7]}' for k, _, nom in P3]
if ELE:
    L += ['', f'ÉLÈVES DU BUS [LM8] ({len(ELE)}, créés le 23.12.2026)',
          '· Mission « Le bus des élèves » (R62). Fichiers : « • Personnage · Élève … [Allégé].glb » et leur version « [Léger].glb ». Planche : /mnt/project-files/• Jeu · Captures/• Graphiste · Élèves du bus et bébé Rex [LM8].jpg',
          '· Format : Celui des autres personnages (7 500 triangles, squelette mixamorig, 3 textures WebP de 512 px), hauteur de 0 à 1, sac à dos compris dans le modèle. Hauteur conseillée dans le jeu : 1,25 m (1,75 m pour un adulte).',
          '· 12 gestes, 12 images par seconde, 23 pistes. Debout : greet_big (grand signe, 3,6 s, joué par défaut), jump (saut de joie, 1,3 s), dance (4,8 s), laugh (rit, plié en deux, 4 s), clap (tape des mains, 3,6 s), idle (2,5 s), walk (1,33 s), run (0,93 s).',
          '· Assis : sit (assis, mains sur les genoux, 4 s), sit_clap (assis, tape des mains en rythme, 3,6 s : Le geste pour « ils chantent »), sit_cheer (assis, bras levés, 3,6 s), sit_laugh (assis, rit et parle avec les mains, 4,4 s : Le geste pour « ils rient »).',
          '· Les 4 gestes assis gardent exactement les mêmes hanches et les mêmes jambes : Ils s\'enchaînent sans que l\'élève bouge de son siège. Hanches à 0,25 fois la hauteur de l\'élève (31 cm pour 1,25 m), à l\'aplomb de leur place debout, pieds à plat devant. Le dessus du siège se règle à l\'œil, vers 24 cm.',
          '· Fabrication : La pose assise et le rire assis sont 2 gestes créés par texte dans Tripo sur le chef (40 crédits). Pour sit_clap et sit_cheer, l\'outil pose le haut du corps de clap et de greet_big sur la pose assise (option --mix de pipe/geste.mjs, sur la branche tools/graphiste_geste.mjs).',
          '· Version « [Léger] » : 3 000 triangles, 1 texture de couleur de 256 px, mêmes os et mêmes 12 gestes.',
          'Nom · Triangles brut → allégé · Poids brut → allégé · Poids léger · Gestes'] + [f'· {nom} · {sp(PM[k][2])} → {sp(PM[k][3])} · {vg(int(PM[k][4]) / 1e6)} Mo → {ko(PM[k][5])} · {ko(LGE[k][3]) if k in LGE else "sans"} · {PM[k][7]}' for k, _, nom in ELE]
if os.path.exists(REX):
    L += ['', 'BÉBÉ REX [LM8] (créé le 23.12.2026)',
          f'· Mission « L\'œuf du Rex » (R47) : Le bébé sur le siège si l\'œuf éclot. Fichier : « • Dinosaure · Bébé Rex [Allégé].glb », {ko(os.path.getsize(REX))}, 7 500 triangles, 3 textures WebP de 512 px. Brut : « • Dinosaure · Bébé Rex avec squelette [23.12.2026].glb » (29 076 triangles, 3,0 Mo). Mêmes couleurs que le Rex du jeu.',
          '· Squelette : Le squelette automatique de Tripo (un bipède de 78 os, sans queue ni mâchoire) le déformait, et ses 5 gestes créés par texte étaient inutilisables (100 crédits). Il a donc le sien : 17 os (Hips, Spine, Neck, Head, Jaw, Tail1 à Tail4, LeftUpLeg, LeftLeg, LeftFoot, LeftArm et les mêmes à droite), poids de peau calculés par l\'outil (branche : tools/graphiste_rex.mjs).',
          '· 5 gestes écrits à la main (aucun crédit), 12 images par seconde : idle (attend, respire, la queue balance, 4 s, joué par défaut), happy (2 petits sauts de joie, bras levés, 1,6 s), roar (petit rugissement, tête levée, gueule ouverte, queue dressée, 2,6 s), walk (marche sur place, 0,8 s pour 2 pas), sit (assis sur son derrière, pattes en avant, 4 s : Pour le siège).',
          '· Repère : Longueur 1 du museau au bout de la queue, hauteur 0,548, pieds à y = 0, il regarde vers +z. Taille conseillée : Échelle 0,8 (44 cm de haut, 80 cm de long). Marche sans glisser : 0,25 fois sa longueur par seconde (20 cm par seconde à l\'échelle 0,8).',
          '· Chargement : Comme rex.glb et les clients (GLTFLoader, AnimationMixer, clips par leur nom).']
if os.path.exists(CAMF) and os.path.exists(NOZ):
    L += ['', 'ACCESSOIRES TENUS EN MAIN [LM3, LM4] (2, créés le 23.12.2026)',
          f'· Fichiers : « • Accessoire · Appareil photo [Allégé].glb » ({ko(os.path.getsize(CAMF))}, 1 196 triangles) et « • Accessoire · Lance du pompier [Allégé].glb » ({ko(os.path.getsize(NOZ))}, 1 000 triangles). Un maillage, une matière, une texture de couleur de 256 px : 1 dessin chacun. Sur la branche graphiste-rendu : tools/graphiste_accessoires/ (camera.glb, nozzle.glb, LISEZMOI.txt). Planche : /mnt/project-files/• Jeu · Captures/• Graphiste · Accessoires tenus en main [LM3 et LM4].jpg',
          '· Repère, différent des autres allégés : Vraie taille en mètres, origine à la prise, avant vers +z, haut vers +y. Appareil photo : 20,5 cm de large, origine au centre du boîtier, objectif vers +z. Lance : 40 cm de long, origine à la poignée pistolet, sortie de l\'eau vers +z. Le jet part du point (0, 0.07, 0.32) de la lance, dans l\'axe +z.',
          '· Pose : L\'accessoire devient enfant de l\'os de la main droite (mixamorigRightHand), avec la position et la rotation ci-dessous (repère de l\'os, valeurs à copier telles quelles) et une échelle de 1 / échelle monde de l\'os : Il garde sa vraie taille quelle que soit la taille donnée au personnage.',
          '    Photographe, geste photo · position (-0.0300, 0.1260, -0.0514) · quaternion (0.2507, 0.8185, 0.2090, 0.4727)',
          '    Touriste, geste photo · position (-0.0193, 0.1144, -0.0395) · quaternion (0.2392, 0.7979, 0.2221, 0.5067)',
          '    Pompier, geste hose · position (-0.0053, 0.0305, 0.0009) · quaternion (-0.5458, 0.2038, 0.5062, 0.6359)',
          '· Valable aussi pour les versions « [Léger] » (mêmes os, mêmes gestes). Chaque pose est réglée pour son geste : L\'accessoire se retire de la main dès que le geste s\'arrête.',
          '· Aucune marque : Le marquage du boîtier brut est effacé sur l\'appareil allégé (plaque blanche). Recette : pipe/one.sh (1 200 et 1 000 triangles, texture 256), pipe/efface.mjs pour le marquage, pipe/prop_norm.py pour la taille et l\'origine.']
if LEG:
    L += ['', f'CLIENTS DE LM1 [Léger] ({len(LEG)}, version pour tous les appareils, téléphone compris)',
          '· Fichiers : « • Personnage · Nom [Léger].glb », à côté de la version complète « [Allégé] » du même nom. Planche : /mnt/project-files/• Jeu · Captures/• Graphiste · Clients légers [Complet et léger].jpg',
          '· Format : 3 000 triangles, 1 seule texture de couleur de 256 px (relief et brillance retirés, leur moyenne est dans la matière), mêmes 65 os, mêmes gestes aux mêmes noms que la version complète (9 pour le chef, le grand-père et la mariée, 10 pour le touriste) : Les deux versions s\'échangent sans toucher au code.',
          f'· Poids : {sum(int(x[3]) for x in LEG) / 1000:.0f} Ko pour les {len(LEG)}, soit {sum(int(x[4]) for x in LEG) / 1000:.0f} Ko dans un zip. Chaque geste pèse 5 à 10 Ko.',
          '· Outil : pipe/geste.mjs, options --doigts 0 --tris 3000 --tex 256 --couleur 1.',
          'Nom · Triangles · Poids · Poids dans un zip'] + [f'· {nom} · {sp(tr)} · {ko(oc)} · {ko(zp)}' for k, nom, tr, oc, zp in LEG]
if POR:
    SV = sorted(glob.glob(f'{T}/carte/*.svg'))
    L += ['', f'CARTE D\'APPEL DU COLIS SANS ADRESSE [LM9] ({len(POR)} portraits, 1 colis, {len(SV) - 1} timbres)',
          '· Dossier : /mnt/project-files/• Jeu · Carte d\'appel [LM9]/ · Planche : /mnt/project-files/• Jeu · Captures/• Graphiste · Carte d\'appel [Portraits, colis et timbres].jpg · Sur la branche graphiste-rendu : tools/graphiste_carte/',
          '· Portraits « • Portrait · Nom [384 px].webp » : Buste de face sur fond uni, carré de 384 px, WebP. La tête tient dans le cercle inscrit : Le portrait peut être affiché rond.',
          '· Rendus depuis le modèle brut du personnage (texture 2K), pose « idle » du chef cuisinier, peau mate. Fond : Une couleur par contact, à reprendre telle quelle dans la carte si elle doit se fondre avec le portrait. Changée en quelques secondes sur demande (ou fond transparent).',
          '· Colis et timbres « • Dessin · Colis sans adresse [Trait].svg » et « • Timbre · Nom [Trait].svg » : SVG en traits simples aux couleurs du jeu (violet #c77dff, rouge #ff2d55, vert #3fd16b, orange #ff9f1a, rose #ff6fb5, clair #f6f3ee), à coller tels quels dans la page. Colis : Carré de 48. Timbres : Carré de 32, dentelure en points.',
          '· Un timbre pas encore gagné : Le même dessin à 25 % d\'opacité, aucun fichier de plus.',
          '· À prendre sur la branche (tools/graphiste_carte, noms simples, LISEZMOI.txt) et non dans le Contexte : Le stockage du Contexte ajoute une étiquette de provenance à chaque image (environ 6 Ko). Les poids ci-dessous sont ceux des fichiers de la branche.',
          'Portrait · Couleur du fond · Poids'] + [f'· {nom} · {col} · ' + f'{int(oc) / 1000:.1f} Ko'.replace('.', ',') for k, nom, col, oc in POR]
    L += ['Dessin · Poids'] + [f'· {os.path.basename(f)[2:-12]} · {os.path.getsize(f)} octets' for f in SV]
MED = sorted(glob.glob(f'{T}/medailles/*.svg'))
if MED:
    L += ['', f'MÉDAILLES ET TROPHÉES DES MISSIONS [LM2] ({len([f for f in MED if "Médaille" in f])} médailles, {len([f for f in MED if "Trophée" in f])} trophées)',
          '· Dossier : /mnt/project-files/• Jeu · Médailles et trophées [LM2]/ · Planche : /mnt/project-files/• Jeu · Captures/• Graphiste · Médailles et trophées [LM2].jpg · Sur la branche graphiste-rendu : tools/graphiste_carte/ (medaille_*.svg, trophee_*.svg)',
          '· SVG en traits simples, même style que les timbres, carré de 32. Médailles : Ruban violet, disque et étoile à la couleur du métal (bronze #e0894a, argent #cfd6e4, or #ffc83d).',
          '· Trophées : Héros de la banque (Le fourgon blindé), Croix verte (Code rouge), Néon du crew (Le défi du crew), Éclair (La panne), Plaque STAR (Les paparazzis). La croix verte et l\'éclair reprennent le signe des timbres, sans la dentelure.',
          '· Un trophée pas encore gagné : Le même dessin à 25 % d\'opacité, aucun fichier de plus. À prendre sur la branche, pas dans le Contexte (étiquette de provenance).',
          'Dessin · Poids'] + [f'· {os.path.basename(f)[2:-12]} · {os.path.getsize(f)} octets' for f in MED]
PIC = sorted(glob.glob(f'{T}/pictos/svg/*.svg'))
if PIC:
    PD = '/mnt/project-files/• Jeu · Pictos et trophées [LM1, LM4, LV2, LV3]/'
    os.makedirs(PD, exist_ok=True)
    for f in PIC: shutil.copyfile(f, PD + os.path.basename(f))
    L += ['', f'PICTOS ET TROPHÉES [LM1, LM4, LV2, LV3] ({len(PIC)} dessins, {sum(os.path.getsize(f) for f in PIC) // 1000} {sum(os.path.getsize(f) for f in PIC) % 1000:03d} octets en tout)',
          '· Dossier : ' + PD + ' · Planche : /mnt/project-files/• Jeu · Captures/• Graphiste · Pictos et trophées [LM1, LM4, LV2, LV3].jpg · Sur la branche graphiste-rendu : tools/graphiste_carte/ (jauge_*.svg, trophee_*.svg, police_*.svg, radio_*.svg) et tools/graphiste_pictos.py',
          '· SVG en traits simples, sans aucun texte, même style que les timbres, carré de 32, couleurs de l\'interface du jeu.',
          '· Jauge du colis [LM1] : Fragile (verre fêlé), chaud (flamme), froid (flocon), qui tangue (carton qui penche).',
          '· Trophées des événements [LM4] : Héros du quartier (Au feu !), Griffes (Le Rex s\'échappe), Tornade (Le cyclone), Sang-froid (Le séisme), Fragment de météorite (Le météore), Photo du volcan (Le volcan).',
          '· Police [LV2] : Étoile à 7 branches (éteinte = le même dessin à 25 %), contravention, trophée « Insaisissable » (menottes restées ouvertes). Radios [LV3] : Lo-fi Constancy (cassette), Drive FM (volant et ondes), station de nuit (lune et néon).',
          'Dessin · Poids'] + [f'· {os.path.basename(f)[2:-12]} · {os.path.getsize(f)} octets' for f in PIC]
L += ['', 'À VENIR', '· Reste du parc des dinosaures, deux-roues, scènes hantées, ville et port, logements, animaux animés.', '',
      'IDÉES NOTÉES', '· Atlas commun pour le mobilier de rue : Une seule texture et un seul dessin pour 10 objets.', '· Version lointaine des véhicules en couleurs de sommets (1 500 triangles, aucune texture).', '· Effacement automatique des emblèmes de calandre à la cuisson.', '']
open(DOC, 'w', encoding='utf-8').write('\n'.join(L))
print(len(ok), 'prêts copiés ·', len(planches), 'planches ·', DOC)
