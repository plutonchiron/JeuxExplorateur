"""Conjugaison pour les jeux « Le bon temps » (tps) et « Conjugue-moi » (cnj).
Les formes sont écrites à la main (aucun calcul de règles hasardeux) ; build-grammaire.py en tire les exercices."""
import random

PERS = ['je', 'tu', 'il', 'elle', 'nous', 'vous', 'ils', 'elles']
IDX = {'je': 0, 'tu': 1, 'il': 2, 'elle': 2, 'nous': 3, 'vous': 4, 'ils': 5, 'elles': 5}

def er(stem, nous=None):
    n = nous or stem
    return ([stem + 'e', stem + 'es', stem + 'e', n + 'ons', stem + 'ez', stem + 'ent'],
            [n + 'ais', n + 'ais', n + 'ait', stem + 'ions', stem + 'iez', n + 'aient'])

def fut(base):
    return [base + s for s in ('ai', 'as', 'a', 'ons', 'ez', 'ont')]

# verbe : (infinitif, présent[6], imparfait[6], futur[6], participe, auxiliaire, passé simple 3e pers. (sg, pl) ou None)
V = {}
def reg(inf, stem, pp, aux='avoir', nous=None, ps=None, futbase=None):
    p, i = er(stem, nous)
    V[inf] = dict(inf=inf, pre=p, imp=i, fut=fut(futbase or inf), pp=pp, aux=aux, ps=ps)

reg('chanter', 'chant', 'chanté', ps=('chanta', 'chantèrent'))
reg('jouer', 'jou', 'joué', ps=('joua', 'jouèrent'))
reg('manger', 'mang', 'mangé', nous='mange', ps=('mangea', 'mangèrent'))
reg('regarder', 'regard', 'regardé', ps=('regarda', 'regardèrent'))
reg('dessiner', 'dessin', 'dessiné', ps=('dessina', 'dessinèrent'))
reg('danser', 'dans', 'dansé', ps=('dansa', 'dansèrent'))
reg('porter', 'port', 'porté', ps=('porta', 'portèrent'))
reg('parler', 'parl', 'parlé', ps=('parla', 'parlèrent'))
reg('travailler', 'travaill', 'travaillé', ps=('travailla', 'travaillèrent'))
reg('ranger', 'rang', 'rangé', nous='range', ps=('rangea', 'rangèrent'))
reg('aimer', 'aim', 'aimé', ps=('aima', 'aimèrent'))
reg('trouver', 'trouv', 'trouvé', ps=('trouva', 'trouvèrent'))
reg('donner', 'donn', 'donné', ps=('donna', 'donnèrent'))
reg('écouter', 'écout', 'écouté', ps=('écouta', 'écoutèrent'))
reg('demander', 'demand', 'demandé', ps=('demanda', 'demandèrent'))
reg('laver', 'lav', 'lavé', ps=('lava', 'lavèrent'))
reg('sauter', 'saut', 'sauté', ps=('sauta', 'sautèrent'))
reg('marcher', 'march', 'marché', ps=('marcha', 'marchèrent'))
reg('arriver', 'arriv', 'arrivé', aux='être', ps=('arriva', 'arrivèrent'))
reg('tomber', 'tomb', 'tombé', aux='être', ps=('tomba', 'tombèrent'))
reg('rester', 'rest', 'resté', aux='être', ps=('resta', 'restèrent'))
reg('entrer', 'entr', 'entré', aux='être', ps=('entra', 'entrèrent'))

def other(inf, pre, imp, fut_, pp, aux='avoir', ps=None):
    V[inf] = dict(inf=inf, pre=pre, imp=imp, fut=fut_, pp=pp, aux=aux, ps=ps)

other('être', ['suis', 'es', 'est', 'sommes', 'êtes', 'sont'], ['étais', 'étais', 'était', 'étions', 'étiez', 'étaient'],
      ['serai', 'seras', 'sera', 'serons', 'serez', 'seront'], 'été', 'avoir', ('fut', 'furent'))
other('avoir', ['ai', 'as', 'a', 'avons', 'avez', 'ont'], ['avais', 'avais', 'avait', 'avions', 'aviez', 'avaient'],
      ['aurai', 'auras', 'aura', 'aurons', 'aurez', 'auront'], 'eu', 'avoir', ('eut', 'eurent'))
