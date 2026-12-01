"""Exercices de grammaire — CE2 (8-9 ans). Même format que gram_ce1.py."""

NATC = ['nom', 'verbe', 'adjectif', 'déterminant', 'pronom']

MJU = [
 # qu’elle / quelle
 ("Je sais ___ est gentille.", 'qu’elle', ['quelle'], 'quelle'), ("Dis-moi ___ heure il est.", 'quelle', ['qu’elle'], 'quelle'),
 ("Léa dit ___ arrive.", 'qu’elle', ['quelle'], 'quelle'), ("Tu vois ___ jolie fleur !", 'quelle', ['qu’elle'], 'quelle'),
 ("Maman pense ___ a raison.", 'qu’elle', ['quelle'], 'quelle'), ("Je me demande ___ couleur elle préfère.", 'quelle', ['qu’elle'], 'quelle'),
 ("Papa croit ___ est partie.", 'qu’elle', ['quelle'], 'quelle'), ("Dans ___ classe es-tu ?", 'quelle', ['qu’elle'], 'quelle'),
 # sa / ça
 ("Léa range ___ chambre.", 'sa', ['ça'], 'ca'), ("Je trouve que ___ sent bon.", 'ça', ['sa'], 'ca'),
 ("Paul cherche ___ casquette.", 'sa', ['ça'], 'ca'), ("Comment ___ va ?", 'ça', ['sa'], 'ca'),
 ("Elle lave ___ voiture.", 'sa', ['ça'], 'ca'), ("Regarde, ___ brille !", 'ça', ['sa'], 'ca'),
 ("Mon frère aime ___ maîtresse.", 'sa', ['ça'], 'ca'), ("Tu fais ___ pour moi ?", 'ça', ['sa'], 'ca'),
 # peu / peut
 ("Il mange très ___.", 'peu', ['peut'], 'peu'), ("Papa ___ venir demain.", 'peut', ['peu'], 'peu'),
 ("Tu as un ___ de temps ?", 'peu', ['peut'], 'peu'), ("Elle ___ sauter très haut.", 'peut', ['peu'], 'peu'),
 ("Il y a ___ de neige.", 'peu', ['peut'], 'peu'), ("Mon frère ne ___ pas dormir.", 'peut', ['peu'], 'peu'),
 # tout / toute / tous / toutes
 ("Il a rangé ___ la chambre.", 'toute', ['tout', 'tous', 'toutes'], 'tout'), ("Je mange des fruits ___ les matins.", 'tous', ['tout', 'toute', 'toutes'], 'tout'),
 ("Il a lu ___ le livre.", 'tout', ['toute', 'tous', 'toutes'], 'tout'), ("Les enfants jouent ___ les soirs.", 'tous', ['tout', 'toute', 'toutes'], 'tout'),
 ("Léa a bu ___ le lait.", 'tout', ['toute', 'tous', 'toutes'], 'tout'), ("Elle chante ___ les chansons.", 'toutes', ['tout', 'toute', 'tous'], 'tout'),
 ("Il pleut ___ la journée.", 'toute', ['tout', 'tous', 'toutes'], 'tout'), ("Je lave ___ les assiettes.", 'toutes', ['tout', 'toute', 'tous'], 'tout'),
 # accord sujet-verbe
 ("Les enfants de la classe ___ au cinéma.", 'vont', ['va'], 'sv'), ("Le chien de mes voisins ___ fort.", 'aboie', ['aboient'], 'sv'),
 ("Les chats du jardin ___ la souris.", 'regardent', ['regarde'], 'sv'), ("La voiture de mes parents ___ rapide.", 'est', ['sont'], 'sv'),
 ("Les fleurs que Léa arrose ___ belles.", 'sont', ['est'], 'sv'), ("Mon frère et ma sœur ___ au judo.", 'vont', ['va'], 'sv'),
 ("Les élèves de CE2 ___ leur leçon.", 'apprennent', ['apprend'], 'sv'), ("Le bruit des vagues ___ fort.", 'est', ['sont'], 'sv'),
 # ces / ses / c’est / s’est
 ("Léa ___ bien coiffée.", 's’est', ['c’est', 'ses', 'ces'], 'cses'), ("Regarde ___ jolies fleurs, là-bas.", 'ces', ['ses', 'c’est', 's’est'], 'cses'),
 ("Tom range ___ affaires dans son sac : ce sont les siennes.", 'ses', ['ces', 'c’est', 's’est'], 'cses'), ("Dis donc, ___ vraiment bien.", 'c’est', ['ces', 'ses', 's’est'], 'cses'),
]

