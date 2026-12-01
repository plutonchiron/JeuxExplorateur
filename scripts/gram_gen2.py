"""Générateurs du « mot juste » (homophones, accords, participes) : chaque famille a des modèles de phrases et des listes de mots.
Chaque générateur renvoie (phrase avec ___, bonne réponse, [fausses réponses], clé d'astuce)."""
import random
import gram_conj as C
from gram_vocab import *

CONS_N = [k for k in NOUNS if not vowel(k)]
NATURE_N = {'nuage', 'lune', 'étoile', 'montagne', 'rivière'}     # on ne les lave pas, ne les range pas, ne les mange pas…
def nouns(R, g=None, kinds=None, cons=False, plural=False, nature=False):
    ks = [k for k, (gg, kk) in NOUNS.items() if (g is None or gg == g) and (kinds is None or kk in kinds) and (not cons or not vowel(k)) and kk != 'x' and (nature or k not in NATURE_N)]
    return R.choice(ks)
def sg_subj(R, kind='h'):
    s = R.choice([x for x in subjects(kind, False)])
    return s
def pl_subj(R, kind='h'): return R.choice(subjects(kind, True))
def low(s): return s if s in FIRST else s[0].lower() + s[1:]

V_ER = ['manger', 'dessiner', 'regarder', 'ranger', 'laver', 'porter', 'trouver', 'chercher', 'préparer', 'réparer', 'donner']
def pp_of(inf): return C.V[inf]['pp']

# ---------- CP ----------
def g_unune(R):
    n = nouns(R, kinds=('a', 'o', 'f', 'h')); g = NOUNS[n][0]
    return (R.choice(["J’ai ___ {}.", "Il y a ___ {} ici.", "Je vois ___ {}.", "Elle a ___ {}.", "Tom cherche ___ {}.", "Papa achète ___ {}."]).format(n), 'un' if g == 'm' else 'une', ['une' if g == 'm' else 'un'], 'un/une')
def g_lela(R):
    n = nouns(R, cons=True, kinds=('a', 'o', 'f')); g = NOUNS[n][0]
    return (R.choice(["Je vois ___ {}.", "Où est ___ {} ?", "Tu aimes ___ {} ?", "Regarde ___ {} !", "Papa prend ___ {}.", "Léa cherche ___ {}."]).format(n), 'le' if g == 'm' else 'la', ['la' if g == 'm' else 'le'], 'le/la')
def g_ilelle(R):
    S = sg_subj(R, 'a'); v = R.choice(['dort', 'joue', 'chante', 'court', 'saute', 'mange']); x = R.choice(['a faim', 'a soif', 'est là', 'est en retard', 'a sommeil', 'est content' if False else 'a chaud'])
    if S[0].startswith('L’') or S[0][0] in 'AEIOUÉ' and False: pass
    return (S[0] + ' ' + v + ' : ___ ' + x + '.', 'il' if S[2] == 'm' else 'elle', ['elle' if S[2] == 'm' else 'il'], 'il/elle')
def g_etest(R):
    if R.random() < .5:
        a, b = R.sample(NAMES_F + NAMES_M, 2)
        return (R.choice(["{} ___ {} jouent.", "{} ___ {} sont amis.", "{} ___ {} chantent."]).format(a, b), 'et', ['est'], 'et/est')
    S = sg_subj(R, 'a'); a = adj_for(R, 'a' if S[4] == 'a' else 'h', 0)
    return (S[0] + ' ___ ' + agree(a, S[2], False) + '.', 'est', ['et'], 'et/est')
def g_aa(R):
    S = sg_subj(R)
    if R.random() < .5:
        n = nouns(R, kinds=('a', 'o', 'f')); g = NOUNS[n][0]
        return (S[0] + ' ___ ' + det(n, g, 'ind') + '.', 'a', ['à'], 'a/à')
    p = R.choice(['école', 'piscine', 'plage', 'gare', 'ferme', 'maison', 'parc', 'zoo', 'marché', 'campagne'])
    return (R.choice(["{} va ___ {}.", "{} arrive ___ {}.", "{} pense ___ {}."]).format(S[0], place(p).replace('à ', '', 1) if False else 'la ' + p if PLACES[p][0] == 'f' and not vowel(p) else 'l’' + p if vowel(p) else 'le ' + p).replace('le ', 'le ', 1), 'à', ['a'], 'a/à') if False else (S[0] + ' va ___ ' + (('l’' + p) if vowel(p) else ('la ' + p) if PLACES[p][0] == 'f' else ('le ' + p)) + '.', 'à', ['a'], 'a/à')
def g_onont(R):
    if R.random() < .5:
        S = pl_subj(R); n = nouns(R, kinds=('o', 'f')); g = NOUNS[n][0]
        return (S[0] + ' ___ ' + det(n, g, 'ind') + '.', 'ont', ['on'], 'on/ont')
    return (R.choice(["Dans la cour, ___ joue au ballon.", "À l’école, ___ apprend à lire.", "Quand ___ a faim, on mange.", "À la piscine, ___ nage.", "Au parc, ___ court sur l’herbe.",
        "Le soir, ___ regarde les étoiles.", "En hiver, ___ met un manteau.", "À la plage, ___ construit des châteaux.", "Dans ce jardin, ___ peut jouer.", "Au marché, ___ achète des fruits."]), 'on', ['ont'], 'on/ont')
def g_sonsont(R):
    if R.random() < .5:
        S = pl_subj(R, 'a'); a = adj_for(R, 'a' if S[4] == 'a' else 'h', 0)
        return (S[0] + ' ___ ' + agree(a, S[2], True) + '.', 'sont', ['son'], 'son/sont')
    S = sg_subj(R); n = nouns(R, g='m', kinds=('o', 'f'))
    return (S[0] + ' ' + R.choice(['range', 'lave', 'cherche', 'porte', 'trouve', 'ouvre']) + ' ___ ' + n + '.', 'son', ['sont'], 'son/sont')
def g_cese(R):
    if R.random() < .5:
        S = sg_subj(R, 'a'); return (S[0] + ' ___ ' + R.choice(['lave', 'cache', 'peigne', 'lève', 'couche', 'repose', 'promène']) + '.', 'se', ['ce'], 'ce/se')
    n = nouns(R, g='m', cons=True, kinds=('o', 'f', 'a')); return (R.choice(["Regarde ___ {} !", "Je prends ___ {}.", "Tu vois ___ {} ?", "J’aime ___ {}."]).format(n), 'ce', ['se'], 'ce/se')
