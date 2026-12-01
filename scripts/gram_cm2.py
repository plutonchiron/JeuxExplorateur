"""Exercices de grammaire — CM2 (10-11 ans). Même format que gram_ce1.py."""

NATC = ['nom', 'verbe', 'adjectif', 'pronom', 'adverbe', 'préposition', 'conjonction']

MJU = [
 # participe passé avec avoir
 ("Les fleurs que j’ai ___ sont belles.", 'cueillies', ['cueilli', 'cueillie', 'cueillis'], 'pa'), ("La chanson que Léa a ___ est jolie.", 'chantée', ['chanté', 'chantés', 'chantées'], 'pa'),
 ("Les livres qu’il a ___ sont lourds.", 'portés', ['porté', 'portée', 'portées'], 'pa'), ("Léa a ___ ses clés.", 'perdu', ['perdue', 'perdus', 'perdues'], 'pa'),
 ("La tarte que maman a ___ est délicieuse.", 'préparée', ['préparé', 'préparés', 'préparées'], 'pa'), ("Elle a ___ les fleurs.", 'cueilli', ['cueillie', 'cueillies', 'cueillis'], 'pa'),
 ("Les exercices qu’elle a ___ étaient faciles.", 'faits', ['fait', 'faite', 'faites'], 'pa'), ("Nous avons ___ la maison.", 'visité', ['visitée', 'visités', 'visitées'], 'pa'),
 ("Les amis que nous avons ___ sont partis.", 'invités', ['invité', 'invitée', 'invitées'], 'pa'), ("Les chansons qu’ils ont ___ sont connues.", 'chantées', ['chanté', 'chantés', 'chantée'], 'pa'),
 # même
 ("Léa et Tom ont les ___ chaussures.", 'mêmes', ['même'], 'meme'), ("Le ___ jour, il a plu.", 'même', ['mêmes'], 'meme'),
 ("Ils ont les ___ goûts.", 'mêmes', ['même'], 'meme'), ("Nous avons la ___ maîtresse.", 'même', ['mêmes'], 'meme'),
 ("Elles ont dit les ___ mots.", 'mêmes', ['même'], 'meme'),
 # quelque / quel que
 ("Il reste ___ bonbons.", 'quelques', ['quelque', 'quel que'], 'quelque'), ("Je te suivrai, ___ soit ton choix.", 'quel que', ['quelque', 'quelques'], 'quelque'),
 ("J’ai acheté ___ livres.", 'quelques', ['quelque', 'quel que'], 'quelque'), ("Mais ___ soit le temps, nous irons dehors.", 'quel que', ['quelque', 'quelques'], 'quelque'),
 # s’en / sans / sens
 ("Il part ___ rien dire.", 'sans', ['s’en', 'sens'], 'sans'), ("Léa ___ va très vite.", 's’en', ['sans', 'sens'], 'sans'),
 ("Tom ne ___ souvient pas.", 's’en', ['sans', 'sens'], 'sans'), ("Elle sort ___ manteau.", 'sans', ['s’en', 'sens'], 'sans'),
 ("Il ___ occupe tout seul.", 's’en', ['sans', 'sens'], 'sans'), ("Je ne comprends pas le ___ de ce mot.", 'sens', ['sans', 's’en'], 'sans'),
 # ni / n’y
 ("Il ne mange ___ viande ni poisson.", 'ni', ['n’y'], 'ni'), ("Je ___ vais pas.", 'n’y', ['ni'], 'ni'),
 ("Léa ___ voit rien.", 'n’y', ['ni'], 'ni'), ("Elle n’aime ___ le chaud ni le froid.", 'ni', ['n’y'], 'ni'),
 # dont / donc
 ("Voici le livre ___ je t’ai parlé.", 'dont', ['donc'], 'dont'), ("Je pense, ___ je suis.", 'donc', ['dont'], 'dont'),
 ("Il pleut, nous restons ___ à la maison.", 'donc', ['dont'], 'dont'), ("L’enfant ___ la mère est médecin vient d’arriver.", 'dont', ['donc'], 'dont'),
 # a / as / à ; es / est / et
 ("Tu ___ un beau dessin.", 'as', ['a', 'à'], 'as'), ("Il pense ___ toi.", 'à', ['a', 'as'], 'as'),
 ("Elle ___ un vélo neuf.", 'a', ['as', 'à'], 'as'), ("Tu ___ gagné la partie.", 'as', ['a', 'à'], 'as'),
 ("Tu ___ très gentil.", 'es', ['est', 'et'], 'es'), ("Il ___ très gentil.", 'est', ['es', 'et'], 'es'),
 ("Léa ___ Tom jouent.", 'et', ['es', 'est'], 'es'), ("Tu ___ en retard.", 'es', ['est', 'et'], 'es'),
 # accord du verbe : plusieurs sujets
 ("Mes amis et moi ___ partis.", 'sommes', ['sont', 'êtes'], 'sv'), ("Toi et moi ___ amis.", 'sommes', ['sont', 'êtes'], 'sv'),
 ("Léa et toi ___ invités.", 'êtes', ['sont', 'sommes'], 'sv'), ("Les parents et leurs enfants ___ arrivés.", 'sont', ['est', 'sommes'], 'sv'),
]

