#!/usr/bin/env python3
"""Banque d'exercices de grammaire (CP à CM2) écrite à la main → data/grammaire.json.
CP : ce fichier ; CE1, CE2, CM1, CM2 : gram_ce1.py … gram_cm2.py ; « Le bon temps » et « Conjugue-moi » sont fabriqués
à partir des tables de gram_conj.py. Les jeux : mju mot juste, plu accords, nat nature, phr phrase en ordre, tps bon temps,
cnj conjugue-moi, suj sujet/verbe/compléments, lex mots et familles.
Python 3 sans dépendance, hors ligne. Retoucher ce script, jamais le .json.
 - mju : « Le mot juste » (phrase à trou), par niveau : (phrase avec ___, bonne réponse, [fausses réponses], paire d'astuce)
 - plu : « Un ou plusieurs ? » : (phrase avec ___, bonne écriture, fausse écriture)
 - nat : « Nom, verbe ou adjectif ? » : (phrase avec le mot ciblé entre *étoiles*, n/v/a)
 - phr : « Remets la phrase en ordre » : phrases (les niveaux se font au nombre de mots)"""
import json, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gram_conj as C, gram_ce1, gram_ce2, gram_cm1, gram_cm2, gram_gen1 as G1, gram_gen2 as G2, gram_gen3 as G3
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

