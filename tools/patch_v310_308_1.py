# V310.308.1 · correctifs du Testeur (20.12 13h15) : créateur de perso traduit, locations traduites, pull de Noël sans ventre blanc, liens @constancygame, GamePush en chargement léger
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
# 2 · locations : le nom du véhicule dans <b> pour que la phrase se traduise à part
rep('`${RIDES[n.kind].name} : elle est à toi. Descends quand tu veux, elle reste là.`', '`<b>${RIDES[n.kind].name}</b> : elle est à toi. Descends quand tu veux, elle reste là.`')
# 3 · pull de Noël : ventre du départ de la même couleur, plus de rectangle blanc
rep('[[u.cShirt, r], [u.cPrint, w]].forEach(([q, c]) => { if (!q) return; const v = q.value; if (v.isColor) v.copy(c); else v.set(c.r, c.g, c.b); }); } } /* V310.308 (E4)', '[[u.cShirt, r], [u.cPrint, r]].forEach(([q, c]) => { if (!q) return; const v = q.value; if (v.isColor) v.copy(c); else v.set(c.r, c.g, c.b); }); const fm = h.userData && h.userData.fatMat; if (fm) { keep.fm = fm; keep.fc = fm.color.clone(); tk.push(() => { fm.color.setHex(0xb3121f).multiplyScalar(0.8); }); } } } /* V310.308.1 : le ventre du départ prend la couleur du pull · V310.308 (E4)')
rep('tk.push(t => { c.setHSL((0.55 + t * 0.12) % 1, 0.8, 0.62); if (c.convertSRGBToLinear) c.convertSRGBToLinear();', '{ const fm = h.userData && h.userData.fatMat; if (fm) { keep.fm = fm; keep.fc = fm.color.clone(); tk.push(() => { fm.color.copy(c).multiplyScalar(0.8); }); } } /* V310.308.1 : ventre du départ sous la veste */ tk.push(t => { c.setHSL((0.55 + t * 0.12) % 1, 0.8, 0.62); if (c.convertSRGBToLinear) c.convertSRGBToLinear();')
rep('if (o.keep.p && o.u.cPrint) o.u.cPrint.value.copy(o.keep.p); }', 'if (o.keep.p && o.u.cPrint) o.u.cPrint.value.copy(o.keep.p); if (o.keep.fm) o.keep.fm.color.copy(o.keep.fc); }')
# 4 · liens réseaux (Thomas 17.12 : plus jamais constancy.academy)
rep('https://www.instagram.com/constancy.academy/', 'https://www.instagram.com/constancygame/', 3)
rep('https://www.tiktok.com/@constancy.academy', 'https://www.tiktok.com/@constancygame', 3)
# 🟠 GamePush en chargement léger, comme Y8 et CrazyGames
rep('on: (/^(cg|pg|y8|pk|ng)$/.test(PORTAL || "")', 'on: (/^(cg|pg|y8|pk|ng|gp)$/.test(PORTAL || "") /* V310.308.1 : GamePush aussi */')
if 'const GAME_V = "310.308";' in s: s = s.replace('const GAME_V = "310.308";', 'const GAME_V = "310.308.1";')
open(p, "w", encoding="utf-8").write(s)
# 1 · créateur de perso et noms de véhicules : [fr, en, de, es, pt, ru]
T = [
 ("Aucun", "None", "Keiner", "Ninguno", "Nenhum", "Нет"), ("Aucune", "None", "Keiner", "Ninguno", "Nenhum", "Нет"),
 ("Aucune tenue premium", "No premium outfit", "Kein Premium-Outfit", "Sin atuendo premium", "Sem roupa premium", "Без премиум-образа"),
 ("Afro", "Afro", "Afro", "Afro", "Afro", "Афро"), ("Banane", "Fanny pack", "Bauchtasche", "Riñonera", "Pochete", "Поясная сумка"),
 ("Bandeau", "Headband", "Stirnband", "Cinta", "Faixa", "Повязка"), ("Barbe", "Beard", "Bart", "Barba", "Barba", "Борода"),
 ("Baskets blanches", "White sneakers", "Weiße Sneaker", "Zapatillas blancas", "Tênis brancos", "Белые кроссовки"),
 ("Baskets roses", "Pink sneakers", "Pinke Sneaker", "Zapatillas rosas", "Tênis rosa", "Розовые кроссовки"),
 ("Beige", "Beige", "Beige", "Beige", "Bege", "Бежевый"), ("Blanc", "White", "Weiß", "Blanco", "Branco", "Белый"),
 ("Bleu", "Blue", "Blau", "Azul", "Azul", "Синий"), ("Blond", "Blond", "Blond", "Rubio", "Loiro", "Блонд"),
 ("Bob", "Bucket hat", "Fischerhut", "Gorro de pescador", "Chapéu bucket", "Панама"), ("Bonnet", "Beanie", "Mütze", "Gorro", "Gorro", "Шапка"),
 ("Bouc", "Goatee", "Spitzbart", "Perilla", "Cavanhaque", "Эспаньолка"), ("Brun", "Brown", "Braun", "Castaño", "Castanho", "Каштановый"),
 ("Brun foncé", "Dark brown", "Dunkelbraun", "Castaño oscuro", "Castanho-escuro", "Тёмно-каштановый"),
 ("Casquette", "Cap", "Kappe", "Gorra", "Boné", "Кепка"), ("Chapeau", "Hat", "Hut", "Sombrero", "Chapéu", "Шляпа"),
 ("Chemise", "Shirt", "Hemd", "Camisa", "Camisa", "Рубашка"), ("Chignon", "Bun", "Dutt", "Moño", "Coque", "Пучок"),
 ("Chino", "Chinos", "Chinohose", "Chinos", "Calça chino", "Чиносы"), ("Clous argent", "Silver studs", "Silberne Stecker", "Pendientes de plata", "Brincos de prata", "Серебряные гвоздики"),
 ("Costume", "Suit", "Anzug", "Traje", "Terno", "Костюм"), ("Couleur", "Color", "Farbe", "Color", "Cor", "Цвет"),
 ("Coupe", "Haircut", "Frisur", "Corte", "Corte", "Стрижка"), ("Courts", "Short", "Kurz", "Corto", "Curto", "Короткие"),
 ("Doré", "Gold", "Gold", "Dorado", "Dourado", "Золотой"), ("Gris", "Gray", "Grau", "Gris", "Cinza", "Серый"),
 ("Haut", "Top", "Oberteil", "Parte de arriba", "Parte de cima", "Верх"), ("Bas", "Bottoms", "Unterteil", "Parte de abajo", "Parte de baixo", "Низ"),
 ("Jaune", "Yellow", "Gelb", "Amarillo", "Amarelo", "Жёлтый"), ("Jean", "Jeans", "Jeans", "Vaqueros", "Jeans", "Джинсы"),
 ("Jean noir", "Black jeans", "Schwarze Jeans", "Vaqueros negros", "Jeans preto", "Чёрные джинсы"), ("Jogging", "Joggers", "Jogginghose", "Pantalón de chándal", "Calça de moletom", "Джоггеры"),
 ("Longs", "Long", "Lang", "Largo", "Longo", "Длинные"), ("Marine", "Navy", "Marineblau", "Azul marino", "Azul-marinho", "Тёмно-синий"),
 ("Minimalistes", "Minimalist", "Minimalistisch", "Minimalistas", "Minimalistas", "Минималистичные"), ("Montre", "Watch", "Uhr", "Reloj", "Relógio", "Часы"),
 ("Montre noire", "Black watch", "Schwarze Uhr", "Reloj negro", "Relógio preto", "Чёрные часы"), ("Moustache", "Mustache", "Schnurrbart", "Bigote", "Bigode", "Усы"),
 ("Noir", "Black", "Schwarz", "Negro", "Preto", "Чёрный"), ("Orange", "Orange", "Orange", "Naranja", "Laranja", "Оранжевый"),
 ("Platine", "Platinum", "Platin", "Platino", "Platinado", "Платиновый"), ("Rose", "Pink", "Pink", "Rosa", "Rosa", "Розовый"),
 ("Rouge", "Red", "Rot", "Rojo", "Vermelho", "Красный"), ("Roux", "Ginger", "Kupferrot", "Pelirrojo", "Ruivo", "Рыжий"),
 ("Sans barbe", "No beard", "Ohne Bart", "Sin barba", "Sem barba", "Без бороды"), ("Short", "Shorts", "Shorts", "Pantalón corto", "Shorts", "Шорты"),
 ("Short noir", "Black shorts", "Schwarze Shorts", "Pantalón corto negro", "Shorts preto", "Чёрные шорты"), ("Style Converse", "Canvas sneakers", "Canvas-Sneaker", "Zapatillas de lona", "Tênis de lona", "Кеды"),
 ("Sweat", "Hoodie", "Hoodie", "Sudadera", "Moletom", "Худи"), ("T-shirt", "T-shirt", "T-Shirt", "Camiseta", "Camiseta", "Футболка"),
 ("Tresses", "Braids", "Zöpfe", "Trenzas", "Tranças", "Косички"), ("Vert", "Green", "Grün", "Verde", "Verde", "Зелёный"),
 ("Violet", "Purple", "Lila", "Morado", "Roxo", "Фиолетовый"), ("Chaussures", "Shoes", "Schuhe", "Zapatos", "Sapatos", "Обувь"),
 ("Couvre-chef", "Headwear", "Kopfbedeckung", "Para la cabeza", "Para a cabeça", "Головной убор"), ("Lunettes", "Glasses", "Brille", "Gafas", "Óculos", "Очки"),
 ("Sans lunettes", "No glasses", "Ohne Brille", "Sin gafas", "Sem óculos", "Без очков"), ("Rondes noires", "Round black", "Rund, schwarz", "Redondas negras", "Redondos pretos", "Круглые чёрные"),
 ("Rondes dorées", "Round gold", "Rund, golden", "Redondas doradas", "Redondos dourados", "Круглые золотые"), ("Carrées noires", "Square black", "Eckig, schwarz", "Cuadradas negras", "Quadrados pretos", "Квадратные чёрные"),
 ("Solaires", "Sunglasses", "Sonnenbrille", "Gafas de sol", "Óculos de sol", "Солнцезащитные"), ("Quelques-unes", "A few", "Ein paar", "Algunas", "Algumas", "Немного"),
 ("Beaucoup", "Lots", "Viele", "Muchas", "Muitas", "Много"), ("Taches de rousseur", "Freckles", "Sommersprossen", "Pecas", "Sardas", "Веснушки"),
 ("Boucles d'oreilles", "Earrings", "Ohrringe", "Pendientes", "Brincos", "Серьги"), ("Sac", "Bag", "Tasche", "Bolso", "Bolsa", "Сумка"),
 ("Premium ✦", "Premium ✦", "Premium ✦", "Premium ✦", "Premium ✦", "Премиум ✦"), ("Voir en entier", "See full body", "Ganzer Körper", "Ver cuerpo entero", "Ver corpo inteiro", "Во весь рост"),
 ("Voir le visage", "See the face", "Gesicht ansehen", "Ver la cara", "Ver o rosto", "Показать лицо"), ("Teinte #", "Tone #", "Hautton #", "Tono #", "Tom #", "Оттенок #"),
 ("Aperçu de ton perso", "Preview of your character", "Vorschau deines Charakters", "Vista previa de tu personaje", "Prévia do seu personagem", "Предпросмотр персонажа"),
 ("Ton perso à l'objectif", "Your character at the goal", "Dein Charakter am Ziel", "Tu personaje en la meta", "Seu personagem na meta", "Твой персонаж у цели"),
 ("Tenue premium en essai.", "Premium outfit on trial.", "Premium-Outfit zur Probe.", "Atuendo premium de prueba.", "Roupa premium em teste.", "Премиум-образ на пробу."),
 ("Capitaine Constance", "Captain Constance", "Captain Constance", "Capitana Constance", "Capitã Constance", "Капитан Констанс"), ("Le Veilleur", "The Watcher", "Der Wächter", "El Vigilante", "O Vigia", "Страж"),
 ("Néon Runner", "Neon Runner", "Neon Runner", "Neon Runner", "Neon Runner", "Неоновый бегун"), ("Titan Doré", "Golden Titan", "Goldener Titan", "Titán Dorado", "Titã Dourado", "Золотой Титан"),
 ("Astronaute de Constancy", "Constancy Astronaut", "Constancy-Astronaut", "Astronauta de Constancy", "Astronauta de Constancy", "Астронавт Constancy"),
 ("Avion", "Plane", "Flugzeug", "Avión", "Avião", "Самолёт"), ("Bateau", "Boat", "Boot", "Barco", "Barco", "Лодка"),
 ("Char d'assaut", "Tank", "Panzer", "Tanque", "Tanque", "Танк"), ("Moto", "Motorbike", "Motorrad", "Moto", "Moto", "Мотоцикл"),
 ("Scooter", "Scooter", "Roller", "Scooter", "Scooter", "Скутер"), ("Tracteur", "Tractor", "Traktor", "Tractor", "Trator", "Трактор"),
]
if len(sys.argv) > 2:
    for d in sys.argv[2:]:
        for li, lg in enumerate(["en", "de", "es", "pt", "ru"]):
            f = os.path.join(d, lg + ".json")
            if not os.path.exists(f): continue
            raw = open(f, encoding="utf-8").read(); J = json.loads(raw); n = 0
            for row in T:
                k, v = (row[0], row[1]) if lg == "en" else (row[1], row[1 + li])
                if k not in J: J[k] = v; n += 1  # jamais écraser une traduction existante
            out = json.dumps(J, ensure_ascii=False, separators=(",", ":")) if raw.count("\n") < 3 else json.dumps(J, ensure_ascii=False, indent=1, separators=(",", ": "))
            open(f, "w", encoding="utf-8").write(out); print(f, n)
print("ok")