def g_ouou(R):
    if R.random() < .55:
        a, b = R.sample([k for k, v in NOUNS.items() if v[1] == 'f' and v[0] == 'm' and not vowel(k)], 2)
        return (R.choice(["Tu veux du {} ___ du {} ?", "Il mange du {} ___ du {}.", "Papa achète du {} ___ du {}."]).format(a, b), 'ou', ['où'], 'ou/où')
    return (R.choice(["Dis-moi ___ tu habites.", "Je sais ___ elle est.", "Voici la ville ___ je suis né.", "Je ne sais pas ___ il est.", "Demande-lui ___ il va.", "Dis-moi ___ tu vas.", "Voici l’école ___ je travaille.", "Regarde ___ est le chat."]), 'où', ['ou'], 'ou/où')
def g_sesces(R):
    if R.random() < .5:
        S = sg_subj(R); n = R.choice(['main', 'pied', 'cheveu', 'jouet', 'livre', 'crayon', 'cahier', 'chapeau']);
        return (S[0] + ' ' + R.choice(['lave', 'range', 'cherche', 'prend']) + ' ___ ' + pl(n) + '.', 'ses', ['ces'], 'ses/ces') if n not in ('main', 'pied') or True else None
    n = nouns(R, kinds=('o', 'a', 'f')); return (R.choice(["Regarde ___ {} !", "Tu vois ___ {} là-bas ?", "Donne-moi ___ {}."]).format(pl(n)), 'ces', ['ses'], 'ses/ces')
def g_verbe(R):
    inf = R.choice(['chanter', 'jouer', 'manger', 'danser', 'courir', 'dormir', 'sauter', 'marcher', 'parler'] if False else ['chanter', 'jouer', 'manger', 'danser', 'courir', 'dormir', 'marcher', 'parler'])
    pl_ = R.random() < .5; S = (pl_subj(R, 'a') if pl_ else sg_subj(R, 'a'))
    right = C.form(inf, 'pre', S[1]); wrong = C.form(inf, 'pre', 'il' if pl_ else 'ils')
    return (S[0] + ' ___ ' + R.choice(['dans la cour.', 'au parc.', 'très bien.', 'tous les jours.']), right, [wrong], 'verbe')

# ---------- CE1 ----------
def g_cest(R):
    if R.random() < .5:
        return (R.choice(["Regarde, ___ mon chat !", "Dépêche-toi, ___ l’heure !", "Pour moi, ___ facile.", "Attention, ___ chaud !", "Aujourd’hui, ___ mon anniversaire.", "Bravo, ___ gagné !" if False else "Voilà, ___ prêt !", "Tu vois, ___ simple.", "Non, ___ trop loin."]), 'c’est', ['s’est'], 'cest')
    n = R.choice(NAMES_F + NAMES_M); f = n in NAMES_F; v = R.choice(['lavé', 'caché', 'levé', 'couché', 'trompé', 'promené', 'reposé'])
    return (n + ' ___ ' + v + ('e' if f else '') + '.', 's’est', ['c’est'], 'cest')
def g_mais(R):
    if R.random() < .5:
        return (R.choice(["Je veux jouer, ___ il pleut.", "Il est petit, ___ il est fort.", "Léa aime les fraises, ___ pas les cerises.", "Je suis fatigué, ___ je continue.", "Il fait beau, ___ il fait froid.", "Papa veut sortir, ___ il travaille.", "Elle court vite, ___ elle est fatiguée.", "J’aime le chocolat, ___ pas la soupe."]), 'mais', ['mes'], 'mais')
    n = nouns(R, kinds=('o', 'f', 'a')); fr = ["Range ___ {}.", "J’ai perdu ___ {}.", "Voici ___ {}.", "Où sont ___ {} ?"]
    if NOUNS[n][1] in ('a', 'h'): fr.append("Ce soir, ___ {} arrivent.")
    return (R.choice(fr).format(pl(n)), 'mes', ['mais'], 'mais')
def g_la3(R):
    r = R.random()
    if r < .35:
        n = nouns(R, g='f', cons=True, kinds=('o', 'f', 'a')); return (R.choice(["Je mange ___ {}.", "Ferme ___ {}.", "Regarde ___ {}, elle est belle.", "Léa cherche ___ {}."]).format(n), 'la', ['là', 'l’a'], 'la3')
    if r < .65: return (R.choice(["Mets ton sac ___, sur la chaise.", "Qui est ___ ? C’est moi !", "Le chat est ___, sous la table.", "Regarde ___, un oiseau !", "Reste ___, ne bouge pas.", "Viens ___, près de moi.", "Pose le livre ___."]), 'là', ['la', 'l’a'], 'la3')
    S = sg_subj(R); return (S[0] + ' ___ ' + R.choice(['vue hier.', 'cherchée partout.', 'trouvée ce matin.', 'perdue hier.', 'appelée hier soir.', 'prise sur la table.']), 'l’a', ['la', 'là'], 'la3')
def g_leur(R):
    r = R.random()
    if r < .5:
        S = pl_subj(R); n = nouns(R, kinds=('o', 'f', 'a')); p = R.random() < .5
        return (S[0] + ' ' + R.choice(['rangent', 'lavent', 'cherchent', 'prennent', 'perdent']) + ' ___ ' + n + ('s' if p and pl(n) == n + 's' else '') + '.', 'leurs' if p and pl(n) == n + 's' else 'leur', ['leur' if p and pl(n) == n + 's' else 'leurs'], 'leur')
    S = sg_subj(R); return (S[0] + ' ___ ' + R.choice(['lit une histoire.', 'donne un gâteau.', 'dit bonjour.', 'prépare un goûter.', 'parle doucement.', 'apporte un cadeau.', 'chante une chanson.']), 'leur', ['leurs'], 'leur')
def g_ma(R):
    if R.random() < .5:
        n = nouns(R, g='f', cons=True, kinds=('o', 'f', 'h', 'a')); return (R.choice(["Voici ___ {}.", "J’aime beaucoup ___ {}.", "Où est ___ {} ?", "Je range ___ {}."]).format(n), 'ma', ['m’a'], 'ma')
    S = sg_subj(R); return (S[0] + ' ___ ' + R.choice(['donné un bonbon.', 'appelé ce matin.', 'prêté son vélo.', 'suivi jusqu’à l’école.', 'aidé hier.', 'montré le chemin.', 'offert un livre.']), 'm’a', ['ma'], 'ma')

