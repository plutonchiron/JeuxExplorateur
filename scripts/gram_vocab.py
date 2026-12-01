"""Vocabulaire et outils d'accord pour fabriquer des phrases correctes (genre, nombre, article, contractions).
Utilisé par gram_gen1.py et gram_gen2.py. Tout est écrit à la main : on n'invente aucune règle."""
import random
import gram_conj as C

VOW = set('aeiouyhéèêëîïôûâà')

# nom : (genre, sorte)   sorte : a animal, h personne, o objet, f aliment
NOUNS = {
 'chat': ('m', 'a'), 'chien': ('m', 'a'), 'lapin': ('m', 'a'), 'cheval': ('m', 'a'), 'oiseau': ('m', 'a'), 'poisson': ('m', 'a'),
 'canard': ('m', 'a'), 'mouton': ('m', 'a'), 'cochon': ('m', 'a'), 'lion': ('m', 'a'), 'singe': ('m', 'a'), 'éléphant': ('m', 'a'),
 'poule': ('f', 'a'), 'vache': ('f', 'a'), 'souris': ('f', 'a'), 'chèvre': ('f', 'a'), 'tortue': ('f', 'a'), 'grenouille': ('f', 'a'),
 'girafe': ('f', 'a'), 'abeille': ('f', 'a'), 'fourmi': ('f', 'a'), 'oie': ('f', 'a'),
 'garçon': ('m', 'h'), 'fille': ('f', 'h'), 'maître': ('m', 'h'), 'maîtresse': ('f', 'h'), 'voisin': ('m', 'h'), 'voisine': ('f', 'h'),
 'boulanger': ('m', 'h'), 'facteur': ('m', 'h'), 'docteur': ('m', 'h'), 'cousin': ('m', 'h'), 'cousine': ('f', 'h'), 'ami': ('m', 'h'),
 'amie': ('f', 'h'), 'frère': ('m', 'h'), 'sœur': ('f', 'h'), 'élève': ('m', 'h'), 'pompier': ('m', 'h'), 'marchand': ('m', 'h'),
 'livre': ('m', 'o'), 'ballon': ('m', 'o'), 'vélo': ('m', 'o'), 'gâteau': ('m', 'f'), 'arbre': ('m', 'o'), 'bateau': ('m', 'o'),
 'train': ('m', 'o'), 'stylo': ('m', 'o'), 'cartable': ('m', 'o'), 'chapeau': ('m', 'o'), 'manteau': ('m', 'o'), 'panier': ('m', 'o'),
 'journal': ('m', 'o'), 'cahier': ('m', 'o'), 'crayon': ('m', 'o'), 'sac': ('m', 'o'), 'nuage': ('m', 'o'), 'jouet': ('m', 'o'),
 'camion': ('m', 'o'), 'pain': ('m', 'f'), 'fromage': ('m', 'f'), 'bonbon': ('m', 'f'), 'repas': ('m', 'x'), 'film': ('m', 'o'),
 'maison': ('f', 'o'), 'voiture': ('f', 'o'), 'pomme': ('f', 'f'), 'fleur': ('f', 'o'), 'porte': ('f', 'o'), 'fenêtre': ('f', 'o'),
 'table': ('f', 'o'), 'chaise': ('f', 'o'), 'robe': ('f', 'o'), 'chanson': ('f', 'o'), 'histoire': ('f', 'o'), 'lettre': ('f', 'o'),
 'clé': ('f', 'o'), 'tarte': ('f', 'f'), 'poire': ('f', 'f'), 'cerise': ('f', 'f'), 'carotte': ('f', 'f'), 'glace': ('f', 'f'),
 'soupe': ('f', 'f'), 'bicyclette': ('f', 'o'), 'étoile': ('f', 'o'), 'lune': ('f', 'o'), 'montagne': ('f', 'o'), 'rivière': ('f', 'o'),
 'chambre': ('f', 'o'), 'valise': ('f', 'o'), 'cabane': ('f', 'o'), 'écharpe': ('f', 'o'), 'banane': ('f', 'f'), 'poupée': ('f', 'o'),
}
IRR_PL = {'cheval': 'chevaux', 'journal': 'journaux', 'animal': 'animaux'}

