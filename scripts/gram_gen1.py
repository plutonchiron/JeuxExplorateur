"""Générateurs d'exercices (phrase en ordre, nature, sujet/verbe, accords) à partir de gram_vocab.py.
Chaque phrase est construite mot à mot avec son rôle (déterminant, nom, verbe…) : l'exercice est donc juste par construction.
Les phrases à deux propositions viennent de modèles écrits à la main (sens naturel garanti)."""
import random
import gram_conj as C
from gram_vocab import *

MARK = {
 'pre': ['Chaque matin,', 'Le soir,', 'Le samedi,', 'En hiver,', 'Le dimanche,', 'Chaque jour,', 'Tous les jours,', 'Au printemps,'],
 'pc': ['Hier,', 'Hier soir,', 'La semaine dernière,', 'Ce matin,', 'Samedi dernier,'],
 'fut': ['Demain,', 'Samedi prochain,', 'L’an prochain,', 'Dans une semaine,', 'Ce soir,'],
 'imp': ['Autrefois,'],
}
PRON = {'il': 'Il', 'elle': 'Elle', 'ils': 'Ils', 'elles': 'Elles', 'nous': 'Nous', 'vous': 'Vous', 'tu': 'Tu'}
LOWER_OK = set(['Il', 'Elle', 'Ils', 'Elles', 'Nous', 'Vous', 'Tu'])
ATTR_V = {'sembler': ['semble', 'sembles', 'semble', 'semblons', 'semblez', 'semblent'], 'paraître': ['parais', 'parais', 'paraît', 'paraissons', 'paraissez', 'paraissent'],
          'devenir': ['deviens', 'deviens', 'devient', 'devenons', 'devenez', 'deviennent'], 'rester': ['reste', 'restes', 'reste', 'restons', 'restez', 'restent']}
SPREP = [('sur', {'table': 'f', 'chaise': 'f', 'toit': 'm', 'lit': 'm'}), ('sous', {'table': 'f', 'lit': 'm', 'chaise': 'f', 'arbre': 'm'}),
         ('devant', {'maison': 'f', 'porte': 'f', 'école': 'f', 'arbre': 'm', 'voiture': 'f'}), ('derrière', {'maison': 'f', 'porte': 'f', 'arbre': 'm', 'voiture': 'f', 'école': 'f'})]
SPREP_V = ['dormir', 'rester', 'jouer', 'courir']
OBJPRON_V = ['manger', 'lire', 'dessiner', 'regarder', 'ranger', 'laver', 'prendre', 'trouver', 'perdre', 'chercher', 'préparer', 'réparer', 'construire', 'voir', 'donner']

def tok(text, role): return [(w, role) for w in text.split(' ')]

def lower_first(w): return w if (w in FIRST) else w[0].lower() + w[1:]

def np_tokens(n, kind='def', plural=False, adj=None, g=None):
    g = g or NOUNS[n][0]
    if adj and adj[6] and det(n, g, kind, plural).startswith('l’'): kind = 'ind'      # pas de « grosse l’écharpe » : « une grosse écharpe »
    d = det(n, g, kind, plural)
    if adj and adj[6] and plural and kind == 'ind': d = 'de ' + pl(n)                 # « de jolies chansons », pas « des jolies chansons »
    out = [('l’' + n, 'dn')] if d.startswith('l’') else [(d.split(' ')[0], 'd'), (d.split(' ')[1], 'n')]
    if adj:
        a = agree(adj, g, plural)
        if adj[6]: out.insert(len(out) - 1, (a, 'a'))
        else: out.append((a, 'a'))
    return out

class Cl:
    def __init__(self): self.t = []; self.g = {}
    def add(self, name, toks):
        if name: self.g[name] = list(range(len(self.t), len(self.t) + len(toks)))
        self.t += toks

def finish(cl):
    """Majuscule au premier mot ; le sujet passe en minuscule après un repère de temps (sauf prénoms)."""
    ws = [w for w, r in cl.t]
    s0 = cl.g['sujet'][0]
    if s0 > 0: ws[s0] = lower_first(ws[s0])
    ws[0] = ws[0][0].upper() + ws[0][1:]
    cl.t = [(w, r) for w, (_, r) in zip(ws, cl.t)]
    return cl

def text_of(cl): return ' '.join(w for w, r in cl.t) + '.'

def pick_subject(R, level, kind, frame, pron):
    if pron:
        pool = ['il', 'elle', 'ils', 'elles'] + (['nous', 'vous', 'tu'] if (frame != 'attr' and level >= 2) else [])
        p = R.choice(pool)
        return (PRON[p], p, 'f' if p in ('elle', 'elles') else 'm', p in ('ils', 'elles', 'nous', 'vous'), 'h')
    return R.choice(subjects(kind, None))

