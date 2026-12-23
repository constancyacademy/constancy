# Livraison : copie les modèles allégés dans le Contexte (noms à la syntaxe), assemble les planches par famille et écrit le document vivant.
import os, shutil, subprocess, sys, datetime
T = '/home/user/t'; CTX = '/mnt/project-files/'
DST = CTX + '• Jeu · Modèles 3D allégés [Tripo]/'; CAP = CTX + '• Jeu · Captures/'; DOC = CTX + '• Documents/• Graphiste · Modèles 3D.txt'
rows = {}; order = []
for l in open(f'{T}/pipe/modeles.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    c = l.rstrip('\n').split('\t'); rows[c[0]] = c; order.append(c[0])
mes = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(f'{T}/opt/final/mesures_tout.tsv', encoding='utf-8')}
FILE = {}  # clé → lot de la file du • Planificateur
for lot, ks in {'L2': 'arch balloons disco n2027 garland horn conehat cannon2 glasses2 glasses cannon tophat', 'L6': 'clock stage trophy', 'LM1': 'fragile plant coolbag tvbox bouquet pizza cake aquarium',
                'LM3': 'armored lightbar bundle cashbag stretcher battery', 'LM4': 'tanker lavarock meteor slab cart sheet bincrush sign volcano1 volcano2', 'LM5': 'treadmill dumbbells squat bench',
                'LM6': 'cashpile blimp', 'LM7': 'biplane stand stuntbus ramp firering', 'LM8': 'terrace schoolbus leaftruck egg', 'LV': 'barricade heli', 'L4': 'tower gantry doghat',
                'LG6': 'bin news meter dumpster planter ac cooling', 'LG7': 'sedan taxi truck truck2 taxi2 wagon muscle bus police coupe minivan hatch pickup suv'}.items():
    for k in ks.split(): FILE[k] = lot
ETAT = {'glasses': 'Écarté : Se lit « 20O7 », remplacé par « Lunettes 2027 bis »', 'cannon': 'Écarté : Ressemble à une lunette sur trépied, remplacé par « Canon à confettis bis »',
        'taxi': 'Écarté : Emblème de calandre trop proche d\'une vraie marque, remplacé par « Taxi sans emblème »', 'truck': 'Écarté : Emblème de calandre, remplacé par « Camion de livraison blanc »',
        'tophat': 'À refaire : Paillettes en pointes, trou sous le ruban', 'volcano1': 'À refaire : Tas de roches trop plat', 'volcano2': 'À refaire : Tas de roches trop plat'}
for k in 'truck2 taxi2 wagon muscle bus police coupe minivan hatch pickup suv sedan armored tanker schoolbus leaftruck stuntbus'.split(): ETAT[k] = 'Prêt · Calandre à contrôler (emblème générique à effacer avant le jeu)'
os.makedirs(DST, exist_ok=True)
fam = lambda k: rows[k][8].split(' · ')[0]
FAMS = ['Nouvel An', "Fin d'année", 'Véhicule', 'Mission', 'Salle', 'Monde', 'Dinosaure', 'Mobilier', 'Toit', 'Décor']
keys = sorted([k for k in order if k in mes], key=lambda k: (FAMS.index(fam(k)) if fam(k) in FAMS else 99, order.index(k)))
ok = [k for k in keys if not ETAT.get(k, 'Prêt').startswith(('Écarté', 'À refaire'))]
# 1) copie des allégés prêts
want = set()
for k in ok:
    n = f'• {rows[k][8]} [Allégé].glb'; want.add(n); shutil.copyfile(f'{T}/opt/final/{k}.glb', DST + n)
for f in os.listdir(DST):
    if f.endswith('.glb') and f not in want: os.remove(DST + f)  # une version écartée ne reste pas à côté des prêtes