def pl(n):
    if n in IRR_PL: return IRR_PL[n]
    if n.endswith(('s', 'x', 'z')): return n
    if n.endswith(('eau', 'eu')): return n + 'x'
    return n + 's'

def vowel(w): return w[0].lower() in VOW

def det(n, g, kind='def', plural=False):
    """Article + nom (sans adjectif). kind : def, ind, dem, p1 (mon), p3 (son), pn (notre)."""
    if plural:
        d = {'def': 'les', 'ind': 'des', 'dem': 'ces', 'p1': 'mes', 'p3': 'ses', 'pn': 'nos'}[kind]
        return d + ' ' + pl(n)
    if kind == 'def': return ('l’' + n) if vowel(n) else ('le ' if g == 'm' else 'la ') + n
    if kind == 'ind': return ('un ' if g == 'm' else 'une ') + n
    if kind == 'dem': return ('cet ' + n) if (g == 'm' and vowel(n)) else ('ce ' if g == 'm' else 'cette ') + n
    if kind in ('p1', 'p3'):
        base = 'm' if kind == 'p1' else 's'
        return (base + 'on ' + n) if (g == 'm' or vowel(n)) else (base + 'a ' + n)
    if kind == 'pn': return 'notre ' + n

# adjectifs : (masc, fém, masc pl, fém pl, public, niveau minimal (1=CE1…), devant le nom ?)
# public : a animé seulement, o objet seulement, b les deux
ADJ = [
 ('grand', 'grande', 'grands', 'grandes', 'b', 0, True), ('petit', 'petite', 'petits', 'petites', 'b', 0, True),
 ('joli', 'jolie', 'jolis', 'jolies', 'b', 0, True), ('gros', 'grosse', 'gros', 'grosses', 'b', 0, True),
 ('noir', 'noire', 'noirs', 'noires', 'b', 0, False), ('blanc', 'blanche', 'blancs', 'blanches', 'b', 1, False),
 ('rouge', 'rouge', 'rouges', 'rouges', 'o', 0, False), ('vert', 'verte', 'verts', 'vertes', 'o', 0, False),
 ('bleu', 'bleue', 'bleus', 'bleues', 'o', 0, False), ('jaune', 'jaune', 'jaunes', 'jaunes', 'o', 0, False),
 ('rond', 'ronde', 'ronds', 'rondes', 'o', 0, False), ('long', 'longue', 'longs', 'longues', 'o', 1, False),
 ('court', 'courte', 'courts', 'courtes', 'o', 1, False), ('lourd', 'lourde', 'lourds', 'lourdes', 'o', 1, False),
 ('froid', 'froide', 'froids', 'froides', 'o', 1, False), ('chaud', 'chaude', 'chauds', 'chaudes', 'o', 1, False),
 ('content', 'contente', 'contents', 'contentes', 'a', 0, False), ('fatigué', 'fatiguée', 'fatigués', 'fatiguées', 'a', 0, False),
 ('gentil', 'gentille', 'gentils', 'gentilles', 'a', 0, False), ('heureux', 'heureuse', 'heureux', 'heureuses', 'a', 1, False),
 ('sage', 'sage', 'sages', 'sages', 'a', 0, False), ('triste', 'triste', 'tristes', 'tristes', 'a', 0, False),
 ('mignon', 'mignonne', 'mignons', 'mignonnes', 'b', 1, False), ('léger', 'légère', 'légers', 'légères', 'o', 2, False),
 ('doux', 'douce', 'doux', 'douces', 'b', 2, False), ('fort', 'forte', 'forts', 'fortes', 'b', 2, False),
 ('rapide', 'rapide', 'rapides', 'rapides', 'b', 2, False), ('lent', 'lente', 'lents', 'lentes', 'b', 2, False),
 ('sportif', 'sportive', 'sportifs', 'sportives', 'a', 2, False), ('curieux', 'curieuse', 'curieux', 'curieuses', 'a', 2, False),
 ('courageux', 'courageuse', 'courageux', 'courageuses', 'a', 2, False), ('fier', 'fière', 'fiers', 'fières', 'a', 2, False),
 ('cher', 'chère', 'chers', 'chères', 'o', 2, False), ('mauvais', 'mauvaise', 'mauvais', 'mauvaises', 'b', 2, True),
 ('bon', 'bonne', 'bons', 'bonnes', 'b', 1, True), ('ancien', 'ancienne', 'anciens', 'anciennes', 'o', 2, False),
 ('naturel', 'naturelle', 'naturels', 'naturelles', 'o', 3, False), ('actif', 'active', 'actifs', 'actives', 'a', 3, False),
 ('muet', 'muette', 'muets', 'muettes', 'a', 3, False), ('violet', 'violette', 'violets', 'violettes', 'o', 3, False),
 ('moyen', 'moyenne', 'moyens', 'moyennes', 'o', 3, False), ('sec', 'sèche', 'secs', 'sèches', 'o', 3, False),
 ('frais', 'fraîche', 'frais', 'fraîches', 'o', 3, False), ('épais', 'épaisse', 'épais', 'épaisses', 'o', 3, False),
 ('principal', 'principale', 'principaux', 'principales', 'o', 3, False), ('normal', 'normale', 'normaux', 'normales', 'o', 3, False),
 ('général', 'générale', 'généraux', 'générales', 'o', 3, False), ('original', 'originale', 'originaux', 'originales', 'o', 3, False),
 ('amusant', 'amusante', 'amusants', 'amusantes', 'b', 1, False), ('travailleur', 'travailleuse', 'travailleurs', 'travailleuses', 'a', 3, False),
 ('joueur', 'joueuse', 'joueurs', 'joueuses', 'a', 3, False), ('paresseux', 'paresseuse', 'paresseux', 'paresseuses', 'a', 3, False),
]
# adjectifs compatibles avec « animé » : a ou b ; avec « objet » : o ou b
def adjs(level, kind):
    ok = ('a', 'b') if kind in ('a', 'h') else ('o', 'b')
    return [a for a in ADJ if a[5] <= level and a[4] in ok]