TIPS = {
 'un/une': 'On dit un chat, une pomme.',
 'le/la': 'On dit le chien, la maison.',
 'il/elle': 'Il pour un garçon ou un animal mâle, elle pour une fille.',
 'et/est': 'Si tu peux dire « était », écris est. Sinon, écris et.',
 'a/à': 'Si tu peux dire « avait », écris a (Léa avait un chat). Sinon, écris à.',
 'on/ont': 'Si tu peux dire « avaient », écris ont. Sinon, écris on.',
 'son/sont': 'Si tu peux dire « étaient », écris sont. Sinon, écris son.',
 'ce/se': 'Se va avec un verbe (il se lave). Ce montre quelque chose (ce livre).',
 'ou/où': 'Ou veut dire « ou bien ». Où parle d’un lieu.',
 'ses/ces': 'Ses = les siens (il lave ses mains). Ces = on montre du doigt (ces fleurs).',
 'verbe': 'Le verbe s’accorde : il chante, ils chantent.',
 'plu': 'Un seul : pas de s. Plusieurs : on ajoute s (des chats).',
 'n': 'Un nom, c’est une personne, un animal ou une chose : le chat, la maison.',
 'v': 'Un verbe dit ce qu’on fait : il dort, elle mange.',
 'a': 'Un adjectif dit comment est quelque chose : un chat noir.',
}
M = {  # (phrase, bonne, fausses, paire)
 'decouverte': [
  ("J’ai ___ chat.", 'un', ['une'], 'un/une'), ("Elle mange ___ pomme.", 'une', ['un'], 'un/une'),
  ("Il a ___ ballon rouge.", 'un', ['une'], 'un/une'), ("Maman a ___ robe bleue.", 'une', ['un'], 'un/une'),
  ("Paul lit ___ livre.", 'un', ['une'], 'un/une'), ("Nous voyons ___ souris.", 'une', ['un'], 'un/une'),
  ("Nous avons ___ cartable.", 'un', ['une'], 'un/une'), ("Elle regarde ___ étoile.", 'une', ['un'], 'un/une'),
  ("Je caresse ___ chien.", 'le', ['la'], 'le/la'), ("Où est ___ maison ?", 'la', ['le'], 'le/la'),
  ("Je vois ___ lune.", 'la', ['le'], 'le/la'), ("Papa ouvre ___ porte.", 'la', ['le'], 'le/la'),
  ("Le chat boit ___ lait.", 'le', ['la'], 'le/la'), ("Il ferme ___ fenêtre.", 'la', ['le'], 'le/la'),
  ("Léa dort : ___ fait un beau rêve.", 'elle', ['il'], 'il/elle'), ("Tom joue : ___ court vite.", 'il', ['elle'], 'il/elle'),
  ("Ma sœur chante : ___ est contente.", 'elle', ['il'], 'il/elle'), ("Le chat saute : ___ attrape la souris.", 'il', ['elle'], 'il/elle'),
  ("La poule picore : ___ a faim.", 'elle', ['il'], 'il/elle'),
  ("Le chat ___ noir.", 'est', ['et'], 'et/est'), ("Paul ___ Léa jouent.", 'et', ['est'], 'et/est'),
  ("Il mange du pain ___ du fromage.", 'et', ['est'], 'et/est'), ("La lune ___ ronde.", 'est', ['et'], 'et/est'),
  ("Le soleil ___ chaud.", 'est', ['et'], 'et/est'), ("Tu as un stylo ___ une gomme.", 'et', ['est'], 'et/est'),
 ],
 'super': [
  ("Léa ___ un chat.", 'a', ['à'], 'a/à'), ("Je vais ___ l’école.", 'à', ['a'], 'a/à'),
  ("Il ___ faim.", 'a', ['à'], 'a/à'), ("Nous allons ___ la plage.", 'à', ['a'], 'a/à'),
  ("Papa ___ une voiture.", 'a', ['à'], 'a/à'), ("Elle donne un jouet ___ son frère.", 'à', ['a'], 'a/à'),
  ("Le chien ___ mangé.", 'a', ['à'], 'a/à'), ("Mon frère ___ une bicyclette.", 'a', ['à'], 'a/à'),
  ("Dans la cour, ___ joue au ballon.", 'on', ['ont'], 'on/ont'), ("Les enfants ___ un gâteau.", 'ont', ['on'], 'on/ont'),
  ("Quand ___ a faim, on mange.", 'on', ['ont'], 'on/ont'), ("Ils ___ des bonbons.", 'ont', ['on'], 'on/ont'),
  ("À la récréation, ___ saute à la corde.", 'on', ['ont'], 'on/ont'),
  ("Les chats ___ gentils.", 'sont', ['son'], 'son/sont'), ("Paul range ___ cartable.", 'son', ['sont'], 'son/sont'),
  ("Elles ___ contentes.", 'sont', ['son'], 'son/sont'), ("Léa caresse ___ chien.", 'son', ['sont'], 'son/sont'),
  ("Les élèves ___ à l’école.", 'sont', ['son'], 'son/sont'),
  ("Il ___ lave les mains.", 'se', ['ce'], 'ce/se'), ("Je lis ___ livre.", 'ce', ['se'], 'ce/se'),
  ("Le chat ___ cache.", 'se', ['ce'], 'ce/se'), ("Regarde ___ beau dessin.", 'ce', ['se'], 'ce/se'),
  ("Léa ___ peigne.", 'se', ['ce'], 'ce/se'), ("Marie ___ lève tôt.", 'se', ['ce'], 'ce/se'),
 ],
 'champion': [
  ("Veux-tu du thé ___ du lait ?", 'ou', ['où'], 'ou/où'), ("Dis-moi ___ tu habites.", 'où', ['ou'], 'ou/où'),
  ("Tu préfères le rouge ___ le bleu ?", 'ou', ['où'], 'ou/où'), ("Voici la ville ___ je suis né.", 'où', ['ou'], 'ou/où'),
  ("Elle dort dans la chambre ___ dans le salon.", 'ou', ['où'], 'ou/où'), ("Je ne sais pas ___ il est.", 'où', ['ou'], 'ou/où'),
  ("Léa a mal à ___ pieds.", 'ses', ['ces'], 'ses/ces'), ("Tom lave ___ mains.", 'ses', ['ces'], 'ses/ces'),
  ("Le chat se lave : il lèche ___ pattes.", 'ses', ['ces'], 'ses/ces'), ("Tom peigne ___ cheveux.", 'ses', ['ces'], 'ses/ces'),
  ("Regarde ___ fleurs, là-bas !", 'ces', ['ses'], 'ses/ces'), ("Tu vois ___ nuages gris, là-haut ?", 'ces', ['ses'], 'ses/ces'),
  ("Donne-moi ___ crayons-là.", 'ces', ['ses'], 'ses/ces'),
  ("Léa ___ à la corde.", 'saute', ['sautent'], 'verbe'), ("Les enfants ___ dans la cour.", 'jouent', ['joue'], 'verbe'),
  ("Mon oiseau ___ très bien.", 'chante', ['chantent'], 'verbe'), ("Les oiseaux ___ dans l’arbre.", 'chantent', ['chante'], 'verbe'),
  ("Paul et Léa ___ ensemble.", 'dansent', ['danse'], 'verbe'), ("Le chien ___ après le chat.", 'court', ['courent'], 'verbe'),
  ("Les chiens ___ vite.", 'courent', ['court'], 'verbe'), ("Elle ___ une chanson.", 'chante', ['chantent'], 'verbe'),
  ("Les filles ___ du chocolat.", 'mangent', ['mange'], 'verbe'), ("Les enfants ___ leurs mains.", 'lavent', ['lave'], 'verbe'),
  ("Tu as un chat ___ un chien ?", 'ou', ['où'], 'ou/où'), ("Léa ___ un beau chapeau.", 'a', ['à'], 'a/à'),
  ("Les chats ___ dans le jardin.", 'sont', ['son'], 'son/sont'), ("Mon frère ___ lave les mains.", 'se', ['ce'], 'ce/se'),
  ("Ils ___ un grand jardin.", 'ont', ['on'], 'on/ont'), ("Je vais ___ la piscine.", 'à', ['a'], 'a/à'),
  ("Le chien ___ fatigué.", 'est', ['et'], 'et/est'), ("Léa ___ Tom sont amis.", 'et', ['est'], 'et/est'),
 ]}
