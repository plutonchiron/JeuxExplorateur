"""Générateur des « mots malins » (lex) : contraires, synonymes, familles, catégories, préfixes, suffixes, expressions, homonymes.
Les listes de mots sont écrites à la main ; le générateur les combine (bonne réponse + fausses réponses tirées d'autres entrées)."""
import random

# (mot, contraire, nature)
ANT = [
 ('grand', 'petit', 'a'), ('chaud', 'froid', 'a'), ('long', 'court', 'a'), ('lourd', 'léger', 'a'), ('gros', 'mince', 'a'), ('fort', 'faible', 'a'), ('rapide', 'lent', 'a'),
 ('heureux', 'triste', 'a'), ('jeune', 'vieux', 'a'), ('propre', 'sale', 'a'), ('plein', 'vide', 'a'), ('facile', 'difficile', 'a'), ('vrai', 'faux', 'a'), ('beau', 'laid', 'a'),
 ('gentil', 'méchant', 'a'), ('doux', 'dur', 'a'), ('sec', 'mouillé', 'a'), ('clair', 'sombre', 'a'), ('ouvert', 'fermé', 'a'), ('large', 'étroit', 'a'), ('haut', 'bas', 'a'),
 ('calme', 'agité', 'a'), ('courageux', 'peureux', 'a'),  ('riche', 'pauvre', 'a'),  
 ('avant', 'après', 'x'), ('dedans', 'dehors', 'x'), ('devant', 'derrière', 'x'), ('dessus', 'dessous', 'x'), ('près', 'loin', 'x'), ('toujours', 'jamais', 'x'), ('tôt', 'tard', 'x'),
 ('beaucoup', 'peu', 'x'), ('plus', 'moins', 'x'), ('souvent', 'rarement', 'x'), ('ici', 'là-bas', 'x'), ('hier', 'demain', 'x'), ('jour', 'nuit', 'n'), ('début', 'fin', 'n'),
 ('monter', 'descendre', 'v'), ('ouvrir', 'fermer', 'v'), ('entrer', 'sortir', 'v'), ('aimer', 'détester', 'v'), ('commencer', 'finir', 'v'), ('avancer', 'reculer', 'v'),
 ('acheter', 'vendre', 'v'), ('donner', 'recevoir', 'v'), ('gagner', 'perdre', 'v'), ('arriver', 'partir', 'v'), ('allumer', 'éteindre', 'v'), ('se lever', 'se coucher', 'v'),
 ('remplir', 'vider', 'v'), ('attacher', 'détacher', 'v'), ('pousser', 'tirer', 'v'), ('rire', 'pleurer', 'v'), ('apprendre', 'oublier', 'v'), ('chercher', 'trouver', 'v'),
 ('construire', 'détruire', 'v'), ('accepter', 'refuser', 'v'), ('approcher', 'éloigner', 'v'), ('se réveiller', 's’endormir', 'v'), ('travailler', 'se reposer', 'v'),
 ('augmenter', 'diminuer', 'v'), ('avoir raison', 'avoir tort', 'v'), ('cacher', 'montrer', 'v'), ('mentir', 'dire la vérité', 'v'),
]
# (mot, synonyme, nature)
SYN = [
 ('content', 'joyeux', 'a'), ('joli', 'beau', 'a'), ('fatigué', 'épuisé', 'a'), ('commencer', 'débuter', 'v'), ('triste', 'malheureux', 'a'), ('grand', 'immense', 'a'),
 ('rapide', 'vif', 'a'), ('gentil', 'aimable', 'a'), ('peur', 'frayeur', 'n'), ('voiture', 'auto', 'n'), ('cadeau', 'présent', 'n'), ('bateau', 'navire', 'n'),
 ('regarder', 'observer', 'v'), ('crier', 'hurler', 'v'), ('jeter', 'lancer', 'v'), ('cacher', 'dissimuler', 'v'), ('sale', 'malpropre', 'a'), ('fort', 'puissant', 'a'),
 ('dangereux', 'risqué', 'a'), ('brillant', 'éclatant', 'a'), ('courageux', 'brave', 'a'), ('bruit', 'vacarme', 'n'), ('ami', 'copain', 'n'),
 ('silencieux', 'calme', 'a'), ('cesser', 'arrêter', 'v'), ('maigre', 'mince', 'a'), ('rusé', 'malin', 'a'), ('froid', 'glacial', 'a'), ('chaud', 'brûlant', 'a'),
 ('petit', 'minuscule', 'a'), ('vieux', 'ancien', 'a'), ('rapidement', 'vite', 'x'), ('autrefois', 'jadis', 'x'), ('entier', 'complet', 'a'), ('difficile', 'pénible', 'a'),
 ('facile', 'simple', 'a'), ('inventer', 'créer', 'v'), ('construire', 'bâtir', 'v'), ('parler', 'discuter', 'v'),
 ('terminer', 'achever', 'v'), ('enfant', 'gamin', 'n'), ('se dépêcher', 'se presser', 'v'), ('se fâcher', 'se mettre en colère', 'v'),
]
# (mot, [famille...], [mots qui y ressemblent sans être de la famille])
FAM = [
 ('lait', ['laitier', 'laiterie', 'laitage'], ['laid', 'lapin', 'lit']), ('dent', ['dentiste', 'dentaire', 'dentier'], ['danse', 'dindon', 'dessin']),
 ('fleur', ['fleuriste', 'fleurir', 'fleuri'], ['fleuve', 'flèche', 'flamme']), ('jardin', ['jardinier', 'jardiner', 'jardinage'], ['jambon', 'jaune', 'jouet']),
 ('neige', ['neiger', 'neigeux', 'enneigé'], ['nager', 'nuage', 'noir']), ('chant', ['chanter', 'chanteur', 'chanson'], ['champ', 'chaud', 'chat']),
 ('fruit', ['fruitier', 'fruité', 'fruiterie'], ['froid', 'front', 'frite']), ('peur', ['peureux', 'apeuré'], ['peu', 'peuple', 'pelouse']),
 ('jour', ['journée', 'journal', 'ajourner'], ['jouer', 'joue', 'jouet']), ('soleil', ['ensoleillé', 'ensoleiller', 'ensoleillement'], ['solide', 'salade', 'sommeil']),
 ('pluie', ['pluvieux', 'parapluie', 'pleuvoir'], ['plume', 'plus', 'plage']), ('bruit', ['bruyant', 'bruitage'], ['brique', 'brun', 'brume']),
 ('sport', ['sportif', 'sportive', 'sportivement'], ['porte', 'sort', 'spirale']), ('roue', ['rouler', 'roulement', 'rouleau'], ['rouge', 'route', 'ronde']),
 ('terre', ['enterrer', 'terrain', 'terrien'], ['enfermer', 'entendre', 'entrer']), ('mer', ['marin', 'maritime', 'marée'], ['marché', 'mari', 'marron']),
 ('cœur', ['courageux', 'encourager', 'courage'], ['courir', 'courrier', 'cour']), ('main', ['manuel', 'manipuler', 'manette'], ['manège', 'marche', 'manger']),
 ('lune', ['lunaire', 'alunir', 'lunette'], ['lutin', 'lumière', 'luminaire']), ('nuit', ['nocturne', 'nuitée'], ['nuage', 'nuire', 'nu']),
 ('eau', ['aquatique', 'aquarium', 'aquarelle'], ['aube', 'autre', 'auto']), ('livre', ['librairie', 'libraire', 'livret'], ['libre', 'liberté', 'lièvre']),
 ('fer', ['ferrer', 'ferraille', 'ferronnier'], ['ferme', 'fermer', 'féroce']), ('bois', ['boisé', 'boiserie', 'reboiser'], ['boire', 'bon', 'bœuf']),
 ('porte', ['portier', 'portail', 'portillon'], ['porter', 'portrait', 'portion']), ('rire', ['risible', 'sourire', 'rieur'], ['rime', 'riz', 'riche']),
 ('lent', ['lenteur', 'ralentir', 'lentement'], ['lentille', 'lanterne', 'lundi']), ('grand', ['grandeur', 'grandir', 'agrandir'], ['grain', 'grappe', 'gras']),
 ('vert', ['verdure', 'verdâtre', 'reverdir'], ['verre', 'ver', 'vers']), ('blanc', ['blancheur', 'blanchir', 'blanchâtre'], ['blé', 'blague', 'bloc']),
 ('noir', ['noirceur', 'noircir', 'noirâtre'], ['nous', 'noix', 'nouveau']), ('chaud', ['chaleur', 'chauffer', 'chauffage'], ['chat', 'chaise', 'chapeau']),
 ('froid', ['froideur', 'refroidir', 'froidement'], ['frite', 'frère', 'fruit']), ('an', ['année', 'annuel', 'anniversaire'], ['âne', 'ange', 'antenne']),
 ('sel', ['salé', 'saler', 'salière'], ['selle', 'sol', 'sable']), ('sucre', ['sucré', 'sucrier', 'sucrerie'], ['succès', 'sec', 'sucer']),
 ('pied', ['piéton', 'trépied', 'piétiner'], ['piège', 'pierre', 'pire']), ('rond', ['rondelle', 'arrondir', 'rondeur'], ['ronce', 'rongeur', 'ronfler']),
 ('vent', ['venteux', 'éventail', 'ventilateur'], ['vendre', 'venir', 'vente']), ('pomme', ['pommier', 'pommeraie'], ['pompe', 'pomper', 'pompier']),
]
CATS = {
 'un animal': ['chat', 'chien', 'lapin', 'cheval', 'vache', 'poule', 'mouton', 'cochon', 'canard', 'lion', 'singe'],
 'un fruit': ['pomme', 'poire', 'cerise', 'banane', 'fraise', 'citron', 'raisin', 'prune', 'abricot'],
 'un légume': ['carotte', 'salade', 'poireau', 'radis', 'oignon', 'haricot', 'chou'],
 'un vêtement': ['pantalon', 'robe', 'chemise', 'manteau', 'pull', 'jupe', 'écharpe', 'chaussette'],
 'un meuble': ['table', 'chaise', 'lit', 'armoire', 'canapé', 'bureau', 'étagère', 'fauteuil'],
 'un moyen de transport': ['voiture', 'train', 'avion', 'bateau', 'vélo', 'bus', 'camion', 'métro'],
 'une couleur': ['rouge', 'bleu', 'vert', 'jaune', 'orange', 'rose', 'noir', 'blanc', 'violet'],
 'une partie du corps': ['tête', 'bras', 'jambe', 'main', 'pied', 'genou', 'coude', 'épaule'],
 'un métier': ['boulanger', 'facteur', 'docteur', 'pompier', 'maçon', 'professeur', 'cuisinier', 'coiffeur'],
 'un instrument de musique': ['piano', 'guitare', 'violon', 'flûte', 'tambour', 'trompette'],
 'un jour de la semaine': ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche'],
 'un mois': ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre'],
 'une saison': ['printemps', 'été', 'automne', 'hiver'],
 'un outil': ['marteau', 'scie', 'tournevis', 'pince', 'perceuse', 'râteau'],
 'un sport': ['football', 'tennis', 'natation', 'judo', 'basket', 'rugby'],
}
CAT_EASY = ['un animal', 'un fruit', 'un légume', 'un vêtement', 'un meuble', 'un moyen de transport', 'une couleur', 'une partie du corps']
# (préfixe, [(base, mot)])
PRE_IN = [('possible', 'impossible'), ('connu', 'inconnu'), ('utile', 'inutile'), ('visible', 'invisible'), ('actif', 'inactif'), ('capable', 'incapable'), ('juste', 'injuste'),
          ('poli', 'impoli'), ('patient', 'impatient'), ('parfait', 'imparfait'), ('mobile', 'immobile'), ('lisible', 'illisible'), ('légal', 'illégal'), ('réel', 'irréel'),
          ('régulier', 'irrégulier'), ('responsable', 'irresponsable'), ('mortel', 'immortel'), ('probable', 'improbable'), ('exact', 'inexact'), ('complet', 'incomplet')]