PLU = [
 # féminin des noms
 ("Mon voisin et ma ___ sont gentils.", 'voisine', 'voisin', 'femn'), ("Le chat et la ___ dorment.", 'chatte', 'chat', 'femn'),
 ("Un lion et une ___.", 'lionne', 'lion', 'femn'), ("Le boulanger et la ___ travaillent.", 'boulangère', 'boulanger', 'femn'),
 ("Mon cousin et ma ___ jouent.", 'cousine', 'cousin', 'femn'), ("Le roi et la ___ saluent.", 'reine', 'roi', 'femn'),
 ("L’acteur et l’___ jouent bien.", 'actrice', 'acteur', 'femn'), ("Le chien et la ___ courent.", 'chienne', 'chien', 'femn'),
 ("Un loup et une ___.", 'louve', 'loup', 'femn'), ("Un infirmier et une ___.", 'infirmière', 'infirmier', 'femn'),
 # pluriels difficiles
 ("Les ___ sont dans l’étable.", 'chevaux', 'chevals', 'pal'), ("Des ___ sont posés sur la table.", 'journaux', 'journals', 'pal'),
 ("Les ___ de la ferme dorment.", 'animaux', 'animals', 'pal'), ("Les ___ volent au-dessus du lac.", 'oiseaux', 'oiseaus', 'plx'),
 ("Des ___ de couleur brillent.", 'bijoux', 'bijous', 'plou'), ("Les ___ sont très hauts.", 'châteaux', 'châteaus', 'plx'),
 ("Il a les ___ longs.", 'cheveux', 'cheveus', 'plx'), ("Les ___ sont tombés du mur.", 'cailloux', 'caillous', 'plou'),
 ("Les ___ se cachent dans le grenier.", 'souris', 'sourises', 'plinv'), ("Il a deux ___.", 'nez', 'nezs', 'plinv'),
 ("Tous les ___ ont augmenté.", 'prix', 'prixs', 'plinv'), ("Il a mangé des ___.", 'noix', 'noixs', 'plinv'),
 # adjectifs
 ("La robe est ___.", 'blanche', 'blanc', 'fem'), ("Des chaussures ___.", 'neuves', 'neufs', 'adjpl'),
 ("Les ballons sont ___.", 'ronds', 'rond', 'adjpl'), ("Une histoire ___.", 'courte', 'court', 'fem'),
 ("Des pommes ___.", 'vertes', 'verts', 'adjpl'), ("Ma voisine est très ___.", 'sportive', 'sportif', 'fem'),
 ("Les filles sont ___.", 'sportives', 'sportifs', 'adjpl'), ("Elles sont ___ de leur travail.", 'fières', 'fiers', 'adjpl'),
 ("Les maisons sont ___.", 'anciennes', 'anciens', 'adjpl'), ("Un garçon ___.", 'poli', 'polie', 'adjm'),
]

NAT = [
 ("*Il* mange une pomme.", 'p'), ("*Nous* jouons au ballon.", 'p'), ("*Elle* chante bien.", 'p'), ("*Tu* lis un livre.", 'p'),
 ("*Ils* dorment encore.", 'p'), ("*Je* regarde un film.", 'p'), ("*Vous* arrivez tard.", 'p'), ("*Elles* dansent.", 'p'),
 ("*Ses* amis arrivent.", 'd'), ("Léa range *sa* chambre.", 'd'), ("Il boit *un* verre d’eau.", 'd'), ("*Cette* fleur sent bon.", 'd'),
 ("*Les* enfants sautent.", 'd'), ("Papa lave *notre* voiture.", 'd'),
 ("Le *boulanger* prépare le pain.", 'n'), ("La *classe* part en sortie.", 'n'), ("Nous voyons un *avion*.", 'n'), ("Les *fruits* sont mûrs.", 'n'),
 ("J’ai acheté un *cadeau*.", 'n'), ("Le *vent* souffle fort.", 'n'), ("Mon *voisin* joue du violon.", 'n'),
 ("Les élèves *écoutent* la maîtresse.", 'v'), ("Papa *prépare* le dîner.", 'v'), ("Le train *arrive* en gare.", 'v'),
 ("Nous *finissons* nos devoirs.", 'v'), ("Elle *cherche* ses clés.", 'v'), ("Les enfants *chantent* en chœur.", 'v'), ("Tu *écris* une lettre.", 'v'),
 ("Une *belle* journée commence.", 'a'), ("Le chat est très *joueur*.", 'a'), ("Elle porte un manteau *chaud*.", 'a'),
 ("Ce film est *drôle*.", 'a'), ("Mon voisin est *courageux*.", 'a'), ("Des fleurs *sauvages* poussent ici.", 'a'),
]

