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
                'LM6': 'cashpile blimp', 'LM7': 'biplane stand stuntbus ramp firering', 'LM8': 'terrace schoolbus leaftruck egg', 'LV': 'barricade heli', 'L4': 'tower gantry doghat catbeanie signair signgreen pedsignal', 'L7': 'parachute wreck', 'L8': 'igloo iceboat iceramp cones startarch icehut',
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
FAMS = ['Nouvel An', "Fin d'année", 'Véhicule', 'Mission', 'Salle', 'Monde', 'Dinosaure', 'Mobilier', 'Décor', 'Façade', 'Toit', 'Glace', 'Campagne']
keys = sorted([k for k in order if k in mes], key=lambda k: (FAMS.index(fam(k)) if fam(k) in FAMS else 99, order.index(k)))
ok = [k for k in keys if not ETAT.get(k, 'Prêt').startswith(('Écarté', 'À refaire'))]
# 1) copie des allégés prêts
want = set()
for k in ok:
    n = f'• {rows[k][8]} [Allégé].glb'; want.add(n); shutil.copyfile(f'{T}/opt/final/{k}.glb', DST + n)
PERS = [l.rstrip('\n').split('\t') for l in open(f'{T}/w6/persos.tsv', encoding='utf-8') if l.strip()]; PM = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(f'{T}/w6/p/mesures.tsv', encoding='utf-8') if l.strip()}
for k, rawn, nom in PERS:  # personnages à squelette : allégés et animés par pipe/geste.mjs
    n = f'• Personnage · {nom} [Allégé].glb'; want.add(n); shutil.copyfile(f'{T}/w6/p/{k}.glb', DST + n)
LEG = [l.rstrip('\n').split('\t') for l in open(f'{T}/w6/leger2/mesures.tsv', encoding='utf-8') if l.strip()] if os.path.exists(f'{T}/w6/leger2/mesures.tsv') else []
for k, nom, tr, oc, zp in LEG:  # version légère des clients de LM1 (3 000 triangles, couleur seule 256 px) : même nom, « [Léger] »
    shutil.copyfile(f'{T}/w6/leger2/{k}.glb', DST + f'• Personnage · {nom} [Léger].glb')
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
        subprocess.run([f'{T}/venv/bin/python', '-I', f'{T}/pipe/grid.py', f'{T}/opt/final/mesures_tout.tsv', f'{T}/pipe/modeles.tsv', out] + part, check=True); planches.append(out)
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
      f'· {len(PERS)} personnages allégés et animés : {sum(int(PM[k][4]) for k, _, _ in PERS) / 1e6:.0f} Mo bruts → {vg(sum(int(PM[k][5]) for k, _, _ in PERS) / 1e6)} Mo, soit {sum(int(PM[k][5]) for k, _, _ in PERS) / len(PERS) / 1000:.0f} Ko en moyenne, 7 à 9 gestes chacun (5 gestes de client, puis attente, marche et les gestes de leur rôle).',
      f'· {len(LEG)} clients de LM1 aussi en version légère : {sum(int(x[3]) for x in LEG) / len(LEG) / 1000:.0f} Ko en moyenne (3 000 triangles, 1 texture de 256 px).',
      '· 4 clients de la livraison refaits (taille, pieds au sol, 6 gestes) : Proposition à part, voir plus bas.', '· Aucun modèle n\'est encore posé dans le jeu. Rien n\'entre dans une version sans le • Développeur, le ✅ du • Testeur et le oui de Thomas.', '',
      'OÙ SONT LES FICHIERS', '· Bruts, Mac : Téléchargements › • B2 · Constancy™ › • Modèles 3D · Tripo [Bruts]', '· Bruts, Contexte : /mnt/project-files/• Jeu · Modèles 3D bruts [Tripo]/ (copie identique, md5 contrôlés par le • Ménage)',
      '· Allégés, Contexte : /mnt/project-files/• Jeu · Modèles 3D allégés [Tripo]/ (« • Famille · Nom [Allégé].glb », et « • Personnage · Client N … [Refait].glb » pour les 4 clients)', '· Planches avant et après : /mnt/project-files/• Jeu · Captures/• Graphiste · Planche avant et après [...].jpg', '· Planches des personnages : /mnt/project-files/• Jeu · Captures/• Graphiste · Personnages et leurs gestes [Avant et après · 1].jpg et [Avant et après · 2].jpg', '',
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
      '· 5 gestes reportés depuis le chef cuisinier, 12 images par seconde, 26 pistes : greet_big (grand signe, 3,6 s, en premier donc joué par défaut), jump (saut de joie, 1,3 s), take_box (prend le colis, 2,6 s, à jouer une fois), dance (4,8 s), defeat (dépit, 4,4 s).',
      '· Gestes repris des passants du jeu (assets/anims.json et assets/anims_mixamo.json, les mouvements des piétons, aucun crédit Tripo), en boucle, sur place, pieds au sol : idle (attente, 2,5 s) et walk (marche, 1,33 s) pour tous · talk (parle avec les mains, 2,9 s) et phone (téléphone à l\'oreille, 4 s) pour le responsable et la répartitrice · run (course, 0,93 s) et push (pousse le brancard, 2,67 s) pour les soignants · run pour le pompier · write (écrit, les deux mains devant lui, 4 s) pour le policier.',
      '· Encore à faire, gestes propres à un rôle : Regarde sa montre, pouce levé, lève l\'appareil photo, donne le départ, bras croisés, tient la lance, bras levé « stop ».',
      '· Outil : pipe/geste.mjs (sur la branche graphiste-rendu : tools/graphiste_geste.mjs), options --doigts 0 --tris 7500 --tex 512. Une seconde par personnage.',
      f'· Poids : {vg(sum(int(PM[k][5]) for k, _, _ in PERS) / 1e6)} Mo pour les 15. Ils ne tiennent pas tous dans le zip Poki (marge d\'environ 440 Ko) : À charger après l\'entrée en jeu. Version légère livrée pour les 4 clients de LM1 (section suivante), sur demande pour les autres.',
      '· File du • Planificateur : Touriste, mariée, chef cuisinier et grand-père (4 clients de LM1) · Soignante, soignant, 3 membres du crew et photographe (LM3) · Mamie Josette et pompier (« Au feu ! », LM4) · Responsable et répartitrice du Dépôt (LM9, deux propositions pour le personnage qui appelle) · Policier à pied (LV).']