PRE_DE = [('faire', 'défaire'), ('couvrir', 'découvrir'), ('monter', 'démonter'), ('plier', 'déplier'), ('boucher', 'déboucher'), ('brancher', 'débrancher'),
          ('coller', 'décoller'), ('charger', 'décharger'), ('visser', 'dévisser'), ('geler', 'dégeler'), ('nouer', 'dénouer'), ('lacer', 'délacer')]
PRE_MAL = [('content', 'mécontent'), ('honnête', 'malhonnête'), ('adroit', 'maladroit'), ('heureux', 'malheureux'), ('propre', 'malpropre'), ('poli', 'malpoli')]
PRE_RE = [('faire', 'refaire'), ('lire', 'relire'), ('voir', 'revoir'), ('mettre', 'remettre'), ('monter', 'remonter'), ('construire', 'reconstruire'), ('partir', 'repartir'),
          ('venir', 'revenir'), ('prendre', 'reprendre'), ('commencer', 'recommencer'), ('dire', 'redire'), ('jouer', 'rejouer')]
SUF_EUR = [('danser', 'danseur'), ('chanter', 'chanteur'), ('vendre', 'vendeur'), ('nager', 'nageur'), ('courir', 'coureur'), ('jouer', 'joueur'), ('voler', 'voleur'),
           ('patiner', 'patineur'), ('skier', 'skieur'), ('travailler', 'travailleur'), ('pêcher', 'pêcheur'), ('chasser', 'chasseur'), ('conduire', 'conducteur'), ]
