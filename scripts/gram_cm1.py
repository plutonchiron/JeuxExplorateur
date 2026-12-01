"""Exercices de grammaire — CM1 (9-10 ans). Même format que gram_ce1.py."""

NATC = ['nom', 'verbe', 'adjectif', 'pronom', 'adverbe', 'préposition']

MJU = [
 # infinitif (-er) / participe passé (-é) / -ez
 ("Il va ___ son vélo.", 'réparer', ['réparé', 'réparez'], 'infpp'), ("Léa a ___ une chanson.", 'chanté', ['chanter', 'chantez'], 'infpp'),
 ("Vous ___ vos mains.", 'lavez', ['laver', 'lavé'], 'infpp'), ("Je veux ___ au ballon.", 'jouer', ['joué', 'jouez'], 'infpp'),
 ("Paul a ___ son gâteau.", 'mangé', ['manger', 'mangez'], 'infpp'), ("Vous devez ___ vos mains.", 'laver', ['lavé', 'lavez'], 'infpp'),
 ("Nous allons ___ au parc.", 'marcher', ['marché', 'marchez'], 'infpp'), ("Tu as bien ___ ta leçon.", 'appris', ['apprendre', 'apprenez'], 'infpp'),
 ("Elle a ___ un message à son amie.", 'envoyé', ['envoyer', 'envoyez'], 'infpp'), ("Pour réussir, il faut ___ tous les jours.", 'travailler', ['travaillé', 'travaillez'], 'infpp'),
 ("Vous ___ très bien.", 'dansez', ['danser', 'dansé'], 'infpp'), ("Le cuisinier vient de ___ le gâteau.", 'préparer', ['préparé', 'préparez'], 'infpp'),
 # plutôt / plus tôt
 ("Je me lève ___ le samedi.", 'plus tôt', ['plutôt'], 'plutot'), ("Je préfère ___ le chocolat.", 'plutôt', ['plus tôt'], 'plutot'),
 ("Il est arrivé ___ que prévu.", 'plus tôt', ['plutôt'], 'plutot'), ("Ce chien est ___ petit que grand.", 'plutôt', ['plus tôt'], 'plutot'),
 ("Couche-toi ___ ce soir.", 'plus tôt', ['plutôt'], 'plutot'), ("Veux-tu du thé ___ que du café ?", 'plutôt', ['plus tôt'], 'plutot'),
 # accord du participe passé avec être
 ("Les filles sont ___ hier.", 'parties', ['parti', 'partis', 'partie'], 'pe'), ("Léa est ___ à l’école.", 'allée', ['allé', 'allés', 'allées'], 'pe'),
 ("Mes cousins sont ___ ce matin.", 'arrivés', ['arrivé', 'arrivée', 'arrivées'], 'pe'), ("Elles sont ___ dans le jardin.", 'tombées', ['tombés', 'tombée', 'tombé'], 'pe'),
 ("Tom est ___ à la maison.", 'resté', ['restée', 'restés', 'restées'], 'pe'), ("La neige est ___ cette nuit.", 'tombée', ['tombé', 'tombés', 'tombées'], 'pe'),
 ("Les enfants sont ___ en classe.", 'entrés', ['entré', 'entrée', 'entrées'], 'pe'), ("Marie est ___ en vacances.", 'partie', ['parti', 'partis', 'parties'], 'pe'),
 ("Les garçons sont ___ tôt.", 'sortis', ['sorti', 'sortie', 'sorties'], 'pe'), ("Ma sœur est ___ à midi.", 'rentrée', ['rentré', 'rentrés', 'rentrées'], 'pe'),
 # imparfait / futur
 ("Quand j’étais petit, je ___ aux billes.", 'jouais', ['jouerai'], 'imfu'), ("Demain, je ___ aux billes.", 'jouerai', ['jouais'], 'imfu'),
 ("Autrefois, Léa ___ chaque jour.", 'dansait', ['dansera'], 'imfu'), ("Bientôt, Léa ___ pour la fête.", 'dansera', ['dansait'], 'imfu'),
 ("Il y a longtemps, nous ___ à la campagne.", 'habitions', ['habiterons'], 'imfu'), ("L’été prochain, nous ___ à la campagne.", 'habiterons', ['habitions'], 'imfu'),
 ("Quand il était petit, il ___ sa soupe.", 'mangeait', ['mangera'], 'imfu'), ("Dans une heure, il ___ sa soupe.", 'mangera', ['mangeait'], 'imfu'),
 # tant / temps / tend
 ("Quel beau ___ aujourd’hui !", 'temps', ['tant', 'tend'], 'temps'), ("Je t’aime ___ !", 'tant', ['temps', 'tend'], 'temps'),
 ("Il ___ la main à son ami.", 'tend', ['tant', 'temps'], 'temps'), ("Il y a ___ de nuages.", 'tant', ['temps', 'tend'], 'temps'),
 ("Je n’ai pas le ___ de jouer.", 'temps', ['tant', 'tend'], 'temps'), ("Papa ___ la corde.", 'tend', ['tant', 'temps'], 'temps'),
 # accord du verbe (sujet éloigné ou inversé)
 ("Les élèves qui chantent ___ contents.", 'sont', ['est'], 'sv'), ("Parmi les enfants, plusieurs ___ le vélo.", 'aiment', ['aime'], 'sv'),
 ("Mes cousins, qui habitent loin, ___ souvent.", 'viennent', ['vient'], 'sv'), ("Les chiens que tu vois ___ à mon voisin.", 'appartiennent', ['appartient'], 'sv'),
 ("Dans le jardin ___ des roses.", 'poussent', ['pousse'], 'sv'), ("Ce sont les enfants qui ___ le plus de bruit.", 'font', ['fait'], 'sv'),
]