PLU = [
 ("Elle porte des écharpes ___.", 'orange', 'oranges', 'coul'), ("Il a les yeux ___.", 'marron', 'marrons', 'coul'),
 ("Léa a des chaussettes ___.", 'marron', 'marrons', 'coul'), ("Des fleurs ___ poussent au bord du chemin.", 'violettes', 'violette', 'adjpl'),
 ("Deux ___ éclairent le ciel après la pluie.", 'arcs-en-ciel', 'arc-en-ciels', 'comp'), ("Des ___ sont posés sur le plan de travail.", 'grille-pain', 'grille-pains', 'comp'),
 ("Les élèves posent leurs ___ sur le banc.", 'sacs à dos', 'sac à dos', 'comp'), ("Ces peintres ont créé des ___.", 'chefs-d’œuvre', 'chef-d’œuvres', 'comp'),
 ("Il y a quatre-___ élèves.", 'vingts', 'vingt', 'nb'), ("Il y a deux ___ élèves.", 'cents', 'cent', 'nb'),
 ("Elle a gagné quatre-___ euros.", 'vingts', 'vingt', 'nb'), ("Cette école compte trois ___ élèves.", 'cents', 'cent', 'nb'),
 ("Léa et sa sœur sont ___.", 'contentes', ['content', 'contente', 'contents'], 'mult'), ("Tom et Léa sont ___.", 'contents', ['contentes', 'content', 'contente'], 'mult'),
 ("Mon chat et ma chienne sont ___.", 'fatigués', ['fatiguées', 'fatigué', 'fatiguée'], 'mult'), ("Les fleurs et les arbres sont ___.", 'verts', ['vertes', 'vert', 'verte'], 'mult'),
 ("Maman et papa sont ___.", 'partis', ['parties', 'parti', 'partie'], 'mult'), ("Marie et Clara sont ___.", 'arrivées', ['arrivés', 'arrivé', 'arrivée'], 'mult'),
 ("Un ___ ami.", 'bel', ['beau', 'belle', 'beaux'], 'bel'), ("Un ___ arbre.", 'vieil', ['vieux', 'vieille', 'vieils'], 'bel'),
 ("Un ___ élève vient d’arriver.", 'nouvel', ['nouveau', 'nouvelle', 'nouveaux'], 'bel'), ("Une ___ idée.", 'nouvelle', ['nouveau', 'nouvel', 'nouveaux'], 'bel'),
 ("Un ___ homme.", 'bel', ['beau', 'belle', 'beaux'], 'bel'), ("Ces ___ amis arrivent.", 'beaux', ['bel', 'beau', 'belles'], 'bel'),
 ("Une ___ histoire.", 'belle', ['bel', 'beau', 'beaux'], 'bel'), ("Une réponse ___.", 'exacte', 'exact', 'fem'),
 ("Les ___ du village sont accueillants.", 'habitants', 'habitant', 'plu'), ("Des ___ en bois ornent la salle.", 'tableaux', 'tableaus', 'plx'),
 ("Ces ___ sont très anciens.", 'châteaux', 'châteaus', 'plx'), ("Les ___ de la forêt sont silencieux.", 'animaux', 'animals', 'pal'),
]