def make_clause(R, level, tense='pre', frame=None, marker=None, pron=False):
    """level : 0 CP, 1 CE1, 2 CE2, 3 CM1, 4 CM2."""
    cl = Cl()
    if frame is None:
        frame = R.choice(['obj', 'obj', 'lieu', 'adv', 'attr', 'obj+lieu', 'prep'] if level >= 1 else ['obj', 'lieu', 'attr', 'adv'])
    if frame in ('obj', 'obj+lieu'): inf = R.choice(list(VO)); sk, objs = VO[inf]
    elif frame == 'objpron': inf = R.choice(OBJPRON_V); sk, objs = VO[inf]
    elif frame == 'lieu': inf = R.choice(list(VL)); sk, objs = VL[inf]
    elif frame == 'adv': inf = R.choice(ADV_VERBS); sk = 'h'
    elif frame == 'prep': inf = R.choice(['dormir', 'rester', 'jouer']) if False else R.choice(SPREP_V); sk = 'a'
    else: inf = None; sk = 'h'
    S = pick_subject(R, level, 'a' if sk == 'a' else 'h', frame, pron)
    if frame == 'objpron': tense = 'pre'
    if marker: cl.add('temps', tok(marker, 'm'))
    cl.add('sujet', [(S[0], 'p')] if pron else subj_tokens(S))
    pers = S[1]
    if frame == 'attr':
        v = 'être'
        if level >= 4 and tense == 'pre' and pers in ('il', 'elle', 'ils', 'elles') and R.random() < .5: v = R.choice(list(ATTR_V))
        if v == 'être': vt = tok(C.form('être', tense, pers), 'v')
        else: vt = tok(ATTR_V[v][C.IDX[pers]], 'v')
        cl.add('verbe', vt)
        if level >= 3 and R.random() < .3: cl.add(None, [('très', 'adv')])
        a = adj_for(R, 'a' if S[4] == 'a' else 'h', level)
        cl.add('attribut', [(agree(a, S[2], S[3]), 'a')])
        return cl, S
    if frame == 'objpron':
        n = R.choice(objs); g = NOUNS[n][0]; plural_o = R.random() < .3
        cl.add(None, [('les' if plural_o else ('le' if g == 'm' else 'la'), 'p')])
        cl.add('verbe', tok(C.form(inf, 'pre', pers), 'v'))
        return cl, S
    cl.add('verbe', tok(C.form(inf, tense, pers), 'v'))
    if frame in ('obj', 'obj+lieu'):
        n = R.choice(objs); g, k = NOUNS[n]
        plural_o = R.random() < .25
        dk = R.choice(['def', 'ind', 'ind', 'p3'])
        if dk == 'p3' and (S[3] or pron): dk = 'ind'
        adj = adj_obj(R, n, k, level) if (level >= 1 and R.random() < .35) else None
        cl.add('cod', np_tokens(n, dk, plural_o, adj))
    if frame in ('lieu', 'obj+lieu'):
        pn = R.choice(objs if frame == 'lieu' else GEN_PLACES)
        words = place(pn).split(' ')
        roles = ['prep'] + [('dn' if w.startswith('l’') else 'n' if w == pn else 'd') for w in words[1:]]
        cl.add('lieu', list(zip(words, roles)))
    if frame == 'prep':
        p, d = R.choice(SPREP); pn = R.choice(list(d))
        if inf == 'courir' and p in ('sur', 'sous'): p, d = R.choice([x for x in SPREP if x[0] in ('devant', 'derrière')]); pn = R.choice(list(d))
        cl.add('lieu', [(p, 'prep')] + np_tokens(pn, 'def', False, None, d[pn]))
    if frame == 'adv':
        opts = [a for a in ADV_OF[inf] if not (tense == 'pc' and a in ('bien', 'beaucoup'))]     # « a beaucoup chanté », pas « a chanté beaucoup »
        cl.add('adv', [(R.choice(opts), 'adv')])
    return cl, S

def sentence(R, level, tense=None, marker_p=.55, **kw):
    tense = tense or R.choice(['pre'] if level <= 1 else ['pre', 'pre', 'pc', 'fut'] if level == 2 else ['pre', 'pc', 'fut', 'imp'])
    mk = R.choice(MARK[tense]) if (level >= 1 and R.random() < marker_p) else None
    return finish(make_clause(R, level, tense, marker=mk, **kw)[0])