# ---------- CE2 ----------
def g_quelle(R):
    if R.random() < .5:
        return (R.choice(["Dis-moi ___ heure il est.", "Tu vois ___ jolie fleur !", "Je me demande ___ couleur elle préfère.", "Dans ___ classe es-tu ?", "Je ne sais pas ___ chanson elle aime.", "Regarde ___ belle maison !", "Dis-moi ___ saison tu préfères."]), 'quelle', ['qu’elle'], 'quelle')
    n = R.choice(NAMES_F); return (n + ' ' + R.choice(['dit ___ arrive.', 'pense ___ a raison.', 'croit ___ est partie.', 'sait ___ est gentille.', 'espère ___ viendra.', 'pense ___ a faim.', 'répond ___ est prête.']), 'qu’elle', ['quelle'], 'quelle')
def g_sa(R):
    if R.random() < .5:
        S = sg_subj(R); n = nouns(R, g='f', cons=True, kinds=('o', 'f'))
        return (S[0] + ' ' + R.choice(['range', 'lave', 'cherche', 'prend', 'perd']) + ' ___ ' + n + '.', 'sa', ['ça'], 'ca')
    return (R.choice(["Comment ___ va ?", "Tu fais ___ pour moi ?", "Regarde, ___ brille !", "Je trouve que ___ sent bon.", "Ne fais pas ___ !", "Tu aimes ___ ?", "Pourquoi ___ ?", "Oh, ___ alors !", "Je n’aime pas ___."]), 'ça', ['sa'], 'ca')
def g_peu(R):
    if R.random() < .5:
        S = sg_subj(R); return (S[0] + ' ___ ' + R.choice(['venir demain.', 'sauter très haut.', 'nous aider.', 'jouer avec nous.', 'courir vite.', 'ouvrir la porte.', 'porter ce sac.']), 'peut', ['peu'], 'peu')
    return (R.choice(["Il mange très ___.", "Tu as un ___ de temps ?", "Il y a ___ de neige.", "Elle parle très ___.", "Il reste un ___ de pain.", "Il a ___ d’amis.", "Nous avons ___ de monde.", "J’ai trop ___ dormi."]), 'peu', ['peut'], 'peu')
def g_tout(R):
    n = nouns(R, kinds=('o', 'f', 'a')); g = NOUNS[n][0]; p = R.random() < .5
    if vowel(n) and not p: return g_tout(R)
    d = det(n, g, 'def', p); first = d.split(' ')[0]
    right = ('tous' if g == 'm' else 'toutes') if p else ('tout' if g == 'm' else 'toute')
    wr = [x for x in ('tout', 'toute', 'tous', 'toutes') if x != right]
    return ('Il a ' + R.choice(['lu', 'rangé', 'lavé', 'vu', 'cherché', 'mangé']) + ' ___ ' + d + '.', right, wr, 'tout')
def g_sv_far(R):
    n1 = nouns(R, kinds=('a', 'h')); g1 = NOUNS[n1][0]; p1 = R.random() < .5; n2 = nouns(R, kinds=('o', 'a', 'h')); p2 = not p1
    a = det(n1, g1, R.choice(['def', 'p1']), p1); b = det(n2, NOUNS[n2][0], R.choice(['def', 'p1']), p2)
    sg, pl_ = R.choice([('aboie', 'aboient'), ('dort', 'dorment'), ('chante', 'chantent'), ('joue', 'jouent'), ('court', 'courent'), ('mange', 'mangent'), ('est là', 'sont là'), ('est content', 'sont contents' if g1 == 'm' else 'sont contentes')])
    if sg == 'est content': sg = 'est content' + ('e' if g1 == 'f' else '')
    right, wrong = (pl_, sg) if p1 else (sg, pl_)
    verb_r, verb_w = right.split(' ')[0], wrong.split(' ')[0]
    return (cap(a) + ' de ' + b + ' ___ ' + ' '.join(right.split(' ')[1:]) + '.' if len(right.split(' ')) > 1 else cap(a) + ' de ' + b + ' ___ ' + R.choice(['fort', 'bien', 'toujours']) + '.', verb_r, [verb_w], 'sv')
def cap(s): return s[0].upper() + s[1:]
def g_cses(R):
    r = R.random()
    if r < .3: n = R.choice(NAMES_F); return (n + ' ___ ' + R.choice(['coiffée', 'lavée', 'cachée', 'levée', 'trompée', 'promenée']) + '.', 's’est', ['c’est', 'ses', 'ces'], 'cses')
    if r < .55: S = sg_subj(R); n = nouns(R, kinds=('o', 'f')); return (S[0] + ' range ___ ' + pl(n) + '.', 'ses', ['ces', 'c’est', 's’est'], 'cses')
    if r < .8: n = nouns(R, kinds=('o', 'f', 'a')); return (R.choice(["Regarde ___ {} là-bas.", "Tu vois ___ {} ?", "Donne-moi ___ {}."]).format(pl(n)), 'ces', ['ses', 'c’est', 's’est'], 'cses')
    return (R.choice(["Dis donc, ___ vraiment bien.", "Bravo, ___ réussi !", "Tu vois, ___ facile.", "Regarde, ___ magnifique.", "Pour moi, ___ très bien."]).replace('Bravo, ___ réussi !', 'Bravo, ___ super !'), 'c’est', ['ses', 'ces', 's’est'], 'cses')

# ---------- CM1 ----------
def g_infpp(R):
    inf = R.choice(V_ER + ['acheter', 'chanter', 'jouer', 'marcher', 'danser', 'travailler']); pp = pp_of(inf); vous = C.V[inf]['pre'][4]
    vs = VO.get(inf)
    obj = det(R.choice(vs[1]), NOUNS[R.choice(vs[1])][0], 'def') if vs else ''
    n = R.choice(vs[1]) if vs else None
    obj = (det(n, NOUNS[n][0], 'def') if n else R.choice(['au parc', 'dans la cour', 'très bien', 'tous les jours']))
    S = R.choice(subjects('h', False))
    k = R.choice(['inf', 'pp', 'vous'])
    if k == 'inf': return (R.choice(["{} va ___ {}.", "{} veut ___ {}.", "{} peut ___ {}.", "{} doit ___ {}.", "{} aime ___ {}."]).format(S[0], obj), inf, [pp, vous], 'infpp')
    if k == 'pp': return ('{} a ___ {}.'.format(S[0], obj), pp, [inf, vous], 'infpp')
    return ('Vous ___ {}.'.format(obj), vous, [inf, pp], 'infpp')
