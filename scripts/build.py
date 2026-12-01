#!/usr/bin/env python3
# Construit dist/ SANS Node ni npm (ni l'un ni l'autre n'est installé sur la machine du propriétaire) : équivalent Python de scripts/build.js.
# Usage : python3 scripts/build.py          (depuis n'importe où ; reconstruit dist/ à la racine du dépôt)
#         python3 scripts/build.py RACINE SORTIE   (autre dossier, pour comparer deux versions)
# La liste des pages (PAGES) est lue dans scripts/build.js : une seule liste à tenir à jour. Sortie identique à celle de « npm run build ».
import re, sys, json, hashlib, shutil, os
root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); out = sys.argv[2] if len(sys.argv) > 2 else 'dist'
src = open(os.path.join(root, 'scripts/build.js'), encoding='utf8').read()
def rd(p):
    t = open(os.path.join(root, p), encoding='utf8').read()
    return t[:-1] if t.endswith('\n') else t
raw = lambda p: open(os.path.join(root, p), encoding='utf8').read()
m = re.search(r"const MATH_HOW = '(.*?)';", src); MATH_HOW = m.group(1)
pg = re.search(r"const PAGES = \[(.*?)\n\];", src, re.S).group(1)
def js_obj(o):
    o = o.replace('MATH_HOW', json.dumps(MATH_HOW, ensure_ascii=False))
    res=[]; i=0; n=len(o)
    while i<n:
        c=o[i]
        if c=="'":
            j=i+1; buf=''
            while o[j]!="'":
                if o[j]=='\\': buf+=o[j:j+2]; j+=2
                else: buf+=o[j]; j+=1
            res.append(json.dumps(buf.replace("\\'","'"), ensure_ascii=False)); i=j+1
        else: res.append(c); i+=1
    o=''.join(res)
    o=re.sub(r'([{,]\s*)([A-Za-z_]\w*)\s*:', r'\1"\2":', o)
    return json.loads(o)
pages = js_obj('[' + pg + ']')
def gram_for(p):   # on n'embarque que le jeu de la page (même sortie que gramFor de build.js)
    g = json.loads(raw(p['gram']))
    return json.dumps({'tips': g['tips'], 'natc': g['natc'], p['page']: g[p['page']]}, ensure_ascii=False, separators=(',', ':'))
fill = lambda t, v: re.sub(r'\{\{(\w+)\}\}', lambda m: str(v.get(m.group(1), 'undefined')), t)
def keep(t, tag, on):
    return re.sub(r'[ \t]*<!--%s-->\n([\s\S]*?)[ \t]*<!--/%s-->\n' % (tag, tag), lambda m: m.group(1) if on else '', t)
layout = rd('src/index.html'); partial = lambda n: rd('src/partials/%s.html' % n) + '\n'
css = rd('src/styles.css'); js = rd('src/game.js')
def assist(p): return f'''      <div class="modes">
        <button class="chip assist" id="btnAssist">🤝 Mode aidé</button>
        <button class="chip assist" id="btnExplore">🔎 Mode exploration</button>
      </div>
      <p class="assisthelp">Mode aidé : passe la souris sur la carte pour voir le nom {p['assistWhat']} ; chaque bonne réponse ne vaut alors que ½ point.<br>Mode exploration : pas de chrono, tu découvres des informations sur chaque {p['noun']}.</p>'''