def agree(adj, g, plural):
    return adj[3] if (g == 'f' and plural) else adj[2] if plural else adj[1] if g == 'f' else adj[0]

# lieux : nom : (genre, préposition)
PLACES = {
 'jardin': ('m', 'dans'), 'cour': ('f', 'dans'), 'chambre': ('f', 'dans'), 'cuisine': ('f', 'dans'), 'salon': ('m', 'dans'),
 'rue': ('f', 'dans'), 'forêt': ('f', 'dans'), 'village': ('m', 'dans'), 'classe': ('f', 'dans'), 'champ': ('m', 'dans'),
 'magasin': ('m', 'dans'), 'garage': ('m', 'dans'), 'grenier': ('m', 'dans'),
 'école': ('f', 'à'), 'piscine': ('f', 'à'), 'plage': ('f', 'à'), 'gare': ('f', 'à'), 'ferme': ('f', 'à'), 'bibliothèque': ('f', 'à'),
 'montagne': ('f', 'à'), 'maison': ('f', 'à'), 'campagne': ('f', 'à'), 'parc': ('m', 'à'), 'cinéma': ('m', 'à'),
 'marché': ('m', 'à'), 'zoo': ('m', 'à'), 'musée': ('m', 'à'), 'stade': ('m', 'à'),
}
def place(n):
    g, p = PLACES[n]
    if p == 'à':
        if vowel(n): return 'à l’' + n
        return ('au ' + n) if g == 'm' else ('à la ' + n)
    return 'dans ' + det(n, g)