PHR = [
 "Le samedi matin, nous allons au marché avec papa.", "Quand il pleut, je reste à la maison pour lire.",
 "Les élèves de la classe partent en sortie demain matin.", "Hier soir, ma grand-mère nous a raconté une belle histoire.",
 "Dans la forêt, les écureuils cherchent des noisettes pour l’hiver.", "Tom a rangé ses livres dans la bibliothèque de sa chambre.",
 "Pendant les vacances, nous irons voir la mer.", "Le petit chat gris dort sur le fauteuil du salon.",
 "Mon grand frère répare le vélo de ma sœur.", "Chaque jour, la maîtresse lit une histoire à la classe.",
 "Au bord de la rivière, des canards nagent doucement.", "Après le repas, nous avons fait la vaisselle ensemble.",
 "Le boulanger prépare du pain tous les matins.", "Léa et son frère construisent une cabane dans le jardin.",
 "Les enfants regardent les étoiles depuis la fenêtre.", "Papa a acheté des fraises au marché ce matin.",
 "Si tu veux, nous pouvons jouer aux cartes.", "Ce matin, il neige sur toute la ville.",
 "Je ne trouve plus mon stylo bleu.", "Les nuages gris cachent le soleil depuis hier.",
 "Le facteur passe devant notre maison à midi.", "Mon voisin promène son chien dans le parc.",
 "Autrefois, les gens voyageaient en diligence.", "Pour mon anniversaire, j’aimerais un nouveau vélo.",
 "Les fleurs du jardin sentent très bon au printemps.", "Il faut mettre un manteau quand il fait froid.",
 "Nous avons visité un château avec la classe.", "Mamie prépare une tarte aux pommes pour le dessert.",
 "Le train arrive en gare à huit heures.", "À la récréation, les enfants jouent aux billes.",
 "Ma sœur a perdu sa clé dans le jardin.", "Le soleil se couche derrière la colline.",
 "Elle écrit une lettre à sa meilleure amie.", "Les pompiers éteignent le feu avec de l’eau.",
]

SUJ = [
 ("Dans la cour, [les enfants] jouent au ballon.", 'sujet'), ("Chaque soir, [mon grand-père] raconte une histoire.", 'sujet'),
 ("[Le chat de ma voisine] dort sur le mur.", 'sujet'), ("Demain, [nous] partons à la mer.", 'sujet'),
 ("[Les fleurs du jardin] sentent bon.", 'sujet'), ("Hier, [Léa et Tom] ont mangé une glace.", 'sujet'),
 ("Au marché, [le marchand] vend des fruits.", 'sujet'), ("[La maîtresse de CE2] corrige les cahiers.", 'sujet'),
 ("Sur le toit, [des oiseaux] chantent.", 'sujet'), ("Souvent, [ma sœur] dessine des chevaux.", 'sujet'),
 ("[Un gros nuage] cache le soleil.", 'sujet'), ("Après l’école, [mes amis] viennent jouer.", 'sujet'),
 ("Dans la cour, les enfants [jouent] au ballon.", 'verbe'), ("Chaque soir, mon grand-père [raconte] une histoire.", 'verbe'),
 ("Le chat de ma voisine [dort] sur le mur.", 'verbe'), ("Demain, nous [partons] à la mer.", 'verbe'),
 ("Les fleurs du jardin [sentent] bon.", 'verbe'), ("Hier, Léa et Tom [ont mangé] une glace.", 'verbe'),
 ("Au marché, le marchand [vend] des fruits.", 'verbe'), ("La maîtresse de CE2 [corrige] les cahiers.", 'verbe'),
 ("Sur le toit, des oiseaux [chantent].", 'verbe'), ("Souvent, ma sœur [dessine] des chevaux.", 'verbe'),
 ("Un gros nuage [cache] le soleil.", 'verbe'), ("Les élèves [écoutent] la maîtresse.", 'verbe'),
 ("Tu [as] une belle écharpe.", 'verbe'), ("Après l’école, mes amis [viennent] jouer.", 'verbe'),
]

