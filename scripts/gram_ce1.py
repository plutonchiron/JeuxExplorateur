"""Exercices de grammaire — CE1 (7-8 ans). Écrits à la main ; lus par build-grammaire.py.
mju : (phrase avec ___, bonne réponse, [fausses], clé d'astuce)   plu : idem avec une seule fausse (ou une liste)
nat : (phrase avec *mot*, clé de nature)                          suj : (phrase avec [cible], question)
lex : (phrase, bonne réponse, [fausses], clé d'astuce)"""

NATC = ['nom', 'verbe', 'adjectif', 'déterminant']

MJU = [
 # c’est / s’est
 ("Dépêche-toi, ___ l’heure !", 'c’est', ['s’est'], 'cest'), ("Léa ___ lavé les mains.", 's’est', ['c’est'], 'cest'),
 ("Regarde, ___ mon chat !", 'c’est', ['s’est'], 'cest'), ("Le chien ___ caché sous le lit.", 's’est', ['c’est'], 'cest'),
 ("Aujourd’hui, ___ mon anniversaire.", 'c’est', ['s’est'], 'cest'), ("Tom ___ levé très tôt.", 's’est', ['c’est'], 'cest'),
 ("Pour moi, ___ facile de jouer au ballon.", 'c’est', ['s’est'], 'cest'), ("Mon frère ___ trompé de chemin.", 's’est', ['c’est'], 'cest'),
 ("La petite fille ___ endormie.", 's’est', ['c’est'], 'cest'), ("Attention, ___ chaud !", 'c’est', ['s’est'], 'cest'),
 # mais / mes
 ("Je voudrais jouer, ___ il pleut.", 'mais', ['mes'], 'mais'), ("Range ___ affaires, s’il te plaît.", 'mes', ['mais'], 'mais'),
 ("Il est petit, ___ il est fort.", 'mais', ['mes'], 'mais'), ("J’ai lavé ___ mains.", 'mes', ['mais'], 'mais'),
 ("Léa aime les fraises, ___ pas les cerises.", 'mais', ['mes'], 'mais'), ("Ce soir, ___ parents arrivent.", 'mes', ['mais'], 'mais'),
 ("Je suis fatigué, ___ je continue.", 'mais', ['mes'], 'mais'), ("Voici ___ crayons de couleur.", 'mes', ['mais'], 'mais'),
 # la / là / l’a
 ("Paul ___ vue hier.", 'l’a', ['la', 'là'], 'la3'), ("Je mange ___ pomme.", 'la', ['là', 'l’a'], 'la3'),
 ("Mets ton sac ___, sur la chaise.", 'là', ['la', 'l’a'], 'la3'), ("Maman ___ appelé.", 'l’a', ['la', 'là'], 'la3'),
 ("Ferme ___ porte.", 'la', ['là', 'l’a'], 'la3'), ("Qui est ___ ? C’est moi !", 'là', ['la', 'l’a'], 'la3'),
 ("Mon frère ___ cherché partout.", 'l’a', ['la', 'là'], 'la3'), ("Regarde ___ maison, elle est belle.", 'la', ['là', 'l’a'], 'la3'),
 ("Le chat est ___, sous la table.", 'là', ['la', 'l’a'], 'la3'),
 # leur / leurs
 ("Les enfants rangent ___ jouets.", 'leurs', ['leur'], 'leur'), ("Je ___ donne un gâteau.", 'leur', ['leurs'], 'leur'),
 ("Les oiseaux construisent ___ nid.", 'leur', ['leurs'], 'leur'), ("Ils lavent ___ mains.", 'leurs', ['leur'], 'leur'),
 ("Maman ___ lit une histoire.", 'leur', ['leurs'], 'leur'), ("Les élèves ouvrent ___ cahiers.", 'leurs', ['leur'], 'leur'),
 ("Papa ___ prépare un goûter.", 'leur', ['leurs'], 'leur'), ("Les filles mettent ___ manteaux.", 'leurs', ['leur'], 'leur'),
 # ma / m’a
 ("Voici ___ maison.", 'ma', ['m’a'], 'ma'), ("Léa ___ donné un bonbon.", 'm’a', ['ma'], 'ma'),
 ("J’aime beaucoup ___ maîtresse.", 'ma', ['m’a'], 'ma'), ("Papa ___ appelé ce matin.", 'm’a', ['ma'], 'ma'),
 ("Où est ___ gomme ?", 'ma', ['m’a'], 'ma'), ("Mon frère ___ prêté son vélo.", 'm’a', ['ma'], 'ma'),
 ("Je range ___ chambre.", 'ma', ['m’a'], 'ma'), ("Le chien ___ suivi jusqu’à l’école.", 'm’a', ['ma'], 'ma'),
 # révision
 ("Ma tante ___ une grande maison.", 'a', ['à'], 'a/à'), ("Nous pensons ___ nos vacances.", 'à', ['a'], 'a/à'),
 ("Les enfants ___ très contents.", 'sont', ['son'], 'son/sont'), ("Léa lave ___ vélo.", 'son', ['sont'], 'son/sont'),
 ("Les enfants ___ des jeux.", 'ont', ['on'], 'on/ont'), ("Dans ce jardin, ___ peut jouer.", 'on', ['ont'], 'on/ont'),
 ("Le ciel ___ bleu et le soleil brille.", 'est', ['et'], 'et/est'), ("Il lit un livre ___ il boit du lait.", 'et', ['est'], 'et/est'),
 ("Tu veux du riz ___ des pâtes ?", 'ou', ['où'], 'ou/où'), ("Je sais ___ elle habite.", 'où', ['ou'], 'ou/où'),
 ("Les enfants ___ de la musique.", 'écoutent', ['écoute'], 'verbe'), ("Mon frère ___ du pain.", 'mange', ['mangent'], 'verbe'),
 ("Les oiseaux ___ dans le ciel.", 'volent', ['vole'], 'verbe'), ("Léa et Tom ___ au ballon.", 'jouent', ['joue'], 'verbe'),
]