P = [  # (phrase, bonne écriture, fausse)
 ("Les ___ dorment.", 'chats', 'chat'), ("Un ___ ronronne.", 'chat', 'chats'), ("Mes ___ sont rouges.", 'crayons', 'crayon'),
 ("Le ___ est grand.", 'livre', 'livres'), ("Les ___ sont belles.", 'fleurs', 'fleur'), ("Ma ___ est jolie.", 'fleur', 'fleurs'),
 ("Des ___ roulent.", 'voitures', 'voiture'), ("Une ___ roule.", 'voiture', 'voitures'), ("Tes ___ sont sales.", 'mains', 'main'),
 ("Sa ___ est propre.", 'main', 'mains'), ("Les ___ chantent.", 'filles', 'fille'), ("La ___ chante.", 'fille', 'filles'),
 ("Mes ___ sont petits.", 'pieds', 'pied'), ("Mon ___ est petit.", 'pied', 'pieds'), ("Des ___ brillent.", 'étoiles', 'étoile'),
 ("Une ___ brille.", 'étoile', 'étoiles'), ("Les ___ jouent.", 'enfants', 'enfant'), ("Un ___ joue.", 'enfant', 'enfants'),
 ("Ces ___ sont gros.", 'livres', 'livre'), ("Ce ___ est gros.", 'livre', 'livres'), ("Des ___ sautent.", 'lapins', 'lapin'),
 ("Le ___ saute.", 'lapin', 'lapins'), ("Nos ___ sont là.", 'amis', 'ami'), ("Notre ___ est là.", 'ami', 'amis'),
 ("Les ___ sont mûres.", 'pommes', 'pomme'), ("La ___ est mûre.", 'pomme', 'pommes'), ("Des ___ courent.", 'chiens', 'chien'),
 ("Un ___ court.", 'chien', 'chiens'), ("Les ___ tournent.", 'roues', 'roue'), ("Ma ___ tourne.", 'roue', 'roues'),
 ("Deux ___ sont là.", 'chats', 'chat'), ("Trois ___ nagent.", 'poissons', 'poisson'),
 ("Un seul ___ reste.", 'gâteau', 'gâteaux'), ("Plusieurs ___ restent.", 'gâteaux', 'gâteau'),
]
N = [  # (phrase avec *mot ciblé*, n = nom, v = verbe, a = adjectif)
 ("Le *chat* dort.", 'n'), ("Papa lit un *livre*.", 'n'), ("La *maison* est grande.", 'n'), ("Léa mange une *pomme*.", 'n'),
 ("Le *soleil* brille.", 'n'), ("Mon *frère* chante.", 'n'), ("Il y a un *arbre* dans le jardin.", 'n'), ("La *voiture* roule vite.", 'n'),
 ("Tom a un *ballon*.", 'n'), ("Les *enfants* jouent.", 'n'), ("Le *lapin* mange une carotte.", 'n'), ("Maman ouvre la *porte*.", 'n'),
 ("Le chat *dort*.", 'v'), ("Léa *mange* une pomme.", 'v'), ("Les oiseaux *chantent*.", 'v'), ("Papa *lit* un livre.", 'v'),
 ("Tom *court* vite.", 'v'), ("La voiture *roule*.", 'v'), ("Nous *jouons* dehors.", 'v'), ("Maman *prépare* le repas.", 'v'),
 ("Je *saute* à la corde.", 'v'), ("Le soleil *brille*.", 'v'), ("Les enfants *dessinent*.", 'v'), ("Le bébé *pleure*.", 'v'),
 ("Le chat *noir* dort.", 'a'), ("Une *grande* maison.", 'a'), ("La pomme est *rouge*.", 'a'), ("Le ballon est *rond*.", 'a'),
 ("Un *petit* chien aboie.", 'a'), ("Léa porte une robe *bleue*.", 'a'), ("Le gâteau est *bon*.", 'a'), ("Cette fleur est *jolie*.", 'a'),
 ("Le ciel est *gris*.", 'a'), ("Papa a une *vieille* voiture.", 'a'), ("L’eau est *froide*.", 'a'), ("Les bonbons sont *sucrés*.", 'a'),
]
F = [
 "Le chat dort.", "Léa chante bien.", "Je mange du pain.", "Tom court vite.", "Papa lit un livre.", "Léa mange une pomme.",
 "Papa lit son journal.", "Tom joue au ballon.", "Il fait beau aujourd’hui.", "Le vent souffle fort.", "Je lave mes mains.", "La voiture roule vite.",
 "Léa ouvre la porte.", "Les oiseaux chantent le matin.", "Maman prépare le repas.", "Le chien court dans le jardin.", "Nous allons à l’école.",
 "La petite fille saute à la corde.", "Le soleil brille dans le ciel.", "Ma sœur dessine un bonhomme.", "Les enfants jouent dans la cour.",
 "Mon frère range sa chambre.", "Le bébé dort dans son lit.", "Elle porte une robe bleue.", "Le lapin mange une carotte.",
 "Les poissons nagent dans l’eau.", "Nous mangeons un bon gâteau.", "Le facteur apporte une lettre.", "Tu écoutes la maîtresse.",
 "La neige tombe sur le toit.", "Papa conduit la grosse voiture.", "Mamie tricote une écharpe.", "Les fleurs poussent au printemps.", "Je vais au parc avec Léa.",
]

