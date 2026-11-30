#!/usr/bin/env python3
"""Banque d'exercices de grammaire (niveau CP) écrite à la main → data/grammaire.json.
Python 3 sans dépendance, hors ligne. Retoucher ce script, jamais le .json.
 - mju : « Le mot juste » (phrase à trou), par niveau : (phrase avec ___, bonne réponse, [fausses réponses], paire d'astuce)
 - plu : « Un ou plusieurs ? » : (phrase avec ___, bonne écriture, fausse écriture)
 - nat : « Nom, verbe ou adjectif ? » : (phrase avec le mot ciblé entre *étoiles*, n/v/a)
 - phr : « Remets la phrase en ordre » : phrases (les niveaux se font au nombre de mots)"""
import json, os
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
  ("Le chat lèche ___ pattes.", 'ses', ['ces'], 'ses/ces'), ("Papa cherche ___ clés.", 'ses', ['ces'], 'ses/ces'),
  ("Regarde ___ fleurs, là-bas !", 'ces', ['ses'], 'ses/ces'), ("Tu vois ___ nuages gris ?", 'ces', ['ses'], 'ses/ces'),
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
for lv in M.values():
    for s, r, w, k in lv: assert '___' in s and k in TIPS and r not in w, s
for s, r, w in P: assert '___' in s and r != w, s
for s, k in N: assert s.count('*') == 2 and k in 'nva', s
out = {
 'tips': TIPS,
 'mju': {lv: [{'s': s, 'r': r, 'w': w, 'k': k} for s, r, w, k in items] for lv, items in M.items()},
 'plu': [{'s': s, 'r': r, 'w': [w], 'k': 'plu'} for s, r, w in P],
 'nat': [{'s': s, 'r': {'n': 'nom', 'v': 'verbe', 'a': 'adjectif'}[k], 'k': k} for s, k in N],
 'phr': F,
}
with open(os.path.join(root, 'data', 'grammaire.json'), 'w', encoding='utf8') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
print({k: (len(v) if not isinstance(v, dict) else {a: len(b) for a, b in v.items()}) for k, v in out.items()})