NAT = [
 ("Il pleut *mais* nous sortons.", 'conj'), ("Léa chante *et* Tom danse.", 'conj'), ("Je reste ici *car* il pleut.", 'conj'),
 ("Prends ton manteau *ou* ton imperméable.", 'conj'), ("Il fait beau *donc* nous sortons.", 'conj'), ("Elle sourit *quand* il arrive.", 'conj'),
 ("Je sais *que* tu viens.", 'conj'),
 ("L’enfant *qui* chante est mon frère.", 'p'), ("Voici le livre *que* j’ai lu.", 'p'), ("La maison *où* j’habite est vieille.", 'p'),
 ("Je *leur* parle.", 'p'), ("Elle *me* regarde.", 'p'), ("Vous *les* voyez ?", 'p'), ("Nous *y* allons.", 'p'),
 ("Tu cours *vite*.", 'adv'), ("Elle parle *très* doucement.", 'adv'), ("Nous sortons *rarement*.", 'adv'), ("Il est *trop* petit.", 'adv'),
 ("Ils arrivent *bientôt*.", 'adv'),
 ("Il vit *chez* sa grand-mère.", 'prep'), ("Nous partons *vers* la mer.", 'prep'), ("Il marche *derrière* son père.", 'prep'),
 ("Elle parle *de* son voyage.", 'prep'), ("Le colis est *pour* mamie.", 'prep'),
 ("La *liberté* est précieuse.", 'n'), ("Une *montagne* enneigée.", 'n'), ("Le *courage* de Tom est grand.", 'n'),
 ("Elle *écrivait* une lettre.", 'v'), ("Vous *finirez* bientôt.", 'v'), ("Il faut que tu *viennes*.", 'v'), ("Nous *avions* faim.", 'v'),
 ("Un *magnifique* paysage.", 'a'), ("Cette soupe est *délicieuse*.", 'a'), ("Des fleurs *sauvages*.", 'a'), ("Un ciel *nuageux*.", 'a'),
]

PHR = [
 "Les élèves qui avaient terminé leur travail ont pu aller à la bibliothèque.", "Pendant que les autres dormaient encore, Léa préparait déjà le petit déjeuner.",
 "Si j’avais plus de temps, je lirais tous les soirs avant de dormir.", "Les explorateurs ont traversé la jungle pour atteindre le sommet de la montagne.",
 "Malgré la pluie, les supporters sont restés jusqu’à la fin du match.", "Le musée que nous avons visité hier expose de magnifiques tableaux.",
 "Chaque année, les hirondelles reviennent au printemps dans notre village.", "Dès qu’il aura fini ses devoirs, Tom pourra rejoindre ses amis.",
 "Mon grand-père, qui est très curieux, lit le journal tous les matins.", "Le médecin m’a conseillé de dormir davantage et de manger plus de fruits.",
 "Nous avons dû rentrer plus tôt parce que l’orage approchait.", "La bibliothèque de l’école prête gratuitement des livres aux élèves.",
 "Lorsque la nuit tombe, les étoiles apparaissent une à une dans le ciel.", "Les ouvriers construisent un grand pont au-dessus de la rivière.",
 "Il faut que tu apprennes ta poésie avant la fin de la semaine.", "Bien qu’il soit fatigué, Paul continue de courir jusqu’à la ligne d’arrivée.",
 "Les enfants, émerveillés, regardaient les lumières de la fête foraine.", "Elle a gardé la lettre que sa meilleure amie lui avait écrite.",
 "Le vent a emporté mon chapeau au loin et je n’ai pas pu le rattraper.", "Les scientifiques observent les planètes avec un puissant télescope.",
 "Pour réussir son gâteau, Léa mesure soigneusement tous les ingrédients.", "Après avoir longtemps hésité, Tom a finalement choisi le livre rouge.",
 "Ce roman raconte l’histoire d’un jeune garçon parti en mer.", "La neige recouvrait les toits et les rues du village endormi.",
 "On ne sait jamais ce que l’avenir nous réserve.", "Les pompiers sont arrivés très vite et ont éteint l’incendie sans difficulté.",
 "L’exposition que nous avons visitée était vraiment passionnante.", "Mon voisin, qui est jardinier, m’a offert des tomates de son potager.",
 "À peine arrivés, les enfants se précipitèrent vers la plage.", "Même si le trajet est long, nous irons voir mes grands-parents.",
]