CLASSES = ['cp', 'ce1', 'ce2', 'cm1', 'cm2']
MODS = {'ce1': gram_ce1, 'ce2': gram_ce2, 'cm1': gram_cm1, 'cm2': gram_cm2}
for m in MODS.values(): TIPS.update(m.TIPS)
TIPS.update({
 'tps': 'Hier, c’est le passé. Maintenant, c’est le présent. Demain, c’est le futur.',
 's:sujet': 'Pour trouver le sujet, demande-toi « Qui est-ce qui … ? » avant le verbe.',
 's:verbe': 'Le verbe dit ce que l’on fait ou ce qui arrive. Change de temps : il change.',
 's:COD': 'Le COD répond à « qui ? » ou « quoi ? » juste après le verbe : Léa mange quoi ? une pomme.',
 's:COI': 'Le COI est relié au verbe par à ou de : il parle à qui ? à son frère.',
 's:attribut': 'L’attribut du sujet vient après être, sembler, paraître, rester, devenir : il dit comment est le sujet.',
 's:lieu': 'Le complément de lieu répond à « où ? ».',
 's:temps': 'Le complément de temps répond à « quand ? ».',
})
NAT_LABEL = {'n': 'nom', 'v': 'verbe', 'a': 'adjectif', 'd': 'déterminant', 'p': 'pronom', 'adv': 'adverbe', 'prep': 'préposition', 'conj': 'conjonction'}