PLU = [
 ("Les ___ sont ouverts.", 'travaux', 'travails', 'pail'), ("Des ___ colorés ornent l’église.", 'vitraux', 'vitrails', 'pail'),
 ("Les ___ s’amusent.", 'jeux', 'jeus', 'plx'), ("Ses ___ sont allumés.", 'feux', 'feus', 'plx'),
 ("Mes ___ arrivent demain.", 'neveux', 'neveus', 'plx'), ("Le plongeur admire les ___.", 'coraux', 'corails', 'pail'),
 ("Des enfants ___ jouent.", 'normaux', 'normals', 'adjal'), ("Ce sont de ___ amis.", 'nouveaux', 'nouvaux', 'adjeau'),
 ("Des fêtes ___ ont lieu.", 'royales', 'royaux', 'adjal'), ("Les pays ___ sont chauds.", 'tropicaux', 'tropicals', 'adjal'),
 ("Ce sont des idées ___.", 'nouvelles', 'nouveaux', 'adjeau'), ("Elle est très ___.", 'courageuse', 'courageux', 'femeux'),
 ("Une fille ___.", 'sportive', 'sportif', 'femif'), ("Une réponse ___.", 'positive', 'positif', 'femif'),
 ("Une voisine très ___.", 'curieuse', 'curieux', 'femeux'), ("Une ___ rencontre.", 'heureuse', 'heureux', 'femeux'),
 ("Un directeur et une ___.", 'directrice', 'directeure', 'femteur'), ("Un chanteur et une ___.", 'chanteuse', 'chanteure', 'femteur'),
 ("Un instituteur et une ___.", 'institutrice', 'instituteure', 'femteur'), ("Un vendeur et une ___.", 'vendeuse', 'vendeure', 'femteur'),
 ("Un épicier et une ___.", 'épicière', 'épicier', 'femn'), ("Un boulanger et une ___.", 'boulangère', 'boulanger', 'femn'),
 ("Les maisons sont ___.", 'construites', 'construits', 'adjpl'), ("Les portes sont ___.", 'fermées', 'fermés', 'adjpl'),
 ("Les garçons sont ___.", 'fatigués', 'fatigué', 'adjpl'), ("La tarte est ___.", 'cuite', 'cuit', 'fem'),
 ("Les devoirs sont ___.", 'finis', 'fini', 'adjpl'), ("Les plantes sont ___.", 'arrosées', 'arrosés', 'adjpl'),
 ("Ces chaussures sont ___.", 'neuves', 'neufs', 'adjpl'), ("Cette réponse est ___.", 'exacte', 'exact', 'fem'),
]