# ---------- modèles de phrases à deux propositions (écrits à la main) ----------
SUBJ_SG = ['Léa', 'Tom', 'Papa', 'Maman', 'Hugo', 'Clara', 'Mon frère', 'Ma sœur', 'Le garçon', 'La fille', 'Mon ami', 'La voisine']
SUBJ_PL = ['Les enfants', 'Mes amis', 'Les élèves', 'Les filles', 'Les garçons', 'Mes cousins', 'Les voisins']
T3 = [  # (singulier, pluriel) ; niveau CM1
 ("{S} prend un parapluie parce qu’il pleut.", "{S} prennent un parapluie parce qu’il pleut."),
 ("{S} reste à la maison quand il pleut.", "{S} restent à la maison quand il pleut."),
 ("{S} met son manteau parce qu’il fait froid.", "{S} mettent un manteau parce qu’il fait froid."),
 ("{S} range la chambre avant de jouer dehors.", "{S} rangent la chambre avant de jouer dehors."),
 ("{S} mange une glace quand il fait chaud.", "{S} mangent une glace quand il fait chaud."),
 ("{S} apprend sa leçon pour réussir le contrôle.", "{S} apprennent leur leçon pour réussir le contrôle."),
 ("{S} lit une histoire avant de s’endormir.", "{S} lisent une histoire avant de s’endormir."),
 ("{S} arrose les fleurs si le temps est sec.", "{S} arrosent les fleurs si le temps est sec."),
 ("{S} joue dehors dès que la cloche sonne.", "{S} jouent dehors dès que la cloche sonne."),
 ("{S} dessine pendant que la maîtresse lit une histoire.", "{S} dessinent pendant que la maîtresse lit une histoire."),
 ("{S} finit le travail puis va jouer au parc.", "{S} finissent le travail puis vont jouer au parc."),
 ("{S} rentre à la maison car la nuit tombe.", "{S} rentrent à la maison car la nuit tombe."),
 ("{S} se lave les mains avant de manger.", "{S} se lavent les mains avant de manger."),
 ("{S} attend le bus devant l’école depuis dix minutes.", "{S} attendent le bus devant l’école depuis dix minutes."),
 ("{S} ouvre la fenêtre parce qu’il fait trop chaud.", "{S} ouvrent la fenêtre parce qu’il fait trop chaud."),
 ("{S} donne du pain aux canards quand la classe va au parc.", "{S} donnent du pain aux canards quand la classe va au parc."),
 ("{S} cherche ses clés partout mais ne les trouve pas.", "{S} cherchent leurs clés partout mais ne les trouvent pas."),
 ("{S} écoute la radio pendant que le repas cuit.", "{S} écoutent la radio pendant que le repas cuit."),
 ("{S} prépare un gâteau pour fêter un anniversaire.", "{S} préparent un gâteau pour fêter un anniversaire."),
 ("{S} traverse la rue quand le feu est vert.", "{S} traversent la rue quand le feu est vert."),
 ("{S} regarde les étoiles quand la nuit est claire.", "{S} regardent les étoiles quand la nuit est claire."),
 ("{S} range les jouets puis ferme la porte.", "{S} rangent les jouets puis ferment la porte."),
 ("{S} marche lentement car la route est glissante.", "{S} marchent lentement car la route est glissante."),
 ("{S} boit un verre d’eau parce qu’il fait très chaud.", "{S} boivent un verre d’eau parce qu’il fait très chaud."),
 ("{S} met la table pendant que le repas cuit.", "{S} mettent la table pendant que le repas cuit."),
]
T4 = [  # niveau CM2
 ("{S} a rangé la chambre pendant que la pluie tombait.", "{S} ont rangé la chambre pendant que la pluie tombait."),
 ("{S} a pris un parapluie parce qu’il pleuvait.", "{S} ont pris un parapluie parce qu’il pleuvait."),
 ("{S} lira un livre dès que les devoirs seront finis.", "{S} liront un livre dès que les devoirs seront finis."),
 ("{S} partira en vacances lorsque l’école sera fermée.", "{S} partiront en vacances lorsque l’école sera fermée."),
 ("Quand il pleuvait, {S} restait à la maison pour lire.", "Quand il pleuvait, {S} restaient à la maison pour lire."),
 ("Si le temps est beau, {S} ira au parc avec un ballon.", "Si le temps est beau, {S} iront au parc avec un ballon."),
 ("Lorsque la nuit tombait, {S} allumait une petite lampe.", "Lorsque la nuit tombait, {S} allumaient une petite lampe."),
 ("Pendant que le repas cuisait, {S} mettait la table.", "Pendant que le repas cuisait, {S} mettaient la table."),
 ("Bien que le ciel soit gris, {S} part se promener au bord du lac.", "Bien que le ciel soit gris, {S} partent se promener au bord du lac."),
 ("Après le déjeuner, {S} a lavé la vaisselle sans rien casser.", "Après le déjeuner, {S} ont lavé la vaisselle sans rien casser."),
 ("{S} apprend ses leçons tous les soirs afin de réussir.", "{S} apprennent leurs leçons tous les soirs afin de réussir."),
 ("Comme il faisait froid, {S} a mis un gros manteau.", "Comme il faisait froid, {S} ont mis un gros manteau."),
 ("{S} a trouvé la clé que la maîtresse avait perdue.", "{S} ont trouvé la clé que la maîtresse avait perdue."),
 ("{S} regarde le film que nous avons choisi hier.", "{S} regardent le film que nous avons choisi hier."),
 ("{S} lisait un livre quand le téléphone a sonné.", "{S} lisaient un livre quand le téléphone a sonné."),
 ("{S} dessinait un bateau pendant que le soleil se couchait.", "{S} dessinaient un bateau pendant que le soleil se couchait."),
 ("Puisque la route était fermée, {S} a pris un autre chemin.", "Puisque la route était fermée, {S} ont pris un autre chemin."),
 ("Avant de partir, {S} ferme toutes les fenêtres de la maison.", "Avant de partir, {S} ferment toutes les fenêtres de la maison."),
 ("{S} range les jouets que les enfants ont laissés dans le jardin.", "{S} rangent les jouets que les enfants ont laissés dans le jardin."),
 ("Quand le printemps arrive, {S} plante des fleurs dans le jardin.", "Quand le printemps arrive, {S} plantent des fleurs dans le jardin."),
 ("{S} écrit une longue lettre à une amie qui habite à la campagne.", "{S} écrivent une longue lettre à une amie qui habite à la campagne."),
 ("Malgré la fatigue, {S} continue de courir jusqu’à la ligne d’arrivée.", "Malgré la fatigue, {S} continuent de courir jusqu’à la ligne d’arrivée."),
 ("{S} prépare une surprise pour la fête qui aura lieu demain.", "{S} préparent une surprise pour la fête qui aura lieu demain."),
 ("Grâce à une bonne préparation, {S} a réussi son exposé.", "Grâce à une bonne préparation, {S} ont réussi leur exposé."),
 ("{S} a perdu le livre que la maîtresse avait prêté.", "{S} ont perdu le livre que la maîtresse avait prêté."),
]
# conjonctions de coordination : <mot> est la conjonction visée
TC = [
 ("{S} aime le chocolat <mais> déteste la soupe.", "{S} aiment le chocolat <mais> détestent la soupe."),
 ("{S} ouvre la porte <et> entre dans la salle.", "{S} ouvrent la porte <et> entrent dans la salle."),
 ("{S} veut du thé <ou> du café.", "{S} veulent du thé <ou> du café."),
 ("{S} reste à la maison <car> il pleut.", "{S} restent à la maison <car> il pleut."),
 ("{S} a faim <donc> mange un fruit.", "{S} ont faim <donc> mangent un fruit."),
 ("{S} sourit <quand> la maîtresse arrive.", "{S} sourient <quand> la maîtresse arrive."),
 ("{S} chante <pendant que> la classe écoute.", "{S} chantent <pendant que> la classe écoute."),
 ("{S} sort <parce que> le soleil brille.", "{S} sortent <parce que> le soleil brille."),
 ("{S} travaille <puisque> la classe commence.", "{S} travaillent <puisque> la classe commence."),
 ("{S} court vite <mais> arrive en retard.", "{S} courent vite <mais> arrivent en retard."),
 ("{S} prend le bus <ou> va à pied.", "{S} prennent le bus <ou> vont à pied."),
 ("{S} dort <car> la journée a été longue.", "{S} dorment <car> la journée a été longue."),
]
TREL = [  # pronoms relatifs : <qui>, <que>, <où>
 ("Le chat <qui> dort est noir.", 'qui'), ("Voici le livre <que> j’ai lu.", 'que'), ("La maison <où> j’habite est vieille.", 'où'),
 ("L’enfant <qui> chante est mon frère.", 'qui'), ("La tarte <que> maman a préparée est délicieuse.", 'que'), ("La ville <où> nous allons est grande.", 'où'),
 ("Le garçon <qui> court est rapide.", 'qui'), ("Les fleurs <que> tu as cueillies sont belles.", 'que'), ("L’école <où> je travaille est proche.", 'où'),
 ("La fille <qui> lit est ma sœur.", 'qui'), ("Le gâteau <que> tu as fait est bon.", 'que'), ("Le jardin <où> les enfants jouent est grand.", 'où'),
 ("La voiture <qui> passe est rouge.", 'qui'), ("Le film <que> nous regardons est drôle.", 'que'), ("La plage <où> nous jouons est longue.", 'où'),
]