def suj_item(s, q):
    pre, rest = s.split('['); tgt, post = rest.split(']')
    while post and post[0] in '.,;!?':                      # la ponctuation reste collée au dernier mot de la cible
        tgt += post[0]; post = post[1:]
    t = pre.split() + tgt.split() + post.split()
    g = list(range(len(pre.split()), len(pre.split()) + len(tgt.split())))
    return {'t': t, 'g': g, 'q': q, 'k': 's:' + q}

def many(w): return list(w) if isinstance(w, (list, tuple)) else [w]

out = {'tips': TIPS, 'mju': {}, 'plu': {}, 'nat': {}, 'natc': {}, 'phr': {}, 'tps': {}, 'cnj': {}, 'suj': {}, 'lex': {}}

# --- CP (existant) ---
for lv in M.values():
    for s, r, w, k in lv: assert '___' in s and k in TIPS and r not in w, s
for s, r, w in P: assert '___' in s and r != w, s
for s, k in N: assert s.count('*') == 2 and k in 'nva', s
out['mju']['cp'] = [{'s': s, 'r': r, 'w': w, 'k': k} for lv in M.values() for s, r, w, k in lv]
out['plu']['cp'] = [{'s': s, 'r': r, 'w': [w], 'k': 'plu'} for s, r, w in P]
out['nat']['cp'] = [{'s': s, 'r': NAT_LABEL[k], 'k': k} for s, k in N]
out['natc']['cp'] = ['nom', 'verbe', 'adjectif']
out['phr']['cp'] = F

# --- CE1 … CM2 : écrits à la main ---
for c, m in MODS.items():
    for s, r, w, k in m.MJU:
        assert '___' in s and k in TIPS and r not in w and len(set(w)) == len(w), (c, s)
        out['mju'].setdefault(c, []).append({'s': s, 'r': r, 'w': w, 'k': k})
    for s, r, w, k in m.PLU:
        w = many(w); assert '___' in s and k in TIPS and r not in w, (c, s)
        out['plu'].setdefault(c, []).append({'s': s, 'r': r, 'w': w, 'k': k})
    for s, k in m.NAT:
        assert s.count('*') == 2 and k in NAT_LABEL and NAT_LABEL[k] in m.NATC and k in TIPS, (c, s)
        out['nat'].setdefault(c, []).append({'s': s, 'r': NAT_LABEL[k], 'k': k})
    out['natc'][c] = m.NATC
    for s in m.PHR:
        t = s.split(' ')
        assert t[0][0].isupper() and 4 <= len(t) and s[-1] in '.!?' and len(set(t)) >= len(t) - 3, (c, s)
        out['phr'].setdefault(c, []).append(s)
    for s, q in m.SUJ:
        assert s.count('[') == 1 and s.count(']') == 1 and ('s:' + q) in TIPS, (c, s)
        out['suj'].setdefault(c, []).append(suj_item(s, q))
    for s, r, w, k in m.LEX:
        assert k in TIPS and r not in w and len(set(w)) == len(w) and 1 <= len(w) <= 3, (c, s)
        assert '___' in s or s.count('*') in (0, 2), (c, s)
        out['lex'].setdefault(c, []).append({'s': s, 'r': r, 'w': w, 'k': k})

# --- « Le bon temps » et « Conjugue-moi » : fabriqués avec les tables de conjugaison ---
SUBJ = [('Léa', 'elle'), ('Tom', 'il'), ('Mon frère', 'il'), ('Ma sœur', 'elle'), ('Les enfants', 'ils'), ('Les filles', 'elles'),
        ('Le garçon', 'il'), ('La fille', 'elle'), ('Papa', 'il'), ('Maman', 'elle'), ('Nous', 'nous'), ('Vous', 'vous'), ('Tu', 'tu'), ('Ils', 'ils'),
        ('Elles', 'elles'), ('Je', 'je'), ('Mes amis', 'ils'), ('La maîtresse', 'elle'), ('Les élèves', 'ils')]