def g_plutot(R):
    return (R.choice([("Je me lève ___ le samedi.", 'plus tôt', ['plutôt']), ("Je préfère ___ le chocolat.", 'plutôt', ['plus tôt']), ("Il est arrivé ___ que prévu.", 'plus tôt', ['plutôt']),
        ("Ce chien est ___ petit que grand.", 'plutôt', ['plus tôt']), ("Couche-toi ___ ce soir.", 'plus tôt', ['plutôt']), ("Veux-tu du thé ___ que du café ?", 'plutôt', ['plus tôt']),
        ("Nous partirons ___ demain.", 'plus tôt', ['plutôt']), ("Il fait ___ chaud aujourd’hui.", 'plutôt', ['plus tôt']), ("Le train est arrivé ___ que l’horaire.", 'plus tôt', ['plutôt']),
        ("Je prends ___ la route de la mer.", 'plutôt', ['plus tôt']), ("Elle se réveille ___ en été.", 'plus tôt', ['plutôt']), ("C’est ___ facile.", 'plutôt', ['plus tôt'])]) + ('plutot',))
def g_pe(R):
    inf = R.choice(['partir', 'arriver', 'tomber', 'entrer', 'sortir', 'rester', 'aller', 'venir']); pp = pp_of(inf)
    S = R.choice(subjects('h', None) + subjects('h', True)); aux = C.V['être']['pre'][C.IDX[S[1]]]
    right = pp + ('e' if S[1] in ('elle', 'elles') else '') + ('s' if S[1] in ('ils', 'elles') else '')
    wr = [x for x in (pp, pp + 'e', pp + 's', pp + 'es') if x != right]
    return (S[0] + ' ' + aux + ' ___ ' + R.choice(['hier.', 'ce matin.', 'à midi.', 'très tôt.', 'ensemble.', 'à la maison.']), right, wr, 'pe')
def g_imfu(R):
    inf = R.choice(['chanter', 'jouer', 'manger', 'danser', 'marcher', 'travailler', 'regarder', 'parler', 'habiter']); S = R.choice(subjects('h', None))
    imp = R.random() < .5
    mk = R.choice(['Autrefois,', 'Quand il était petit,'] if False else ['Autrefois,', 'Il y a longtemps,']) if imp else R.choice(['Demain,', 'Bientôt,', 'L’été prochain,', 'Dans une heure,'])
    r, w = C.form(inf, 'imp' if imp else 'fut', S[1]), C.form(inf, 'fut' if imp else 'imp', S[1])
    return (mk + ' ' + low(S[0]) + ' ___ ' + R.choice(['souvent.', 'dehors.', 'à la maison.', 'avec ses amis.'] if False else ['dehors.', 'à la maison.', 'avec des amis.', 'ensemble.']), r, [w], 'imfu')
def g_temps(R):
    return (R.choice([("Quel beau ___ aujourd’hui !", 'temps', ['tant', 'tend']), ("Je t’aime ___ !", 'tant', ['temps', 'tend']), ("Il ___ la main à son ami.", 'tend', ['tant', 'temps']),
        ("Il y a ___ de nuages.", 'tant', ['temps', 'tend']), ("Je n’ai pas le ___ de jouer.", 'temps', ['tant', 'tend']), ("Papa ___ la corde.", 'tend', ['tant', 'temps']),
        ("Il fait beau ___ !", 'temps', ['tant', 'tend']), ("Elle ___ le bras vers la branche.", 'tend', ['tant', 'temps']), ("Il mange ___ qu’il est malade.", 'tant', ['temps', 'tend']),
        ("Nous avons tout le ___ de jouer.", 'temps', ['tant', 'tend']), ("Le magicien ___ son chapeau.", 'tend', ['tant', 'temps']), ("Il y a ___ de bruit ici !", 'tant', ['temps', 'tend']),
        ("Le ___ passe vite en vacances.", 'temps', ['tant', 'tend'])]) + ('temps',))
def g_sv2(R):
    n1 = nouns(R, kinds=('h',)); g1 = NOUNS[n1][0]; p = R.random() < .5
    r = R.random()
    if r < .5:
        sg, pl_ = R.choice([('chante', 'chantent'), ('vient', 'viennent'), ('habite', 'habitent'), ('travaille', 'travaillent'), ('joue', 'jouent'), ('part', 'partent')])
        a = det(n1, g1, 'p1', p)
        return (cap(a) + ', qui ' + (pl_ if p else sg) + ' ici, ___ ' + R.choice(['souvent en retard', 'toujours contents', 'très gentils']) .replace('contents', 'contents') + '.', None, None, 'sv') if False else \
               (cap(a) + ' que tu vois ___ ' + R.choice(['à la maison', 'dans le jardin', 'au parc']) + '.', *( ('habitent', ['habite']) if p else ('habite', ['habitent']) ), 'sv')
    sg, pl_ = R.choice([('aime', 'aiment'), ('prend', 'prennent'), ('veut', 'veulent'), ('fait', 'font'), ('dit', 'disent'), ('sait', 'savent')])
    return ('Ce sont ' + det(n1, g1, 'def', True) + ' qui ___ le plus de bruit.' if False else 'Ce sont ' + det(n1, g1, 'def', True) + ' qui ___ ' + R.choice(['le plus de bruit', 'toujours la vaisselle', 'les devoirs']) + '.', pl_, [sg], 'sv')

# ---------- CM2 ----------
PA = [('cueillir', 'cueilli', 'cueillie', 'cueillis', 'cueillies', ['fleur', 'cerise', 'poire', 'pomme']), ('chanter', 'chanté', 'chantée', 'chantés', 'chantées', ['chanson']),
      ('porter', 'porté', 'portée', 'portés', 'portées', ['sac', 'panier', 'valise', 'manteau', 'chapeau', 'écharpe']), ('préparer', 'préparé', 'préparée', 'préparés', 'préparées', ['tarte', 'gâteau', 'soupe', 'repas']),
      ('prendre', 'pris', 'prise', 'pris', 'prises', ['clé', 'stylo', 'crayon', 'cartable', 'manteau']), ('perdre', 'perdu', 'perdue', 'perdus', 'perdues', ['clé', 'stylo', 'chapeau', 'cartable', 'écharpe']),
      ('trouver', 'trouvé', 'trouvée', 'trouvés', 'trouvées', ['clé', 'stylo', 'chapeau', 'livre', 'ballon']), ('écrire', 'écrit', 'écrite', 'écrits', 'écrites', ['lettre', 'histoire', 'chanson']),
      ('ouvrir', 'ouvert', 'ouverte', 'ouverts', 'ouvertes', ['porte', 'fenêtre', 'livre', 'cahier', 'valise']), ('mettre', 'mis', 'mise', 'mis', 'mises', ['robe', 'chapeau', 'manteau', 'écharpe']),
      ('voir', 'vu', 'vue', 'vus', 'vues', ['étoile', 'montagne', 'oiseau', 'bateau', 'film']), ('acheter', 'acheté', 'achetée', 'achetés', 'achetées', ['robe', 'livre', 'vélo', 'cahier']),
      ('réparer', 'réparé', 'réparée', 'réparés', 'réparées', ['vélo', 'voiture', 'porte', 'chaise']), ('construire', 'construit', 'construite', 'construits', 'construites', ['maison', 'cabane', 'bateau']),
      ('dessiner', 'dessiné', 'dessinée', 'dessinés', 'dessinées', ['maison', 'arbre', 'fleur', 'bateau']), ('perdre', 'perdu', 'perdue', 'perdus', 'perdues', ['ballon', 'jouet'])]