# verbes à complément d'objet : infinitif → (sujet : h personne / a animé, [objets])
VO = {
 'manger': ('a', ['pomme', 'gâteau', 'tarte', 'poire', 'cerise', 'soupe', 'pain', 'fromage', 'carotte', 'bonbon', 'glace', 'banane']),
 'lire': ('h', ['livre', 'journal', 'histoire', 'lettre']), 'écrire': ('h', ['lettre', 'histoire', 'chanson']),
 'dessiner': ('h', ['maison', 'arbre', 'fleur', 'bateau', 'chat', 'cheval', 'lune', 'étoile', 'montagne']),
 'regarder': ('h', ['film', 'étoile', 'nuage', 'lune', 'oiseau', 'bateau', 'train', 'montagne']),
 'ouvrir': ('h', ['porte', 'fenêtre', 'livre', 'cahier', 'sac', 'panier', 'valise']),
 'fermer': ('h', ['porte', 'fenêtre', 'livre', 'cahier', 'sac', 'valise']),
 'ranger': ('h', ['chambre', 'jouet', 'livre', 'cahier', 'cartable', 'crayon']),
 'laver': ('h', ['voiture', 'robe', 'chapeau', 'manteau', 'écharpe', 'bicyclette']),
 'porter': ('h', ['sac', 'panier', 'manteau', 'chapeau', 'robe', 'cartable', 'écharpe', 'valise']),
 'prendre': ('h', ['train', 'stylo', 'clé', 'crayon', 'cartable', 'manteau', 'chapeau', 'valise']),
 'trouver': ('h', ['clé', 'stylo', 'chapeau', 'livre', 'crayon', 'cartable', 'ballon']),
 'perdre': ('h', ['clé', 'stylo', 'chapeau', 'cartable', 'crayon', 'ballon', 'écharpe']),
 'chercher': ('h', ['clé', 'stylo', 'chapeau', 'cartable', 'livre', 'ballon', 'crayon', 'jouet']),
 'aimer': ('h', ['glace', 'gâteau', 'tarte', 'chanson', 'histoire', 'carotte', 'poire', 'banane']),
 'préparer': ('h', ['gâteau', 'tarte', 'soupe', 'repas', 'valise', 'cabane']),
 'acheter': ('h', ['pain', 'gâteau', 'livre', 'journal', 'stylo', 'cahier', 'robe', 'manteau', 'chapeau', 'vélo', 'bonbon']),
 'réparer': ('h', ['vélo', 'voiture', 'porte', 'chaise', 'table', 'bicyclette', 'camion']),
 'construire': ('h', ['maison', 'cabane', 'bateau', 'camion']),
 'voir': ('a', ['oiseau', 'nuage', 'bateau', 'arbre', 'montagne', 'étoile', 'lune', 'train']),
 'entendre': ('a', ['chanson', 'oiseau', 'train', 'camion']),
 'chanter': ('h', ['chanson']), 'donner': ('h', ['livre', 'ballon', 'gâteau', 'bonbon', 'jouet', 'pomme', 'stylo']),
}
# verbes sans objet + un lieu : (infinitif, sujet, lieux possibles)
VL = {
 'dormir': ('a', ['chambre', 'maison', 'ferme', 'grenier']), 'jouer': ('h', ['jardin', 'cour', 'parc', 'plage', 'salon', 'rue']),
 'courir': ('a', ['jardin', 'cour', 'parc', 'forêt', 'champ', 'plage', 'rue']), 'nager': ('a', ['piscine']),
 'travailler': ('h', ['école', 'bibliothèque', 'magasin', 'ferme', 'garage', 'jardin', 'cuisine']),
 'habiter': ('h', ['maison', 'campagne', 'village', 'montagne', 'ferme']),
 'marcher': ('a', ['forêt', 'rue', 'parc', 'champ', 'jardin', 'montagne']), 'rester': ('a', ['maison', 'chambre', 'salon', 'cour', 'classe']),
 'arriver': ('h', ['école', 'gare', 'maison', 'plage', 'zoo', 'cinéma', 'stade']), 'aller': ('h', ['école', 'piscine', 'parc', 'plage', 'zoo', 'musée', 'cinéma', 'marché', 'campagne', 'stade']),
 'entrer': ('h', ['classe', 'cuisine', 'salon', 'magasin', 'garage', 'chambre']),
}
# verbes à complément « à » / « de » : (infinitif, préposition, sorte de complément) — pour le COI
VOI = [
 ('parler', 'à', 'h'), ('téléphoner', 'à', 'h'), ('sourire', 'à', 'h'), ('obéir', 'à', 'h'), ('répondre', 'à', 'h'), ('ressembler', 'à', 'h'),
 ('penser', 'à', 'o'), ('jouer', 'à', 'jeu'), ('parler', 'de', 'o'), ('rêver', 'de', 'o'),
]
ADV = ['bien', 'vite', 'doucement', 'beaucoup', 'souvent', 'toujours', 'rarement', 'longtemps']
ADV_VERBS = ['chanter', 'courir', 'parler', 'marcher', 'dormir', 'travailler', 'jouer', 'manger', 'lire', 'danser']
CONJ_PLACES = ['parce que', 'pendant que', 'quand', 'si']