COMPL = {
 'chanter': ['une chanson', 'dans la chorale'], 'jouer': ['au ballon', 'dans la cour'], 'manger': ['une pomme', 'du pain'],
 'regarder': ['un film', 'par la fenêtre'], 'dessiner': ['un cheval', 'un bonhomme'], 'danser': ['sur la musique', 'avec des amis'],
 'porter': ['un sac lourd', 'un chapeau rouge'], 'parler': ['à la voisine', 'très fort'], 'travailler': ['à la bibliothèque', 'toute la matinée'],
 'ranger': ['la chambre', 'les jouets'], 'aimer': ['les fraises', 'le chocolat'], 'trouver': ['une clé', 'un trésor'],
 'donner': ['un cadeau', 'du pain aux canards'], 'écouter': ['la radio', 'une histoire'], 'demander': ['un verre d’eau', 'l’heure'],
 'laver': ['la voiture', 'les assiettes'], 'sauter': ['à la corde', 'par-dessus le mur'], 'marcher': ['dans la forêt', 'jusqu’à l’école'],
 'arriver': ['à l’école', 'en retard'], 'tomber': ['dans l’herbe', 'sur le sol'], 'rester': ['à la maison', 'dans le jardin'],
 'entrer': ['dans la classe', 'dans la maison'], 'être': ['à la maison', 'en retard', 'de bonne humeur', 'en forme'], 'avoir': ['un chat', 'une bicyclette'],
 'aller': ['au parc', 'à la piscine'], 'faire': ['un gâteau', 'du sport'], 'dire': ['bonjour', 'la vérité'],
 'venir': ['chez nous', 'avec des amis'], 'prendre': ['le bus', 'un manteau'], 'voir': ['un oiseau', 'un bel arc-en-ciel'],
 'pouvoir': ['venir avec nous', 'sortir'], 'vouloir': ['un gâteau', 'jouer dehors'], 'finir': ['le travail', 'un dessin'],
 'choisir': ['un livre', 'un dessert'], 'grandir': ['très vite', 'à la campagne'], 'partir': ['en vacances', 'de bonne heure'],
 'sortir': ['de la maison', 'avec un chien'], 'lire': ['un livre', 'le journal'], 'écrire': ['une lettre', 'une carte postale'],
 'mettre': ['la table', 'un manteau'], 'savoir': ['nager', 'la réponse'], 'courir': ['dans le jardin', 'très vite'],
 'dormir': ['dans un grand lit', 'tard le matin'], 'attendre': ['le bus', 'un ami devant l’école'],
}
VERBS = {
 'ce1': ['chanter', 'jouer', 'manger', 'regarder', 'dessiner', 'danser', 'porter', 'parler', 'laver', 'sauter', 'marcher', 'ranger', 'donner', 'être', 'avoir', 'aller', 'faire', 'dire', 'venir'],
}
VERBS['ce2'] = VERBS['ce1'] + ['aimer', 'trouver', 'écouter', 'demander', 'travailler', 'prendre', 'voir', 'pouvoir', 'vouloir', 'finir', 'choisir', 'lire', 'écrire', 'mettre', 'courir', 'dormir']
VERBS['cm1'] = VERBS['ce2'] + ['arriver', 'tomber', 'rester', 'entrer', 'partir', 'sortir', 'grandir', 'savoir', 'attendre']
VERBS['cm2'] = VERBS['cm1']
MARK = {'pre': ['Maintenant,', 'En ce moment,'], 'imp': ['Autrefois,'], 'fut': ['Demain,', 'L’an prochain,', 'Dans une semaine,'],
        'pc': ['Hier,', 'Hier soir,', 'La semaine dernière,']}