def g_pa(R):
    inf, m, f, mp, fp, ns = R.choice(PA); n = R.choice(ns); g = NOUNS[n][0]; S = R.choice(subjects('h', None))
    aux = C.V['avoir']['pre'][C.IDX[S[1]]]
    forms = {'m': m, 'f': f}
    if R.random() < .6:
        p = R.random() < .5
        right = (fp if g == 'f' else mp) if p else (f if g == 'f' else m)
        wr = [x for x in {m, f, mp, fp} if x != right]
        a = adj_obj(R, n, NOUNS[n][1], 2)
        d = ('Les ' + pl(n)) if p else (('L’' + n) if vowel(n) else (('Le ' if g == 'm' else 'La ') + n))
        isw = ('sont' if p else 'est')
        s = d + ' que ' + (S[0] if S[0] in FIRST else low(S[0])) + ' ' + aux + ' ___ ' + isw + ' ' + agree(a, g, p) + '.' if S[0] not in ('Il',) else None
        s = d + ' que ' + (S[0] if S[0] in FIRST else low(S[0])) + (' ' if not (S[0] in FIRST and False) else ' ') + aux + ' ___ ' + isw + ' ' + agree(a, g, p) + '.'
        return (s, right, wr, 'pa')
    d = det(n, g, R.choice(['ind', 'def']), R.random() < .3)
    return (S[0] + ' ' + aux + ' ___ ' + d + '.', m, [x for x in {f, mp, fp} if x != m], 'pa')
def g_meme(R):
    n = nouns(R, kinds=('o', 'f', 'a')); g = NOUNS[n][0]; p = R.random() < .5
    if vowel(n) and not p: return g_meme(R)
    if p: return (R.choice(["Léa et Tom ont les ___ {}.", "Ils ont les ___ {}.", "Elles ont dit les ___ {}.", "Nous avons les ___ {}."]).format(pl(n)), 'mêmes', ['même'], 'meme')
    return (R.choice(["Nous avons {} ___ {}.", "Léa et Tom ont {} ___ {}."]).format('le' if g == 'm' else 'la', n), 'même', ['mêmes'], 'meme')
def g_quelque(R):
    r = R.random()
    if r < .6:
        n = nouns(R, kinds=('o', 'f', 'a')); return (R.choice(["Il reste ___ {}.", "J’ai acheté ___ {}.", "Elle a trouvé ___ {}.", "Nous voyons ___ {}."]).format(pl(n)), 'quelques', ['quelque', 'quel que'], 'quelque')
    return (R.choice(["Je te suivrai, ___ soit ton choix.", "Mais ___ soit le temps, nous irons dehors.", "___ soit la réponse, dis-la.".replace('___ soit la', 'Dis-la, ___ soit la'), "Je viendrai, ___ soit l’heure."]), 'quel que', ['quelque', 'quelques'], 'quelque')
def g_sans(R):
    r = R.random()
    if r < .5:
        n = nouns(R, kinds=('o', 'f')); return (R.choice(["Il part ___ {}.", "Elle sort ___ {}.", "Il mange ___ {}.", "Il vient ___ {}."]).format(det(n, NOUNS[n][0], 'ind').split(' ', 1)[1] if False else n), 'sans', ['s’en', 'sens'], 'sans')
    if r < .8:
        S = sg_subj(R); return (S[0] + ' ___ ' + R.choice(['va très vite.', 'occupe tout seul.', 'sert très bien.', 'souvient bien.', 'moque.', 'fiche pas mal.'][:4]), 's’en', ['sans', 'sens'], 'sans')
    return (R.choice(["Je ne comprends pas le ___ de ce mot.", "Tu vas dans le bon ___.", "Cette rue est à ___ unique.", "Quel est le ___ de cette phrase ?"]), 'sens', ['sans', 's’en'], 'sans')
def g_ni(R):
    if R.random() < .6:
        a, b = R.sample([k for k, v in NOUNS.items() if v[1] == 'f' and v[0] == 'm' and not vowel(k)], 2)
        return ('Il ne mange ___ ' + a + ' ni ' + b + '.', 'ni', ['n’y'], 'ni')
    return (R.choice(["Je ___ vais pas.", "Léa ___ voit rien.", "Il ___ pense plus.", "Tom ___ croit pas.", "Nous ___ allons jamais."]), 'n’y', ['ni'], 'ni')
def g_dont(R):
    if R.random() < .5:
        n = nouns(R, kinds=('o', 'a')); g = NOUNS[n][0]; d = det(n, g, 'def'); return (R.choice(["Voici {} ___ je t’ai parlé.", "C’est {} ___ j’ai besoin.", "Voilà {} ___ tu rêves."]).format(d), 'dont', ['donc'], 'dont')
    return (R.choice(["Il pleut, nous restons ___ à la maison.", "Je pense, ___ je suis.", "Il est tard, ___ je rentre.", "Il a faim, ___ il mange.", "Tu es fatigué, ___ repose-toi."]), 'donc', ['dont'], 'dont')
def g_as(R):
    r = R.random()
    if r < .4: return ('Tu ___ ' + R.choice(['un beau dessin.', 'gagné la partie.', 'raison.', 'trouvé ta clé.', 'de la chance.', 'oublié ton sac.']), 'as', ['a', 'à'], 'as')
    if r < .7: S = sg_subj(R); return (S[0] + ' ___ ' + R.choice(['un vélo neuf.', 'gagné la partie.', 'raison.', 'trouvé la clé.', 'de la chance.']), 'a', ['as', 'à'], 'as')
    S = sg_subj(R); return (R.choice(["Il pense ___ toi.", "Nous allons ___ la plage.", "Elle parle ___ sa sœur.", "Je donne un jouet ___ Léa.", "Tu penses ___ moi."]), 'à', ['a', 'as'], 'as')