# sujets : (texte, pronom de conjugaison, genre, pluriel, sorte)
NAMES_F = ['Léa', 'Marie', 'Clara', 'Emma', 'Inès', 'Lola']
NAMES_M = ['Tom', 'Paul', 'Sam', 'Hugo', 'Lucas', 'Noé']
FIRST = NAMES_F + NAMES_M + ['Papa', 'Maman', 'Mamie', 'Papi']
_H_SG = [('Mon frère', 'm'), ('Ma sœur', 'f'), ('Mon cousin', 'm'), ('Ma cousine', 'f'), ('Mon ami', 'm'), ('Mon amie', 'f'), ('Mon voisin', 'm'), ('Ma voisine', 'f'),
         ('Le garçon', 'm'), ('La fille', 'f'), ('Le voisin', 'm'), ('La voisine', 'f'), ('Le maître', 'm'), ('La maîtresse', 'f'), ('Le facteur', 'm'),
         ('Le boulanger', 'm'), ('Le docteur', 'm'), ('Le pompier', 'm'), ('L’élève', 'm')]
_H_PL = [('Les enfants', 'm'), ('Les filles', 'f'), ('Les garçons', 'm'), ('Mes amis', 'm'), ('Mes cousins', 'm'), ('Mes cousines', 'f'), ('Les élèves', 'm'),
         ('Les voisins', 'm'), ('Les pompiers', 'm'), ('Mes frères', 'm'), ('Mes sœurs', 'f'), ('Les voisines', 'f'), ('Mes amies', 'f')]
_A_SG = [('Le chat', 'm'), ('Le chien', 'm'), ('Le lapin', 'm'), ('Le cheval', 'm'), ('L’oiseau', 'm'), ('Le canard', 'm'), ('Le mouton', 'm'), ('La poule', 'f'),
         ('La vache', 'f'), ('La souris', 'f'), ('La chèvre', 'f'), ('La tortue', 'f'), ('Mon chat', 'm'), ('Mon chien', 'm')]
_A_PL = [('Les chats', 'm'), ('Les chiens', 'm'), ('Les lapins', 'm'), ('Les chevaux', 'm'), ('Les oiseaux', 'm'), ('Les canards', 'm'), ('Les moutons', 'm'),
         ('Les poules', 'f'), ('Les vaches', 'f'), ('Les souris', 'f'), ('Les chèvres', 'f'), ('Les tortues', 'f')]