TPS = {'ce1': ['pre', 'fut', 'pc'], 'ce2': ['pre', 'imp', 'fut', 'pc'], 'cm1': ['pre', 'imp', 'fut', 'pc'], 'cm2': ['pre', 'imp', 'fut', 'pc']}
CNJ = {'ce1': ['pre'], 'ce2': ['pre', 'imp', 'fut'], 'cm1': ['pre', 'imp', 'fut', 'pc'], 'cm2': ['pre', 'imp', 'fut', 'pc', 'ps']}
NTPS = {'ce1': 150, 'ce2': 180, 'cm1': 200, 'cm2': 200}
NCNJ = {'ce1': 180, 'ce2': 200, 'cm1': 220, 'cm2': 220}
TLAB = {'pre': 'au présent', 'imp': 'à l’imparfait', 'fut': 'au futur', 'pc': 'au passé composé', 'ps': 'au passé simple'}
rng = random.Random(2024)

def usable(c, inf, t, p):
    v = C.V[inf]
    if t == 'pc' and c == 'ce1' and v['aux'] == 'être': return False       # pas d'accord du participe au CE1
    if t == 'ps' and p not in ('il', 'elle', 'ils', 'elles'): return False
    if t == 'ps' and inf in ('être', 'avoir', 'aller', 'faire', 'dire', 'venir', 'prendre', 'voir', 'pouvoir', 'vouloir', 'finir', 'choisir', 'lire', 'écrire', 'mettre', 'courir', 'dormir', 'grandir', 'partir', 'sortir', 'arriver', 'tomber', 'rester', 'entrer', 'attendre', 'savoir'): return True
    return True

def make(c, tenses, n, mode):
    items, seen, tries = [], set(), 0
    while len(items) < n and tries < 60000:
        tries += 1
        t = tenses[len(items) % len(tenses)] if mode == 'tps' else rng.choice(tenses if len(tenses) == 1 or rng.random() < .7 else tenses[:-1] if tenses[-1] == 'ps' else tenses)
        if mode == 'cnj' and 'ps' in tenses and len(items) % 5 == 4: t = 'ps'
        inf = rng.choice(VERBS[c]); subj, p = rng.choice(SUBJ)
        if not usable(c, inf, t, p): continue
        if t == 'ps' and subj in ('Nous', 'Vous', 'Tu', 'Je'): continue
        compl = rng.choice(COMPL[inf])
        right_v = C.form(inf, t, p)
        # le pronom « je » entre dans le trou (j’aime / je chante)
        je = (p == 'je')
        right = C.say(inf, t, p) if je else right_v
        pool_t = TPS[c] if mode == 'tps' else [x for x in CNJ[c] if x != 'ps' or t == 'ps'] + ([] if 'ps' in CNJ[c] else [])
        wrongs = []
        def cand(tt, pp):
            f = C.say(inf, tt, pp) if je else C.form(inf, tt, pp)
            if f != right and f not in wrongs and not (not je and f == right_v): wrongs.append(f)
        if mode == 'tps':
            for tt in TPS[c]:
                if tt != t: cand(tt, p)
            need = 2 if len(TPS[c]) == 3 else 3
        else:
            same = [q for q in C.PERS if q != p and not (q in ('il', 'elle') and p in ('il', 'elle')) and not (q in ('ils', 'elles') and p in ('ils', 'elles'))]
            rng.shuffle(same)
            if t == 'ps':
                for tt in ('pre', 'imp', 'pc'):
                    if len(wrongs) < 3: cand(tt, p)
            else:
                for q in same:
                    if len(wrongs) < 2 and q != 'je': cand(t, q) if not je else None
                if je:
                    for q in same:
                        if len(wrongs) < 2: cand(t, q)
                others = [tt for tt in CNJ[c] if tt != t and tt != 'ps'] or ['fut']
                rng.shuffle(others)
                for tt in others:
                    if len(wrongs) < 3: cand(tt, p)
            need = 3
        wrongs = wrongs[:need]
        if len(wrongs) < 2: continue
        if mode == 'tps':
            mk = rng.choice(MARK[t])
            s = (mk + ' ' + ('___' if je else (subj if subj in ('Léa', 'Tom') else subj[0].lower() + subj[1:]) + ' ___')) + ' (' + inf + ') ' + compl + '.'
            tip = '« ' + mk[:-1] + ' » : ' + TLAB[t] + ' → ' + C.say(inf, t, p) + '.'
            h = 'Choisis le bon temps'
        else:
            s = ('___' if je else subj + ' ___') + ' (' + inf + ') ' + compl + '.'
            tip = TLAB[t][0].upper() + TLAB[t][1:] + ', avec « ' + p + ' » : ' + C.say(inf, t, p) + '.'
            h = 'Conjugue ' + TLAB[t] + (' (comme dans les contes)' if t == 'ps' else '')
        if s in seen: continue
        seen.add(s)
        items.append({'s': s, 'r': right, 'w': wrongs, 'k': mode, 'tp': tip, 'h': h})
    assert len(items) >= n - 2, (c, mode, len(items))
    for it in items:
        assert it['r'] not in it['w'] and len(set(it['w'])) == len(it['w']), it
    return items