SUJ = [
 ("Après la pluie, [les enfants du quartier] sont sortis jouer.", 'sujet'), ("[Le facteur que tu connais] passe chaque matin.", 'sujet'),
 ("[La plupart des élèves] aiment la récréation.", 'sujet'), ("Dans la forêt, [un renard] guettait sa proie.", 'sujet'),
 ("[Ceux qui ont fini] peuvent lire.", 'sujet'),
 ("Après la pluie, les enfants du quartier [sont sortis] jouer.", 'verbe'), ("Le facteur que tu connais [passe] chaque matin.", 'verbe'),
 ("Dans la forêt, un renard [guettait] sa proie.", 'verbe'), ("La plupart des élèves [aiment] la récréation.", 'verbe'),
 ("Léa a cueilli [des fraises].", 'COD'), ("Le chat poursuit [la souris].", 'COD'), ("Tom a perdu [son cartable].", 'COD'),
 ("Nous avons admiré [le coucher de soleil].", 'COD'), ("Papa prépare [un grand repas].", 'COD'), ("Les élèves écoutent [la maîtresse].", 'COD'),
 ("Léa parle [à son frère].", 'COI'), ("Tom pense [à ses vacances].", 'COI'), ("Le professeur s’adresse [aux élèves].", 'COI'),
 ("Elle se souvient [de son enfance].", 'COI'), ("Il téléphone [à sa grand-mère].", 'COI'),
 ("Le ciel est [bleu].", 'attribut'), ("Ma tante est [infirmière].", 'attribut'), ("Cette histoire semble [vraie].", 'attribut'),
 ("Tom reste [calme] devant le danger.", 'attribut'), ("Léa paraît [fatiguée].", 'attribut'),
 ("[Hier soir], nous avons regardé un film.", 'temps'), ("Il se lève [à sept heures].", 'temps'), ("[Le dimanche], mamie prépare un gâteau.", 'temps'),
 ("Elle a voyagé [pendant les vacances].", 'temps'),
 ("Les enfants jouent [au fond du jardin].", 'lieu'), ("[Sur la plage], Léa construit un château.", 'lieu'), ("Nous avons dîné [chez mes grands-parents].", 'lieu'),
]

LEX = [
 # expressions
 ("Que veut dire « avoir le cœur sur la main » ?", 'être généreux', ['avoir mal au cœur', 'être malade', 'être maladroit'], 'expr'),
 ("Que veut dire « il pleut des cordes » ?", 'il pleut très fort', ['il pleut peu', 'il neige', 'il y a du vent'], 'expr'),
 ("Que veut dire « avoir un chat dans la gorge » ?", 'avoir la voix enrouée', ['avoir faim', 'avoir peur', 'aimer les chats'], 'expr'),
 ("Que veut dire « casser les pieds à quelqu’un » ?", 'l’ennuyer, l’agacer', ['le blesser', 'faire du sport', 'l’aider'], 'expr'),
 ("Que veut dire « poser un lapin à quelqu’un » ?", 'ne pas venir au rendez-vous', ['lui offrir un animal', 'le chasser', 'faire un tour'], 'expr'),
 ("Que veut dire « tomber dans les pommes » ?", 's’évanouir', ['manger un fruit', 'glisser', 'se cacher'], 'expr'),
 ("Que veut dire « avoir le bras long » ?", 'avoir de l’influence', ['avoir un grand bras', 'être grand', 'être fort'], 'expr'),
 ("Que veut dire « coûter les yeux de la tête » ?", 'coûter très cher', ['faire mal', 'être joli', 'coûter peu'], 'expr'),
 ("Que veut dire « être dans la lune » ?", 'être distrait', ['voyager', 'être fatigué', 'être fou'], 'expr'),
 ("Que veut dire « se mettre en quatre » ?", 'faire de gros efforts', ['se couper en morceaux', 'se fâcher', 'partir vite'], 'expr'),
 # du nom à l’adjectif
 ("Quel nom vient de l’adjectif *lent* ?", 'la lenteur', ['lentement', 'ralentir', 'la lentille'], 'sfn'), ("Quel nom vient de l’adjectif *triste* ?", 'la tristesse', ['tristement', 'attrister', 'tristounet'], 'sfn'),
 ("Quel nom vient de l’adjectif *courageux* ?", 'le courage', ['courageusement', 'encourager', 'courir'], 'sfn'), ("Quel nom vient de l’adjectif *généreux* ?", 'la générosité', ['généreusement', 'générer', 'généralement'], 'sfn'),
 ("Quel nom vient de l’adjectif *patient* ?", 'la patience', ['patiemment', 'patienter', 'les patients'], 'sfn'), ("Quel nom vient de l’adjectif *vrai* ?", 'la vérité', ['vraiment', 'vraisemblable', 'vérifier'], 'sfn'),
 ("Quel nom vient de l’adjectif *beau* ?", 'la beauté', ['beaucoup', 'embellir', 'bellement'], 'sfn'), ("Quel nom vient de l’adjectif *fort* ?", 'la force', ['fortement', 'fortifier', 'forgeron'], 'sfn'),
 # familles
 ("Quel mot est de la famille de *mer* ?", 'marin', ['marché', 'mari', 'marron'], 'fam'), ("Quel mot est de la famille de *cœur* ?", 'courageux', ['courir', 'courrier', 'cour'], 'fam'),
 ("Quel mot est de la famille de *pied* ?", 'piéton', ['piège', 'pierre', 'pire'], 'fam'), ("Quel mot est de la famille de *main* ?", 'manuel', ['manège', 'marche', 'manger'], 'fam'),
 ("Quel mot est de la famille de *lune* ?", 'lunaire', ['lutin', 'lumière', 'luminaire'], 'fam'),
 # homonymes
 ("Une goutte de ___ rouge.", 'sang', ['cent', 'sans', 's’en'], 'hom'), ("Compte jusqu’à ___.", 'cent', ['sang', 'sans', 's’en'], 'hom'),
 ("Il boit son café ___ sucre.", 'sans', ['cent', 'sang', 'sens'], 'hom'), ("Remplis le ___ d’eau.", 'seau', ['saut', 'sot', 'sceau'], 'hom'),
 ("Il a fait un grand ___ en longueur.", 'saut', ['seau', 'sot', 'sceau'], 'hom'), ("Le ___ du roi est en cire.", 'sceau', ['seau', 'saut', 'sot'], 'hom'),
 ("Les vaches mangent l’herbe dans le ___.", 'pré', ['prêt', 'près'], 'hom'),
 ("Il est ___ à partir.", 'prêt', ['pré', 'près'], 'hom'), ("Il habite tout ___ de l’école.", 'près', ['pré', 'prêt'], 'hom'),
]