L += ['Nom · Triangles brut → allégé · Poids brut → allégé · Gestes'] + [f'· {nom} · {sp(PM[k][2])} → {sp(PM[k][3])} · {vg(int(PM[k][4]) / 1e6)} Mo → {ko(PM[k][5])} · {PM[k][7] if len(PM[k]) > 7 else PM[k][6]}' for k, _, nom in PERS]
if LEG:
    L += ['', f'CLIENTS DE LM1 [Léger] ({len(LEG)}, version pour tous les appareils, téléphone compris)',
          '· Fichiers : « • Personnage · Nom [Léger].glb », à côté de la version complète « [Allégé] » du même nom. Planche : /mnt/project-files/• Jeu · Captures/• Graphiste · Clients légers [Complet et léger].jpg',
          '· Format : 3 000 triangles, 1 seule texture de couleur de 256 px (relief et brillance retirés, leur moyenne est dans la matière), mêmes 65 os, mêmes 7 gestes aux mêmes noms (5 gestes de client, idle, walk) : Les deux versions s\'échangent sans toucher au code.',
          f'· Poids : {sum(int(x[3]) for x in LEG) / 1000:.0f} Ko pour les {len(LEG)}, soit {sum(int(x[4]) for x in LEG) / 1000:.0f} Ko dans un zip. Les 7 gestes (182 pistes) pèsent environ 65 Ko sur 140.',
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
L += ['', 'À VENIR', '· Reste du parc des dinosaures, deux-roues, scènes hantées, ville et port, logements, animaux animés.', '',
      'IDÉES NOTÉES', '· Atlas commun pour le mobilier de rue : Une seule texture et un seul dessin pour 10 objets.', '· Version lointaine des véhicules en couleurs de sommets (1 500 triangles, aucune texture).', '· Effacement automatique des emblèmes de calandre à la cuisson.', '']
open(DOC, 'w', encoding='utf-8').write('\n'.join(L))
print(len(ok), 'prêts copiés ·', len(planches), 'planches ·', DOC)