# 2) planches par groupes
groups = [('1 · Nouvel An et fin d\'année', [k for k in ok if fam(k) in ('Nouvel An', "Fin d'année")]), ('2 · Véhicules', [k for k in ok if fam(k) == 'Véhicule']),
          ('3 · Missions', [k for k in ok if fam(k) == 'Mission']), ('4 · Salle, monde, mobilier', [k for k in ok if fam(k) not in ('Nouvel An', "Fin d'année", 'Véhicule', 'Mission')])]
planches = []
for name, ks in groups:
    for i in range(0, len(ks), 12):
        part = ks[i:i + 12]; suf = '' if len(ks) <= 12 else f' · {i // 12 + 1}'
        out = f'{CAP}• Graphiste · Planche avant et après [{name}{suf}].jpg'
        subprocess.run([f'{T}/venv/bin/python', '-I', f'{T}/pipe/grid.py', f'{T}/opt/final/mesures_tout.tsv', f'{T}/pipe/modeles.tsv', out] + part, check=True); planches.append(out)
for f in os.listdir(CAP):
    if f.startswith('• Graphiste · Planche avant et après') and CAP + f not in planches: os.remove(CAP + f)
# 3) document vivant
now = sys.argv[1] if len(sys.argv) > 1 else ''
ko = lambda o: f'{int(o) / 1000:.0f} Ko'; sp = lambda n: f'{int(n):,}'.replace(',', ' ')
L = []
L += ['• GRAPHISTE · MODÈLES 3D [TRIPO]', '━━━━━━━━━━━━━━━━━━━━━━━━━━━━', f'Document vivant du fil • Graphiste. Dernière mise à jour : {now}.', '',
      'EN BREF', f'· {len(mes) + 1} modèles bruts générés et gardés (plan Max actif, tous créés le 22.12.2026, tous privés).',
      f'· {len(ok)} modèles allégés prêts : {sum(int(mes[k][5]) for k in ok) / 1e6:.0f} Mo bruts → {sum(int(mes[k][6]) for k in ok) / 1e6:.1f} Mo, soit {sum(int(mes[k][6]) for k in ok) / len(ok) / 1000:.0f} Ko en moyenne.',
      f'· {len(keys) - len(ok)} écartés ou à refaire (gardés bruts, absents du dossier des allégés).', '· Aucun modèle n\'est encore posé dans le jeu. Rien n\'entre dans une version sans le • Développeur, le ✅ du • Testeur et le oui de Thomas.', '',
      'OÙ SONT LES FICHIERS', '· Bruts, Mac : Téléchargements › • B2 · Constancy™ › • Modèles 3D · Tripo [Bruts]', '· Bruts, Contexte : /mnt/project-files/• Jeu · Modèles 3D bruts [Tripo]/ (copie identique, md5 contrôlés par le • Ménage)',
      '· Allégés, Contexte : /mnt/project-files/• Jeu · Modèles 3D allégés [Tripo]/ (« • Famille · Nom [Allégé].glb »)', '· Planches avant et après : /mnt/project-files/• Jeu · Captures/• Graphiste · Planche avant et après [...].jpg', '',
      'RÈGLES SUIVIES', '· Licence : Seuls les modèles créés avec le plan Max actif (depuis le 22.12.2026) entrent dans le jeu. Rien de la période gratuite.', '· Aucune vraie marque, aucun logo, aucun texte français. Le mot « POLICE » de la barrière est le seul texte.',
      '· Règle du • Planificateur : Moins de 300 Ko, moins de 8 000 triangles (1 500 si vu de loin), texture 512 px (1 024 px pour les véhicules et les grands décors), instancié si répété, chargé à moins de 250 m.',
      '· Règle du • Producteur : Modèles posés un par un au banc « petite machine », jamais en masse avant G6.', '',
      'FORMAT DES ALLÉGÉS (identique aux modèles déjà dans le jeu, dossier assets/3d)', '· GLB à un seul maillage et une seule matière : 1 dessin par modèle.', '· Compression meshopt + quantification + texture WebP (EXT_meshopt_compression, KHR_mesh_quantization, EXT_texture_webp) : Le décodeur du jeu (V310.13) les lit déjà.',
      '· Une seule texture de couleur. Les reflets (or, argent, chrome, facettes) et le petit relief sont cuits dedans : Aucune texture de relief ni de métal, donc aucun coût de plus à l\'affichage.',
      '· Matière : metalness 0, roughness 0,8. Compatible avec le chargement actuel (new THREE.GLTFLoader().load, comme SNW_DEF) et avec prepModel.', '· Repère : Base posée à y = 0, centré en x et z, plus grande dimension = 1. La hauteur réelle se règle à la pose (comme h dans SNW_DEF).', '',
      'RECETTE (outils dans /home/user/t/pipe du fil, éphémères, à recréer depuis ce texte si besoin)', '1. Soudure des sommets, lissage léger si besoin, simplification meshopt jusqu\'au nombre de triangles visé, normales recalculées.',
      '2. Nouveau dépliage UV (xatlas), puis couleur recuite depuis le modèle brut (1,5 à 3 millions de points, contrôle du côté de la surface pour les coques fines).', '3. Options : Relief du brut cuit dans la couleur, reflets de studio cuits sur les parties métalliques, métal uniforme pour les ballons.',
      '4. Emballage : WebP qualité 62 à 76, quantification 14 / 8 / 12 bits, meshopt.', '',
      'À SAVOIR POUR LA POSE', '· Chiffres « 2027 » : Les ampoules peuvent briller la nuit avec emissiveMap = map et une couleur d\'émission chaude (comme les bonshommes de neige). Un masque d\'émission des seules ampoules est possible sur demande.',
      '· Arche de ballons : 7 986 triangles et 245 Ko. Une arche faite dans le code (sphères instanciées) serait plus légère si elle est répétée, à voir avec le • Développeur.', '· Grappe de ballons : 3 tailles = 3 échelles du même modèle.',
      '· Véhicules : 8 000 triangles et 1 024 px, roues solidaires de la caisse (pas de roues qui tournent). Version lointaine à 1 500 triangles à produire avant tout usage dans le trafic (LG7).',
      '· Personnages et animaux : Pas encore faits. Ils demandent une pose en T et le squelette de Tripo, comme client1 à client4.', '',
      f'LISTE DES MODÈLES ({len(keys)})', 'Nom · Lot de la file · Triangles brut → allégé · Poids brut → allégé · Texture · État']