LEX = [
 # synonymes
 ("Quel mot veut dire presque la même chose que *courageux* ?", 'brave', ['peureux', 'fatigué', 'pressé'], 'sy'),
 ("Quel mot veut dire presque la même chose que *le bruit* ?", 'le vacarme', ['le silence', 'la chanson', 'la parole'], 'sy'),
 ("Quel mot veut dire presque la même chose que *un ami* ?", 'un copain', ['un voisin', 'un inconnu', 'un cousin'], 'sy'),
 ("Quel mot veut dire presque la même chose que *regarder* ?", 'observer', ['entendre', 'goûter', 'toucher'], 'sy'),
 ("Quel mot veut dire presque la même chose que *crier* ?", 'hurler', ['chuchoter', 'murmurer', 'chanter'], 'sy'),
 ("Quel mot veut dire presque la même chose que *jeter* ?", 'lancer', ['attraper', 'ramasser', 'garder'], 'sy'),
 ("Quel mot veut dire presque la même chose que *silencieux* ?", 'calme', ['bruyant', 'rapide', 'joyeux'], 'sy'),
 ("Quel mot veut dire presque la même chose que *une histoire* ?", 'un récit', ['un dessin', 'une chanson', 'un jeu'], 'sy'),
 ("Quel mot veut dire presque la même chose que *se tromper* ?", 'faire une erreur', ['faire un cadeau', 'faire un gâteau', 'faire un tour'], 'sy'),
 ("Quel mot veut dire presque la même chose que *gentil* ?", 'aimable', ['méchant', 'pressé', 'fort'], 'sy'),
 ("Quel mot veut dire presque la même chose que *rapide* ?", 'vif', ['lent', 'lourd', 'froid'], 'sy'),
 # familles
 ("Quel mot est de la famille de *fruit* ?", 'fruitier', ['froid', 'front', 'frite'], 'fam'), ("Quel mot est de la famille de *lent* ?", 'lenteur', ['lentille', 'lanterne', 'lundi'], 'fam'),
 ("Quel mot est de la famille de *peur* ?", 'peureux', ['peu', 'peuple', 'pelouse'], 'fam'), ("Quel mot est de la famille de *jour* ?", 'journée', ['jouer', 'joue', 'jouet'], 'fam'),
 ("Quel mot est de la famille de *soleil* ?", 'ensoleillé', ['solide', 'salade', 'sommeil'], 'fam'), ("Quel mot est de la famille de *pluie* ?", 'pluvieux', ['plume', 'plus', 'plage'], 'fam'),
 ("Quel mot est de la famille de *bruit* ?", 'bruyant', ['brique', 'brun', 'brume'], 'fam'), ("Quel mot est de la famille de *sport* ?", 'sportif', ['porte', 'sort', 'spirale'], 'fam'),
 ("Quel mot est de la famille de *roue* ?", 'rouler', ['rouge', 'route', 'ronde'], 'fam'), ("Quel mot est de la famille de *terre* ?", 'enterrer', ['enfermer', 'entendre', 'entrer'], 'fam'),
 # contraires
 ("Quel est le contraire de *mince* ?", 'épais', ['long', 'petit', 'lourd'], 'ct'), ("Quel est le contraire de *lourd* ?", 'léger', ['gros', 'solide', 'fort'], 'ct'),
 ("Quel est le contraire de *riche* ?", 'pauvre', ['malade', 'content', 'grand'], 'ct'), ("Quel est le contraire de *avancer* ?", 'reculer', ['courir', 'tourner', 'sauter'], 'ct'),
 ("Quel est le contraire de *se lever* ?", 'se coucher', ['se laver', 'se cacher', 'se peigner'], 'ct'), ("Quel est le contraire de *tôt* ?", 'tard', ['vite', 'bientôt', 'longtemps'], 'ct'),
 ("Quel est le contraire de *toujours* ?", 'jamais', ['souvent', 'parfois', 'déjà'], 'ct'), ("Quel est le contraire de *entrer* ?", 'sortir', ['arriver', 'rester', 'marcher'], 'ct'),
]

TIPS = {
 'quelle': 'Qu’elle = que + elle (on peut dire « qu’il »). Quelle va avec un nom : quelle heure ?',
 'ca': 'Si tu peux dire « cela », écris ça (avec ç). Sa va devant un nom : sa chambre.',
 'peu': 'Si tu peux dire « pouvait », écris peut. Peu veut dire « pas beaucoup ».',
 'tout': 'Tout s’accorde comme le nom : tout le gâteau, toute la chambre, tous les jours, toutes les nuits.',
 'sv': 'Cherche le sujet : qui fait l’action ? Le verbe s’accorde avec lui, pas avec le mot juste avant.',
 'cses': 'S’est = s’était (il s’était lavé). C’est = cela est. Ses = les siens. Ces = on les montre.',
 'femn': 'Au féminin, la fin du nom change souvent : voisin / voisine, boulanger / boulangère, acteur / actrice.',
 'plinv': 'Les noms qui finissent par -s, -x ou -z ne changent pas au pluriel : une souris, des souris.',
 'adjm': 'Au masculin, on n’ajoute pas de e : un garçon poli, une fille polie.',
 'p': 'Un pronom remplace un nom : Léa chante → elle chante.',
}