def fill(tpl, subj, plural):
    if tpl.startswith('{S}'): s = tpl.replace('{S}', subj)
    else: s = tpl.replace('{S}', lower_first(subj))
    return s[0].upper() + s[1:]

def gen_compound(R, level):
    tpl = R.choice(T3 if level == 3 else T4)
    plural = R.random() < .35
    subj = R.choice(SUBJ_PL if plural else SUBJ_SG)
    return fill(tpl[1 if plural else 0], subj, plural)

# ---------- phrase en ordre ----------
def gen_phr(R, level, n):
    out, seen, tries = [], set(), 0
    lo, hi = {0: (3, 6), 1: (5, 9), 2: (6, 11), 3: (8, 14), 4: (10, 16)}[level]
    while len(out) < n and tries < n * 100:
        tries += 1
        if level >= 3 and R.random() < .7: s = gen_compound(R, level) + ''
        else: s = text_of(sentence(R, level, adjs_ok=True) if False else sentence(R, level))
        if not s.endswith('.'): s += '.'
        ws = s.split(' ')
        if not (lo <= len(ws) <= hi) or s in seen: continue
        if any(w[0].isupper() for w in ws[1:]): continue      # un prénom au milieu rendrait l'ordre ambigu
        seen.add(s); out.append(s)
    return out

# ---------- nature des mots ----------
NAT_ROLES = {0: {'n': 'nom', 'v': 'verbe', 'a': 'adjectif'},
             1: {'n': 'nom', 'v': 'verbe', 'a': 'adjectif', 'd': 'déterminant'},
             2: {'n': 'nom', 'v': 'verbe', 'a': 'adjectif', 'd': 'déterminant', 'p': 'pronom'},
             3: {'n': 'nom', 'v': 'verbe', 'a': 'adjectif', 'p': 'pronom', 'adv': 'adverbe', 'prep': 'préposition'},
             4: {'n': 'nom', 'v': 'verbe', 'a': 'adjectif', 'p': 'pronom', 'adv': 'adverbe', 'prep': 'préposition', 'conj': 'conjonction'}}