SUF_IER = [('jardin', 'jardinier'), ('cuisine', 'cuisinier'), ('pâtisserie', 'pâtissier'), ('fruit', 'fruitier'), ('ferme', 'fermier'), ('épice', 'épicier')]
SUF_ABLE = [('laver', 'lavable'), ('manger', 'mangeable'), ('porter', 'portable'), ('aimer', 'aimable'), ('réparer', 'réparable'), ('utiliser', 'utilisable'), ('jouer', 'jouable')]
SUF_MENT = [('lent', 'lentement', ['lentment', 'lentemment', 'lentemant']), ('doux', 'doucement', ['douxment', 'douçement', 'doucemant']), ('vif', 'vivement', ['vifment', 'vivment', 'vivemant']),
            ('heureux', 'heureusement', ['heureuxment', 'heureusment', 'heureusemant']), ('gentil', 'gentiment', ['gentilment', 'gentillement', 'gentimant']),
            ('rapide', 'rapidement', ['rapidment', 'rapidemment', 'rapidemant']), ('calme', 'calmement', ['calmment', 'calmemant', 'calmeement']), ('sage', 'sagement', ['sagment', 'sagemant', 'sagemment']),
            ('poli', 'poliment', ['polîment', 'polimant', 'polliment']), ('fort', 'fortement', ['fortment', 'fortemant', 'fortemment']), ('vrai', 'vraiment', ['vraiement', 'vraimant', 'vrément']),
            ('prudent', 'prudemment', ['prudentment', 'prudament', 'prudemant']), ('patient', 'patiemment', ['patientment', 'patiament', 'patiemant']), ('évident', 'évidemment', ['évidentment', 'évidament', 'évidemant'])]