def subjects(kind='h', plural=None):
    """Sujets de 3e personne naturels. kind 'h' : personnes ; 'a' : personnes et animaux."""
    out = []
    if plural in (None, False):
        for n in NAMES_F: out.append((n, 'elle', 'f', False, 'h'))
        for n in NAMES_M: out.append((n, 'il', 'm', False, 'h'))
        for t, g in (('Papa', 'm'), ('Maman', 'f'), ('Mamie', 'f'), ('Papi', 'm')): out.append((t, 'il' if g == 'm' else 'elle', g, False, 'h'))
        for t, g in _H_SG: out.append((t, 'il' if g == 'm' else 'elle', g, False, 'h'))
        if kind == 'a':
            for t, g in _A_SG: out.append((t, 'il' if g == 'm' else 'elle', g, False, 'a'))
    if plural in (None, True):
        for t, g in _H_PL: out.append((t, 'ils' if g == 'm' else 'elles', g, True, 'h'))
        if kind == 'a':
            for t, g in _A_PL: out.append((t, 'ils' if g == 'm' else 'elles', g, True, 'a'))
    return out

def subj_tokens(S):
    w = S[0].split(' ')
    if len(w) == 1: return [(w[0], 'n')]
    if w[0].startswith('L’'): return [(w[0], 'dn')]
    return [(w[0], 'd'), (w[1], 'n')]

# adjectifs naturels selon le sujet ou l'objet (formes masculines ; voir ADJ)
ADJ += [
 ('sucré', 'sucrée', 'sucrés', 'sucrées', 'o', 1, False), ('délicieux', 'délicieuse', 'délicieux', 'délicieuses', 'o', 3, False),
 ('neuf', 'neuve', 'neufs', 'neuves', 'o', 1, False), ('propre', 'propre', 'propres', 'propres', 'o', 1, False), ('sale', 'sale', 'sales', 'sales', 'o', 1, False),
 ('cassé', 'cassée', 'cassés', 'cassées', 'o', 1, False), ('vide', 'vide', 'vides', 'vides', 'o', 1, False), ('plein', 'pleine', 'pleins', 'pleines', 'o', 2, False),
 ('ouvert', 'ouverte', 'ouverts', 'ouvertes', 'o', 2, False), ('fermé', 'fermée', 'fermés', 'fermées', 'o', 2, False), ('utile', 'utile', 'utiles', 'utiles', 'o', 2, False),
]
_BY = {a[0]: a for a in ADJ}
POOL = {
 'h': {0: ['grand', 'petit', 'content', 'fatigué', 'gentil', 'sage', 'triste'],
       1: ['grand', 'petit', 'content', 'fatigué', 'gentil', 'sage', 'triste', 'heureux'],
       2: ['grand', 'petit', 'content', 'fatigué', 'gentil', 'sage', 'triste', 'heureux', 'fort', 'rapide', 'lent', 'amusant', 'sportif', 'curieux', 'fier', 'courageux'],
       3: ['grand', 'petit', 'content', 'fatigué', 'gentil', 'sage', 'triste', 'heureux', 'fort', 'rapide', 'lent', 'amusant', 'sportif', 'curieux', 'fier', 'courageux', 'actif', 'travailleur', 'joueur']},
 'a': {0: ['petit', 'grand', 'gros', 'noir', 'blanc', 'content', 'fatigué', 'gentil', 'sage'],
       1: ['petit', 'grand', 'gros', 'noir', 'blanc', 'content', 'fatigué', 'gentil', 'sage', 'mignon', 'heureux'],
       2: ['petit', 'grand', 'gros', 'noir', 'blanc', 'content', 'fatigué', 'gentil', 'sage', 'mignon', 'heureux', 'fort', 'rapide', 'lent', 'doux', 'joueur', 'curieux'],
       3: ['petit', 'grand', 'gros', 'noir', 'blanc', 'content', 'fatigué', 'gentil', 'sage', 'mignon', 'heureux', 'fort', 'rapide', 'lent', 'doux', 'joueur', 'curieux', 'actif']},
 'o': {0: ['grand', 'petit', 'gros', 'joli', 'rouge', 'vert', 'bleu', 'jaune', 'noir', 'rond'],
       1: ['grand', 'petit', 'gros', 'joli', 'rouge', 'vert', 'bleu', 'jaune', 'noir', 'blanc', 'rond', 'long', 'court', 'lourd', 'neuf', 'propre', 'cassé'],
       2: ['grand', 'petit', 'gros', 'joli', 'rouge', 'vert', 'bleu', 'jaune', 'noir', 'blanc', 'rond', 'long', 'court', 'lourd', 'léger', 'neuf', 'propre', 'sale', 'cassé', 'cher', 'utile'],
       3: ['grand', 'petit', 'gros', 'joli', 'rouge', 'vert', 'bleu', 'jaune', 'noir', 'blanc', 'rond', 'long', 'court', 'lourd', 'léger', 'neuf', 'propre', 'sale', 'cassé', 'cher', 'utile', 'ancien', 'violet', 'épais']},
 'f': {0: ['grand', 'petit', 'gros', 'bon', 'joli'], 1: ['grand', 'petit', 'gros', 'bon', 'chaud', 'froid', 'sucré'], 2: ['grand', 'petit', 'gros', 'bon', 'chaud', 'froid', 'sucré', 'frais', 'doux'],
       3: ['grand', 'petit', 'gros', 'bon', 'chaud', 'froid', 'sucré', 'frais', 'doux', 'délicieux', 'sec', 'épais']},
}
def adj_for(R, kind, level):
    return _BY[R.choice(POOL[kind][min(level, 3)])]