NAT = [
 ("Léa chante *bien*.", 'adv'), ("Il court *vite*.", 'adv'), ("Nous mangeons *souvent* des fruits.", 'adv'), ("Tom parle *doucement*.", 'adv'),
 ("Elle est *très* gentille.", 'adv'), ("Il pleut *beaucoup*.", 'adv'), ("Les enfants arrivent *bientôt*.", 'adv'),
 ("Le chat dort *sur* le canapé.", 'prep'), ("Je vais *à* l’école.", 'prep'), ("Il joue *avec* son frère.", 'prep'),
 ("Le livre est *dans* le sac.", 'prep'), ("Nous partons *sans* toi.", 'prep'), ("Le ballon roule *sous* la table.", 'prep'),
 ("*Ils* chantent.", 'p'), ("*Nous* mangeons.", 'p'), ("Léa *le* regarde.", 'p'), ("Papa *nous* appelle.", 'p'),
 ("Je *lui* donne un livre.", 'p'), ("*Elles* arrivent.", 'p'),
 ("La *rivière* traverse la ville.", 'n'), ("Le *courage* de Tom est grand.", 'n'), ("J’aime cette *chanson*.", 'n'),
 ("Un *orage* approche.", 'n'), ("Mamie tricote une *écharpe*.", 'n'),
 ("Les élèves *rangent* leurs affaires.", 'v'), ("Nous *irons* à la mer.", 'v'), ("Elle *finissait* son dessin.", 'v'),
 ("Vous *choisissez* un livre.", 'v'), ("Les oiseaux *migrent* vers le sud.", 'v'),
 ("Un *énorme* camion passe.", 'a'), ("Cette eau est *glacée*.", 'a'), ("Léa a un *joli* sourire.", 'a'),
 ("Le ciel est *nuageux*.", 'a'), ("Mon frère est *timide*.", 'a'),
]

PHR = [
 "Quand il pleut, nous jouons à l’intérieur.", "Léa lit un livre pendant que son frère dessine.", "Je mets mon manteau parce qu’il fait froid.",
 "Si tu veux, tu peux venir avec nous.", "Après avoir mangé, les enfants vont jouer dehors.", "Mon père, qui travaille à Lyon, rentre tard.",
 "Les élèves ont fini leur exercice avant la récréation.", "Nous irons au cinéma si le temps est mauvais.",
 "Le chat que j’ai adopté s’appelle Minou.", "Même s’il pleut, nous irons nous promener.",
 "Tom a oublié son cartable, alors il est retourné le chercher.", "Le jour se lève et les oiseaux commencent à chanter.",
 "Elle sourit parce que son frère lui a fait un cadeau.", "Dès que la cloche sonne, les élèves rentrent en classe.",
 "Ma sœur apprend à nager depuis le début de l’été.", "On entend le tonnerre mais on ne voit pas encore l’orage.",
 "Les enfants qui ont fini leur travail peuvent lire.", "Pendant que maman cuisine, je mets la table.",
 "Léa ne mange jamais de poisson le vendredi.", "Le vent souffle si fort que les branches cassent.",
 "Il fait si chaud que nous restons à l’ombre.", "Lorsque le soleil se couche, le ciel devient rose.",
 "Mon grand-père m’a offert un livre que j’adore.", "Nous avons gagné le match grâce à notre gardien.",
 "Tu apprendras ta leçon avant de jouer.", "Le directeur de l’école a félicité les élèves.",
 "Grâce à ses efforts, Tom a réussi son exposé.", "Certains animaux dorment tout l’hiver dans leur terrier.",
 "Le facteur sonne puis dépose le colis.", "Elle a mis ses bottes puisqu’il pleut beaucoup.",
]