PLU = [
 ("Les ___ volent dans le ciel.", 'oiseaux', 'oiseaus', 'plx'), ("Léa porte de beaux ___.", 'chapeaux', 'chapeaus', 'plx'),
 ("Les ___ flottent sur l’eau.", 'bateaux', 'bateaus', 'plx'), ("Maman prépare des ___ au chocolat.", 'gâteaux', 'gâteaus', 'plx'),
 ("Les ___ coulent dans la vallée.", 'ruisseaux', 'ruisseaus', 'plx'), ("Mes ___ sont verts.", 'rideaux', 'rideaus', 'plx'),
 ("Les ___ boivent à la mare.", 'chevaux', 'chevals', 'pal'), ("Ce sont des ___ de la ferme.", 'animaux', 'animals', 'pal'),
 ("Papa lit les ___.", 'journaux', 'journals', 'pal'), ("Les ___ s’ouvrent au printemps.", 'fleurs', 'fleur', 'plu'),
 ("Léa porte deux ___.", 'bijoux', 'bijous', 'plou'), ("Sur le chemin, il y a des ___.", 'cailloux', 'caillous', 'plou'),
 ("Les ___ nagent dans la mer.", 'poissons', 'poisson', 'plu'), ("Mes ___ sont rouges.", 'crayons', 'crayon', 'plu'),
 ("La fille est ___.", 'contente', 'content', 'fem'), ("Elle porte une ___ robe.", 'jolie', 'joli', 'fem'),
 ("Ma sœur est très ___.", 'grande', 'grand', 'fem'), ("La maison est ___.", 'blanche', 'blanc', 'fem'),
 ("Une pomme ___.", 'verte', 'vert', 'fem'), ("La neige est ___.", 'froide', 'froid', 'fem'),
 ("La soupe est ___.", 'chaude', 'chaud', 'fem'), ("Mamie est très ___.", 'gentille', 'gentil', 'fem'),
 ("Une journée ___.", 'longue', 'long', 'fem'), ("Cette histoire est ___.", 'amusante', 'amusant', 'fem'),
 ("Elle est ___ de son cadeau.", 'heureuse', 'heureux', 'fem'),
 ("Les chats sont ___.", 'noirs', 'noir', 'adjpl'), ("Des fleurs ___.", 'jaunes', 'jaune', 'adjpl'),
 ("Les rues sont ___.", 'étroites', 'étroite', 'adjpl'), ("Mes chaussures sont ___.", 'neuves', 'neuve', 'adjpl'),
 ("Les enfants sont ___.", 'contents', 'content', 'adjpl'), ("Des pommes ___.", 'rouges', 'rouge', 'adjpl'),
]