SUF_N = [('inventer', 'invention'), ('construire', 'construction'), ('décorer', 'décoration'), ('former', 'formation'), ('réparer', 'réparation'), ('punir', 'punition'),
         ('beau', 'beauté'), ('vrai', 'vérité'), ('libre', 'liberté'), ('gentil', 'gentillesse'), ('fort', 'force'), ('sale', 'saleté'), ('gai', 'gaieté'), ('propre', 'propreté'),
         ('rapide', 'rapidité'), ('lent', 'lenteur'), ('triste', 'tristesse'), ('courageux', 'courage'), ('généreux', 'générosité'), ('patient', 'patience')]
EXPR = [
 ('avoir le cœur sur la main', 'être généreux'), ('il pleut des cordes', 'il pleut très fort'), ('avoir un chat dans la gorge', 'avoir la voix enrouée'),
 ('casser les pieds à quelqu’un', 'l’ennuyer, l’agacer'), ('poser un lapin', 'ne pas venir au rendez-vous'), ('tomber dans les pommes', 's’évanouir'),
 ('avoir le bras long', 'avoir de l’influence'), ('coûter les yeux de la tête', 'coûter très cher'), ('être dans la lune', 'être distrait'), ('se mettre en quatre', 'faire de gros efforts'),
 ('avoir la tête dans les nuages', 'rêvasser, être distrait'), ('avoir un poil dans la main', 'être très paresseux'), ('mettre les pieds dans le plat', 'dire une chose maladroite'),
 ('prendre ses jambes à son cou', 's’enfuir en courant'), ('avoir les yeux plus gros que le ventre', 'prendre plus de nourriture qu’on ne peut manger'),
 ('revenir bredouille', 'revenir sans rien avoir trouvé'), ('être comme un poisson dans l’eau', 'être très à l’aise'), ('raconter des salades', 'dire des mensonges'),
 ('se jeter à l’eau', 'se décider à agir'), ('couper les cheveux en quatre', 'chercher des détails inutiles'), ('avoir un cœur d’artichaut', 'tomber souvent amoureux'),
 ('être sur son trente et un', 'être très bien habillé'), ('noyer le poisson', 'éviter de répondre'), ('tourner autour du pot', 'ne pas aller droit au but'),
 ('avoir le trac', 'avoir peur avant de se produire'), ('faire la tête', 'bouder'), ('donner sa langue au chat', 'renoncer à deviner'), ('mettre la main à la pâte', 'participer au travail'),
 ('avoir du pain sur la planche', 'avoir beaucoup de travail'), ('jeter l’éponge', 'abandonner'), ('être aux anges', 'être très heureux'), ('avoir la main verte', 'réussir avec les plantes'),
 ('rire aux éclats', 'rire très fort'), ('être fauché', 'ne plus avoir d’argent'), ('un froid de canard', 'un très grand froid'), ('être tout ouïe', 'écouter attentivement'),
 ('faire d’une pierre deux coups', 'réussir deux choses à la fois'), ('se faire une montagne de tout', 'exagérer les difficultés'), ('prendre le taureau par les cornes', 'affronter le problème'),
 ('monter sur ses grands chevaux', 's’emporter'), ('avoir la langue bien pendue', 'parler beaucoup'), ('mener quelqu’un par le bout du nez', 'le diriger comme on veut'),
 ('mettre de l’eau dans son vin', 'se calmer, faire des concessions'), ('être au bout du rouleau', 'être épuisé'), ('marcher sur des œufs', 'agir avec beaucoup de précaution'),
]
HOM = [  # phrase avec ___, bonne réponse, fausses réponses
 ("Je bois un ___ d’eau.", 'verre', ['vert', 'ver', 'vers']), ("L’herbe est ___.", 'verte', ['verre', 'ver', 'vers']), ("Le ___ de terre sort du sol.", 'ver', ['verre', 'vert', 'vers']),
 ("Il court ___ la maison.", 'vers', ['verre', 'vert', 'ver']), ("Ma ___ prépare le repas.", 'mère', ['mer', 'maire']), ("Le bateau flotte sur la ___.", 'mer', ['mère', 'maire']),
 ("Le ___ de la ville est élu.", 'maire', ['mère', 'mer']), ("Une goutte de ___ rouge.", 'sang', ['cent', 'sans', 's’en']), ("Compte jusqu’à ___.", 'cent', ['sang', 'sans', 's’en']),
 ("Il boit son café ___ sucre.", 'sans', ['cent', 'sang', 'sens']), ("Remplis le ___ d’eau.", 'seau', ['saut', 'sot', 'sceau']), ("Il a fait un grand ___ en longueur.", 'saut', ['seau', 'sot', 'sceau']),
 ("Le ___ du roi est en cire.", 'sceau', ['seau', 'saut', 'sot']), ("Les vaches broutent l’herbe dans le ___.", 'pré', ['prêt', 'près']), ("Il est ___ à partir.", 'prêt', ['pré', 'près']),
 ("Il habite tout ___ de l’école.", 'près', ['pré', 'prêt']), ("Le ___ est une couleur.", 'vert', ['verre', 'ver']), ("Le ___ est un arbre.", 'pin', ['pain', 'peint']),
 ("Le ___ est frais ce matin.", 'pain', ['pin', 'peint']), ("Il a ___ un joli tableau.", 'peint', ['pain', 'pin']), ("Ma ___ habite à Lyon.", 'tante', ['tente']),
 ("Nous dormons dans une ___.", 'tente', ['tante']), ("La ___ de l’école est grande.", 'cour', ['court', 'cours']), ("Il ___ très vite.", 'court', ['cour', 'cours']),
 ("Le ___ de maths commence.", 'cours', ['cour', 'court']), ("Il donne un ___ de pied.", 'coup', ['cou', 'coût']),
 ("Je passe le ___.", 'balai', ['ballet']), ("Elle fait du ___ à l’école de danse.", 'ballet', ['balai']), ("Le ___ de ce sac est lourd.", 'poids', ['pois', 'poix']),
 ("Il a mangé des petits ___.", 'pois', ['poids', 'poix']), ("Je bois du ___ chaud.", 'thé', ['tes', 'tais']), ("Où sont ___ clés ?", 'tes', ['thé', 'tais']),
 ("La ___ de classe est propre.", 'salle', ['sale']), ("Ce linge est très ___.", 'sale', ['salle']), ("Je ___ partir.", 'dois', ['doigt']),
 ("Un beau ___ blanc nage sur le lac.", 'cygne', ['signe']), ("Il fait un ___ de la main.", 'signe', ['cygne']), ("Le ___ est chaud.", 'lait', ['laid', 'les']),
 ("Ce chien est très ___.", 'laid', ['lait', 'les']), ("J’ai très ___.", 'faim', ['fin']), ("La ___ de l’histoire est triste.", 'fin', ['faim']), ("Le ___ de mai est joli.", 'mois', ['moi', 'mon']),
 ("Un fruit ___ est bon pour la santé.", 'sain', ['saint', 'sein', 'ceint']), ("Cette fête est celle du ___ patron.", 'saint', ['sain', 'sein']),
 ("Le fermier laboure son ___.", 'champ', ['chant']), ("Les oiseaux apprennent le ___.", 'chant', ['champ']), ("Ce chat a mal aux ___.", 'pattes', ['pâtes']),
 ("Papa cuit des ___ pour le dîner.", 'pâtes', ['pattes']), ("Voici un ___ de la ville.", 'plan', ['plat']), ("Elle pose le ___ sur la table.", 'plat', ['plan']),
 ("Le chat porte un collier autour du ___.", 'cou', ['coup', 'coût']), ("Elle a une bague au ___.", 'doigt', ['dois']),
]
HOM = [h for h in HOM if h]