other('aller', ['vais', 'vas', 'va', 'allons', 'allez', 'vont'], ['allais', 'allais', 'allait', 'allions', 'alliez', 'allaient'],
      ['irai', 'iras', 'ira', 'irons', 'irez', 'iront'], 'allé', 'être', ('alla', 'allèrent'))
other('faire', ['fais', 'fais', 'fait', 'faisons', 'faites', 'font'], ['faisais', 'faisais', 'faisait', 'faisions', 'faisiez', 'faisaient'],
      ['ferai', 'feras', 'fera', 'ferons', 'ferez', 'feront'], 'fait', 'avoir', ('fit', 'firent'))
other('dire', ['dis', 'dis', 'dit', 'disons', 'dites', 'disent'], ['disais', 'disais', 'disait', 'disions', 'disiez', 'disaient'],
      ['dirai', 'diras', 'dira', 'dirons', 'direz', 'diront'], 'dit', 'avoir', ('dit', 'dirent'))
other('venir', ['viens', 'viens', 'vient', 'venons', 'venez', 'viennent'], ['venais', 'venais', 'venait', 'venions', 'veniez', 'venaient'],
      ['viendrai', 'viendras', 'viendra', 'viendrons', 'viendrez', 'viendront'], 'venu', 'être', ('vint', 'vinrent'))
other('prendre', ['prends', 'prends', 'prend', 'prenons', 'prenez', 'prennent'], ['prenais', 'prenais', 'prenait', 'prenions', 'preniez', 'prenaient'],
      ['prendrai', 'prendras', 'prendra', 'prendrons', 'prendrez', 'prendront'], 'pris', 'avoir', ('prit', 'prirent'))
other('voir', ['vois', 'vois', 'voit', 'voyons', 'voyez', 'voient'], ['voyais', 'voyais', 'voyait', 'voyions', 'voyiez', 'voyaient'],
      ['verrai', 'verras', 'verra', 'verrons', 'verrez', 'verront'], 'vu', 'avoir', ('vit', 'virent'))
other('pouvoir', ['peux', 'peux', 'peut', 'pouvons', 'pouvez', 'peuvent'], ['pouvais', 'pouvais', 'pouvait', 'pouvions', 'pouviez', 'pouvaient'],
      ['pourrai', 'pourras', 'pourra', 'pourrons', 'pourrez', 'pourront'], 'pu', 'avoir', ('put', 'purent'))
other('vouloir', ['veux', 'veux', 'veut', 'voulons', 'voulez', 'veulent'], ['voulais', 'voulais', 'voulait', 'voulions', 'vouliez', 'voulaient'],
      ['voudrai', 'voudras', 'voudra', 'voudrons', 'voudrez', 'voudront'], 'voulu', 'avoir', ('voulut', 'voulurent'))
other('finir', ['finis', 'finis', 'finit', 'finissons', 'finissez', 'finissent'], ['finissais', 'finissais', 'finissait', 'finissions', 'finissiez', 'finissaient'],
      ['finirai', 'finiras', 'finira', 'finirons', 'finirez', 'finiront'], 'fini', 'avoir', ('finit', 'finirent'))
other('choisir', ['choisis', 'choisis', 'choisit', 'choisissons', 'choisissez', 'choisissent'], ['choisissais', 'choisissais', 'choisissait', 'choisissions', 'choisissiez', 'choisissaient'],
      ['choisirai', 'choisiras', 'choisira', 'choisirons', 'choisirez', 'choisiront'], 'choisi', 'avoir', ('choisit', 'choisirent'))
other('grandir', ['grandis', 'grandis', 'grandit', 'grandissons', 'grandissez', 'grandissent'], ['grandissais', 'grandissais', 'grandissait', 'grandissions', 'grandissiez', 'grandissaient'],
      ['grandirai', 'grandiras', 'grandira', 'grandirons', 'grandirez', 'grandiront'], 'grandi', 'avoir', ('grandit', 'grandirent'))