shutil.rmtree(os.path.join(root, out), ignore_errors=True); os.makedirs(os.path.join(root, out))
built = {}
for p in pages:
    pg_ = p['page']; mode = p.get('mode')
    home = pg_=='home'; geoh = pg_=='geoh'; calc = pg_=='calc'; anah = pg_=='anah'; orth = pg_=='orth'; gramh = pg_=='gram'; mots = pg_=='mots'
    word = mode in ('word','gram'); geo = mode=='geo'; qcm = mode=='qcm'; mp = geo or qcm
    if p.get('parent'): back = {'backHref': p['parent'], 'backLabel': p['parentLabel']}
    elif geo: back = {'backHref': 'geographie.html', 'backLabel': '← Géographie'}
    else: back = {'backHref': 'calcul.html', 'backLabel': '← Calcul'}
    if home: screens = partial('players') + partial('home') + partial('end')
    elif geoh: screens = partial('geomenu') + partial('end')
    elif calc: screens = partial('calc') + partial('end')
    elif anah: screens = partial('anamenu') + partial('end')
    elif orth: screens = partial('orthomenu') + partial('end')
    elif gramh: screens = partial('grammenu') + partial('end')
    elif mots: screens = partial('mots')
    else:
        v = dict(p); v.update(back); v['assist'] = assist(p) if geo and not p.get('noAssist') else ''
        v['levelsClass'] = 'zones' if (mp or word) else 'ops single'; v['levelsId'] = 'zones' if (mp or word) else 'ops'
        g = keep(keep(keep(keep(fill(partial('game'), p), 'GEO', geo), 'MATH', mode=='math'), 'QCM', qcm), 'WORD', word)
        screens = fill(partial('menu'), v) + g + partial('end')
    bh = 'index.html' if home else ('index.html#menu' if (calc or geoh or anah or orth or gramh) else back['backHref'])
    title = p.get('title') or p['name'] + ' · Les Jeux des Explorateurs'
    o = fill(layout, {'title': title, 'page': pg_, 'backHref': bh})
    def rep(o, tag, val):
        i = o.find(tag)
        if i < 0: return o
        return o[:i] + val + o[i+len(tag):]
    o = rep(o, '<!--SCREENS-->', screens); o = rep(o, '/*CSS*/', css); o = rep(o, '/*JS*/', js)
    o = rep(o, '/*PATHS*/', raw(p['paths']) if mp else '')
    o = rep(o, '/*DATA*/', raw(p['data']) if mp else '{}')
    o = rep(o, '/*GRAM*/', gram_for(p) if p.get('gram') else '{}')
    o = rep(o, '/*CAPS*/', raw(p['caps']) if qcm else '{}')
    o = rep(o, '/*MEDIA*/', raw(p['media']) if mp and p.get('media') else '{}')
    o = rep(o, '/*INFO*/', raw(p['info']) if geo and p.get('info') else '{}')
    o = rep(o, '/*PHOTOS*/', raw(p['photos']) if geo and p.get('photos') else '{}')
    open(os.path.join(root, out, p['file']), 'w', encoding='utf8').write(o); built[p['file']] = o
    print('OK', p['file'], len(o)//1024, 'Ko')
PWA = ['manifest.webmanifest','icon-192.png','icon-512.png','icon-maskable-512.png','apple-touch-icon.png']
for f in PWA: shutil.copyfile(os.path.join(root,'src/pwa',f), os.path.join(root,out,f))
version = hashlib.sha1(''.join(built.values()).encode('utf8')).hexdigest()[:10]
cached = ['./'] + [p['file'] for p in pages] + PWA
sw = rd('src/pwa/sw.js'); sw = sw.replace('/*VERSION*/', version).replace('/*FILES*/', json.dumps(cached))
open(os.path.join(root,out,'sw.js'),'w',encoding='utf8').write(sw + '\n')
def lit(s): return json.dumps(s, ensure_ascii=False, separators=(',',':')).replace('</', '<\\/').replace('<!--', '<\\!--')
bundle = '''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Les Jeux des Explorateurs</title></head>
<body style="font-family:sans-serif;text-align:center;padding:2em">Chargement…
<script>
window.__jxPages = {%s};
window.__jxNav = function(url){
  var i = url.indexOf('#'), f = i < 0 ? url : url.slice(0, i);
  window.__jxHash = i < 0 ? '' : url.slice(i);
  document.open(); document.write(window.__jxPages[f] || window.__jxPages['index.html']); document.close();
};
setTimeout(function(){ window.__jxNav('index.html'); }, 0);
</script></body></html>''' % ',\n'.join(lit(f) + ':' + lit(h) for f, h in built.items())
open(os.path.join(root,out,'jeux-explorateurs.html'),'w',encoding='utf8').write(bundle)
print('OK bundle', len(bundle)//1024, 'Ko')