cur = None
for k in keys:
    f = fam(k)
    if f != cur: L += ['', f.upper()]; cur = f
    m = mes[k]; L.append(f'· {rows[k][8]} · {FILE.get(k, "hors file")} · {sp(m[1])} → {sp(m[2])} · {int(m[5]) / 1e6:.1f} Mo → {ko(m[6])} · {m[4]} px · {ETAT.get(k, "Prêt")}')
L += ['· Mission · Aquarium (première version) · LM1 · brut gardé · Écarté : Meuble en bois cassé, remplacé par « Aquarium sans meuble »', '',
      'EN COURS', '· 24 modèles en génération depuis le 22.12.2026 à 21h10 : Glace (cabane de pêche, arche de départ, plots et fanions, tremplin de glace, bateau pris dans la glace, igloo), feu piéton, 2 panneaux de direction, voile de parachute, épave carbonisée, bonnet pour chat, campagne (grange, silo, éolienne en bois, épouvantail, barrière, cochon, mouton, veau, poules), parc des dinosaures (portail, manège, montagnes russes).',
      '· À venir : Reste du parc des dinosaures, deux-roues, scènes hantées, ville et port, logements, puis personnages et animaux animés.', '',
      'IDÉES NOTÉES', '· Atlas commun pour le mobilier de rue : Une seule texture et un seul dessin pour 10 objets.', '· Version lointaine des véhicules en couleurs de sommets (1 500 triangles, aucune texture).', '· Effacement automatique des emblèmes de calandre à la cuisson.', '']
open(DOC, 'w', encoding='utf-8').write('\n'.join(L))
print(len(ok), 'prêts copiés ·', len(planches), 'planches ·', DOC)