SUJ = [
 ("Chaque matin, [le boulanger] prépare du pain.", 'sujet'), ("[Les enfants de la classe] visitent un musée.", 'sujet'),
 ("Dans le ciel, [de gros nuages] avancent.", 'sujet'), ("[Mon cousin et sa sœur] jouent aux cartes.", 'sujet'),
 ("Pendant les vacances, [Léa] a lu trois livres.", 'sujet'), ("[Un avion] traverse le ciel.", 'sujet'),
 ("Chaque matin, le boulanger [prépare] du pain.", 'verbe'), ("Les enfants de la classe [visitent] un musée.", 'verbe'),
 ("Mon cousin et sa sœur [jouent] aux cartes.", 'verbe'), ("Pendant les vacances, Léa [a lu] trois livres.", 'verbe'),
 ("Un avion [traverse] le ciel.", 'verbe'),
 ("Le boulanger prépare [du pain].", 'COD'), ("Les enfants visitent [un musée].", 'COD'), ("Léa a lu [trois livres].", 'COD'),
 ("Papa répare [le vélo de ma sœur].", 'COD'), ("Tom mange [une grosse glace].", 'COD'), ("Maman cherche [ses clés].", 'COD'),
 ("J’ai vu [un renard] dans le bois.", 'COD'),
 ("Le chat dort [sur le canapé].", 'lieu'), ("Nous jouons [dans la cour].", 'lieu'), ("Les oiseaux nichent [dans les arbres].", 'lieu'),
 ("Léa range ses livres [dans la bibliothèque].", 'lieu'), ("[À la piscine], Tom nage vite.", 'lieu'), ("Mamie habite [près de la gare].", 'lieu'),
 ("[Hier], nous avons visité un château.", 'temps'), ("[Chaque soir], papa lit une histoire.", 'temps'), ("Léa part en vacances [demain].", 'temps'),
 ("[Le samedi], nous allons au marché.", 'temps'), ("Il a plu [toute la nuit].", 'temps'), ("[Ce matin], le facteur est passé.", 'temps'),
]

LEX = [
 # préfixes
 ("Quel est le contraire de *possible* ?", 'impossible', ['inpossible', 'dépossible'], 'pre'), ("Quel est le contraire de *poli* ?", 'impoli', ['inpoli', 'dépoli'], 'pre'),
 ("Quel est le contraire de *lisible* ?", 'illisible', ['inlisible', 'imlisible'], 'pre'), ("Quel est le contraire de *réel* ?", 'irréel', ['inréel', 'imréel'], 'pre'),
 ("Quel est le contraire de *mobile* ?", 'immobile', ['inmobile', 'démobile'], 'pre'), ("Quel est le contraire de *actif* ?", 'inactif', ['imactif', 'illactif'], 'pre'),
 ("Quel est le contraire de *patient* ?", 'impatient', ['inpatient', 'dépatient'], 'pre'), ("Quel est le contraire de *visible* ?", 'invisible', ['imvisible', 'désvisible'], 'pre'),
 ("Quel est le contraire de *content* ?", 'mécontent', ['incontent', 'décontent'], 'pre'), ("Quel est le contraire de *honnête* ?", 'malhonnête', ['inhonnête', 'déhonnête'], 'pre'),
 ("Quel est le contraire de *faire* ?", 'défaire', ['parfaire', 'satisfaire', 'refaire'], 'pre2'), ("Quel mot veut dire « lire à nouveau » ?", 'relire', ['délire', 'élire', 'relier'], 'pre2'),
 # suffixes
 ("Celui qui *danse* est un…", 'danseur', ['danseux', 'dansard', 'dansier'], 'suf'), ("Celui qui *chante* est un…", 'chanteur', ['chanteux', 'chantard', 'chantier'], 'suf'),
 ("Celui qui *vend* est un…", 'vendeur', ['vendeux', 'vendard', 'vendier'], 'suf'), ("Celui qui *nage* est un…", 'nageur', ['nageux', 'nagier', 'nagard'], 'suf'),
 ("Celui qui *court* est un…", 'coureur', ['courseur', 'courier', 'courard'], 'suf'), ("Celui qui travaille au *jardin* est un…", 'jardinier', ['jardineur', 'jardiniste', 'jardinard'], 'suf'),
 ("Qu’on peut *laver* : c’est…", 'lavable', ['lavage', 'lavoir', 'lavette'], 'suf'), ("Qu’on peut *lire* : c’est…", 'lisible', ['liseur', 'lecteur', 'lecture'], 'suf'),
 # intrus dans une famille
 ("Quel mot n’est pas de la famille de *dent* ?", 'dindon', ['dentiste', 'dentaire', 'dentier'], 'intrus'),
 ("Quel mot n’est pas de la famille de *fleur* ?", 'fleuve', ['fleuriste', 'fleurir', 'fleuri'], 'intrus'),
 ("Quel mot n’est pas de la famille de *terre* ?", 'terrible', ['terrier', 'terrien', 'terrain'], 'intrus'),
 ("Quel mot n’est pas de la famille de *lait* ?", 'laid', ['laitier', 'laiterie', 'laitage'], 'intrus'),
 ("Quel mot n’est pas de la famille de *chant* ?", 'champ', ['chanteur', 'chanson', 'chanter'], 'intrus'),
 ("Quel mot n’est pas de la famille de *vent* ?", 'vendre', ['venteux', 'éventail', 'ventilateur'], 'intrus'),
 ("Quel mot n’est pas de la famille de *rond* ?", 'ronce', ['ronde', 'rondelle', 'arrondir'], 'intrus'),
 # synonymes plus fins
 ("Quel mot veut dire presque la même chose que *énorme* ?", 'gigantesque', ['minuscule', 'léger', 'lent'], 'sy'),
 ("Quel mot veut dire presque la même chose que *brillant* ?", 'éclatant', ['terne', 'sombre', 'léger'], 'sy'),
 ("Quel mot veut dire presque la même chose que *fort* ?", 'puissant', ['faible', 'calme', 'léger'], 'sy'),
 ("Quel mot veut dire presque la même chose que *dangereux* ?", 'risqué', ['sûr', 'prudent', 'calme'], 'sy'),
 ("Quel mot veut dire presque la même chose que *cacher* ?", 'dissimuler', ['montrer', 'trouver', 'chercher'], 'sy'),
 ("Quel mot veut dire presque la même chose que *sale* ?", 'malpropre', ['propre', 'net', 'lavé'], 'sy'),
 # homonymes
 ("Je bois un ___ d’eau.", 'verre', ['vert', 'ver', 'vers'], 'hom'), ("L’herbe est ___.", 'verte', ['verre', 'ver', 'vers'], 'hom'),
 ("Le ___ de terre sort du sol.", 'ver', ['verre', 'vert', 'vers'], 'hom'), ("Il court ___ la maison.", 'vers', ['verre', 'vert', 'ver'], 'hom'),
 ("Ma ___ prépare le repas.", 'mère', ['mer', 'maire'], 'hom'), ("Le bateau flotte sur la ___.", 'mer', ['mère', 'maire'], 'hom'),
 ("Le ___ de la ville est élu.", 'maire', ['mère', 'mer'], 'hom'),
]