NAT = [
 ("*Le* chat dort.", 'd'), ("Papa lit *un* livre.", 'd'), ("*La* maison est grande.", 'd'), ("Léa mange *une* pomme.", 'd'),
 ("*Mes* amis arrivent.", 'd'), ("J’ai perdu *mon* stylo.", 'd'), ("*Les* oiseaux chantent.", 'd'), ("Elle porte *des* gants.", 'd'),
 ("*Ce* livre est lourd.", 'd'), ("Il range *sa* chambre.", 'd'),
 ("Le *chien* aboie.", 'n'), ("La *fleur* est jolie.", 'n'), ("Léa ouvre la *fenêtre*.", 'n'), ("Un *oiseau* chante.", 'n'),
 ("Papa prend son *vélo*.", 'n'), ("Les *enfants* jouent.", 'n'), ("J’aime ma *maîtresse*.", 'n'), ("Le *gâteau* est chaud.", 'n'),
 ("Le chien *aboie*.", 'v'), ("Léa *ouvre* la fenêtre.", 'v'), ("Nous *mangeons* du pain.", 'v'), ("Tu *lis* un livre.", 'v'),
 ("Les enfants *dessinent*.", 'v'), ("Je *regarde* la télé.", 'v'), ("Ils *dorment* encore.", 'v'), ("Le bébé *pleure*.", 'v'),
 ("Un chat *gris* dort.", 'a'), ("La soupe est *chaude*.", 'a'), ("Léa a une *jolie* robe.", 'a'), ("Le ciel est *bleu*.", 'a'),
 ("Ce garçon est *gentil*.", 'a'), ("Une *grande* tour.", 'a'), ("Les fleurs sont *rouges*.", 'a'), ("Il porte un manteau *long*.", 'a'),
]

PHR = [
 "Le matin, je mange du pain.", "Hier, nous sommes allés au parc.", "Mon frère joue avec son ballon rouge.",
 "Les enfants rangent leurs jouets dans la caisse.", "Léa a mis son manteau bleu.", "Il y a un chat sur le toit.",
 "Ce soir, papa prépare un bon repas.", "Les oiseaux construisent un nid dans l’arbre.", "Nous allons à la piscine le mercredi.",
 "Maman lit une histoire à mon petit frère.", "Le chien dort sous la table de la cuisine.", "Tom a perdu sa casquette verte.",
 "Au printemps, les fleurs poussent dans le jardin.", "La maîtresse écrit un mot au tableau.", "Mes amis viennent jouer chez moi.",
 "Je prends mon cartable et je pars.", "Demain, nous irons au zoo avec la classe.", "Le soir, la lune brille dans le ciel.",
 "Léa donne un biscuit à son chien.", "Papa gare la voiture devant la maison.", "Les poules picorent du grain dans la cour.",
 "Tu peux venir manger à la maison.", "Ma grande sœur dessine un joli cheval.", "Nous avons fait un gâteau pour maman.",
 "En hiver, il fait très froid dehors.", "Tom range ses affaires avant de partir.", "Le facteur dépose les lettres dans la boîte.",
 "Elle a mangé toute la tarte aux pommes.", "Les enfants chantent une chanson de Noël.", "Il pleut, alors je prends mon parapluie.",
 "Après la classe, nous rentrons à la maison.", "Le bébé dort dans son petit lit.",
]