ADJ.append(('drôle', 'drôle', 'drôles', 'drôles', 'b', 1, False))
_BY['drôle'] = ADJ[-1]
ABSTRACT = {'chanson', 'histoire', 'lettre', 'film'}
NATURAL = {'nuage', 'lune', 'étoile', 'montagne', 'rivière'}
def adj_obj(R, n, kind, level):
    """Adjectif naturel pour un objet : on évite « une lune rouge », « une chanson lourde »…"""
    if n in ABSTRACT: return _BY[R.choice(['grand', 'petit', 'joli', 'long', 'court', 'bon', 'amusant', 'drôle'] if level >= 1 else ['grand', 'petit', 'joli'])]
    if n in NATURAL: return _BY[R.choice(['grand', 'petit', 'gros', 'joli', 'blanc'])]
    return adj_for(R, 'f' if kind in ('f', 'x') else 'a' if kind == 'a' else 'o', level)
GEN_PLACES = ['jardin', 'cuisine', 'cour', 'maison', 'école', 'salon', 'chambre', 'classe', 'parc']
ADV_OF = {'chanter': ['bien', 'doucement', 'beaucoup', 'longtemps'], 'courir': ['vite', 'beaucoup', 'longtemps'], 'parler': ['doucement', 'bien', 'beaucoup'],
          'marcher': ['vite', 'doucement', 'longtemps'], 'dormir': ['bien', 'beaucoup', 'longtemps', 'doucement'], 'travailler': ['bien', 'beaucoup', 'longtemps'],
          'jouer': ['bien', 'beaucoup', 'longtemps'], 'manger': ['beaucoup', 'vite', 'bien', 'doucement'], 'lire': ['beaucoup', 'doucement', 'bien', 'longtemps'],
          'danser': ['bien', 'beaucoup', 'longtemps']}
ADV_VERBS = list(ADV_OF)
ADV_FREQ = ['souvent', 'toujours', 'rarement']          # placés après le verbe quand il n'y a pas de repère de temps

def conj(inf, tense, pers):
    return C.form(inf, tense, pers)