def g_es(R):
    r = R.random()
    if r < .35: return ('Tu ___ ' + R.choice(['très gentil.', 'en retard.', 'mon ami.', 'content ?', 'là.']), 'es', ['est', 'et'], 'es')
    if r < .7: S = sg_subj(R); return (S[0] + ' ___ ' + R.choice(['très gentil.' if S[2] == 'm' else 'très gentille.', 'en retard.', 'là.', 'prêt.' if S[2] == 'm' else 'prête.']), 'est', ['es', 'et'], 'es')
    a, b = R.sample(NAMES_F + NAMES_M, 2); return (a + ' ___ ' + b + ' ' + R.choice(['jouent.', 'dansent.', 'chantent.', 'arrivent.']), 'et', ['es', 'est'], 'es')
def g_sv3(R):
    r = R.random()
    if r < .35:
        n = R.choice(['Mes amis', 'Mes cousins', 'Léa et Tom', 'Paul et Clara']); return (n + ' et moi ___ ' + R.choice(['partis.', 'contents.', 'en retard.', 'amis.']), 'sommes', ['sont', 'êtes'], 'sv')
    if r < .6: return (R.choice(["Toi et moi ___ amis.", "Léa et toi ___ invités.", "Ton frère et toi ___ en retard.", "Marie et toi ___ prêts."]).replace('invités', 'invités'), None, None, 'sv') if False else (R.choice([("Toi et moi ___ amis.", 'sommes', ['sont', 'êtes']), ("Léa et toi ___ invités.", 'êtes', ['sont', 'sommes']), ("Ton frère et toi ___ en retard.", 'êtes', ['sont', 'sommes']), ("Marie et toi ___ prêts.", 'êtes', ['sont', 'sommes']), ("Paul et moi ___ prêts.", 'sommes', ['sont', 'êtes'])]) [0:1] + (None,)) if False else None
    S = pl_subj(R); return (S[0] + ' et ' + R.choice(['leurs parents', 'leurs amis', 'leurs voisins']) + ' ___ ' + R.choice(['arrivés.', 'là.', 'contents.']), 'sont', ['est', 'sommes'], 'sv')


# ---------- versions corrigées (remplacent les premières) ----------
A_PLACES = ['l’école', 'la plage', 'la piscine', 'la maison', 'la campagne', 'la ferme', 'la gare', 'la bibliothèque', 'la montagne', 'l’hôpital', 'la mer', 'la fête']
def g_aa(R):
    S = sg_subj(R)
    if R.random() < .5:
        n = nouns(R, kinds=('a', 'o', 'f')); g = NOUNS[n][0]
        return (S[0] + ' ___ ' + det(n, g, 'ind') + '.', 'a', ['à'], 'a/à')
    return (S[0] + ' ' + R.choice(['va', 'arrive', 'pense', 'reste', 'travaille']) + ' ___ ' + R.choice(A_PLACES) + '.', 'à', ['a'], 'a/à')
def g_verbe(R):
    inf = R.choice(['chanter', 'jouer', 'manger', 'danser', 'courir', 'dormir', 'marcher', 'parler'])
    pl_ = R.random() < .5; S = (pl_subj(R, 'h') if pl_ else sg_subj(R, 'h'))
    right = C.form(inf, 'pre', S[1]); wrong = C.form(inf, 'pre', 'il' if pl_ else 'ils')
    return (S[0] + ' ___ ' + R.choice(['dans la cour.', 'au parc.', 'très bien.', 'tous les jours.']), right, [wrong], 'verbe')
TOUT_F = ['gâteau', 'pain', 'fromage', 'soupe', 'tarte', 'glace', 'pomme', 'poire', 'cerise', 'carotte', 'banane', 'bonbon']
TOUT_L = ['livre', 'journal', 'cahier', 'histoire', 'lettre']
def g_tout(R):
    foods = R.random() < .6; n = R.choice(TOUT_F if foods else TOUT_L); g = NOUNS[n][0]; p = R.random() < .5
    if vowel(n) and not p: return None
    d = det(n, g, 'def', p)
    right = ('tous' if g == 'm' else 'toutes') if p else ('tout' if g == 'm' else 'toute')
    wr = [x for x in ('tout', 'toute', 'tous', 'toutes') if x != right]
    return ('Il a ' + R.choice(['mangé', 'acheté', 'préparé'] if foods else ['lu', 'rangé', 'trouvé']) + ' ___ ' + d.replace('l’', 'l’') + '.', right, wr, 'tout')
N1 = ['chat', 'chien', 'lapin', 'cheval', 'oiseau', 'garçon', 'fille', 'voisin', 'voisine', 'cousin', 'cousine', 'ami', 'amie', 'élève', 'maître', 'maîtresse', 'poule', 'vache', 'canard']
N2 = [('de la maison', False), ('du jardin', False), ('de la ferme', False), ('de l’école', False), ('de la classe', False), ('du village', False),
      ('des voisins', True), ('des enfants', True), ('des élèves', True), ('de mes amis', True), ('de mes cousins', True), ('de ma sœur', False), ('de mon frère', False)]
SVP = [('aboie', 'aboient', 'fort'), ('dort', 'dorment', 'bien'), ('chante', 'chantent', 'joliment'), ('joue', 'jouent', 'dehors'), ('court', 'courent', 'vite'),
       ('mange', 'mangent', 'beaucoup'), ('est', 'sont', 'là'), ('travaille', 'travaillent', 'beaucoup'), ('arrive', 'arrivent', 'demain')]
def g_sv_far(R):
    n1 = R.choice(N1); g1 = NOUNS[n1][0]; p1 = R.random() < .5
    c2 = [x for x in N2 if x[1] != p1]; b = R.choice(c2)[0]
    sg, pl_, cpl = R.choice(SVP)
    if n1 in ('chat', 'chien', 'lapin', 'cheval', 'oiseau', 'poule', 'vache', 'canard') and sg in ('travaille', 'chante') : sg, pl_, cpl = 'dort', 'dorment', 'bien'
    if sg == 'aboie' and n1 != 'chien': n1, g1 = 'chien', 'm'
    if sg == 'est' : cpl = 'là'
    a = det(n1, g1, 'def', p1)
    return (cap(a) + ' ' + b + ' ___ ' + cpl + '.', pl_ if p1 else sg, [sg if p1 else pl_], 'sv')