def art(w):
    return w

def a_words(w): return w

def gen_lex(R, c, n):
    items = []
    seen = set()
    def add(s, r, w, k):
        w = [x for x in dict.fromkeys(w) if x != r]
        if len(w) > 3: w = R.sample(w, 3)
        if len(w) < 1 or s in seen: return
        seen.add(s); items.append({'s': s, 'r': r, 'w': w, 'k': k})
    # tranches de mots selon la classe
    slicer = {'ce1': (0, 34, 0, 22, 0, 12), 'ce2': (20, 55, 8, 32, 6, 20), 'cm1': (35, 75, 20, 48, 14, 32), 'cm2': (0, 75, 0, 48, 24, 46)}[c]
    a0, a1, s0, s1, f0, f1 = slicer
    pool_a = {t: [x for x in ANT if x[2] == t] for t in 'avxn'}
    def anti(k):
        w, r, t = k
        same = [x for p in pool_a[t] for x in (p[0], p[1]) if x not in (w, r)] if t in pool_a else []
        if len(same) < 3: same = [x for p in ANT for x in (p[0], p[1]) if x not in (w, r)]
        return same
    def ant_items():
        for pair in ANT[a0:a1]:
            w, r, t = pair
            q = {'v': 'Quel est le contraire de *{}* ?', 'a': 'Quel est le contraire de *{}* ?', 'x': 'Quel est le contraire de *{}* ?', 'n': 'Quel est le contraire de *{}* ?'}[t]
            for x, y in ((w, r), (r, w)):
                d = R.sample(anti(pair), 3)
                add(q.format(x), y, d, 'ct')
    def syn_items():
        for pair in SYN[s0:s1]:
            w, r, t = pair
            pool = [x for p in SYN if p[2] == t for x in (p[0], p[1]) if x not in (w, r)]
            if len(pool) < 3: pool = [x for p in SYN for x in (p[0], p[1]) if x not in (w, r)]
            for x, y in ((w, r), (r, w)):
                if x in ('présent', 'vif', 'brave'): continue                # mots à plusieurs sens : on ne les pose pas en question
                add('Quel mot veut dire presque la même chose que *{}* ?'.format(x), y, R.sample(pool, 3), 'sy')
    def fam_items(intrus=False, ranges=(f0, f1)):
        for (w, fam, fake) in FAM[ranges[0]:ranges[1]]:
            for f in fam:
                add('Quel mot est de la famille de *{}* ?'.format(w), f, fake, 'fam')
            if intrus:
                for t in fake:
                    add('Quel mot n’est pas de la famille de *{}* ?'.format(w), t, fam, 'intrus')
    def cat_items(names):
        for name in names:
            mem = CATS[name]; others = [x for k, v in CATS.items() if k != name for x in v if x not in mem]
            for m in mem:
                add('Quel mot est {} ?'.format(name), m, R.sample(others, 3), 'cat')
            for o in R.sample(others, min(len(mem), len(others))):
                add('Quel mot n’est pas {} ?'.format(name), o, R.sample(mem, 3), 'cat')
    def pre_items():
        def wrong_in(base, good):
            ws = []
            for p in ('in', 'im', 'il', 'ir', 'dé', 'mal'):
                x = p + base
                if x != good: ws.append(x)
            return ws
        for base, good in PRE_IN: add('Quel est le contraire de *{}* ?'.format(base), good, wrong_in(base, good), 'pre')
        for base, good in PRE_DE: add('Quel est le contraire de *{}* ?'.format(base), good, ['in' + base, 'mal' + base, 'im' + base, 're' + base], 'pre2')
        for base, good in PRE_MAL: add('Quel est le contraire de *{}* ?'.format(base), good, ['in' + base, 'dé' + base, 'im' + base], 'pre')
        for base, good in PRE_RE: add('Quel mot veut dire « {} à nouveau » ?'.format(C_INF(base)), good, ['dé' + base, 'in' + base, 'mal' + base], 'pre2')
    def suf_items():
        for base, good in SUF_EUR: add('Quel nom désigne celui qui sait *{}* ?'.format(base), good, [good[:-3] + 'eux', good[:-3] + 'ard', good[:-3] + 'ier'], 'suf')
        for base, good in SUF_IER: add('Quel nom désigne celui qui s’occupe de *{}* ?'.format(base), good, [good[:-3] + 'eur', good[:-3] + 'iste', good[:-3] + 'ard'], 'suf')
        for base, good in SUF_ABLE: add('Quel adjectif veut dire « qu’on peut *{}* » ?'.format(base), good, [base[:-2] + 'age', base[:-2] + 'eur', base[:-2] + 'oir'], 'suf')
        for base, good, bad in SUF_MENT: add('Comment s’écrit l’adverbe qui vient de *{}* ?'.format(base), good, bad, 'sfn')
        for base, good in SUF_N: add('Quel nom vient de *{}* ?'.format(base), good, R.sample([g for b2, g in SUF_N if g != good], 3), 'sfn')
    def expr_items():
        for e, m in EXPR:
            others = [x for y in EXPR if y[0] != e for x in (y[1],)]
            add('Que veut dire « {} » ?'.format(e), m, R.sample(others, 3), 'expr')
            oe = [y[0] for y in EXPR if y[0] != e]
            add('Quelle expression veut dire « {} » ?'.format(m), e, R.sample(oe, 3), 'expr')
    def hom_items():
        for s, r, w in HOM: add(s, r, w, 'hom')
    if c == 'ce1': ant_items(); syn_items(); fam_items(); cat_items(CAT_EASY + ['un métier', 'un instrument de musique', 'un jour de la semaine', 'un sport'])
    elif c == 'ce2': ant_items(); syn_items(); fam_items(); cat_items(list(CATS)[8:] + CAT_EASY[:3])
    elif c == 'cm1': pre_items(); fam_items(True, (14, 36)); syn_items(); ant_items(); hom_items(); suf_items()
    else: expr_items(); suf_items(); fam_items(True, (24, 46)); hom_items(); syn_items(); pre_items()
    R.shuffle(items)
    return items[:n * 2]

def C_ER(base): return base if not base.endswith('re') else base
def C_INF(base): return base