other('partir', ['pars', 'pars', 'part', 'partons', 'partez', 'partent'], ['partais', 'partais', 'partait', 'partions', 'partiez', 'partaient'],
      ['partirai', 'partiras', 'partira', 'partirons', 'partirez', 'partiront'], 'parti', 'être', ('partit', 'partirent'))
other('sortir', ['sors', 'sors', 'sort', 'sortons', 'sortez', 'sortent'], ['sortais', 'sortais', 'sortait', 'sortions', 'sortiez', 'sortaient'],
      ['sortirai', 'sortiras', 'sortira', 'sortirons', 'sortirez', 'sortiront'], 'sorti', 'être', ('sortit', 'sortirent'))
other('lire', ['lis', 'lis', 'lit', 'lisons', 'lisez', 'lisent'], ['lisais', 'lisais', 'lisait', 'lisions', 'lisiez', 'lisaient'],
      ['lirai', 'liras', 'lira', 'lirons', 'lirez', 'liront'], 'lu', 'avoir', ('lut', 'lurent'))
other('écrire', ['écris', 'écris', 'écrit', 'écrivons', 'écrivez', 'écrivent'], ['écrivais', 'écrivais', 'écrivait', 'écrivions', 'écriviez', 'écrivaient'],
      ['écrirai', 'écriras', 'écrira', 'écrirons', 'écrirez', 'écriront'], 'écrit', 'avoir', ('écrivit', 'écrivirent'))
other('mettre', ['mets', 'mets', 'met', 'mettons', 'mettez', 'mettent'], ['mettais', 'mettais', 'mettait', 'mettions', 'mettiez', 'mettaient'],
      ['mettrai', 'mettras', 'mettra', 'mettrons', 'mettrez', 'mettront'], 'mis', 'avoir', ('mit', 'mirent'))
other('savoir', ['sais', 'sais', 'sait', 'savons', 'savez', 'savent'], ['savais', 'savais', 'savait', 'savions', 'saviez', 'savaient'],
      ['saurai', 'sauras', 'saura', 'saurons', 'saurez', 'sauront'], 'su', 'avoir', ('sut', 'surent'))
other('courir', ['cours', 'cours', 'court', 'courons', 'courez', 'courent'], ['courais', 'courais', 'courait', 'courions', 'couriez', 'couraient'],
      ['courrai', 'courras', 'courra', 'courrons', 'courrez', 'courront'], 'couru', 'avoir', ('courut', 'coururent'))
other('dormir', ['dors', 'dors', 'dort', 'dormons', 'dormez', 'dorment'], ['dormais', 'dormais', 'dormait', 'dormions', 'dormiez', 'dormaient'],
      ['dormirai', 'dormiras', 'dormira', 'dormirons', 'dormirez', 'dormiront'], 'dormi', 'avoir', ('dormit', 'dormirent'))
other('attendre', ['attends', 'attends', 'attend', 'attendons', 'attendez', 'attendent'], ['attendais', 'attendais', 'attendait', 'attendions', 'attendiez', 'attendaient'],
      ['attendrai', 'attendras', 'attendra', 'attendrons', 'attendrez', 'attendront'], 'attendu', 'avoir', ('attendit', 'attendirent'))


for _inf, _st, _pp in (('préparer', 'prépar', 'préparé'), ('fermer', 'ferm', 'fermé'), ('chercher', 'cherch', 'cherché'), ('réparer', 'répar', 'réparé'),
                       ('habiter', 'habit', 'habité'), ('penser', 'pens', 'pensé'), ('rêver', 'rêv', 'rêvé'), ('téléphoner', 'téléphon', 'téléphoné'),
                       ('ressembler', 'ressembl', 'ressemblé')):
    reg(_inf, _st, _pp)
reg('nager', 'nag', 'nagé', nous='nage')
other('acheter', ['achète', 'achètes', 'achète', 'achetons', 'achetez', 'achètent'], ['achetais', 'achetais', 'achetait', 'achetions', 'achetiez', 'achetaient'],
      ['achèterai', 'achèteras', 'achètera', 'achèterons', 'achèterez', 'achèteront'], 'acheté')