TIPS = {
 'infpp': 'Remplace par « vendre » : si ça marche, écris -er. Remplace par « vendu » : écris -é. Avec « vous », écris -ez.',
 'plutot': 'En un mot, plutôt veut dire « de préférence ». En deux mots, plus tôt s’oppose à plus tard.',
 'pe': 'Avec être, le participe passé s’accorde avec le sujet : elle est partie, ils sont partis.',
 'imfu': 'Imparfait (autrefois) : -ais, -ait. Futur (demain) : -rai, -ra. Ex. jouais / jouerai.',
 'temps': 'Le temps = la météo ou l’heure. Tant = tellement. Tend vient du verbe tendre.',
 'pail': 'Les noms en -ail font -aux au pluriel : un travail, des travaux ; un vitrail, des vitraux.',
 'adjal': 'Les adjectifs en -al font -aux au masculin pluriel : normal, normaux ; au féminin : normales.',
 'adjeau': 'Beau et nouveau font beaux et nouveaux au pluriel. Au féminin : belle, nouvelle.',
 'femeux': 'Les adjectifs en -eux font -euse au féminin : heureux, heureuse.',
 'femif': 'Les adjectifs en -if font -ive au féminin : sportif, sportive.',
 'femteur': 'Les noms en -teur font souvent -trice au féminin : directeur, directrice. Ceux en -eur font -euse : chanteur, chanteuse.',
 'adv': 'Un adverbe ne change jamais. Il précise un verbe ou un adjectif : il court vite, très gentil.',
 'prep': 'Une préposition relie des mots : à, de, dans, sur, sous, avec, sans, pour, chez.',
 'pre': 'Devant b, m, p, in- devient im- ; devant l et r, il devient il- et ir- : impossible, illisible, irréel.',
 'pre2': 'Le préfixe re- veut dire « de nouveau » (relire). Le préfixe dé- veut dire le contraire (défaire).',
 'suf': 'Le suffixe -eur désigne celui qui fait (danseur). Le suffixe -able veut dire « qu’on peut » (lavable).',
 'intrus': 'Les mots d’une même famille viennent du même mot et ont le même sens de base.',
 'hom': 'Ces mots se prononcent pareil mais n’ont pas le même sens : lis bien la phrase.',
 'lieu': 'Le complément de lieu répond à la question « où ? ».',
 'temps_c': 'Le complément de temps répond à la question « quand ? ».',
}