def mark_conj(tpl, plural, R):
    subj = R.choice(SUBJ_PL if plural else SUBJ_SG)
    s = fill(tpl[1 if plural else 0], subj, plural)
    return s

def gen_nat(R, level, n):
    out, seen, tries = [], set(), 0
    keys = list(NAT_ROLES[level])
    while len(out) < n and tries < n * 200:
        tries += 1
        want = keys[len(out) % len(keys)]
        if want == 'conj':
            if R.random() < .35:
                tpl, k = R.choice(TREL); s = tpl.replace('<', '*').replace('>', '*'); key = 'p'; lab = 'pronom'
                if s in seen: continue
                seen.add(s); out.append((s, key)); continue
            tpl = R.choice(TC); plural = R.random() < .35
            s = mark_conj(tpl, plural, R).replace('<', '*').replace('>', '*')
            if s in seen: continue
            seen.add(s); out.append((s, 'conj')); continue
        frame = {'p': R.choice(['objpron', 'obj', 'lieu']), 'adv': 'adv', 'prep': R.choice(['lieu', 'obj+lieu', 'prep']), 'a': R.choice(['attr', 'obj']), 'd': 'obj', 'n': R.choice(['obj', 'lieu']), 'v': None}[want]
        pron = (want == 'p' and frame != 'objpron' and R.random() < .8)
        tense = R.choice(['pre']) if level <= 2 else R.choice(['pre', 'pre', 'pc', 'fut'])
        if frame == 'objpron': tense = 'pre'
        mk = R.choice(MARK[tense]) if (level >= 1 and R.random() < .4) else None
        cl, S = make_clause(R, level, tense, frame=frame, marker=mk, pron=pron)
        cl = finish(cl)
        cands = [i for i, (w, r) in enumerate(cl.t) if r == want]
        if want == 'v': cands = [cl.g['verbe'][0]]
        if not cands: continue
        i = R.choice(cands)
        ws = [w for w, r in cl.t]
        if want == 'v' and len(cl.g['verbe']) > 1:
            a, b = cl.g['verbe'][0], cl.g['verbe'][-1]
            ws2 = ws[:a] + ['*' + ' '.join(ws[a:b + 1]) + '*'] + ws[b + 1:]
        else: ws2 = ws[:i] + ['*' + ws[i] + '*'] + ws[i + 1:]
        s = ' '.join(ws2) + '.'
        if s in seen or len(ws) > 12: continue
        seen.add(s); out.append((s, want))
    return out

# ---------- sujet, verbe et compagnie ----------
SUJ_Q = {1: ['sujet', 'verbe'], 2: ['sujet', 'verbe'], 3: ['sujet', 'verbe', 'COD', 'lieu', 'temps'],
         4: ['sujet', 'verbe', 'COD', 'COI', 'attribut', 'temps', 'lieu']}
GROUP = {'sujet': 'sujet', 'verbe': 'verbe', 'COD': 'cod', 'lieu': 'lieu', 'temps': 'temps', 'attribut': 'attribut', 'COI': 'coi'}
COI_T = [  # (sg, pl, groupe COI) — écrits à la main
 ("{S} parle {C} à sa maîtresse.", "à sa maîtresse"), ("{S} téléphone à sa grand-mère.", "à sa grand-mère"), ("{S} sourit à ses voisins.", "à ses voisins"),
 ("{S} obéit à la maîtresse.", "à la maîtresse"), ("{S} répond à la question.", "à la question"), ("{S} ressemble à son frère.", "à son frère"),
 ("{S} pense à ses vacances.", "à ses vacances"), ("{S} joue au ballon.", "au ballon"), ("{S} rêve de voyages.", "de voyages"),
 ("{S} parle de son voyage.", "de son voyage"), ("{S} s’occupe de son petit frère.", "de son petit frère"), ("{S} se souvient de son enfance.", "de son enfance"),
 ("{S} profite de la plage.", "de la plage"), ("{S} s’intéresse aux étoiles.", "aux étoiles"), ("{S} s’adresse aux élèves.", "aux élèves"),
]
COI_T = [t for t in COI_T if '{C}' not in t[0]] + [("{S} parle à sa maîtresse.", "à sa maîtresse")]
COI_PL = {'sa ': 'leur ', 'son ': 'leur ', 'ses ': 'leurs '}
COI_V = [  # verbes au singulier et au pluriel pour chaque modèle (même ordre que COI_T)
]

def coi_sentence(R):
    sg_plural = R.random() < .3
    subj = R.choice(SUBJ_PL if sg_plural else SUBJ_SG)
    tpl, grp = R.choice(COI_T)
    # accord du verbe : on reprend le verbe conjugué à la 3e personne et on met le pluriel si besoin
    words = tpl.split(' ')
    verb = words[1] if words[1] not in ('se', 's’') else words[2]
    s = tpl
    if sg_plural:
        PLV = {'parle': 'parlent', 'téléphone': 'téléphonent', 'sourit': 'sourient', 'obéit': 'obéissent', 'répond': 'répondent', 'ressemble': 'ressemblent', 'pense': 'pensent',
               'joue': 'jouent', 'rêve': 'rêvent', 's’occupe': 's’occupent', 'se': 'se', 'profite': 'profitent', 's’intéresse': 's’intéressent', 's’adresse': 's’adressent', 'souvient': 'souviennent'}
        w = tpl.split(' ')
        out = []
        for x in w:
            out.append(PLV.get(x, x))
        s = ' '.join(out)
        s = s.replace('se souviennent', 'se souviennent')
        for k, v in COI_PL.items(): s = s.replace(k, v); grp = grp.replace(k, v)
        s = s.replace('à sa maîtresse', 'à leur maîtresse')
    sent = fill(s, subj, sg_plural)
    return sent, grp if not sg_plural else grp.replace('sa ', 'leur ').replace('son ', 'leur ').replace('ses ', 'leurs ')