INF_C = {'chanter': 'une chanson', 'jouer': 'au ballon', 'marcher': 'dans la forêt', 'danser': 'dans la cour', 'travailler': 'à l’école'}
def g_infpp(R):
    inf = R.choice(V_ER + ['acheter', 'chanter', 'jouer', 'marcher', 'danser', 'travailler']); pp = pp_of(inf); vous = C.V[inf]['pre'][4]
    if inf in INF_C: obj = INF_C[inf]
    else:
        n = R.choice(VO[inf][1]); obj = det(n, NOUNS[n][0], 'def')
    S = R.choice(subjects('h', False)); k = R.choice(['inf', 'pp', 'vous'])
    if k == 'inf': return (R.choice(["{} va ___ {}.", "{} veut ___ {}.", "{} peut ___ {}.", "{} doit ___ {}.", "{} aime ___ {}."]).format(S[0], obj), inf, [pp, vous], 'infpp')
    if k == 'pp': return ('{} a ___ {}.'.format(S[0], obj), pp, [inf, vous], 'infpp')
    return ('Vous ___ {}.'.format(obj), vous, [inf, pp], 'infpp')
SV2P = [('aiment', 'aime', 'la musique'), ('prennent', 'prend', 'le bus'), ('font', 'fait', 'la vaisselle'), ('savent', 'sait', 'nager'), ('veulent', 'veut', 'jouer dehors'), ('ont', 'a', 'une idée')]
def g_sv2(R):
    n1 = R.choice(['garçon', 'fille', 'voisin', 'voisine', 'cousin', 'cousine', 'ami', 'amie', 'élève', 'frère', 'sœur']); g1 = NOUNS[n1][0]; p = R.random() < .5
    if R.random() < .5:
        sg, pl_ = R.choice([('habite', 'habitent'), ('travaille', 'travaillent'), ('joue', 'jouent'), ('arrive', 'arrivent')])
        return (cap(det(n1, g1, 'def', p)) + ' que tu vois là ___ ' + R.choice(['près d’ici', 'dans ce village', 'à côté']) + '.', pl_ if p else sg, [sg if p else pl_], 'sv')
    vp, vs, c = R.choice(SV2P)
    return ('Ce sont ' + det(n1, g1, 'def', True) + ' qui ___ ' + c + '.', vp, [vs], 'sv')
SANS_L = ["Il part ___ manteau.", "Elle sort ___ parapluie.", "Il boit son café ___ sucre.", "Il mange ___ fourchette.", "Elle part ___ rien dire.", "Il répond ___ réfléchir.",
          "Je vais au lit ___ lumière.", "Il vient ___ ses amis.", "Tu viens ___ moi ?", "Elle chante ___ musique.", "Il lit ___ lunettes.", "Nous partons ___ bruit."]
def g_sans(R):
    r = R.random()
    if r < .45: return (R.choice(SANS_L), 'sans', ['s’en', 'sens'], 'sans')
    if r < .8:
        S = sg_subj(R); return (S[0] + ' ___ ' + R.choice(['va très vite.', 'occupe tout seul.', 'sert très bien.', 'souvient bien.']), 's’en', ['sans', 'sens'], 'sans')
    return (R.choice(["Je ne comprends pas le ___ de ce mot.", "Tu vas dans le bon ___.", "Quel est le ___ de cette phrase ?", "Cette rue est à ___ unique.", "Je cherche le ___ de ce mot."]), 'sens', ['sans', 's’en'], 'sans')
SV3 = [("Toi et moi ___ amis.", 'sommes', ['sont', 'êtes']), ("Léa et toi ___ invités.", 'êtes', ['sont', 'sommes']), ("Ton frère et toi ___ en retard.", 'êtes', ['sont', 'sommes']),
       ("Marie et toi ___ prêts.", 'êtes', ['sont', 'sommes']), ("Paul et moi ___ prêts.", 'sommes', ['sont', 'êtes']), ("Ma sœur et moi ___ contents.", 'sommes', ['sont', 'êtes'])]
def g_sv3(R):
    r = R.random()
    if r < .35:
        n = R.choice(['Mes amis', 'Mes cousins', 'Léa et Tom', 'Paul et Clara', 'Mes frères']); return (n + ' et moi ___ ' + R.choice(['partis.', 'contents.', 'en retard.', 'amis.']), 'sommes', ['sont', 'êtes'], 'sv')
    if r < .6: a, b, c = R.choice(SV3); return (a, b, c, 'sv')
    S = pl_subj(R); return (S[0] + ' et ' + R.choice(['leurs parents', 'leurs amis', 'leurs voisins']) + ' ___ ' + R.choice(['arrivés.', 'là.', 'contents.']), 'sont', ['est', 'sommes'], 'sv')


# ---------- corrections après relecture ----------
BODY = [('mains', ['lave', 'lève', 'secoue', 'tend']), ('pieds', ['lave', 'essuie', 'secoue']), ('dents', ['brosse', 'lave']), ('cheveux', ['peigne', 'brosse', 'lave']), ('yeux', ['ferme', 'frotte'])]
def g_sesces(R):
    if R.random() < .5:
        S = sg_subj(R); n, vs = R.choice(BODY)
        return (S[0] + ' ' + R.choice(vs) + ' ___ ' + n + '.', 'ses', ['ces'], 'ses/ces')
    n = nouns(R, kinds=('o', 'a', 'f')); return (R.choice(["Regarde ___ {} là-bas !", "Tu vois ___ {} là-bas ?", "Donne-moi ___ {}-là.", "Je veux ___ {}-ci."]).format(pl(n)), 'ces', ['ses'], 'ses/ces')
def g_cses(R):
    r = R.random()
    if r < .3: n = R.choice(NAMES_F); return (n + ' ___ ' + R.choice(['coiffée', 'lavée', 'cachée', 'levée', 'trompée', 'promenée']) + '.', 's’est', ['c’est', 'ses', 'ces'], 'cses')
    if r < .55: S = sg_subj(R); n, vs = R.choice(BODY); return (S[0] + ' ' + R.choice(vs) + ' ___ ' + n + '.', 'ses', ['ces', 'c’est', 's’est'], 'cses')
    if r < .8: n = nouns(R, kinds=('o', 'a', 'f')); return (R.choice(["Regarde ___ {} là-bas.", "Tu vois ___ {} là-bas ?", "Donne-moi ___ {}-là."]).format(pl(n)), 'ces', ['ses', 'c’est', 's’est'], 'cses')
    return (R.choice(["Dis donc, ___ vraiment bien.", "Bravo, ___ super !", "Tu vois, ___ facile.", "Regarde, ___ magnifique.", "Pour moi, ___ très bien."]), 'c’est', ['ses', 'ces', 's’est'], 'cses')