SUJ = [
 ("[Le chat] dort sur le canapé.", 'sujet'), ("[Léa] mange une pomme.", 'sujet'), ("[Les enfants] jouent dans la cour.", 'sujet'),
 ("Dans le jardin, [papa] arrose les fleurs.", 'sujet'), ("[Ma sœur] chante une chanson.", 'sujet'), ("[Tom et Paul] courent vite.", 'sujet'),
 ("Chaque matin, [le coq] chante.", 'sujet'), ("[Elle] ouvre la porte.", 'sujet'), ("[Les oiseaux] construisent un nid.", 'sujet'),
 ("[Le petit garçon] lit un livre.", 'sujet'), ("Le soir, [maman] lit une histoire.", 'sujet'), ("[Mon frère] joue au ballon.", 'sujet'),
 ("[Nous] allons à l’école.", 'sujet'), ("[Je] regarde un dessin animé.", 'sujet'),
 ("Le chat [dort] sur le canapé.", 'verbe'), ("Léa [mange] une pomme.", 'verbe'), ("Les enfants [jouent] dans la cour.", 'verbe'),
 ("Papa [arrose] les fleurs.", 'verbe'), ("Ma sœur [chante] une chanson.", 'verbe'), ("Tom et Paul [courent] vite.", 'verbe'),
 ("Le coq [chante] chaque matin.", 'verbe'), ("Elle [ouvre] la porte.", 'verbe'), ("Les oiseaux [construisent] un nid.", 'verbe'),
 ("Le petit garçon [lit] un livre.", 'verbe'), ("Maman [lit] une histoire.", 'verbe'), ("Mon frère [joue] au ballon.", 'verbe'),
 ("Nous [allons] à l’école.", 'verbe'), ("Je [regarde] un dessin animé.", 'verbe'),
]