def gen_suj(R, level, n):
    out, seen, tries = [], set(), 0
    qs = SUJ_Q[level]
    while len(out) < n and tries < n * 300:
        tries += 1
        q = qs[len(out) % len(qs)]
        if q == 'COI':
            sent, grp = coi_sentence(R)
            if grp not in sent: continue
            s = sent.replace(grp, '[' + grp + ']', 1)
            if s in seen: continue
            seen.add(s); out.append((s + ('' if s.endswith('.') else '.'), q)); continue
        tense = R.choice(['pre', 'pre', 'pc', 'fut']) if level >= 3 else R.choice(['pre', 'pre', 'pc']) if level == 2 else 'pre'
        frame = {'COD': 'obj', 'lieu': R.choice(['lieu', 'obj+lieu', 'prep']), 'attribut': 'attr', 'temps': R.choice(['obj', 'lieu', 'adv']),
                 'sujet': None, 'verbe': None}[q]
        mk = R.choice(MARK[tense]) if (q == 'temps' or R.random() < .4) else None
        cl, S = make_clause(R, level, tense, frame=frame, marker=mk)
        cl = finish(cl)
        key = GROUP[q]
        if key not in cl.g: continue
        idx = cl.g[key]; ws = [w for w, r in cl.t]
        if len(ws) > 11: continue
        s = ' '.join(ws[:idx[0]] + ['[' + ' '.join(ws[idx[0]:idx[-1] + 1]) + ']'] + ws[idx[-1] + 1:]) + '.'
        if s in seen: continue
        seen.add(s); out.append((s, q))
    return out

# ---------- accords ----------
IRR = {
 'gâteau': ('gâteaux', 'plx'), 'oiseau': ('oiseaux', 'plx'), 'bateau': ('bateaux', 'plx'), 'chapeau': ('chapeaux', 'plx'), 'manteau': ('manteaux', 'plx'),
 'rideau': ('rideaux', 'plx'), 'ruisseau': ('ruisseaux', 'plx'), 'château': ('châteaux', 'plx'), 'bureau': ('bureaux', 'plx'), 'tableau': ('tableaux', 'plx'),
 'drapeau': ('drapeaux', 'plx'), 'couteau': ('couteaux', 'plx'), 'cadeau': ('cadeaux', 'plx'), 'anneau': ('anneaux', 'plx'), 'cheveu': ('cheveux', 'plx'),
 'neveu': ('neveux', 'plx'), 'jeu': ('jeux', 'plx'), 'feu': ('feux', 'plx'), 'lieu': ('lieux', 'plx'), 'vœu': ('vœux', 'plx'),
 'cheval': ('chevaux', 'pal'), 'animal': ('animaux', 'pal'), 'journal': ('journaux', 'pal'), 'canal': ('canaux', 'pal'), 'hôpital': ('hôpitaux', 'pal'),
 'signal': ('signaux', 'pal'), 'bijou': ('bijoux', 'plou'), 'caillou': ('cailloux', 'plou'), 'chou': ('choux', 'plou'), 'genou': ('genoux', 'plou'),
 'hibou': ('hiboux', 'plou'), 'joujou': ('joujoux', 'plou'), 'travail': ('travaux', 'pail'), 'vitrail': ('vitraux', 'pail'), 'corail': ('coraux', 'pail'),
 'souris': ('souris', 'plinv'), 'nez': ('nez', 'plinv'), 'prix': ('prix', 'plinv'), 'bois': ('bois', 'plinv'), 'voix': ('voix', 'plinv'),
 'repas': ('repas', 'plinv'), 'tapis': ('tapis', 'plinv'), 'gaz': ('gaz', 'plinv'), 'riz': ('riz', 'plinv'), 'fois': ('fois', 'plinv'),
}
FEM_PAIRS = [('voisin', 'voisine'), ('cousin', 'cousine'), ('ami', 'amie'), ('chat', 'chatte'), ('chien', 'chienne'), ('lion', 'lionne'),
 ('boulanger', 'boulangère'), ('infirmier', 'infirmière'), ('épicier', 'épicière'), ('directeur', 'directrice'), ('acteur', 'actrice'),
 ('chanteur', 'chanteuse'), ('vendeur', 'vendeuse'), ('instituteur', 'institutrice'), ('roi', 'reine'), ('loup', 'louve'), ('âne', 'ânesse'),
 ('prince', 'princesse'), ('berger', 'bergère'), ('pâtissier', 'pâtissière'), ('coiffeur', 'coiffeuse'), ('danseur', 'danseuse'),
 ('nageur', 'nageuse'), ('lecteur', 'lectrice'), ('moniteur', 'monitrice'), ('paysan', 'paysanne'), ('musicien', 'musicienne'),
 ('mécanicien', 'mécanicienne'), ('champion', 'championne'), ('cuisinier', 'cuisinière'), ('fermier', 'fermière'), ('conducteur', 'conductrice'),
 ('spectateur', 'spectatrice'), ('collégien', 'collégienne'), ('tigre', 'tigresse'), ('lapin', 'lapine'), ('canard', 'cane')]