TIPS['cnj'] = 'On conjugue le verbe avec le bon sujet et le bon temps.'
TIPS['cat'] = 'Une catégorie réunit des mots de même sorte : les animaux, les fruits, les métiers…'
for c in MODS:
    out['tps'][c] = make(c, TPS[c], NTPS[c], 'tps')
    out['cnj'][c] = make(c, CNJ[c], NCNJ[c], 'cnj')


# --- ×5 : on complète chaque jeu avec des exercices générés (phrases construites mot à mot, voir gram_gen1/2/3) ---
FACTOR = 5
LV = {'cp': 0, 'ce1': 1, 'ce2': 2, 'cm1': 3, 'cm2': 4}
def topup(game, c, new):
    have = out[game][c]
    key = lambda it: it if isinstance(it, str) else it.get('s') or ' '.join(it['t']) + str(it['g'])
    seen = set(key(x) for x in have)
    target = FACTOR * len(have)
    r = random.Random(hash((game, c)) & 0xffff if False else (sum(map(ord, game + c)) * 7919))
    r.shuffle(new)
    for it in new:
        if len(have) >= target: break
        k = key(it)
        if k in seen: continue
        seen.add(k); have.append(it)
for c in CLASSES:
    L = LV[c]; R = random.Random(1000 + L)
    T = len(out['phr'][c]) * (FACTOR - 1)
    topup('phr', c, G1.gen_phr(R, L, T * 3))
    T = len(out['nat'][c]) * (FACTOR - 1)
    topup('nat', c, [{'s': s, 'r': G1.NAT_ROLES[L][k] if k in G1.NAT_ROLES[L] else NAT_LABEL[k], 'k': k} for s, k in G1.gen_nat(R, L, T * 2)])
    topup('plu', c, G1.gen_plu(R, L, len(out['plu'][c]) * FACTOR * 2))
    topup('mju', c, G2.gen_mju(R, c, len(out['mju'][c]) * FACTOR * 2))
    if c != 'cp':
        topup('suj', c, [suj_item(s, q) for s, q in G1.gen_suj(R, L, len(out['suj'][c]) * FACTOR * 2)])
        topup('lex', c, G3.gen_lex(R, c, len(out['lex'][c]) * FACTOR))
for g in ('mju', 'plu', 'nat', 'suj', 'lex', 'tps', 'cnj'):
    for c, items in out[g].items():
        for it in items:
            assert it.get('k') in TIPS or it.get('tp'), (g, c, it)
for g in out:
    if g in ('tips', 'natc'): continue
    for c, items in out[g].items():
        for it in items:
            if isinstance(it, dict) and 'w' in it: assert it['r'] not in it['w'] and len(set(it['w'])) == len(it['w']) and it['w'], (g, c, it)

with open(os.path.join(root, 'data', 'grammaire.json'), 'w', encoding='utf8') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
for g in ('mju', 'plu', 'nat', 'phr', 'tps', 'cnj', 'suj', 'lex'):
    print(g, {c: len(v) for c, v in out[g].items()})