LEX = [
 # contraires
 ("Quel est le contraire de *grand* ?", 'petit', ['gros', 'haut', 'long'], 'ct'), ("Quel est le contraire de *chaud* ?", 'froid', ['sec', 'doux', 'lourd'], 'ct'),
 ("Quel est le contraire de *jour* ?", 'nuit', ['soir', 'matin', 'midi'], 'ct'), ("Quel est le contraire de *monter* ?", 'descendre', ['marcher', 'courir', 'grimper'], 'ct'),
 ("Quel est le contraire de *ouvrir* ?", 'fermer', ['casser', 'pousser', 'tirer'], 'ct'), ("Quel est le contraire de *avant* ?", 'après', ['pendant', 'toujours', 'hier'], 'ct'),
 ("Quel est le contraire de *gentil* ?", 'méchant', ['poli', 'joyeux', 'doux'], 'ct'), ("Quel est le contraire de *heureux* ?", 'triste', ['content', 'calme', 'fort'], 'ct'),
 ("Quel est le contraire de *plein* ?", 'vide', ['lourd', 'gros', 'haut'], 'ct'), ("Quel est le contraire de *rapide* ?", 'lent', ['fort', 'court', 'doux'], 'ct'),
 ("Quel est le contraire de *vrai* ?", 'faux', ['grand', 'bon', 'beau'], 'ct'), ("Quel est le contraire de *sale* ?", 'propre', ['lisse', 'mouillé', 'doux'], 'ct'),
 ("Quel est le contraire de *dedans* ?", 'dehors', ['dessous', 'devant', 'loin'], 'ct'), ("Quel est le contraire de *mouillé* ?", 'sec', ['froid', 'sale', 'plein'], 'ct'),
 ("Quel est le contraire de *gros* ?", 'mince', ['lourd', 'grand', 'long'], 'ct'), ("Quel est le contraire de *facile* ?", 'difficile', ['lent', 'lourd', 'petit'], 'ct'),
 ("Quel est le contraire de *aimer* ?", 'détester', ['manger', 'regarder', 'chercher'], 'ct'), ("Quel est le contraire de *commencer* ?", 'finir', ['partir', 'rester', 'venir'], 'ct'),
 # synonymes
 ("Quel mot veut dire presque la même chose que *content* ?", 'joyeux', ['fâché', 'grand', 'petit'], 'sy'),
 ("Quel mot veut dire presque la même chose que *joli* ?", 'beau', ['laid', 'petit', 'grand'], 'sy'),
 ("Quel mot veut dire presque la même chose que *fatigué* ?", 'épuisé', ['reposé', 'pressé', 'content'], 'sy'),
 ("Quel mot veut dire presque la même chose que *commencer* ?", 'débuter', ['finir', 'partir', 'rester'], 'sy'),
 ("Quel mot veut dire presque la même chose que *triste* ?", 'malheureux', ['joyeux', 'fort', 'gentil'], 'sy'),
 ("Quel mot veut dire presque la même chose que *se fâcher* ?", 'se mettre en colère', ['se réjouir', 'se cacher', 'se laver'], 'sy'),
 ("Quel mot veut dire presque la même chose que *un bateau* ?", 'un navire', ['un train', 'un camion', 'un avion'], 'sy'),
 ("Quel mot veut dire presque la même chose que *grand* ?", 'immense', ['minuscule', 'léger', 'lent'], 'sy'),
 ("Quel mot veut dire presque la même chose que *un cadeau* ?", 'un présent', ['un gâteau', 'un papier', 'un repas'], 'sy'),
 # familles
 ("Quel mot est de la famille de *lait* ?", 'laitier', ['laid', 'lapin', 'lit'], 'fam'), ("Quel mot est de la famille de *dent* ?", 'dentiste', ['danse', 'dessin', 'dinde'], 'fam'),
 ("Quel mot est de la famille de *fleur* ?", 'fleuriste', ['flèche', 'fleuve', 'flamme'], 'fam'), ("Quel mot est de la famille de *jardin* ?", 'jardinier', ['jambon', 'jaune', 'jouet'], 'fam'),
 ("Quel mot est de la famille de *neige* ?", 'neiger', ['nager', 'nuage', 'noir'], 'fam'), ("Quel mot est de la famille de *chant* ?", 'chanter', ['champ', 'chaud', 'chat'], 'fam'),
]

TIPS = {
 'cest': 'Si tu peux dire « cela est », écris c’est. Sinon, écris s’est (il s’est lavé : il a lavé lui-même).',
 'mais': 'Mes = les miens (mes jouets). Mais sert à opposer deux idées (je veux, mais je ne peux pas).',
 'la3': 'Là montre un endroit. L’a = l’avait (Paul l’avait vue). La va devant un nom (la porte).',
 'leur': 'Leurs prend un s devant un nom au pluriel (leurs jouets). Devant un verbe, leur ne prend jamais de s (je leur donne).',
 'ma': 'M’a = m’avait (il m’avait aidé). Ma va devant un nom féminin (ma sœur).',
 'plx': 'Les noms qui finissent par -eau ou -au prennent un x au pluriel : un oiseau, des oiseaux.',
 'pal': 'Les noms en -al font -aux au pluriel : un cheval, des chevaux.',
 'plou': 'Quelques noms en -ou prennent un x au pluriel : bijou, caillou, chou, genou, hibou, joujou, pou.',
 'fem': 'Au féminin, on ajoute souvent un e : petit, petite. Devant le mot féminin, l’adjectif s’accorde.',
 'adjpl': 'L’adjectif s’accorde avec le nom : un chat noir, des chats noirs.',
 'd': 'Un déterminant se place devant le nom : le, la, un, une, des, mon, ma, mes, ce…',
 'ct': 'Les contraires veulent dire l’opposé : grand / petit.',
 'sy': 'Les synonymes ont presque le même sens.',
 'fam': 'Les mots d’une même famille ont une partie en commun : lait, laitier.',
}