IRR_FR = ['Les ___ sont là.', 'Voici des ___.', 'Il y a plusieurs ___.', 'Nous parlons des ___.', 'On voit des ___.', 'Il y a deux ___ ici.']
VP_PL = [('dort', 'dorment'), ('joue', 'jouent'), ('chante', 'chantent'), ('court', 'courent'), ('mange', 'mangent'), ('saute', 'sautent'), ('danse', 'dansent'), ('marche', 'marchent'), ('boit', 'boivent'), ('rit', 'rient')]
ETRE_V = ['partir', 'arriver', 'tomber', 'entrer', 'sortir', 'rester', 'aller', 'venir']

ADJAL = [("Les résultats sont ___.", 'normaux', 'normals'), ("Les routes ___ sont fermées.", 'principales', 'principaux'), ("Les gestes ___ sont simples.", 'normaux', 'normals'),
 ("Ce sont des idées ___.", 'originales', 'originaux'), ("Les magasins ___ ferment tôt.", 'locaux', 'locals'), ("Ils ont des chevaux ___.", 'royaux', 'royals'),
 ("Les repas ___ sont bons.", 'familiaux', 'familials'), ("Nous visitons des pays ___.", 'tropicaux', 'tropicals'), ("Il porte des habits ___.", 'spéciaux', 'spécials'),
 ("Les journaux ___ arrivent.", 'nationaux', 'nationals'), ("Ces animaux sont ___.", 'sociaux', 'socials'), ("Les parcs ___ sont ouverts.", 'municipaux', 'municipals')]

def bad_pl(n): return n + 'es' if n.endswith('s') else n + 's'

def cap(s): return s[0].upper() + s[1:]