other('entendre', ['entends', 'entends', 'entend', 'entendons', 'entendez', 'entendent'], ['entendais', 'entendais', 'entendait', 'entendions', 'entendiez', 'entendaient'],
      ['entendrai', 'entendras', 'entendra', 'entendrons', 'entendrez', 'entendront'], 'entendu')
other('perdre', ['perds', 'perds', 'perd', 'perdons', 'perdez', 'perdent'], ['perdais', 'perdais', 'perdait', 'perdions', 'perdiez', 'perdaient'],
      ['perdrai', 'perdras', 'perdra', 'perdrons', 'perdrez', 'perdront'], 'perdu')
other('répondre', ['réponds', 'réponds', 'répond', 'répondons', 'répondez', 'répondent'], ['répondais', 'répondais', 'répondait', 'répondions', 'répondiez', 'répondaient'],
      ['répondrai', 'répondras', 'répondra', 'répondrons', 'répondrez', 'répondront'], 'répondu')
other('ouvrir', ['ouvre', 'ouvres', 'ouvre', 'ouvrons', 'ouvrez', 'ouvrent'], ['ouvrais', 'ouvrais', 'ouvrait', 'ouvrions', 'ouvriez', 'ouvraient'],
      ['ouvrirai', 'ouvriras', 'ouvrira', 'ouvrirons', 'ouvrirez', 'ouvriront'], 'ouvert')
other('construire', ['construis', 'construis', 'construit', 'construisons', 'construisez', 'construisent'], ['construisais', 'construisais', 'construisait', 'construisions', 'construisiez', 'construisaient'],
      ['construirai', 'construiras', 'construira', 'construirons', 'construirez', 'construiront'], 'construit')
other('sourire', ['souris', 'souris', 'sourit', 'sourions', 'souriez', 'sourient'], ['souriais', 'souriais', 'souriait', 'souriions', 'souriiez', 'souriaient'],
      ['sourirai', 'souriras', 'sourira', 'sourirons', 'sourirez', 'souriront'], 'souri')
other('obéir', ['obéis', 'obéis', 'obéit', 'obéissons', 'obéissez', 'obéissent'], ['obéissais', 'obéissais', 'obéissait', 'obéissions', 'obéissiez', 'obéissaient'],
      ['obéirai', 'obéiras', 'obéira', 'obéirons', 'obéirez', 'obéiront'], 'obéi')

TENSES = {'pre': 'présent', 'imp': 'imparfait', 'fut': 'futur', 'pc': 'passé composé', 'ps': 'passé simple'}

def elide(p, form):                       # j’ai, j’aime…
    if p == 'je' and form[0] in 'aeiouhéèêàâîôû':
        return 'j’' + form, True
    return p + ' ' + form, False

def form(inf, tense, p):
    """Forme verbale seule (sans pronom) du verbe `inf` au temps `tense` avec le pronom `p`."""
    v, i = V[inf], IDX[p]
    if tense in ('pre', 'imp', 'fut'):
        return v[tense][i]
    if tense == 'ps':
        return v['ps'][0] if i == 2 else v['ps'][1]
    # passé composé
    aux = V[v['aux']]['pre'][i]
    pp = v['pp']
    if v['aux'] == 'être':
        if p in ('elle', 'elles'): pp += 'e'
        if p in ('nous', 'vous', 'ils', 'elles'): pp += 's'
    return aux + ' ' + pp

def say(inf, tense, p):
    """Pronom + forme, avec élision de « je »."""
    f = form(inf, tense, p)
    return elide(p, f)[0]

def verb_only(inf, tense, p):             # forme à écrire dans le trou (le pronom reste dans la phrase)
    return form(inf, tense, p)

def blank_subject(sj):                    # « je » devant voyelle : « j’___ » dans la phrase
    return sj

def selfcheck():
    for inf, v in V.items():
        for k in ('pre', 'imp', 'fut'):
            assert len(v[k]) == 6, (inf, k)
    assert say('manger', 'pre', 'nous') == 'nous mangeons'
    assert say('aimer', 'pre', 'je') == 'j’aime'
    assert say('aller', 'pc', 'elles') == 'elles sont allées'
    assert say('arriver', 'pc', 'elle') == 'elle est arrivée'
selfcheck()