TIPS = {
 'pa': 'Avec avoir : si le complément (COD) est placé avant le verbe, le participe s’accorde avec lui (la tarte que j’ai faite). Sinon, il ne change pas (j’ai fait la tarte).',
 'meme': 'Même s’accorde avec le nom devant lequel il est : le même jour, les mêmes chaussures.',
 'quelque': 'Quelques (avec s) = un petit nombre, devant un nom pluriel. Quel que (en deux mots) = peu importe : quel que soit le choix.',
 'sans': 'Sans = pas de (sans sucre). S’en = se + en (il s’en va). Sens = la signification.',
 'ni': 'N’y = ne + y (je n’y vais pas). Ni relie deux choses niées (ni l’un ni l’autre).',
 'dont': 'Dont remplace « de qui, de quoi » (le livre dont je parle). Donc = par conséquent.',
 'as': 'Tu as (avoir) ; il a (avoir) ; à = préposition. Si tu peux dire « avait », écris a.',
 'es': 'Tu es (être) ; il est (être) ; et relie deux mots. Si tu peux dire « et puis », écris et.',
 'coul': 'Les noms de couleur utilisés comme adjectifs ne s’accordent pas : des yeux marron, des écharpes orange.',
 'comp': 'Dans les noms composés, il n’y a pas toujours un s à chaque mot : des arcs-en-ciel, des grille-pain.',
 'nb': 'Vingt et cent prennent un s quand ils sont multipliés et qu’aucun nombre ne les suit : quatre-vingts élèves, deux cents élèves.',
 'mult': 'Avec plusieurs noms, l’adjectif prend le pluriel ; si l’un est masculin, il s’écrit au masculin pluriel.',
 'bel': 'Devant une voyelle, beau, nouveau, vieux deviennent bel, nouvel, vieil : un bel ami, un nouvel élève.',
 'coul2': '',
 'conj': 'Une conjonction relie deux mots ou deux phrases : et, mais, ou, car, donc, quand, que, si.',
 'expr': 'Une expression n’a pas son sens habituel : il faut comprendre l’image.',
 'sfn': 'Les noms qui viennent d’un adjectif se terminent souvent par -eur, -esse, -ité, -ence ou -e.',
}
del TIPS['coul2']