def gen_plu(R, level, n):
    out, seen, tries = [], set(), 0
    animals = [k for k, v in NOUNS.items() if v[1] == 'a' and k not in IRR and pl(k) == k + 's']
    anyn = [k for k, v in NOUNS.items() if k not in IRR and pl(k) == k + 's']
    while len(out) < n and tries < n * 100:
        tries += 1
        r = R.random(); it = None
        if level >= 3 and R.random() < .12:
            a_, b_, c_ = R.choice(ADJAL); it = (a_, b_, c_, 'adjal')
        elif level == 0:
            if r < .5:
                nn = R.choice(animals); g = NOUNS[nn][0]; vs, vp = R.choice(VP_PL)
                if R.random() < .5: it = (R.choice(['Les', 'Mes', 'Ces']) + ' ___ ' + vp + '.', pl(nn), nn, 'plu')
                else: it = (R.choice(['Un', 'Mon', 'Ce']) if g == 'm' else R.choice(['Une', 'Ma', 'Cette']), None, None, 'plu'); it = (it[0] + ' ___ ' + vs + '.', nn, pl(nn), 'plu')
            else:
                nn = R.choice(anyn); g = NOUNS[nn][0]
                if R.random() < .5: it = (R.choice(['Voici des ___.', 'Je vois des ___.', 'Regarde mes ___ !', 'Où sont mes ___ ?', 'Les ___ sont là.', 'Il y a deux ___.', 'Voilà des ___.', 'Il y a trois ___ ici.', 'Tu as vu mes ___ ?', 'J’aime les ___.', 'Je cherche mes ___.', 'Ces ___ sont à moi.']), pl(nn), nn, 'plu')
                else: it = (R.choice(['Voici un ___.', 'Je vois un ___.', 'Regarde mon ___ !', 'Où est mon ___ ?', 'Le ___ est là.', 'Voilà un ___.', 'Tu as vu mon ___ ?', 'J’aime ce ___.', 'Je cherche mon ___.', 'Ce ___ est à moi.']) if g == 'm' else R.choice(['Voici une ___.', 'Je vois une ___.', 'Regarde ma ___ !', 'Où est ma ___ ?', 'La ___ est là.', 'Voilà une ___.', 'Tu as vu ma ___ ?', 'J’aime cette ___.', 'Je cherche ma ___.', 'Cette ___ est à moi.']), nn, pl(nn), 'plu')
        elif level == 1:
            if r < .45:
                nn = R.choice([k for k in IRR if IRR[k][1] in ('plx', 'pal', 'plou')])
                it = (R.choice(IRR_FR), IRR[nn][0], bad_pl(nn), IRR[nn][1])
            else:
                nn = R.choice(list(NOUNS)); g, kind = NOUNS[nn]
                if nn in IRR or kind == 'h' and False: continue
                a = adj_for(R, kind, 1); pl_ = R.random() < .4
                right = agree(a, g, pl_); wrong = agree(a, 'm' if g == 'f' else 'f', pl_) if not pl_ else agree(a, g, False)
                if right == wrong: continue
                it = (cap(det(nn, g, R.choice(['def', 'p1']), pl_)) + (' sont' if pl_ else ' est') + ' ___.', right, wrong, 'adjpl' if pl_ else 'fem')
        elif level == 2:
            if r < .35:
                m, f = R.choice(FEM_PAIRS)
                a = det(m, 'm', 'def') if R.random() < .5 else det(m, 'm', 'ind'); b = det(f, 'f', 'def' if a.startswith(('le ', 'l’')) else 'ind')
                bl = 'l’' if b.startswith('l’') else b.split(' ')[0] + ' '
                it = (cap(a) + ' et ' + bl + '___ ' + R.choice(['jouent', 'sont là', 'arrivent', 'travaillent', 'chantent']) + '.', f, m, 'femn')
            elif r < .6:
                nn = R.choice(list(IRR)); right, tk = IRR[nn]
                it = (R.choice(IRR_FR), right, bad_pl(nn), tk)
            else:
                nn = R.choice(list(NOUNS)); g, kind = NOUNS[nn]
                if nn in IRR: continue
                a = adj_for(R, kind, 2); pl_ = R.random() < .5
                right = agree(a, g, pl_); wr = [x for x in (a[0], a[1], a[2], a[3]) if x != right]
                if not wr: continue
                wrong = wr[0] if pl_ is False else (a[0] if a[0] != right else wr[0])
                it = (cap(det(nn, g, R.choice(['def', 'p1', 'dem']), pl_)) + (' sont ' if pl_ else ' est ') + R.choice(['très ', '']) + '___.', right, wrong, 'adjpl' if pl_ else 'fem')
        elif level == 3:
            if r < .25:
                m, f = R.choice(FEM_PAIRS)
                it = (R.choice(['Un ' + m + ' et une ___.', 'Le ' + m + ' et la ___ travaillent.']) if not m[0] in VOW else 'Un ' + m + ' et une ___.', f, m, 'femteur' if m.endswith('teur') else 'femn')
            elif r < .5:
                nn = R.choice(list(IRR)); right, tk = IRR[nn]
                it = (R.choice(['Ce sont des ___ importants.', 'Les ___ sont nombreux.', 'Il a vu plusieurs ___.', 'On parle de ces ___.', 'Il possède quatre ___.']), right, bad_pl(nn), tk)
            else:
                nn = R.choice(list(NOUNS)); g, kind = NOUNS[nn]
                if nn in IRR: continue
                a = adj_for(R, kind, 3); pl_ = R.random() < .5
                right = agree(a, g, pl_); wr = [x for x in (a[0], a[1], a[2], a[3]) if x != right]
                if not wr: continue
                wrong = R.choice(wr)
                tk = 'femeux' if (a[0].endswith('eux') and g == 'f' and not pl_) else 'femif' if (a[0].endswith('if') and g == 'f' and not pl_) else 'adjal' if (a[0].endswith('al') and pl_ and g == 'm') else 'adjpl' if pl_ else 'fem'
                it = (cap(det(nn, g, R.choice(['def', 'p1', 'dem']), pl_)) + (' sont' if pl_ else ' est') + ' ___.', right, wrong, tk)
        else:
            if r < .35:
                n1 = R.choice([k for k in NOUNS if NOUNS[k][1] == 'h']); n2 = R.choice([k for k in NOUNS if NOUNS[k][1] == 'h' and k != n1])
                g1, g2 = NOUNS[n1][0], NOUNS[n2][0]
                a = adj_for(R, 'h', 3)
                if a[0] == a[1] and a[2] == a[3]: continue
                right = a[2] if 'm' in (g1, g2) else a[3]
                wr = [x for x in (a[0], a[1], a[2], a[3]) if x != right]; R.shuffle(wr)
                it = (cap(det(n1, g1, 'def')) + ' et ' + det(n2, g2, 'def') + ' sont ___.', right, wr[:3], 'mult')
            elif r < .75:
                inf = R.choice(ETRE_V); pp = C.V[inf]['pp']
                S = R.choice(subjects('h', None) + subjects('h', True))
                aux = C.V['être']['pre'][C.IDX[S[1]]]
                right = pp + ('e' if S[1] in ('elle', 'elles') else '') + ('s' if S[1] in ('ils', 'elles') else '')
                forms = [pp, pp + 'e', pp + 's', pp + 'es']; wr = [x for x in forms if x != right]
                it = (S[0] + ' ' + aux + ' ___ ' + R.choice(['hier.', 'ce matin.', 'à midi.', 'très tôt.'] + (['ensemble.'] if S[3] else [])), right, wr, 'pe')
            else:
                nn = R.choice(list(IRR)); right, tk = IRR[nn]
                it = (R.choice(['Ces ___ sont très anciens.', 'Les ___ de la ville sont connus.', 'Il admire les ___.', 'On a rangé tous les ___.']), right, [bad_pl(nn)], tk)
        s, right, wrong, k = it
        if right is None: continue
        wrong = wrong if isinstance(wrong, list) else [wrong]
        if '___' not in s or right in wrong or len(set(wrong)) != len(wrong): continue
        if s in seen: continue
        seen.add(s); out.append({'s': s, 'r': right, 'w': wrong, 'k': k})
    return out