OU_FOODS = ['pain', 'fromage', 'gâteau', 'riz', 'poisson', 'jambon', 'lait', 'beurre', 'miel', 'chocolat', 'jus', 'yaourt']
def g_ouou(R):
    if R.random() < .55:
        a, b = R.sample(OU_FOODS, 2)
        return (R.choice(["Tu veux du {} ___ du {} ?", "Il mange du {} ___ du {}.", "Papa achète du {} ___ du {}."]).format(a, b), 'ou', ['où'], 'ou/où')
    return (R.choice(["Dis-moi ___ tu habites.", "Je sais ___ elle est.", "Voici la ville ___ je suis né.", "Je ne sais pas ___ il est.", "Demande-lui ___ il va.", "Dis-moi ___ tu vas.", "Voici l’école ___ je travaille.", "Regarde ___ est le chat."]), 'où', ['ou'], 'ou/où')
def g_sonsont(R):
    if R.random() < .5:
        S = pl_subj(R, 'a'); a = adj_for(R, 'a' if S[4] == 'a' else 'h', 0)
        return (S[0] + ' ___ ' + agree(a, S[2], True) + '.', 'sont', ['son'], 'son/sont')
    S = sg_subj(R); n = nouns(R, g='m', kinds=('o', 'f'))
    return (S[0] + ' ' + R.choice(['range', 'lave', 'cherche', 'porte', 'trouve']) + ' ___ ' + n + '.', 'son', ['sont'], 'son/sont')
def g_unune(R):
    n = nouns(R, kinds=('a', 'o', 'f', 'h')); g = NOUNS[n][0]
    return (R.choice(["J’ai ___ {}.", "Il y a ___ {} ici.", "Je vois ___ {}.", "Elle a ___ {}.", "Tom cherche ___ {}.", "Papa achète ___ {}."]).format(n), 'un' if g == 'm' else 'une', ['une' if g == 'm' else 'un'], 'un/une')
def g_lela(R):
    n = nouns(R, cons=True, kinds=('a', 'o', 'f')); g = NOUNS[n][0]
    return (R.choice(["Je vois ___ {}.", "Où est ___ {} ?", "Tu aimes ___ {} ?", "Regarde ___ {} !", "Léa cherche ___ {}."]).format(n), 'le' if g == 'm' else 'la', ['la' if g == 'm' else 'le'], 'le/la')
def g_la3(R):
    r = R.random()
    if r < .35:
        n = nouns(R, g='f', cons=True, kinds=('o', 'f', 'a')); return (R.choice(["Regarde ___ {}, elle est belle.", "Où est ___ {} ?", "Je vois ___ {}.", "Léa cherche ___ {}."]).format(n), 'la', ['là', 'l’a'], 'la3')
    if r < .65: return (R.choice(["Mets ton sac ___, sur la chaise.", "Qui est ___ ? C’est moi !", "Le chat est ___, sous la table.", "Regarde ___, un oiseau !", "Reste ___, ne bouge pas.", "Viens ___, près de moi.", "Pose le livre ___."]), 'là', ['la', 'l’a'], 'la3')
    S = sg_subj(R); return (S[0] + ' ___ ' + R.choice(['vue hier.', 'cherchée partout.', 'trouvée ce matin.', 'perdue hier.', 'appelée hier soir.', 'prise sur la table.']), 'l’a', ['la', 'là'], 'la3')
def g_cese(R):
    if R.random() < .5:
        S = sg_subj(R, 'a'); return (S[0] + ' ___ ' + R.choice(['lave', 'cache', 'peigne', 'lève', 'couche', 'repose', 'promène']) + '.', 'se', ['ce'], 'ce/se')
    n = nouns(R, g='m', cons=True, kinds=('o', 'f', 'a')); return (R.choice(["Regarde ___ {} !", "Tu vois ___ {} ?", "J’aime ___ {}.", "Où est ___ {} ?"]).format(n), 'ce', ['se'], 'ce/se')
def g_pe(R):
    inf = R.choice(['partir', 'arriver', 'tomber', 'entrer', 'sortir', 'rester', 'aller', 'venir']); pp = pp_of(inf)
    S = R.choice(subjects('h', None) + subjects('h', True)); aux = C.V['être']['pre'][C.IDX[S[1]]]
    right = pp + ('e' if S[1] in ('elle', 'elles') else '') + ('s' if S[1] in ('ils', 'elles') else '')
    wr = [x for x in (pp, pp + 'e', pp + 's', pp + 'es') if x != right]
    end = ['hier.', 'ce matin.', 'à midi.', 'très tôt.', 'à la maison.'] + (['ensemble.'] if S[3] else [])
    return (S[0] + ' ' + aux + ' ___ ' + R.choice(end), right, wr, 'pe')

GEN_MJU = {
 'cp': [g_unune, g_lela, g_ilelle, g_etest, g_aa, g_onont, g_sonsont, g_cese, g_ouou, g_sesces, g_verbe],
 'ce1': [g_cest, g_mais, g_la3, g_leur, g_ma, g_etest, g_aa, g_onont, g_sonsont, g_ouou, g_verbe],
 'ce2': [g_quelle, g_sa, g_peu, g_tout, g_sv_far, g_cses],
 'cm1': [g_infpp, g_plutot, g_pe, g_imfu, g_temps, g_sv2],
 'cm2': [g_pa, g_meme, g_quelque, g_sans, g_ni, g_dont, g_as, g_es, g_sv3],
}

def gen_mju(R, c, n):
    out, seen, tries = [], set(), 0
    fs = GEN_MJU[c]
    while len(out) < n and tries < n * 80:
        tries += 1
        f = fs[len(out) % len(fs)] if R.random() < .7 else R.choice(fs)
        try: it = f(R)
        except Exception: continue
        if not it or it[1] is None: continue
        if len(it) == 5: it = it[:3] + (it[4],)
        s, r, w, k = it
        if '___' not in s or r in w or len(set(w)) != len(w) or s in seen: continue
        seen.add(s); out.append({'s': s, 'r': r, 'w': w, 'k': k})
    return out
