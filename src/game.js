(function(){
'use strict';
const DATA = /*DATA*/;
const MEDIA = /*MEDIA*/;                           // mode aidé : drapeaux des pays (geo.html)
const INFO = /*INFO*/;                             // mode exploration : fiches des pays / des départements
const PHOTOS = /*PHOTOS*/;                         // mode exploration : une photo par pays / par département (avec crédit)
const GRAM = /*GRAM*/;                              // exercices de grammaire (data/grammaire.json)
const CAPS = /*CAPS*/;                              // quiz des capitales : { code du pays : capitale } (data/capitales.json)
const TIME = 60, MIN_PX2 = 50, KEY = 'jeuxexplorateurs.v1';
const PAGE = document.body.dataset.page;          // 'home' | 'geoh' | 'calc' | 'anah' | 'orth' (sous-menu orthographe) | 'mots' (saisie des mots) | 'dic' | 'mel' | 'lac' | 'bon' | 'geo' | 'fra' | 'cap' | 'eau' | 'org' | 'cm2' | 'os5' | 'ske' | 'add' | 'sub' | 'mul' : une page HTML par écran principal
const HOME = 'index.html#menu';                  // menu principal, sans repasser par le choix du joueur
// Un élément absent de la page (ex. la carte sur une page de calcul) est remplacé par un élément détaché : le code commun n'a pas à tester sa présence.
const $ = id => document.getElementById(id) || document.createElement('div');
const svg = $('map'), mapwrap = $('mapwrap');
function el(tag, cls, text){ const e = document.createElement(tag); if(cls) e.className = cls; if(text != null) e.textContent = text; return e; }
const fmt = n => Number.isInteger(n) ? String(n) : String(n).replace('.', ',');   // les points du mode aidé valent 0,5
const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));

/* ---------- Définition des jeux ---------- */
const CLS = [                                      // les classes de la grammaire : un niveau par classe
  {k:'cp',  n:'CP',  e:'🌱', c:'#93D8A0'},
  {k:'ce1', n:'CE1', e:'🌿', c:'#8FD3FF'},
  {k:'ce2', n:'CE2', e:'🌳', c:'#FFD97D'},
  {k:'cm1', n:'CM1', e:'⛰️', c:'#F7A8C8'},
  {k:'cm2', n:'CM2', e:'🚀', c:'#B8A9F2'}
];
const GAMES = {
  geo: {id:'geo', mode:'geo', ask:'Trouve', assistHint:4, name:'Géo Explorateurs', short:'Géo', emoji:'🌍', def:'monde',
    one:'pays trouvé', many:'pays trouvés', b1:'pays', bn:'pays',
    levels:[
      {k:'europe',    n:'Europe',       e:'🏰', c:'#B8A9F2', reg:['E']},
      {k:'asie',      n:'Asie',         e:'🐼', c:'#FFD97D', reg:['A']},
      {k:'afrique',   n:'Afrique',      e:'🦁', c:'#FFB48A', reg:['F']},
      {k:'ameriques', n:'Amériques',    e:'🦜', c:'#93D8A0', reg:['M']},
      {k:'monde',     n:'Monde entier', e:'🌍', c:'#8FD3FF', reg:['E','A','F','M','O']}
    ]},
  fra: {id:'fra', mode:'geo', ask:'Trouve le département', minpx:100, hintAfter:4, name:'Départements de France', short:'Départements', emoji:'🗺️', def:'france',
    one:'département trouvé', many:'départements trouvés', b1:'département', bn:'départements',
    levels:[{k:'france', n:'Toute la France', e:'🇫🇷', c:'#8FD3FF', reg:['E','A','F','M']}]},
  eau: {id:'eau', mode:'geo', ask:'Trouve', minpx:1, keepOrder:true, noAssist:true, name:'Eaux et montagnes', short:'Eaux et montagnes', emoji:'🏞️',
    one:'lieu trouvé', many:'lieux trouvés', b1:'lieu', bn:'lieux',
    levels:[{k:'eaux', n:'Toute la France', e:'🏞️', c:'#8FD3FF', reg:['W']}]},
  cap: {id:'cap', mode:'qcm', noAssist:true, name:'Capitales du monde', short:'Capitales', emoji:'🏛️', def:'monde',
    one:'capitale trouvée', many:'capitales trouvées', b1:'capitale', bn:'capitales',
    levels:[
      {k:'decouverte', n:'Découverte',   e:'🌱', c:'#93D8A0', zone:'monde',  codes:['FRA','ITA','ESP','DEU','GBR','PRT','BEL','CHE','NLD','GRC','IRL','AUT','SWE','USA','CAN','MEX','BRA','ARG','CHN','JPN','IND','EGY','MAR','AUS']},
      {k:'europe',     n:'Europe',       e:'🏰', c:'#B8A9F2', zone:'europe', reg:['E']},
      {k:'monde',      n:'Monde entier', e:'🌍', c:'#8FD3FF', zone:'monde',  reg:['E','A','F','M','O']}
    ]},
  org: {id:'org', mode:'geo', ask:'Trouve', minpx:1, noAssist:true, keepOrder:true, direct:true, exit:'anatomie.html', name:'Les organes', short:'Organes', emoji:'🧠',
    one:'organe trouvé', many:'organes trouvés', b1:'organe', bn:'organes',
    levels:[{k:'tous', n:'Tous les organes', e:'🧠', c:'#F7A8C8', reg:['A','B','C']}]},
  cm2: {id:'cm2', mode:'geo', ask:'Situe', minpx:1, noAssist:true, keepOrder:true, direct:true, exit:'anatomie.html', name:'Situer les organes', short:'Organes CM2', emoji:'🔬',
    one:'organe situé', many:'organes situés', b1:'organe', bn:'organes',
    levels:[{k:'tous', n:'Tous les organes', e:'🔬', c:'#B8A9F2', reg:['A']}]},
  os5: {id:'os5', mode:'geo', ask:'Situe', minpx:1, noAssist:true, keepOrder:true, direct:true, exit:'anatomie.html', name:'Situer les os (5ème)', short:'Os 5ème', emoji:'🦴',
    one:'os situé', many:'os situés', b1:'os', bn:'os',
    levels:[{k:'tous', n:'Tout le squelette', e:'🦴', c:'#E8D7B4', reg:['A']}]},
  ske: {id:'ske', mode:'geo', ask:'Trouve', minpx:1, noAssist:true, keepOrder:true, direct:true, exit:'anatomie.html', name:'Le squelette', short:'Squelette', emoji:'💀',
    one:'os trouvé', many:'os trouvés', b1:'os', bn:'os',
    levels:[{k:'tous', n:'Tout le squelette', e:'💀', c:'#E8D7B4', reg:['A','B','C']}]},
  dic: {id:'dic', mode:'word', name:'La dictée', short:'Dictée', emoji:'🔊',
    one:'mot écrit', many:'mots écrits', b1:'mot', bn:'mots',
    levels:[
      {k:'mots',  n:'En 1 minute', e:'📝', c:'#8FD3FF'},
      {k:'libre', n:'Sans limite de temps', e:'🎯', c:'#FFD97D', free:true}   // pas de chrono : on s'arrête quand tous les mots sont écrits sans faute
    ]},
  mel: {id:'mel', mode:'word', name:'Lettres mélangées', short:'Lettres mélangées', emoji:'🔤',
    one:'mot remis en ordre', many:'mots remis en ordre', b1:'mot', bn:'mots',
    levels:[{k:'mots', n:'Mes mots', e:'📝', c:'#B8A9F2'}]},
  lac: {id:'lac', mode:'word', name:'La lettre manquante', short:'Lettre manquante', emoji:'🕳️',
    one:'lettre trouvée', many:'lettres trouvées', b1:'lettre', bn:'lettres',
    levels:[{k:'mots', n:'Mes mots', e:'📝', c:'#93D8A0'}]},
  bon: {id:'bon', mode:'word', name:'Le bon mot', short:'Le bon mot', emoji:'✅',
    one:'mot trouvé', many:'mots trouvés', b1:'mot', bn:'mots',
    levels:[{k:'mots', n:'Mes mots', e:'📝', c:'#F7A8C8'}]},
  mju: {id:'mju', mode:'gram', name:'Le mot juste', short:'Mot juste', emoji:'🧩',
    one:'phrase réussie', many:'phrases réussies', b1:'phrase', bn:'phrases', levels:CLS},
  plu: {id:'plu', mode:'gram', name:'Les accords', short:'Accords', emoji:'🔢',
    one:'mot bien écrit', many:'mots bien écrits', b1:'mot', bn:'mots', levels:CLS},
  nat: {id:'nat', mode:'gram', name:'La nature des mots', short:'Nature', emoji:'🏷️',
    one:'mot reconnu', many:'mots reconnus', b1:'mot', bn:'mots', levels:CLS},
  phr: {id:'phr', mode:'gram', name:'La phrase en ordre', short:'Phrase en ordre', emoji:'🔀',
    one:'phrase remise en ordre', many:'phrases remises en ordre', b1:'phrase', bn:'phrases', levels:CLS},
  tps: {id:'tps', mode:'gram', name:'Le bon temps', short:'Bon temps', emoji:'🔄',
    one:'phrase réussie', many:'phrases réussies', b1:'phrase', bn:'phrases', levels:CLS.slice(1)},
  cnj: {id:'cnj', mode:'gram', name:'Conjugue-moi', short:'Conjugaison', emoji:'✍️',
    one:'verbe conjugué', many:'verbes conjugués', b1:'verbe', bn:'verbes', levels:CLS.slice(1)},
  suj: {id:'suj', mode:'gram', name:'Sujet, verbe et compagnie', short:'Sujet et verbe', emoji:'🔍',
    one:'mot trouvé', many:'mots trouvés', b1:'mot', bn:'mots', levels:CLS.slice(1)},
  lex: {id:'lex', mode:'gram', name:'Les mots malins', short:'Mots malins', emoji:'🧱',
    one:'bonne réponse', many:'bonnes réponses', b1:'réponse', bn:'réponses', levels:CLS.slice(1)},
  add: {id:'add', mode:'math', name:'Additions', short:'Additions', emoji:'➕', sign:'+', color:'#93D8A0',
    one:'addition réussie', many:'additions réussies', b1:'addition', bn:'additions',
    levels:[
      {k:'dix',    n:'Découverte', sub:'Sommes jusqu’à 10', e:'🌱', min:2,  max:10, dots:true},
      {k:'vingt',  n:'Super',      sub:'Sommes jusqu’à 20', e:'🌟', min:6,  max:20},
      {k:'trente', n:'Champion',   sub:'Sommes jusqu’à 30', e:'🚀', min:11, max:30}
    ]},
  sub: {id:'sub', mode:'math', name:'Soustractions', short:'Soustractions', emoji:'➖', sign:'−', color:'#7FC8F8',
    one:'soustraction réussie', many:'soustractions réussies', b1:'soustraction', bn:'soustractions',
    levels:[
      {k:'dix',    n:'Découverte', sub:'Nombres jusqu’à 10', e:'🌱', min:3,  max:10, dots:true},
      {k:'vingt',  n:'Super',      sub:'Nombres jusqu’à 20', e:'🌟', min:8,  max:20},
      {k:'trente', n:'Champion',   sub:'Nombres jusqu’à 30', e:'🚀', min:15, max:30}
    ]},
  mul: {id:'mul', mode:'math', name:'Multiplications', short:'Multiplications', emoji:'✖️', sign:'×', color:'#F7A8C8',
    one:'multiplication réussie', many:'multiplications réussies', b1:'multiplication', bn:'multiplications',
    levels:[
      {k:'t1', n:'Découverte', sub:'Tables de 2, 5 et 10', e:'🌱', tables:[2,5,10],            bmin:1, bmax:10},
      {k:'t2', n:'Super',      sub:'Tables de 2 à 5',      e:'🌟', tables:[2,3,4,5],           bmin:2, bmax:10},
      {k:'t3', n:'Champion',   sub:'Tables de 2 à 10',     e:'🚀', tables:[2,3,4,5,6,7,8,9,10], bmin:2, bmax:10}
    ]}
};
const defLevel = G => G.def || G.levels[0].k;
const levelOf = (G, k) => G.levels.find(l => l.k === k);

/* ---------- Stockage (localStorage avec repli mémoire) ---------- */
// Version « un seul fichier » (jeux-explorateurs.html) : les pages sont embarquées dans le fichier et échangées sans changer d'adresse
// (utile quand le téléphone/la tablette n'ouvre qu'un fichier isolé et ne retrouve pas les autres pages).
const NAV = window.__jxNav;                          // défini seulement par le fichier tout-en-un
const goTo = (url, replace) => NAV ? NAV(url) : (replace ? location.replace(url) : (location.href = url));
const HASH = NAV ? (window.__jxHash || '') : location.hash;
if(NAV) document.addEventListener('click', e => {
  const a = e.target.closest && e.target.closest('a[href]');
  if(a && !/^(https?:|#)/.test(a.getAttribute('href'))){ e.preventDefault(); NAV(a.getAttribute('href')); }
});
if(window.__jxStop) window.__jxStop();               // arrête les minuteries de la page précédente
const mem = window.__jxMem || (window.__jxMem = {}); // repli mémoire conservé d'une page à l'autre
const store = {
  get(k, d){ try{ const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; }catch(e){ return k in mem ? mem[k] : d; } },
  set(k, v){ try{ localStorage.setItem(k, JSON.stringify(v)); }catch(e){ mem[k] = v; } }
};
const scores = () => store.get(KEY, {});
const bkey = (gid, lk) => gid + ':' + lk;
const bestOf = (gid, lk) => (scores()[bkey(gid, lk)] || []).reduce((m, e) => Math.max(m, e.s), 0);

// Reprise des scores des anciens fichiers (jeu des pays, additions) s'ils existent sur cet ordinateur
(function migrate(){
  if(store.get(KEY + '.migrated', false)) return;
  const all = scores(); let changed = false;
  const take = (oldKey, prefix) => {
    const o = store.get(oldKey, null);
    if(o && typeof o === 'object') Object.keys(o).forEach(k => {
      if(Array.isArray(o[k]) && !all[prefix + k]){ all[prefix + k] = o[k]; changed = true; }
    });
  };
  take('geoexplorateurs.v1', 'geo:');
  take('superadditions.v1', 'add:');
  if(changed) store.set(KEY, all);
  const nm = store.get('geoexplorateurs.v1.name', '') || store.get('superadditions.v1.name', '');
  if(nm && !store.get(KEY + '.name', '')) store.set(KEY + '.name', nm);
  store.set(KEY + '.migrated', true);
})();

/* ---------- Joueurs ---------- */
const PKEY = KEY + '.players', CKEY = KEY + '.player';
const players = () => store.get(PKEY, []);
// Les anciennes versions ne gardaient que le dernier prénom : on le reprend comme premier joueur
(function(){ const old = store.get(KEY + '.name', ''); if(old && !players().length) store.set(PKEY, [old]); })();
let player = store.get(CKEY, '');
let assist = !!store.get(KEY + '.assist', false);      // mode aidé des jeux de géographie
if(!players().includes(player)) player = '';
if(PAGE !== 'home' && !player) goTo('index.html', true);   // pas de joueur choisi : retour au choix du joueur
function setPlayer(n){ player = n; store.set(CKEY, n); refreshWho(); }
function refreshWho(){ document.querySelectorAll('.who').forEach(w => w.textContent = '👤 ' + player + (w.tagName === 'BUTTON' ? ' · changer' : '')); }
function addPlayer(){
  const inp = $('newName'), name = inp.value.trim().slice(0, 14);
  if(!name) { inp.focus(); return; }
  const list = players(), known = list.find(n => n.toLowerCase() === name.toLowerCase());
  if(!known){ list.push(name); store.set(PKEY, list); }
  inp.value = ''; setPlayer(known || name); enterHome();
}
const AVATARS = ['🦊','🐼','🦁','🐯','🐸','🐙','🦄','🐧','🐨','🦉'], AVCOL = ['#FFD97D','#8FD3FF','#93D8A0','#F7A8C8','#B8A9F2','#FFB48A'];
function buildPlayers(){
  const pl = $('plist'); pl.textContent = '';
  players().forEach((n, i) => {
    const b = el('button', 'zone'); b.style.setProperty('--zc', AVCOL[i % AVCOL.length]);
    b.append(el('div', 'emo', AVATARS[i % AVATARS.length]), el('div', 'zn', n));
    b.addEventListener('click', () => { audio(); setPlayer(n); enterHome(); });
    pl.appendChild(b);
  });
  $('plTagline').textContent = players().length ? 'Qui joue ? Choisis ton prénom, ou ajoute un joueur.' : 'Bienvenue ! Ajoute ton prénom pour commencer.';
}
function enterHome(){ $('hello').textContent = 'Salut ' + player + ' ! À quoi veux-tu jouer ?'; show('home'); }
$('btnAddPlayer').addEventListener('click', addPlayer);
$('newName').addEventListener('keydown', e => { if(e.key === 'Enter') addPlayer(); });
$('btnSwitch').addEventListener('click', () => { buildPlayers(); show('players'); });
// Sur les autres pages de menu, la pastille du joueur renvoie au choix du joueur (index.html sans #menu)
document.querySelectorAll('.who').forEach(w => { if(w.id !== 'btnSwitch') w.addEventListener('click', () => goTo('index.html')); });
refreshWho();

/* ---------- Sons ---------- */
let ac = window.__jxAc || null, muted = !!store.get(KEY + '.muted', false);
function audio(){
  if(!ac){ try{ ac = new (window.AudioContext || window.webkitAudioContext)(); window.__jxAc = ac; }catch(e){} }
  if(ac && ac.state === 'suspended') ac.resume();
  return ac;
}
function beep(freq, t0, dur, type, vol){
  const a = audio(); if(!a || muted) return;
  const o = a.createOscillator(), g = a.createGain(), t = a.currentTime + t0;
  o.type = type || 'sine'; o.frequency.value = freq;
  g.gain.setValueAtTime(0.0001, t);
  g.gain.linearRampToValueAtTime(vol || 0.15, t + 0.012);
  g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g); g.connect(a.destination);
  o.start(t); o.stop(t + dur + 0.03);
}
const sfx = {
  ok(){ beep(660,0,.12); beep(880,.09,.2); },
  ko(){ beep(260,0,.16,'triangle',.18); beep(190,.12,.26,'triangle',.18); },
  key(){ beep(520,0,.04,'sine',.05); },
  tick(){ beep(1000,0,.05,'square',.05); },
  count(){ beep(520,0,.14,'sine',.14); },
  go(){ beep(784,0,.2,'sine',.16); },
  end(){ [523,659,784,1047].forEach((f,i)=>beep(f,i*.13,.28)); }
};
/* ---------- Nouveau record : feu d'artifice (canvas) + texte qui jaillit lettre par lettre ---------- */
let fxRaf = 0, fxTimer = 0, fxEnd = 0;
function boom(){                                     // détonation : bruit court, filtré
  const a = audio(); if(!a || muted || a.state !== 'running') return;
  const len = Math.floor(a.sampleRate * .5), buf = a.createBuffer(1, len, a.sampleRate), d = buf.getChannelData(0);
  for(let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3);
  const s = a.createBufferSource(), f = a.createBiquadFilter(), g = a.createGain();
  s.buffer = buf; f.type = 'lowpass'; f.frequency.value = 600 + Math.random() * 600; g.gain.value = .2;
  s.connect(f); f.connect(g); g.connect(a.destination); s.start();
}
sfx.fanfare = () => { [523, 659, 784, 1047].forEach((f, i) => beep(f, i * .11, .3, 'triangle', .16)); [784, 1047, 1319, 1568].forEach(f => beep(f, .5, .7, 'triangle', .1)); };
function stopFx(){
  cancelAnimationFrame(fxRaf); clearTimeout(fxTimer); clearTimeout(fxEnd); fxRaf = 0;
  const o = $('recordfx'); o.hidden = true; o.classList.remove('out');
}
function recordFx(unit){
  stopFx();
  const ov = $('recordfx'), cv = $('fxCanvas'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const word = (box, txt, d0) => {
    box.textContent = ''; box.setAttribute('aria-label', txt);
    [...txt].forEach((ch, i) => {
      const s = el('span', 'rl', ch === ' ' ? ' ' : ch); s.setAttribute('aria-hidden', 'true');
      s.style.animationDelay = (d0 + i * .07) + 's, ' + (1.6 + i * .12) + 's'; box.appendChild(s);
    });
  };
  word($('recW1'), 'Nouveau', .2); word($('recW2'), 'Record !', .75);
  $('recSub').textContent = fmt(S.score) + ' ' + unit;
  cv.hidden = calm; ov.hidden = false; ov.classList.remove('out');
  sfx.fanfare();
  ov.onpointerdown = stopFx;                         // un toucher ferme l'animation
  const life = calm ? 3500 : 7000;
  fxEnd = setTimeout(() => { ov.classList.add('out'); fxEnd = setTimeout(stopFx, 700); }, life);
  if(calm) return;
  const dpr = Math.min(2, window.devicePixelRatio || 1), W = innerWidth, H = innerHeight, ctx = cv.getContext('2d');
  cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
  const rockets = [], parts = [], t0 = performance.now(); let last = t0, nextLaunch = t0 + 100, booms = 0;
  function explode(x, y){
    const hue = rnd(0, 360), n = rnd(60, 90), two = Math.random() < .5;
    for(let i = 0; i < n; i++){
      const a = Math.PI * 2 * i / n + Math.random() * .1, sp = (two && i % 2 ? .55 : 1) * (130 + Math.random() * 110);
      parts.push({x, y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, life: 1, decay: .5 + Math.random() * .45, h: (hue + (two && i % 2 ? 40 : 0)) % 360, s: 1.6 + Math.random() * 1.8});
    }
    if(booms++ < 8) boom();
  }
  (function frame(now){
    const dt = Math.min(.05, (now - last) / 1000); last = now;
    if(now < t0 + 5200 && now >= nextLaunch){ rockets.push({x: W * (.12 + Math.random() * .76), y: H, ty: H * (.12 + Math.random() * .36), vx: (Math.random() - .5) * 40}); nextLaunch = now + 350 + Math.random() * 350; }
    ctx.globalCompositeOperation = 'destination-out'; ctx.fillStyle = 'rgba(0,0,0,.22)'; ctx.fillRect(0, 0, W, H);   // les traînées s'effacent doucement
    ctx.globalCompositeOperation = 'lighter';
    for(let i = rockets.length - 1; i >= 0; i--){
      const r = rockets[i]; r.y -= H * .95 * dt; r.x += r.vx * dt;
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(r.x, r.y, 2.4, 0, 7); ctx.fill();
      if(r.y <= r.ty){ explode(r.x, r.y); rockets.splice(i, 1); }
    }
    for(let i = parts.length - 1; i >= 0; i--){
      const p = parts[i]; p.vy += 170 * dt; p.vx *= .992; p.x += p.vx * dt; p.y += p.vy * dt; p.life -= p.decay * dt;
      if(p.life <= 0){ parts.splice(i, 1); continue; }
      ctx.fillStyle = 'hsla(' + p.h + ',100%,' + (55 + 25 * p.life) + '%,' + p.life + ')';
      ctx.beginPath(); ctx.arc(p.x, p.y, p.s * (.4 + p.life * .6), 0, 7); ctx.fill();
    }
    fxRaf = requestAnimationFrame(frame);
  })(last);
}
function refreshMute(){ document.querySelectorAll('.muteBtn').forEach(b => b.textContent = muted ? '🔇' : '🔊'); }
document.querySelectorAll('.muteBtn').forEach(b => b.addEventListener('click', () => { muted = !muted; store.set(KEY + '.muted', muted); refreshMute(); if(!muted) sfx.count(); }));
refreshMute();

/* ---------- Thème Halloween (manoir hanté) ---------- */
const TKEY = KEY + '.theme';
let theme = ['halloween', 'noel'].includes(store.get(TKEY, 'classic')) ? store.get(TKEY, 'classic') : 'classic';   // 'classic' | 'halloween' | 'noel'
let decor = null, xmas = null, ghostTimer = 0, santaTimer = 0, xmusicTimer = 0;
const DECOR_HTML = '<div class="moon"></div><span class="bat b1">🦇</span><span class="bat b2">🦇</span>'
  + '<div class="fog f1"></div><div class="fog f2"></div>'
  + '<svg class="web" viewBox="0 0 120 120"><g stroke="rgba(255,255,255,.38)" stroke-width="1" fill="none"><path d="M0 0 L120 0 M0 0 L110 40 M0 0 L85 85 M0 0 L40 110 M0 0 L0 120"/>'
  + '<path d="M28 0 Q22 22 0 28 M55 0 Q44 44 0 55 M85 0 Q66 66 0 85 M112 0 Q88 88 0 112"/></g></svg>'
  + '<div class="spider s1"><i></i>🕷️</div><div class="spider s2"><i></i>🕷️</div><div class="spider s3"><i></i>🕷️</div>'
  + '<div class="gleyes e1"></div><div class="gleyes e2"></div><div class="gleyes e3"></div>'
  + '<svg class="manor" viewBox="0 0 400 240" preserveAspectRatio="xMaxYMax meet"><g fill="#06030d">'
  + '<rect x="110" y="120" width="180" height="120"/><polygon points="100,122 200,60 300,122"/>'
  + '<rect x="60" y="90" width="52" height="150"/><polygon points="52,92 86,30 120,92"/>'
  + '<rect x="290" y="105" width="44" height="135"/><polygon points="282,107 312,50 342,107"/>'
  + '<rect x="250" y="60" width="14" height="40"/><rect x="0" y="228" width="400" height="12"/></g>'
  + '<path d="M365 240 V170 M365 192 l-24 -24 M365 182 l28 -30 M393 152 l8 -12 M341 168 l-10 -20" stroke="#06030d" stroke-width="5" fill="none" stroke-linecap="round"/>'
  + '<g fill="#FFC857"><rect class="win" x="135" y="150" width="18" height="26"/><rect class="win" x="247" y="150" width="18" height="26" style="animation-delay:-1.3s"/>'
  + '<rect class="win" x="77" y="120" width="14" height="22" style="animation-delay:-2.6s"/><rect class="win" x="303" y="135" width="12" height="20" style="animation-delay:-.7s"/>'
  + '<circle class="win" cx="200" cy="100" r="10" style="animation-delay:-3.2s"/></g></svg>'
  + '<div class="pk pk1"><i class="glow"></i>🎃</div><div class="pk pk2"><i class="glow"></i>🎃</div>';
// « Ouuuuh » : une voix qui monte puis retombe, avec un vibrato lent. Silencieux tant qu'aucun clic n'a débloqué le son.
function ooh(sec){
  if(!ac || ac.state !== 'running' || muted) return;
  const t = ac.currentTime, d = sec || 2.2;
  const o = ac.createOscillator(), f = ac.createBiquadFilter(), g = ac.createGain(), lfo = ac.createOscillator(), lg = ac.createGain();
  o.type = 'sawtooth';
  o.frequency.setValueAtTime(170, t); o.frequency.linearRampToValueAtTime(290, t + d * .35); o.frequency.linearRampToValueAtTime(200, t + d);
  f.type = 'lowpass'; f.Q.value = 5; f.frequency.setValueAtTime(380, t); f.frequency.linearRampToValueAtTime(820, t + d * .4); f.frequency.linearRampToValueAtTime(300, t + d);
  lfo.frequency.value = 5.5; lg.gain.value = 9; lfo.connect(lg); lg.connect(o.frequency);
  g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.1, t + d * .3); g.gain.linearRampToValueAtTime(0.07, t + d * .65); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
  o.connect(f); f.connect(g); g.connect(ac.destination);
  o.start(t); lfo.start(t); o.stop(t + d + .05); lfo.stop(t + d + .05);
}
// Petite musique de boîte à musique (valse mineure) : jouée seulement dans les menus, une fois le son débloqué par un clic
const NOTE = {A3:220, C4:261.6, E4:329.6, Ab4:415.3, A4:440, B4:493.9, C5:523.3, D5:587.3, Eb5:622.3, E5:659.3};
const PHRASES = [
  [['E5',0],['C5',1],['A4',2],['B4',3],['C5',4],['B4',5],['A4',6],['Ab4',7],['B4',8],['E5',10]],
  [['A4',0],['C5',1],['E5',2],['D5',3],['C5',4],['B4',5],['C5',6],['D5',7],['B4',8],['A4',10]],
  [['E5',0],['Eb5',1],['E5',2],['Eb5',3],['E5',4],['B4',5],['D5',6],['C5',7],['A4',8],['A4',10]]
];
let musicTimer = 0, phraseIx = 0;
function musicTick(){
  clearTimeout(musicTimer);
  if(theme !== 'halloween') return;
  if(!ac || ac.state !== 'running' || muted || $('game').classList.contains('active') || document.hidden){ musicTimer = setTimeout(musicTick, 800); return; }
  const beat = .42, ph = PHRASES[phraseIx++ % PHRASES.length];
  ph.forEach(([n, b]) => beep(NOTE[n] || 622.3, b * beat, 1.1, 'sine', .06));
  [0, 3, 6, 9].forEach(b => { beep(NOTE.A3, b * beat, 1.0, 'triangle', .06); beep(NOTE.E4, (b + 1) * beat, .5, 'triangle', .022); beep(NOTE.C4, (b + 2) * beat, .5, 'triangle', .022); });
  musicTimer = setTimeout(musicTick, 14 * beat * 1000);
}
// Orage lointain : éclair doux (jamais de clignotement rapide) puis grondement
function thunder(){
  if(!ac || ac.state !== 'running' || muted) return;
  const len = Math.floor(ac.sampleRate * 2.6), buf = ac.createBuffer(1, len, ac.sampleRate), d = buf.getChannelData(0);
  for(let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 2);
  const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain();
  s.buffer = buf; f.type = 'lowpass'; f.frequency.value = 160; g.gain.value = .85;
  s.connect(f); f.connect(g); g.connect(ac.destination); s.start();
}
let lightTimer = 0, flashEl = null, boltBox = null;
function drawBolt(){                                 // un éclair en zigzag, avec une branche, à une place différente à chaque fois
  const NS = 'http://www.w3.org/2000/svg', pts = [];
  let x = rnd(12, 88), y = 0; pts.push([x, y]);
  while(y < 64){ y += rnd(6, 11); x = Math.max(3, Math.min(97, x + rnd(-9, 9))); pts.push([x, y]); }
  const line = a => 'M' + a.map(p => p[0] + ' ' + p[1]).join(' L');
  const k = rnd(2, pts.length - 3), br = [pts[k]];
  for(let i = 0, bx = pts[k][0], by = pts[k][1]; i < 3; i++){ bx = Math.max(3, Math.min(97, bx + rnd(-3, 12) * (Math.random() < .5 ? -1 : 1))); by += rnd(5, 9); br.push([bx, by]); }
  boltBox.textContent = '';
  [line(pts), line(br)].forEach((d, i) => {
    const p = document.createElementNS(NS, 'path'); p.setAttribute('d', d); p.setAttribute('class', i ? 'bolt branch' : 'bolt'); boltBox.appendChild(p);
  });
}
function scheduleLightning(ms){
  clearTimeout(lightTimer);
  lightTimer = setTimeout(() => {
    if(theme === 'halloween' && flashEl && !document.hidden && !$('game').classList.contains('active') && !matchMedia('(prefers-reduced-motion: reduce)').matches){
      // deux éclats espacés d'un peu plus d'un tiers de seconde (jamais plus de 3 par seconde)
      drawBolt();
      flashEl.animate([{opacity:0}, {opacity:.5, offset:.12}, {opacity:.06, offset:.3}, {opacity:.38, offset:.42}, {opacity:0}], {duration: 1300});
      boltBox.animate([{opacity:0}, {opacity:1, offset:.1}, {opacity:.3, offset:.3}, {opacity:1, offset:.4}, {opacity:0}], {duration: 1300});
      setTimeout(thunder, 650);
    }
    scheduleLightning(rnd(9000, 20000));
  }, ms);
}
sfx.spooky = () => { beep(392, 0, .35, 'triangle', .08); beep(311, .25, .4, 'triangle', .08); beep(233, .55, .8, 'triangle', .08); };
// Un fantôme traverse l'écran, ou surgit au milieu en grossissant
function surge(){
  if(matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const size = rnd(90, 170), g = el('div', 'ghost', '👻'), dur = rnd(3600, 5200);
  g.style.fontSize = size + 'px'; document.body.appendChild(g);
  let an;
  if(Math.random() < .5){
    const left = Math.random() < .5, x0 = left ? -size * 1.5 : innerWidth + size * .5, x1 = left ? innerWidth + size * .5 : -size * 1.5, fr = [];
    g.style.top = rnd(6, 60) + 'vh';
    for(let i = 0; i <= 8; i++){ const k = i / 8, w = Math.sin(k * Math.PI * 3);
      fr.push({transform:'translate(' + (x0 + (x1 - x0) * k) + 'px,' + (w * 40) + 'px) scaleX(' + (left ? 1 : -1) + ') rotate(' + (w * 8) + 'deg)', opacity: k < .1 || k > .9 ? 0 : .85}); }
    an = g.animate(fr, {duration: dur, easing:'linear'});
  } else {
    g.style.left = rnd(8, 75) + 'vw'; g.style.top = rnd(12, 60) + 'vh';
    an = g.animate([{transform:'scale(.2)', opacity:0}, {transform:'scale(1.1)', opacity:.9, offset:.4}, {transform:'scale(1.7) translateY(-30px)', opacity:0}], {duration: 2600, easing:'ease-out'});
  }
  an.onfinish = () => g.remove();
  ooh(dur / 1000 * .55);
}
function scheduleGhost(ms){
  clearTimeout(ghostTimer);
  ghostTimer = setTimeout(() => {
    if(theme === 'halloween' && !document.hidden && !$('game').classList.contains('active')) surge();   // jamais pendant une partie
    scheduleGhost(rnd(9000, 22000));
  }, ms);
}
/* ---------- Thème Noël : nuit étoilée, neige, guirlande, sapin ; le Père Noël passe en traîneau (html[data-theme="noel"]) ---------- */
const XLIGHTS = ['#ff4d5e', '#ffd34d', '#4dd67a', '#5ab8ff'];
// Un pin de bowling de Noël : rouge à bandeau blanc et bonnet, ou vert à bandeau doré et étoile (origine = le pied du pin)
const XPIN = {
  r: '<path d="M-9,0 C-13,-14 -12,-28 -6,-38 C-3,-44 -3,-48 -5,-54 A8,8 0 1 1 5,-54 C3,-48 3,-44 6,-38 C12,-28 13,-14 9,0 Z" fill="#D7263D" stroke="#8f1424" stroke-width="1.5"/>'
   + '<path d="M-11,-25 Q0,-21 11,-25 L11,-18 Q0,-14 -11,-18 Z" fill="#fff"/><path d="M-8,-66 L0,-86 L8,-66 Z" fill="#D7263D"/><rect x="-9.5" y="-69" width="19" height="5" rx="2.5" fill="#fff"/><circle cx="0" cy="-87" r="3.4" fill="#fff"/>',
  g: '<path d="M-9,0 C-13,-14 -12,-28 -6,-38 C-3,-44 -3,-48 -5,-54 A8,8 0 1 1 5,-54 C3,-48 3,-44 6,-38 C12,-28 13,-14 9,0 Z" fill="#23904F" stroke="#145a33" stroke-width="1.5"/>'
   + '<path d="M-11,-25 Q0,-21 11,-25 L11,-18 Q0,-14 -11,-18 Z" fill="#FFD34D"/><polygon points="0,-84 2.6,-77 10,-77 4,-72 6.2,-65 0,-69 -6.2,-65 -4,-72 -10,-77 -2.6,-77" fill="#FFD34D"/>'
};
const xpin = (x, y, kind, d) => '<g transform="translate(' + x + ' ' + y + ') scale(1.7)"><g class="pin" style="animation-delay:' + d + 's">' + XPIN[kind] + '</g></g>';
// Guirlande lumineuse du sapin : des ampoules posées le long d'une courbe, dont la couleur change en continu
function xlights(a, c, b, n, off){
  let s = '';
  for(let i = 0; i < n; i++){
    const t = (i + .5) / n, u = 1 - t, x = u * u * a[0] + 2 * u * t * c[0] + t * t * b[0], y = u * u * a[1] + 2 * u * t * c[1] + t * t * b[1] + 4;
    s += '<g transform="translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ')"><g class="xl" style="animation-delay:-' + (((i * 3 + off) % 8) * .5).toFixed(1) + 's"><circle r="9" fill="currentColor" opacity=".3"/><circle r="4.2" fill="currentColor"/></g></g>';
  }
  return s;
}
// Peu de flocons, mais gros : 15 flocons à six branches de tailles différentes (les plus gros tombent plus vite et sont plus visibles),
// chacun avec sa position, sa durée, son balancement et son retard ; seulement des transformations CSS (légères pour l'affichage).
const XFLAKES = '<div class="flakes">' + Array.from({length: 15}, (_, i) => {
  const s = 30 + (i * 13) % 36, k = (s - 30) / 36, t = 18 - k * 7;
  return '<i style="--x:' + ((i * 61.8 + 7) % 96).toFixed(1) + 'vw;--s:' + s + 'px;--t:' + t.toFixed(1) + 's;--d:-' + ((i * 1.7) % t).toFixed(1) + 's;--w:' + (18 + (i * 11) % 36) + 'px;--o:' + (.55 + k * .4).toFixed(2) + '"></i>';
}).join('') + '</div>';
// La lune au bonnet de Père Noël : de temps en temps elle bâille (bouche grande ouverte, yeux plissés, petits « z » qui s'envolent) ; tout en CSS
const XMOON = '<svg class="xmoon" viewBox="0 -12 200 212"><defs><radialGradient id="xmg" cx="38%" cy="34%" r="75%"><stop offset="0" stop-color="#FFFBE6"/><stop offset="1" stop-color="#EBD488"/></radialGradient>'
  + '<radialGradient id="xmh" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE9A0" stop-opacity=".45"/><stop offset="1" stop-color="#FFE9A0" stop-opacity="0"/></radialGradient></defs>'
  + '<circle cx="100" cy="108" r="98" fill="url(#xmh)"/><g class="xmb"><circle cx="100" cy="108" r="70" fill="url(#xmg)"/>'
  + '<g fill="#E2C86F" opacity=".45"><circle cx="64" cy="132" r="9"/><circle cx="142" cy="96" r="7"/><circle cx="132" cy="146" r="5"/><circle cx="58" cy="94" r="5"/></g>'
  + '<circle cx="70" cy="122" r="10" fill="#ff9aa8" opacity=".35"/><circle cx="130" cy="122" r="10" fill="#ff9aa8" opacity=".35"/>'
  + '<ellipse class="xeye" cx="80" cy="106" rx="6" ry="7.5" fill="#5a4a1c"/><ellipse class="xeye" cx="120" cy="106" rx="6" ry="7.5" fill="#5a4a1c"/>'
  + '<ellipse class="xmo" cx="100" cy="134" rx="9" ry="3" fill="#8a3a30"/><ellipse class="xmo" cx="100" cy="137" rx="6" ry="2" fill="#f07a8a"/>'
  + '<path d="M46 52 C50 14 86 -2 118 6 C140 12 154 22 158 38 L146 54 Z" fill="#D7263D" stroke="#8f1424" stroke-width="2"/>'
  + '<rect x="36" y="42" width="116" height="22" rx="11" fill="#fff" stroke="#e3e9f5" stroke-width="2" transform="rotate(-8 94 53)"/><circle cx="160" cy="40" r="11" fill="#fff" stroke="#e3e9f5" stroke-width="2"/></g>'
  + '<g fill="#fff" font-family="sans-serif" font-weight="900"><text class="xz" x="150" y="86" font-size="26">z</text><text class="xz" x="166" y="64" font-size="20" style="animation-delay:.25s">z</text></g></svg>';
const XMAS_HTML = '<div class="stars"></div>' + XMOON + XFLAKES
  + '<div class="lights">' + Array.from({length: 26}, (_, i) => '<i style="--c:' + XLIGHTS[i % 4] + ';--d:' + ((i * .37) % 1.8).toFixed(2) + 's"></i>').join('') + '</div>'
  // Bonhomme de neige (à gauche) et sa piste de bowling : de temps en temps il enlève sa tête et la fait rouler sur les quilles de Noël (classe « play », voir bowl())
  + '<svg class="xbowl" viewBox="0 0 640 440" preserveAspectRatio="xMinYMax meet"><ellipse cx="320" cy="433" rx="330" ry="14" fill="#EAF3FF"/>'
  + xpin(430, 430, 'r', 0) + xpin(486, 420, 'g', .25) + xpin(542, 430, 'r', .5) + xpin(598, 420, 'g', .75)
  + '<g class="xarmL"><path d="M84,200 L8,152 M34,168 L24,184 M22,160 L4,170" stroke="#6B3E1E" stroke-width="7" stroke-linecap="round" fill="none"/></g>'
  + '<g class="xarmR"><path d="M196,200 L272,152 M246,168 L256,184 M258,160 L276,170" stroke="#6B3E1E" stroke-width="7" stroke-linecap="round" fill="none"/></g>'
  + '<g fill="#fff" stroke="#C5D6EE" stroke-width="3"><circle cx="140" cy="334" r="96"/><circle cx="140" cy="210" r="68"/></g>'
  + '<g fill="#1b1b22"><circle cx="140" cy="196" r="6"/><circle cx="140" cy="226" r="6"/><circle cx="140" cy="256" r="6"/><circle cx="140" cy="320" r="6.5"/><circle cx="140" cy="354" r="6.5"/></g>'
  + '<rect x="92" y="150" width="96" height="20" rx="10" fill="#D7263D"/><rect x="156" y="162" width="18" height="52" rx="7" fill="#D7263D"/><path d="M112,152 v16 M132,152 v16 M152,152 v16 M160,180 h14 M160,196 h14" stroke="#fff" stroke-width="3"/>'
  + '<g class="xhead"><circle cx="140" cy="116" r="48" fill="#fff" stroke="#C5D6EE" stroke-width="3"/>'
  + '<ellipse cx="140" cy="76" rx="54" ry="9" fill="#1b1b22"/><rect x="110" y="14" width="60" height="62" rx="3" fill="#1b1b22"/><rect x="110" y="56" width="60" height="12" fill="#D7263D"/>'
  + '<circle cx="124" cy="110" r="5" fill="#1b1b22"/><circle cx="156" cy="110" r="5" fill="#1b1b22"/><polygon points="140,118 186,126 140,134" fill="#FF8A1F" stroke="#d96a00" stroke-width="1.5"/>'
  + '<circle cx="112" cy="126" r="7" fill="#ff8aa0" opacity=".45"/><circle cx="168" cy="126" r="7" fill="#ff8aa0" opacity=".45"/>'
  + '<g fill="#1b1b22"><circle cx="116" cy="138" r="3"/><circle cx="124" cy="146" r="3"/><circle cx="134" cy="151" r="3"/><circle cx="146" cy="151" r="3"/><circle cx="156" cy="146" r="3"/><circle cx="164" cy="138" r="3"/></g></g></svg>'
  // Sapin décoré, ses guirlandes lumineuses changent de couleur
  + '<svg class="xtree" viewBox="0 0 300 300" preserveAspectRatio="xMaxYMax meet"><ellipse cx="150" cy="292" rx="150" ry="14" fill="#EAF3FF"/>'
  + '<rect x="138" y="250" width="24" height="40" fill="#6B3E1E"/>'
  + '<g stroke="#145a33" stroke-width="2"><polygon points="150,150 52,262 248,262" fill="#1E7A46"/><polygon points="150,95 68,205 232,205" fill="#23904F"/><polygon points="150,45 88,140 212,140" fill="#2BA85B"/></g>'
  + '<g fill="none" stroke="#0c2a1c" stroke-width="2.4" stroke-linecap="round"><path d="M80 238 Q150 270 220 238"/><path d="M96 183 Q150 210 204 183"/><path d="M112 128 Q150 148 188 128"/></g>'
  + xlights([80, 238], [150, 270], [220, 238], 8, 0) + xlights([96, 183], [150, 210], [204, 183], 6, 3) + xlights([112, 128], [150, 148], [188, 128], 5, 5)
  + '<polygon points="150,6 157,26 178,26 161,38 167,58 150,46 133,58 139,38 122,26 143,26" fill="#FFD34D"/>'
  + '<circle class="ball" cx="108" cy="266" r="8" fill="#ff4d5e"/><circle class="ball" cx="192" cy="266" r="8" fill="#5ab8ff" style="animation-delay:-.8s"/>'
  + '<circle class="ball" cx="124" cy="214" r="7" fill="#ffd34d" style="animation-delay:-.4s"/><circle class="ball" cx="176" cy="214" r="7" fill="#ff4d5e" style="animation-delay:-1.2s"/>'
  + '<circle class="ball" cx="150" cy="160" r="6.5" fill="#5ab8ff" style="animation-delay:-2s"/>'
  + '<rect x="62" y="258" width="40" height="32" fill="#E63946"/><rect x="79" y="258" width="6" height="32" fill="#FFD34D"/><rect x="62" y="271" width="40" height="6" fill="#FFD34D"/>'
  + '<rect x="204" y="266" width="34" height="24" fill="#3B82F6"/><rect x="218" y="266" width="6" height="24" fill="#fff"/><rect x="204" y="275" width="34" height="5" fill="#fff"/></svg>';
// Le traîneau du Père Noël : deux rennes (le premier au nez rouge) qui galopent, le traîneau doré et Santa assis avec son sac de cadeaux
const reindeer = (tx, ty, red) => '<g transform="translate(' + tx + ' ' + ty + ')"><g class="rd">'
  + '<g class="lg b"><path d="M-22,8 L-28,44" stroke="#8a5a30" stroke-width="7" stroke-linecap="round"/></g><g class="lg"><path d="M16,8 L22,44" stroke="#8a5a30" stroke-width="7" stroke-linecap="round"/></g>'
  + '<ellipse rx="36" ry="18" fill="#B27340"/><ellipse cy="8" rx="26" ry="7" fill="#D9A56B" opacity=".65"/><circle cx="-37" cy="-6" r="6" fill="#E8D6BD"/>'
  + '<g class="lg"><path d="M-12,8 L-16,44" stroke="#B27340" stroke-width="7" stroke-linecap="round"/></g><g class="lg b"><path d="M26,8 L32,44" stroke="#B27340" stroke-width="7" stroke-linecap="round"/></g>'
  + '<path d="M18,-12 L38,-40 L52,-30 L34,2 Z" fill="#B27340"/><ellipse cx="54" cy="-38" rx="14" ry="10" transform="rotate(-18 54 -38)" fill="#B27340"/>'
  + '<ellipse cx="66" cy="-33" rx="8" ry="6.5" fill="#D9A56B"/>'
  + (red ? '<circle class="rnose" cx="73" cy="-33" r="11" fill="#ff2d2d" opacity=".4"/><circle cx="73" cy="-33" r="5" fill="#ff2d2d"/>' : '<circle cx="72" cy="-33" r="3.4" fill="#3a2416"/>')
  + '<circle cx="57" cy="-41" r="2" fill="#1b1b22"/><ellipse cx="44" cy="-48" rx="4" ry="9" transform="rotate(-28 44 -48)" fill="#B27340"/>'
  + '<path d="M52,-47 L48,-70 M48,-70 L40,-78 M48,-70 L55,-80 M49,-60 L40,-62" stroke="#5E3A1C" stroke-width="3.2" stroke-linecap="round" fill="none"/>'
  + '<path d="M24,-8 L42,-32" stroke="#D7263D" stroke-width="6" stroke-linecap="round"/><circle cx="30" cy="-14" r="4" fill="#FFD34D"/></g></g>';
const SANTA_SVG = '<svg viewBox="0 -14 420 164" xmlns="http://www.w3.org/2000/svg" overflow="visible">'
  + '<g class="spk" fill="#FFD34D"><circle cx="-8" cy="70" r="3.4"/><circle cx="-30" cy="84" r="2.6"/><circle cx="-52" cy="66" r="3"/><circle cx="-70" cy="92" r="2.2"/></g>'
  + reindeer(258, 92, false) + reindeer(338, 88, true)
  + '<path d="M208,58 Q250,66 292,82 M296,86 Q326,92 362,84" stroke="#5a3a1a" stroke-width="2" fill="none"/><path d="M236,76 L262,90" stroke="#6B3E1E" stroke-width="5" stroke-linecap="round"/>'
  + '<path d="M20,132 L190,132 C214,132 232,126 238,108 C241,99 232,94 226,100" stroke="#E0B84A" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M70,132 V112 M170,132 V112" stroke="#E0B84A" stroke-width="4"/>'
  + '<path d="M30,38 C26,10 44,-2 62,4 C76,10 76,28 72,40 Z" fill="#8B5A2B" stroke="#5E3A1C" stroke-width="2"/><rect x="38" y="-8" width="18" height="16" fill="#3B82F6"/><rect x="45" y="-8" width="4" height="16" fill="#fff"/><rect x="58" y="-12" width="16" height="14" fill="#22A35A"/><rect x="64" y="-12" width="4" height="14" fill="#FFD34D"/>'
  + '<path d="M114,70 C112,46 124,30 144,30 C164,30 174,46 172,70 Z" fill="#D7263D" stroke="#8f1424" stroke-width="2"/><rect x="114" y="52" width="58" height="7" fill="#2b2b2b"/><rect x="136" y="50" width="10" height="11" rx="2" fill="#FFD34D"/>'
  + '<circle cx="144" cy="22" r="13" fill="#FFD7B5"/><path d="M130,22 C128,44 160,44 158,22 C152,31 136,31 130,22 Z" fill="#fff" stroke="#ddd"/><circle cx="139" cy="19" r="1.7" fill="#1b1b22"/><circle cx="149" cy="19" r="1.7" fill="#1b1b22"/><circle cx="144" cy="25" r="2.6" fill="#f4a3a3"/>'
  + '<path d="M131,17 C133,2 142,-6 154,-6 C166,-6 170,4 166,10 L158,17 Z" fill="#D7263D" stroke="#8f1424" stroke-width="1.5"/><rect x="129" y="13" width="30" height="7" rx="3.5" fill="#fff"/><circle cx="167" cy="10" r="5" fill="#fff"/>'
  + '<path d="M168,42 Q190,48 206,58" stroke="#D7263D" stroke-width="10" stroke-linecap="round" fill="none"/><circle cx="208" cy="58" r="6.5" fill="#fff"/>'
  + '<path d="M28,72 C40,70 70,66 100,66 L214,66 C226,66 232,64 238,56 C240,70 236,92 222,104 C214,112 204,114 192,114 L52,114 C38,114 32,104 30,92 Z" fill="#D7263D" stroke="#8f1424" stroke-width="2.5"/>'
  + '<path d="M28,72 C40,70 70,66 100,66 L214,66 C226,66 232,64 238,56" stroke="#FFD34D" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M60,98 q14,-18 30,-4 M120,98 q14,-18 30,-4" stroke="#FFD34D" stroke-width="3" fill="none" stroke-linecap="round"/></svg>';
const XNOTE = {C4:261.6, D4:293.7, E4:329.6, F4:349.2, G4:392, A4:440, B4:493.9, C5:523.3, D5:587.3, E5:659.3, F5:698.5, G5:784};
const XTUNES = [   // [note, durée en temps] : « Vive le vent » (Jingle Bells) et « Douce nuit » : deux airs du domaine public
  {b:.34, n:[['E5',1],['E5',1],['E5',2],['E5',1],['E5',1],['E5',2],['E5',1],['G5',1],['C5',1.5],['D5',.5],['E5',4],
    ['F5',1],['F5',1],['F5',1.5],['F5',.5],['F5',1],['E5',1],['E5',1],['E5',.5],['E5',.5],['E5',1],['D5',1],['D5',1],['E5',1],['D5',2],['G5',2]]},
  {b:.27, n:[['G4',1.5],['A4',.5],['G4',1],['E4',3],['G4',1.5],['A4',.5],['G4',1],['E4',3],['D5',2],['D5',1],['B4',3],['C5',2],['C5',1],['G4',3],
    ['A4',2],['A4',1],['C5',1.5],['B4',.5],['A4',1],['G4',1.5],['A4',.5],['G4',1],['E4',3],['A4',2],['A4',1],['C5',1.5],['B4',.5],['A4',1],['G4',1.5],['A4',.5],['G4',1],['E4',3],
    ['D5',2],['D5',1],['F5',1.5],['D5',.5],['B4',1],['C5',6],['C5',2],['G4',1],['E4',3],['G4',1.5],['F4',.5],['D4',1],['C4',6]]}
];
let xIx = 0;
function xmusicTick(){                              // boîte à musique : seulement dans les menus, une fois le son débloqué par un clic
  clearTimeout(xmusicTimer);
  if(theme !== 'noel') return;
  if(!ac || ac.state !== 'running' || muted || $('game').classList.contains('active') || document.hidden){ xmusicTimer = setTimeout(xmusicTick, 800); return; }
  const tune = XTUNES[xIx++ % XTUNES.length]; let t = 0;
  tune.n.forEach(([n, d]) => { const f = XNOTE[n]; beep(f, t * tune.b, Math.min(1.1, d * tune.b + .5), 'sine', .055); beep(f * 2, t * tune.b, .3, 'triangle', .012); t += d; });
  xmusicTimer = setTimeout(xmusicTick, (t * tune.b + 2.5) * 1000);
}
function chime(){ [1568, 2093, 2637].forEach((f, i) => beep(f, i * .12, .5, 'sine', .035)); }
const noelOk = () => theme === 'noel' && !document.hidden && !$('game').classList.contains('active');   // jamais pendant une partie
function santa(){                                   // le Père Noël traverse l'écran en traîneau
  if(matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const wd = rnd(250, 360), s = el('div', 'santa'), dur = rnd(5200, 7400), left = Math.random() < .5, fr = [];
  s.innerHTML = SANTA_SVG;                          // dessin fixe, aucun contenu saisi par un joueur
  s.style.width = wd + 'px'; s.style.top = rnd(4, 40) + 'vh'; document.body.appendChild(s);
  const x0 = left ? -wd * 1.2 : innerWidth + wd * .2, x1 = left ? innerWidth + wd * .2 : -wd * 1.2;
  for(let i = 0; i <= 10; i++){ const k = i / 10, w = Math.sin(k * Math.PI * 2);
    fr.push({transform:'translate(' + (x0 + (x1 - x0) * k) + 'px,' + (w * -26) + 'px) scaleX(' + (left ? 1 : -1) + ') rotate(' + (w * -4) + 'deg)', opacity: k < .05 || k > .95 ? 0 : 1}); }
  const an = s.animate(fr, {duration: dur, easing:'linear'}); an.onfinish = () => s.remove();
}
function bowl(){                                    // le bonhomme de neige enlève sa tête et joue au bowling (12 s d'animation CSS, classe « play »)
  const b = document.querySelector('#xmas .xbowl');
  if(!b || b.classList.contains('play') || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  b.classList.add('play');
  setTimeout(() => { if(noelOk()) knock(); }, 3000);   // l'impact sur les quilles
  setTimeout(() => b.classList.remove('play'), 13600);
}
function knock(){ for(let i = 0; i < 7; i++) beep(160 + Math.random() * 180, i * .05 + Math.random() * .03, .09, 'triangle', .07); setTimeout(chime, 500); }
function shoot(){                                   // étoile filante
  if(matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const s = el('div', 'shoot'); s.style.left = rnd(8, 60) + 'vw'; s.style.top = rnd(4, 30) + 'vh'; document.body.appendChild(s);
  const an = s.animate([{transform:'translate(0,0) rotate(28deg)', opacity:0}, {opacity:1, offset:.15}, {transform:'translate(45vw,24vh) rotate(28deg)', opacity:0}], {duration: 1400, easing:'ease-in'});
  an.onfinish = () => s.remove(); chime();
}
function scheduleSanta(ms){
  clearTimeout(santaTimer);
  santaTimer = setTimeout(() => {
    if(noelOk()){ const r = Math.random(); if(r < .36) santa(); else if(r < .64) bowl(); else if(r < .85) shoot(); else chime(); }
    scheduleSanta(rnd(9000, 22000));
  }, ms);
}
function applyTheme(first){
  document.documentElement.dataset.theme = theme;
  if(theme === 'halloween' && !decor){
    decor = el('div'); decor.id = 'decor'; decor.setAttribute('aria-hidden', 'true');
    decor.innerHTML = DECOR_HTML;                     // texte fixe, aucun contenu saisi par un joueur
    document.body.insertBefore(decor, $('app'));
    flashEl = el('div'); flashEl.id = 'flash'; document.body.appendChild(flashEl);
    boltBox = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); boltBox.id = 'boltbox';
    boltBox.setAttribute('viewBox', '0 0 100 100'); boltBox.setAttribute('preserveAspectRatio', 'none'); document.body.appendChild(boltBox);
  }
  if(theme === 'noel' && !xmas){
    xmas = el('div'); xmas.id = 'xmas'; xmas.setAttribute('aria-hidden', 'true');
    xmas.innerHTML = XMAS_HTML;                       // texte fixe, aucun contenu saisi par un joueur
    document.body.insertBefore(xmas, $('app'));
  }
  document.querySelectorAll('#players .logo .globe, #home .logo .globe, #geoh .logo .globe, #calc .logo .globe, #orth .logo .globe, #gram .logo .globe').forEach(gl => {
    if(!gl.dataset.orig) gl.dataset.orig = gl.textContent;
    gl.textContent = theme === 'halloween' ? '🎃' : theme === 'noel' ? '🎄' : gl.dataset.orig;
  });
  const setBtn = (b, on, icon, label) => { b.textContent = ''; b.append(on ? '☀️' : icon, el('span', 'tl', ' ' + (on ? 'Thème normal' : label))); b.setAttribute('aria-pressed', on); };
  document.querySelectorAll('.themeBtn').forEach(b => setBtn(b, theme === 'halloween', '🎃', 'Halloween'));
  document.querySelectorAll('.noelBtn').forEach(b => setBtn(b, theme === 'noel', '🎄', 'Noël'));
  clearTimeout(ghostTimer); clearTimeout(lightTimer); clearTimeout(musicTimer); clearTimeout(santaTimer); clearTimeout(xmusicTimer);
  if(theme === 'halloween'){ scheduleGhost(first ? rnd(6000, 10000) : 1500); scheduleLightning(rnd(4000, 9000)); musicTick(); }
  else if(theme === 'noel'){ scheduleSanta(first ? rnd(5000, 9000) : 1500); xmusicTick(); }
}
function pickTheme(t){
  theme = theme === t ? 'classic' : t; store.set(TKEY, theme);
  audio(); if(theme === 'halloween') sfx.spooky(); else if(theme === 'noel') chime(); else sfx.count();
  applyTheme(false);
}
document.querySelectorAll('.themeBtn').forEach(b => b.addEventListener('click', () => pickTheme('halloween')));
document.querySelectorAll('.noelBtn').forEach(b => b.addEventListener('click', () => pickTheme('noel')));
document.addEventListener('pointerdown', () => { if(theme !== 'classic') audio(); }, {once: true});   // débloque le son (« ouuuh », grelots, musique)
applyTheme(true);

/* ---------- Navigation & menus ---------- */
function show(id){ document.querySelectorAll('.screen').forEach(s => s.classList.toggle('active', s.id === id)); }
function go(id){ buildMenus(); show(id); }
const home = () => goTo(HOME);
const toMenu = () => S.game && S.game.exit ? goTo(S.game.exit) : go('menu');   // jeux sans menu de niveau (anatomie) : retour au sous-menu

function refreshAssist(){
  const b = $('btnAssist'); b.textContent = assist ? '🤝 Mode aidé : oui (points ÷ 2)' : '🤝 Mode aidé : non';
  b.classList.toggle('on', assist); b.setAttribute('aria-pressed', assist);
}
$('btnAssist').addEventListener('click', () => { assist = !assist; store.set(KEY + '.assist', assist); refreshAssist(); sfx.key(); });
function buildMenus(){
  if(GAMES[PAGE] && GAMES[PAGE].mode !== 'math'){
    const G = GAMES[PAGE], zb = $('zones'); zb.textContent = ''; refreshAssist(); zb.classList.toggle('single', G.levels.length === 1);
    G.levels.forEach(z => {
      const b = el('button', 'zone' + (z.k === G.def ? ' world' : ''));
      b.style.setProperty('--zc', z.c);
      const best = bestOf(G.id, z.k);
      b.append(el('div', 'emo', z.e), el('div', 'zn', z.n), el('div', 'rec', z.free ? 'Tous les mots, sans chrono' : best ? '🏅 Record : ' + fmt(best) : 'Pas encore joué'));
      b.addEventListener('click', () => {
        audio();
        if(G.mode === 'word' && !curWords().length){ goTo('mots.html#vide'); return; }   // pas encore de mots : on va les saisir
        startGame(G.id, z.k);
      });
      zb.appendChild(b);
    });
    if(G.mode === 'word'){                            // jeux d'orthographe : nombre de mots + lien vers la saisie
      const n = curWords().length, m = wMine();
      document.querySelector('#menu .how').textContent = n ? '📝 ' + n + (n > 1 ? ' mots' : ' mot') + ' dans « ' + m.lists[m.cur].n + ' »' : 'Tu n’as pas encore de mots : ajoute-les dans « Mes mots ».';
      const foot = document.querySelector('#menu .menu-foot');
      if(!foot.querySelector('.wmlink')){ const a = el('a', 'chip wmlink', '📝 Mes mots'); a.href = 'mots.html'; foot.prepend(a); }
    }
  } else if(GAMES[PAGE]){
    const G = GAMES[PAGE], ob = $('ops'); ob.textContent = '';
    const card = el('div', 'opcard'); card.style.setProperty('--zc', G.color);
    const head = el('div', 'ophead');
    head.append(el('div', 'opsign', G.sign), el('div', 'opname', G.name));
    card.appendChild(head);
    G.levels.forEach(l => {
      const b = el('button', 'lvl');
      const best = bestOf(G.id, l.k);
      const ln = el('div', 'ln', l.n); ln.appendChild(el('small', null, l.sub));
      b.append(el('span', 'le', l.e), ln, el('span', 'lr', best ? '🏅 ' + best : ''));
      b.addEventListener('click', () => { audio(); startGame(G.id, l.k); });
      card.appendChild(b);
    });
    ob.appendChild(card);
  }
}

/* ---------- Carte : index, vue, zoom, déplacement ---------- */
const byCode = {};
svg.querySelectorAll('path[data-c]').forEach(p => { (byCode[p.dataset.c] = byCode[p.dataset.c] || []).push(p); });
const MAPBOX = DATA.box ? {x0:DATA.box[0], y0:DATA.box[1], x1:DATA.box[2], y1:DATA.box[3]} : {x0:0, y0:0, x1:1000, y1:520};
let zoneView = {x:0,y:0,w:1000,h:520}, view = {x:0,y:0,w:1000,h:520};   // remplacés dès le début d'une partie par le cadrage de la zone
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

function fitView(zone){
  const [x0,y0,x1,y1] = DATA.zones[zone];
  const r = mapwrap.getBoundingClientRect();
  const ar = (r.width / r.height) || 1.6;
  let w = (x1 - x0) * 1.06, h = (y1 - y0) * 1.06;
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  if(w / h < ar) w = h * ar; else h = w / ar;
  return {x:cx - w/2, y:cy - h/2, w, h};
}
function applyView(){ svg.setAttribute('viewBox', view.x + ' ' + view.y + ' ' + view.w + ' ' + view.h); }
function clampPan(){
  view.x = clamp(view.x, MAPBOX.x0 - view.w * .25, MAPBOX.x1 - view.w * .75);
  view.y = clamp(view.y, MAPBOX.y0 - view.h * .25, MAPBOX.y1 - view.h * .75);
}
function zoomAt(factor, cx, cy){
  const r = svg.getBoundingClientRect();
  const fx = (cx - r.left) / r.width, fy = (cy - r.top) / r.height;
  const nw = clamp(view.w * factor, zoneView.w / 12, zoneView.w);
  const nh = nw * view.h / view.w;
  view = {x: view.x + (view.w - nw) * fx, y: view.y + (view.h - nh) * fy, w:nw, h:nh};
  clampPan(); applyView();
}
function zoomCenter(f){ const r = svg.getBoundingClientRect(); zoomAt(f, r.left + r.width/2, r.top + r.height/2); }
svg.addEventListener('wheel', e => {
  e.preventDefault();
  zoomAt(Math.exp(clamp(e.deltaY, -100, 100) * 0.002), e.clientX, e.clientY);
}, {passive:false});
$('zIn').addEventListener('click', () => zoomCenter(0.7));
$('zOut').addEventListener('click', () => zoomCenter(1/0.7));
$('zReset').addEventListener('click', () => { view = {...zoneView}; applyView(); });

let drag = null, dragMoved = false;
svg.addEventListener('pointerdown', e => {
  if(e.pointerType === 'mouse' && e.button !== 0) return;
  drag = {x:e.clientX, y:e.clientY, vx:view.x, vy:view.y};
  dragMoved = false;
});
window.addEventListener('pointermove', e => {
  if(!drag) return;
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
  if(!dragMoved && Math.hypot(dx, dy) < 6) return;
  dragMoved = true; svg.classList.add('dragging');
  const k = view.w / svg.getBoundingClientRect().width;
  view.x = drag.vx - dx * k; view.y = drag.vy - dy * k;
  clampPan(); applyView();
});
window.addEventListener('pointerup', () => {
  if(!drag) return;
  drag = null; svg.classList.remove('dragging');
  setTimeout(() => { dragMoved = false; }, 80);
});
window.addEventListener('resize', () => {
  if($('game').classList.contains('active') && S.game && (S.game.mode === 'geo' || S.game.mode === 'qcm')){ zoneView = fitView(S.zoneKey || S.level.zone || S.level.k); view = {...zoneView}; applyView(); }
});

/* ---------- État de partie ---------- */
const S = {game:null, level:null, pool:[], queue:[], cur:null, q:null, typed:'', recent:[], score:0, wrong:0, t0:0, running:false, locked:true, timerId:null, runId:0, saved:false, entry:null, lastSec:99, from:'menu'};
function later(fn, ms){ const id = S.runId; return setTimeout(() => { if(id === S.runId) fn(); }, ms); }
function shuffle(a){ a = a.slice(); for(let i = a.length - 1; i > 0; i--){ const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function setTarget(label, name, cls){
  $('tLabel').textContent = label; $('tName').textContent = name; $('target').className = 'target' + (cls ? ' ' + cls : '');
  const m = PAGE === 'geo' && S.cur && MEDIA[S.cur], f = $('tFlag');            // pays : le drapeau à gauche du nom
  f.hidden = !m; if(m) f.src = m.i || m;
  const ic = $('tIcon'), ps = PAGE === 'eau' && S.cur && byCode[S.cur], cl = ps && ps[0].classList;      // eaux et montagnes : une icône à gauche du nom
  ic.hidden = !cl; if(cl) ic.textContent = cl.contains('mtn') ? '🏔️' : cl.contains('sea') ? '🌊' : cl.contains('lake') ? '💧' : '🏞️';
}
function setScore(){ $('score').textContent = fmt(S.score); }
function setTime(left){
  $('time').textContent = Math.max(0, Math.ceil(left));
  $('barFill').style.width = Math.max(0, left / TIME * 100) + '%';
  $('bar').className = 'bar' + (left <= 5 ? ' danger' : left <= 15 ? ' warn' : '');
  $('timePill').classList.toggle('danger', left <= 5);
}

function startGame(gid, lk){
  stopFx(); S.runId++; clearInterval(S.timerId);
  S.game = GAMES[gid]; S.level = levelOf(S.game, lk);
  S.score = 0; S.wrong = 0; S.saved = false; S.entry = null;
  S.assist = assist && S.game.mode === 'geo' && !S.game.noAssist;
  S.explore = false; $('game').classList.remove('explore');
  hideTip();
  S.running = false; S.locked = true; S.lastSec = 99; S.typed = ''; S.recent = []; S.zoneKey = null;
  const geo = S.game.mode === 'geo', qcm = S.game.mode === 'qcm';
  $('game').dataset.mode = S.game.mode;
  show('game');
  setScore(); setTime(TIME); $('timeIcon').textContent = '⏱'; $('timePill').title = '';
  if(qcm){
    unmark(); $('qFlag').hidden = true; $('qChoices').textContent = '';
    zoneView = fitView(S.level.zone); view = {...zoneView}; applyView();
    S.pool = capPool(S.level); S.queue = shuffle(S.pool);
    setTarget('Prépare-toi !', S.level.e + ' ' + S.level.n);
  } else if(geo){
    unmark();
    zoneView = fitView(S.level.k); view = {...zoneView}; applyView();
    const scale = svg.getBoundingClientRect().width / view.w;
    S.pool = eligible(S.level, scale); S.queue = shuffle(S.pool);
    $('btnSkip').disabled = true;
    setTarget('Prépare-toi !', S.level.e + ' ' + S.level.n);
  } else if(S.game.mode === 'word' || S.game.mode === 'gram'){
    S.pool = S.game.mode === 'word' ? curWords().slice() : gramPool(S.game, S.level); S.queue = []; S.cur = null; S.w = null;
    if(!S.pool.length){ goTo('mots.html#vide'); return; }
    S.todo = S.level.free ? shuffle(S.pool) : [];        // niveau sans limite : les mots qu'il reste à réussir
    if(S.level.free) setFreeProgress();
    $('wordgame').dataset.g = S.game.id; $('wordgame').dataset.f = S.game.mode; $('wSent').textContent = ''; $('wTip').textContent = ''; $('wTiles').textContent = ''; $('wSlots').textContent = ''; $('wHint').textContent = ''; $('wcard').className = 'wcard';
    setTarget('Prépare-toi !', S.game.emoji + ' ' + S.game.name);
  } else {
    $('qcard').className = 'qcard hide';
    $('hint').textContent = '';
    $('qop').textContent = S.game.sign;
    setTarget('Prépare-toi !', S.game.emoji + ' ' + S.level.n + ' · ' + S.level.sub);
  }
  countdown(() => {
    S.running = true; S.t0 = performance.now();
    if(qcm) nextCapital(); else if(geo) nextTarget(); else if(S.game.mode === 'word') nextWord(); else if(S.game.mode === 'gram') nextGram(); else nextQuestion();
    if(!S.level.free) S.timerId = setInterval(tick, 100);   // le niveau sans limite n'a pas de chrono
  });
}

/* ---------- Mode exploration : pas de chrono, une fiche au survol (ou au toucher) ---------- */
const CONT = {E:'Europe', A:'Asie', F:'Afrique', M:'Amériques', O:'Océanie'};
const FRANCE_KM2 = 551695;
const nf = n => n.toLocaleString('fr-FR');
const up = s => s.charAt(0).toUpperCase() + s.slice(1);
function popText(n){
  if(n >= 1e6){
    const big = n >= 1e9, v = n / (big ? 1e9 : 1e6), t = v >= 10 ? String(Math.round(v)) : v.toFixed(1).replace('.', ',').replace(',0', '');
    return 'environ ' + t + (big ? (v < 2 ? ' milliard' : ' milliards') : (v < 2 ? ' million' : ' millions')) + ' de personnes';
  }
  return 'environ ' + nf(n >= 10000 ? Math.round(n / 1000) * 1000 : n >= 1000 ? Math.round(n / 100) * 100 : n) + ' personnes';
}
function areaText(a, withFrance){
  let s = nf(a < 10 ? a : Math.round(a)).replace('.', ',') + ' km²';
  if(withFrance){
    const r = a / FRANCE_KM2;
    if(r >= 1.5) s += ' (environ ' + (r >= 10 ? nf(Math.round(r)) : r.toFixed(1).replace('.', ',').replace(',0', '')) + ' fois la France)';
    else if(r > 0.67) s += ' (à peu près comme la France)';
    else if(r < 0.002) s += ' (minuscule !)';
    else s += ' (environ ' + nf(Math.round(1 / r)) + ' fois plus petit que la France)';
  }
  return s;
}
function infoRow(dl, label, value){ if(value) dl.append(el('dt', null, label), el('dd', null, value)); }
let infoCode = '';
function hideInfo(){ infoCode = ''; }
function showInfo(code){
  if(code === infoCode) return;
  const c = DATA.countries[code]; if(!c) return;
  infoCode = code;
  const i = INFO[code], ph = PHOTOS[code], geo = PAGE === 'geo', dl = $('infoList'); dl.textContent = '';
  $('infoHint').hidden = true; $('infoBody').hidden = false;
  $('infoName').textContent = c.n;
  const flag = geo && MEDIA[code]; $('infoFlag').hidden = !flag; if(flag) $('infoFlag').src = MEDIA[code];
  $('infoPhoto').hidden = !ph; if(ph) $('infoPhoto').src = ph.i;
  $('infoCredit').textContent = ph ? '📷 ' + (geo ? '' : ph.t + ' · ') + ph.c : '';
  if(i){
    const nb = (i.nb || []).map(k => DATA.countries[k] && DATA.countries[k].n).filter(Boolean);
    if(geo){
      infoRow(dl, 'Capitale', i.cap); infoRow(dl, 'Continent', CONT[c.r]);
      infoRow(dl, 'Habitants', i.pop && popText(i.pop)); infoRow(dl, 'Superficie', i.area && areaText(i.area, code !== 'FRA'));
      infoRow(dl, 'Langues', i.lang && i.lang.slice(0, 4).map(up).join(', ') + (i.lang.length > 4 ? '…' : ''));
      infoRow(dl, 'Monnaie', i.cur && i.cur.map(up).join(', '));
      infoRow(dl, 'Voisins', nb.length ? nb.slice(0, 8).join(', ') + (nb.length > 8 ? '…' : '') : 'aucun voisin par la terre');
    } else {
      infoRow(dl, 'Numéro', code); infoRow(dl, 'Préfecture', i.pref); infoRow(dl, 'Région', i.reg);
      infoRow(dl, 'Habitants', i.pop && popText(i.pop)); infoRow(dl, 'Superficie', i.area && areaText(i.area, false));
      infoRow(dl, 'Voisins', nb.join(', '));
    }
  }
  $('infoFact').textContent = i && i.fact ? '💡 Le savais-tu ? ' + i.fact : (i ? '' : 'Ce territoire n’est pas un pays indépendant.');
  $('infoBox').scrollTop = 0;
}
function exploreAt(e){
  if(!S.explore) return;
  const p = e.target.closest ? e.target.closest('path[data-c]') : null;
  if(p) showInfo(p.dataset.c);                      // dans la mer : on garde la fiche affichée
}
svg.addEventListener('pointermove', exploreAt);
svg.addEventListener('pointerdown', exploreAt);      // sur tablette : on touche un pays pour voir sa fiche
function startExplore(gid){
  S.runId++; clearInterval(S.timerId);
  S.game = GAMES[gid]; S.level = levelOf(S.game, S.game.def);
  S.running = false; S.locked = true; S.assist = false; S.explore = true;
  hideTip(); hideInfo(); unmark();
  $('infoBody').hidden = true; $('infoHint').hidden = false;
  $('game').dataset.mode = 'geo'; $('game').classList.add('explore');
  show('game');
  zoneView = fitView(S.level.k); view = {...zoneView}; applyView();
  setTarget('🔎 Exploration', 'Survole ' + (gid === 'fra' ? 'un département' : 'un pays'));
}
$('btnExplore').addEventListener('click', () => { audio(); startExplore(PAGE); });

function countdown(done){
  const elc = $('count'), steps = ['3','2','1','Go !'];
  let i = 0;
  elc.classList.add('show');
  (function step(){
    const old = $('countTxt');                       // on remplace l'élément pour relancer l'animation
    const fresh = old.cloneNode(false); fresh.id = 'countTxt'; fresh.textContent = steps[i];
    old.parentNode.replaceChild(fresh, old);
    if(i < 3){ sfx.count(); i++; later(step, 700); }
    else { sfx.go(); done(); later(() => elc.classList.remove('show'), 350); }
  })();
}

function tick(){
  if(!S.running) return;
  const left = TIME - (performance.now() - S.t0) / 1000;
  if(left <= 0){ endGame(); return; }
  setTime(left);
  const sec = Math.ceil(left);
  if(sec <= 5 && sec !== S.lastSec){ sfx.tick(); }
  S.lastSec = sec;
}

function bumpScore(){ const pill = $('scorePill'); pill.classList.remove('bump'); void pill.offsetWidth; pill.classList.add('bump'); }

/* ===== Jeu de géographie ===== */
function eligible(level, scale){
  const all = Object.entries(DATA.countries).filter(([k, v]) => v.t && level.reg.includes(v.r));
  let thr = S.game.minpx || MIN_PX2, pool = [];
  while(thr >= 0){
    pool = all.filter(([, v]) => v.a * scale * scale >= thr).map(([k]) => k);
    if(pool.length >= 12 || thr === 0) break;
    thr = Math.max(0, thr - 10);
  }
  return pool;
}
function mark(code, cls){
  const ps = byCode[code] || [];
  ps.forEach(p => { p.classList.add(cls); if(!S.game.keepOrder) p.parentNode.appendChild(p); });   // organes : on garde l'ordre de superposition du dessin
  const dec = ps.length && ps[ps.length - 1].nextElementSibling;           // organes : les détails dessinés par-dessus s'estompent pour que le vert se voie bien
  if(S.game.keepOrder && dec && dec.classList.contains('deco')) dec.classList.add('dim');
}
function unmark(){ clearTimeout(S.hintT); hidePin();  svg.querySelectorAll('.ok,.ko,.show,.gray,.hl').forEach(p => p.classList.remove('ok','ko','show','gray','hl')); svg.querySelectorAll('.deco.dim').forEach(g => g.classList.remove('dim')); }
// Indice des départements : sans clic au bout de 4 s, les zones où le département n'est pas passent en gris
// Pays (mode aidé) : au bout de 4 s, les 2/3 des autres pays de la zone, les plus éloignés du pays demandé, passent en gris
const centers = {};
function centerOf(code){                             // centre du plus grand morceau du pays (la France compte aussi ses îles lointaines : on les ignore)
  if(centers[code]) return centers[code];
  let best = null, area = -1;
  (byCode[code] || []).forEach(p => {
    (p.getAttribute('d').match(/M[^M]+/g) || []).forEach(sub => {          // un sous-tracé par morceau du pays
      const n = sub.match(/-?\d+\.?\d*/g).map(Number); let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for(let i = 0; i + 1 < n.length; i += 2){ x0 = Math.min(x0, n[i]); x1 = Math.max(x1, n[i]); y0 = Math.min(y0, n[i + 1]); y1 = Math.max(y1, n[i + 1]); }
      const a = (x1 - x0) * (y1 - y0);
      if(a > area){ area = a; best = [(x0 + x1) / 2, (y0 + y1) / 2] }
    });
  });
  return centers[code] = best || [0, 0];
}
function grayFar(){
  const t = centerOf(S.cur), dist = k => { const c = centerOf(k); return Math.hypot(c[0] - t[0], c[1] - t[1]); };
  const others = Object.keys(DATA.countries).filter(k => k !== S.cur && byCode[k] && S.level.reg.includes(DATA.countries[k].r));
  others.sort((a, b) => dist(a) - dist(b));
  others.slice(Math.ceil(others.length / 3)).forEach(k => byCode[k].forEach(p => p.classList.add('gray')));
}
function grayOut(){
  if(S.locked || !S.running) return;
  if(S.game.id === 'geo') grayFar();
  else {
    const zone = DATA.countries[S.cur].r;
    svg.querySelectorAll('path[data-c]').forEach(p => { if(DATA.countries[p.dataset.c].r !== zone) p.classList.add('gray'); });
  }
  $('tLabel').textContent = S.game.ask + ' · 💡 indice';
}
function nextTarget(){
  unmark(); hideTip();
  if(!S.queue.length){                              // nouveau tour : on évite de redemander l'organe qui vient de passer
    S.queue = shuffle(S.pool);
    if(S.queue.length > 1 && S.queue[S.queue.length - 1] === S.cur) S.queue.unshift(S.queue.pop());
  }
  S.cur = S.queue.pop();
  setTarget(S.game.ask, DATA.countries[S.cur].n);
  S.locked = false; $('btnSkip').disabled = false;
  const hs = S.game.hintAfter || (S.assist && S.game.assistHint);        // départements : toujours ; pays : seulement en mode aidé
  if(hs) S.hintT = later(grayOut, hs * 1000);
}
function popAtMouse(cx, cy, text){
  const r = mapwrap.getBoundingClientRect();
  const p = el('div', 'pop', text);
  p.style.left = (cx - r.left) + 'px'; p.style.top = (cy - r.top) + 'px';
  mapwrap.appendChild(p); setTimeout(() => p.remove(), 950);
}
function geoGood(e){
  S.locked = true; $('btnSkip').disabled = true;
  S.score += S.assist ? .5 : 1; setScore(); bumpScore();           // mode aidé : chaque bonne réponse vaut un demi-point
  mark(S.cur, 'ok'); sfx.ok(); popAtMouse(e.clientX, e.clientY, S.assist ? '+½' : '+1');
  setTarget('Bravo !', DATA.countries[S.cur].n, 'ok');
  later(nextTarget, 450);
}
function geoBad(clicked){
  S.locked = true; $('btnSkip').disabled = true; S.wrong++;
  const info = DATA.countries[clicked];
  mark(clicked, 'ko'); mark(S.cur, 'show'); sfx.ko();
  setTarget('Tu as cliqué sur : ' + (info ? info.n : '…'), 'C’était : ' + DATA.countries[S.cur].n, 'ko');
  later(nextTarget, 1500);
}
function geoSkip(){
  if(!S.running || S.locked || S.game.mode !== 'geo') return;
  S.locked = true; $('btnSkip').disabled = true;
  mark(S.cur, 'show');
  setTarget('Pas de souci !', 'C’était : ' + DATA.countries[S.cur].n, 'ko');
  later(nextTarget, 1500);
}
svg.addEventListener('click', e => {
  if(dragMoved){ dragMoved = false; return; }
  if(!S.running || S.locked || !S.game || S.game.mode !== 'geo') return;
  const p = e.target.closest ? e.target.closest('path[data-c]') : null;
  if(!p) return;                     // clic dans la mer : on ignore
  if(p.dataset.c === S.cur) geoGood(e); else geoBad(p.dataset.c);
});
$('btnSkip').addEventListener('click', geoSkip);

/* ---------- Mode aidé : nom + drapeau (pays) ou photo (départements) au survol ---------- */
let tipCode = '';
function hideTip(){ tipCode = ''; $('tip').hidden = true; }
function showTip(code, e){
  const c = DATA.countries[code], tip = $('tip'); if(!c){ hideTip(); return; }
  if(code !== tipCode){
    tipCode = code;
    const m = MEDIA[code], img = $('tipImg'), src = m ? (m.i || m) : '';
    $('tipName').textContent = c.n;
    img.hidden = !src; if(src) img.src = src;
    tip.classList.toggle('photo', !!src && PAGE === 'fra');
    tip.hidden = false;
  }
  const r = mapwrap.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
  let x = e.clientX - r.left + 16, y = e.clientY - r.top + 16;
  if(x + w > r.width - 6) x = e.clientX - r.left - w - 16;
  if(y + h > r.height - 6) y = e.clientY - r.top - h - 16;
  tip.style.left = Math.max(4, x) + 'px'; tip.style.top = Math.max(4, y) + 'px';
}
function tipAt(e){
  if(!S.assist || !S.running || (drag && dragMoved)){ hideTip(); return; }
  const p = e.target.closest ? e.target.closest('path[data-c]') : null;
  if(p) showTip(p.dataset.c, e); else hideTip();
}
svg.addEventListener('pointermove', tipAt);
svg.addEventListener('pointerdown', tipAt);          // sur tablette : le doigt posé fait apparaître l'aide
svg.addEventListener('pointerleave', hideTip);

/* ===== Quiz des capitales : un pays (drapeau + carte), 4 capitales au choix ===== */
let capPin = null;
function hidePin(){ if(capPin) capPin.setAttribute('visibility', 'hidden'); }
function showPin(code){                              // repère sur le pays, même quand il est minuscule
  if(!capPin){
    const NS = 'http://www.w3.org/2000/svg'; capPin = document.createElementNS(NS, 'g');
    ['pinring', 'pindot'].forEach(c => { const e = document.createElementNS(NS, 'circle'); e.setAttribute('class', c); capPin.appendChild(e); });
    svg.appendChild(capPin);
  }
  const [x, y] = centerOf(code), k = view.w / 110;
  [[capPin.firstChild, 3.4 * k], [capPin.lastChild, k]].forEach(([c, r]) => { c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('r', r); });
  capPin.removeAttribute('visibility'); svg.appendChild(capPin);
}
function capPool(L){ return Object.keys(CAPS).filter(k => DATA.countries[k] && (L.codes ? L.codes.includes(k) : L.reg.includes(DATA.countries[k].r))); }
function capChoices(code, L){                        // la bonne capitale + 3 autres : de la même région (Europe, continent) ou parmi les pays connus
  const right = CAPS[code], r = DATA.countries[code].r;
  const pool = L.codes ? L.codes : L.reg.length === 1 ? capPool(L) : Object.keys(CAPS).filter(k => DATA.countries[k] && DATA.countries[k].r === r);
  const ok = k => k !== code && CAPS[k] && CAPS[k] !== right;
  const picks = shuffle(pool.filter(ok)).slice(0, 3);
  if(picks.length < 3) shuffle(Object.keys(CAPS).filter(k => ok(k) && !picks.includes(k))).slice(0, 3 - picks.length).forEach(k => picks.push(k));
  return shuffle([right].concat(picks.map(k => CAPS[k])));
}
function nextCapital(){
  unmark();
  if(!S.queue.length){
    S.queue = shuffle(S.pool);
    if(S.queue.length > 1 && S.queue[S.queue.length - 1] === S.cur) S.queue.unshift(S.queue.pop());
  }
  S.cur = S.queue.pop();
  const c = DATA.countries[S.cur], m = MEDIA[S.cur], fl = $('qFlag');
  setTarget('Quelle est la capitale de', c.n);
  fl.hidden = !m; if(m) fl.src = m.i || m;
  S.zoneKey = S.level.reg && S.level.reg.length === 1 ? S.level.zone : ({E:'europe', A:'asie', F:'afrique', M:'ameriques'}[c.r] || 'monde');   // la carte se cadre sur le continent du pays
  zoneView = fitView(S.zoneKey); view = {...zoneView}; applyView();
  mark(S.cur, 'hl'); showPin(S.cur);
  const box = $('qChoices'); box.textContent = '';
  capChoices(S.cur, S.level).forEach(name => {
    const b = el('button', 'choice' + (name.length > 14 ? ' long' : ''), name); b.dataset.n = name;
    b.addEventListener('click', () => pickCap(b)); box.appendChild(b);
  });
  S.locked = false;
}
function popAtEl(elm, text, box){
  box = box || $('qcm'); const r = box.getBoundingClientRect(), b = elm.getBoundingClientRect(), p = el('div', 'pop', text);
  p.style.left = (b.left + b.width / 2 - r.left) + 'px'; p.style.top = (b.top - r.top) + 'px';
  box.appendChild(p); setTimeout(() => p.remove(), 950);
}
function pickCap(b){
  if(!S.running || S.locked || !S.game || S.game.mode !== 'qcm') return;
  S.locked = true;
  const right = CAPS[S.cur];
  if(b.dataset.n === right){
    S.score++; setScore(); bumpScore(); b.classList.add('ok'); sfx.ok(); popAtEl(b, '+1');
    setTarget('Bravo !', right, 'ok'); later(nextCapital, 650);
  } else {
    S.wrong++; b.classList.add('ko');
    [...$('qChoices').children].forEach(x => { if(x.dataset.n === right) x.classList.add('ok'); });
    sfx.ko(); setTarget('Presque ! C’est', right, 'ko'); later(nextCapital, 1700);
  }
}

/* ===== Jeux de calcul ===== */
function qAdd(L){ const s = rnd(L.min, L.max), a = rnd(1, s - 1), b = s - a; return {a, b, r:s, key:[a, b].sort((x, y) => x - y).join('+')}; }
function qSub(L){ const a = rnd(L.min, L.max), b = rnd(1, a - 1); return {a, b, r:a - b, key:a + '-' + b}; }
function qMul(L){
  const t = L.tables[rnd(0, L.tables.length - 1)], m = rnd(L.bmin, L.bmax), swap = Math.random() < .5;
  return {a: swap ? m : t, b: swap ? t : m, r:t * m, key:[t, m].sort((x, y) => x - y).join('x')};
}
function makeQ(){
  const id = S.game.id, L = S.level; let q, tries = 0;
  do{ q = id === 'add' ? qAdd(L) : id === 'sub' ? qSub(L) : qMul(L); tries++; }
  while(S.recent.includes(q.key) && tries < 40);
  S.recent.push(q.key); if(S.recent.length > 8) S.recent.shift();
  return q;
}
function frame(n, clsOf){
  const fr = el('div', 'frame');
  fr.style.gridTemplateColumns = 'repeat(' + Math.min(n, 5) + ', var(--d))';
  for(let i = 0; i < n; i++) fr.appendChild(el('span', 'dot ' + clsOf(i)));
  return fr;
}
function renderFrames(){
  const f = $('frames'); f.textContent = '';
  if(!S.level.dots){ f.classList.remove('on'); return; }
  f.classList.add('on');
  const q = S.q;
  if(S.game.id === 'add'){ f.append(frame(q.a, () => 'a'), frame(q.b, () => 'b')); }
  else if(S.game.id === 'sub'){ f.append(frame(q.a, i => i < q.r ? 'a' : 'x')); }   // les points barrés = ceux qu'on enlève
}
function renderAns(){
  const a = $('ans');
  a.textContent = S.typed || '?';
  a.classList.toggle('empty', !S.typed);
}
function nextQuestion(){
  S.q = makeQ(); S.typed = '';
  $('qa').textContent = S.q.a; $('qb').textContent = S.q.b;
  $('hint').textContent = '';
  $('qcard').className = 'qcard';
  renderAns(); renderFrames();
  setTarget('Calcule !', S.game.emoji + ' ' + S.level.n);
  S.locked = false;
}
function popAtAnswer(text){
  const stage = $('stage'), sr = stage.getBoundingClientRect(), ar = $('ans').getBoundingClientRect();
  const p = el('div', 'pop', text); p.style.fontSize = '44px';
  p.style.left = (ar.left + ar.width / 2 - sr.left) + 'px'; p.style.top = (ar.top + ar.height / 2 - sr.top) + 'px';
  stage.appendChild(p); setTimeout(() => p.remove(), 950);
}
const isMath = () => S.game && S.game.mode === 'math';
function press(d){
  if(!S.running || S.locked || !isMath()) return;
  if(S.typed.length >= String(S.q.r).length) return;
  S.typed += d; sfx.key(); renderAns();
  if(S.typed.length === String(S.q.r).length) check();   // validation automatique
}
function back(){
  if(!S.running || S.locked || !isMath() || !S.typed) return;
  S.typed = S.typed.slice(0, -1); renderAns();
}
function validate(){
  if(!S.running || S.locked || !isMath() || !S.typed) return;
  check();
}
function check(){
  S.locked = true;
  const ok = parseInt(S.typed, 10) === S.q.r;
  const eq = S.q.a + ' ' + S.game.sign + ' ' + S.q.b + ' = ' + S.q.r;
  if(ok){
    S.score++; setScore(); bumpScore();
    $('qcard').className = 'qcard ok';
    sfx.ok(); popAtAnswer('+1');
    setTarget('Bravo !', eq, 'ok');
    later(nextQuestion, 450);
  } else {
    S.wrong++;
    $('qcard').className = 'qcard ko';
    $('hint').textContent = 'La réponse est ' + S.q.r;
    sfx.ko();
    setTarget('Presque !', eq, 'ko');
    later(nextQuestion, 1500);
  }
}

(function buildPad(){
  const pad = $('pad');
  ['1','2','3','4','5','6','7','8','9','del','0','go'].forEach(k => {
    const b = el('button');
    b.dataset.k = k;
    if(k === 'del'){ b.className = 'del'; b.textContent = '⌫'; b.setAttribute('aria-label', 'Effacer'); }
    else if(k === 'go'){ b.className = 'go'; b.textContent = '✓'; b.setAttribute('aria-label', 'Valider'); }
    else b.textContent = k;
    pad.appendChild(b);
  });
  pad.addEventListener('pointerdown', e => {
    const b = e.target.closest('button'); if(!b) return;
    e.preventDefault();
    const k = b.dataset.k;
    if(k === 'del') back(); else if(k === 'go') validate(); else press(k);
  });
})();
document.addEventListener('keydown', e => {
  if(!$('game').classList.contains('active') || !isMath()) return;
  if(/^[0-9]$/.test(e.key)){ e.preventDefault(); press(e.key); }
  else if(e.key === 'Backspace'){ e.preventDefault(); back(); }
  else if(e.key === 'Enter'){ e.preventDefault(); validate(); }
});

/* ===== Orthographe : les jeux utilisent les mots saisis dans « Mes mots » ===== */
// Mots du joueur : {cur: liste active, lists: [{n: nom, w: [mots]}]} ; les clés « p: » et « w: » évitent les noms réservés (prénom ou mot « constructor »…).
const WKEY = KEY + '.words', MKEY = KEY + '.wmiss';
const isL = c => /\p{L}/u.test(c);
function wMine(){
  const m = store.get(WKEY, {})['p:' + player];
  const r = m && Array.isArray(m.lists) && m.lists.length ? m : {cur:0, lists:[{n:'Ma liste', w:[]}]};
  if(!(r.cur >= 0 && r.cur < r.lists.length)) r.cur = 0;
  return r;
}
function wSave(m){ const a = store.get(WKEY, {}); a['p:' + player] = m; store.set(WKEY, a); }
const curWords = () => { const m = wMine(); return m.lists[m.cur].w; };
// Déterminants : rattachés au mot qui suit (« le chat », « l'ami »). Dans les jeux ils sont lus et déjà écrits (grisés), jamais à saisir.
const DETS = 'le la les un une des du mon ma mes ton ta tes son sa ses notre nos votre vos leur leurs ce cet cette ces'.split(' ');
function splitDet(s){                              // « le chat » → {det:'le', base:'chat'} ; « l'ami » → {det:"l'", base:'ami'}
  let m = s.match(/^l'(\p{L}.*)$/u); if(m) return {det: "l'", base: m[1]};
  m = s.match(/^(\S+) (\S.*)$/u); if(m && DETS.includes(m[1])) return {det: m[1], base: m[2]};
  return {det: '', base: s};
}
function parseWords(text){                         // « chat, le maison\nécole » → ['chat','le maison','école']
  const out = [], seen = new Set(); let skipped = 0, merged = 0;
  const clean = raw => raw.normalize('NFC').toLocaleLowerCase('fr').replace(/’/g, "'").replace(/[^\p{L}'-]/gu, '').replace(/^['-]+|['-]+$/g, '');
  text.split(/[,;\n\r]+/).forEach(seg => {         // la virgule et le retour à la ligne séparent toujours deux mots ; l'espace aussi, sauf après un déterminant
    const toks = seg.split(/\s+/).filter(Boolean).map(clean);
    for(let i = 0; i < toks.length; i++){
      let w = toks[i];
      if(DETS.includes(w) && toks[i + 1] && !DETS.includes(toks[i + 1])){ w += ' ' + toks[i + 1]; i++; merged++; }
      const b = splitDet(w).base;
      if(b.length > 24 || (b.match(/\p{L}/gu) || []).length < 2){ skipped++; continue; }
      if(!seen.has(w)){ seen.add(w); out.push(w); }
    }
  });
  return {words: out, skipped, merged};
}
// Mots ratés : ils reviennent plus souvent (jusqu'à 3 fois dans un tour) ; chaque réussite en retire un cran.
const missMine = () => store.get(MKEY, {})['p:' + player] || {};
const missOf = w => missMine()['w:' + w] || 0;
function missAdd(w, d){ const a = store.get(MKEY, {}), k = 'p:' + player, m = a[k] || (a[k] = {}); m['w:' + w] = Math.max(0, Math.min(6, (m['w:' + w] || 0) + d)); store.set(MKEY, a); }

function stopSpeech(){ try{ if(window.speechSynthesis) speechSynthesis.cancel(); }catch(e){} }
const DIC_HINT = 'Écoute, puis écris le mot';
function flashWord(w){                             // sans voix française (ou son coupé) : le mot s'affiche un instant
  const h = $('wHint'); h.textContent = w.word; h.classList.add('flash');
  later(() => { if(S.w === w){ h.classList.remove('flash'); h.textContent = DIC_HINT; } }, 2200);
}
function sayWord(w, quiet){                         // quiet : si on ne peut pas parler, on n'affiche pas le mot (lettres mélangées : ce serait la réponse)
  const ss = window.speechSynthesis; let spoke = false;
  if(ss && !muted && window.SpeechSynthesisUtterance){
    try{
      const vs = ss.getVoices(), fr = vs.find(v => /^fr/i.test(v.lang));
      if(fr || !vs.length){                        // liste de voix pas encore chargée : on tente quand même en français
        ss.cancel(); const u = new SpeechSynthesisUtterance(w.word); u.lang = 'fr-FR'; u.rate = .8; if(fr) u.voice = fr;
        ss.speak(u); spoke = true;
      }
    }catch(e){}
  }
  if(!spoke && !quiet) flashWord(w);
}
const isWord = () => S.game && S.game.mode === 'word';

function nextWord(){
  if(S.level.free) S.cur = S.todo[0];                 // sans limite : toujours le premier mot qu'il reste à réussir
  else {
    if(!S.queue.length) S.queue = shuffle(S.pool.flatMap(w => Array(1 + Math.min(2, missOf(w))).fill(w)));
    let i = S.queue.length - 1;
    if(S.queue[i] === S.cur){ const j = S.queue.findIndex(w => w !== S.cur); if(j >= 0) i = j; }   // jamais deux fois de suite le même mot
    S.cur = S.queue.splice(i, 1)[0];
  }
  const id = S.game.id, word = S.cur, sp = splitDet(word), chars = [...sp.base], letters = chars.filter(isL);   // le déterminant (« le », « l' »…) est lu et affiché mais pas à saisir
  const w = S.w = {word, det: sp.det, chars, letters, typed:[], hole:-1, fill:'', placed:[], tiles:[], right:''};
  $('wcard').className = 'wcard'; $('wordgame').dataset.g = id; $('wordgame').dataset.f = 'word'; $('wSent').textContent = ''; $('wTip').textContent = '';
  const tiles = $('wTiles'); tiles.textContent = '';
  if(id === 'dic'){
    setTarget('La dictée', '🔊 Écoute');
    $('wHint').textContent = DIC_HINT; renderSlots(); sayWord(w);
  } else if(id === 'mel'){
    setTarget('Remets en ordre', '🔤');
    $('wHint').textContent = 'Écoute le mot, puis touche les lettres dans le bon ordre';
    let t; let tries = 0;
    do{ t = shuffle(letters); tries++; }while(t.join('') === letters.join('') && new Set(letters).size > 1 && tries < 20);
    w.tiles = t;
    t.forEach((ch, k) => { const b = el('button', 'wt', ch); b.dataset.t = k; b.addEventListener('click', () => melPlace(k)); tiles.appendChild(b); });
    renderSlots(); sayWord(w, true);                 // le mot est lu pour aider
  } else if(id === 'lac'){
    setTarget('La lettre manquante', '🕳️');
    $('wHint').textContent = 'Quelle lettre manque ?';
    w.hole = rnd(0, letters.length - 1); w.right = letters[w.hole];
    shuffle([w.right].concat(lookalikes(w.right))).forEach(ch => {
      const b = el('button', 'wt', ch); b.dataset.l = ch; b.addEventListener('click', () => lacPick(b)); tiles.appendChild(b);
    });
    renderSlots();
  } else {
    setTarget('Le bon mot', '✅');
    $('wHint').textContent = 'Quelle écriture est la bonne ?';
    w.right = word;
    const pre = sp.det ? sp.det + (sp.det.endsWith("'") ? '' : ' ') : '';   // le déterminant reste devant chaque proposition : seul le mot change
    shuffle([word].concat(misspell(sp.base, 2).map(v => pre + v))).forEach(s => {
      const b = el('button', 'choice' + (s.length > 14 ? ' long' : ''), s); b.dataset.w = s; b.addEventListener('click', () => bonPick(b)); tiles.appendChild(b);
    });
  }
  S.locked = false;
}
function renderSlots(reveal){                      // reveal : on montre le bon mot (après une erreur)
  const w = S.w, id = S.game.id, box = $('wSlots'); box.textContent = ''; box.style.setProperty('--n', w.chars.length + [...w.det].length + 1);
  [...w.det].forEach(c => box.appendChild(el('span', isL(c) ? 'wslot full pre' : 'wslot fixed', c)));   // déterminant : déjà écrit, grisé
  if(w.det && !w.det.endsWith("'")) box.appendChild(el('span', 'wslot fixed', ''));
  let k = 0;
  w.chars.forEach(c => {
    if(!isL(c)){ box.appendChild(el('span', 'wslot fixed', c)); return; }
    const i = k++, hole = id === 'lac' && i === w.hole;
    const ch = reveal ? w.letters[i] : id === 'lac' ? (hole ? w.fill : w.letters[i]) : w.typed[i];
    const s = el('span', 'wslot' + (ch ? ' full' : '') + (hole ? ' hole' : ''), ch || '');
    if(id === 'mel' && !reveal && ch) s.addEventListener('click', () => melRemove(i));
    box.appendChild(s);
  });
}
function wResult(ok){
  S.locked = true; const w = S.w, card = $('wcard');
  missAdd(w.word, ok ? -1 : 1);
  if(ok){
    S.score++; setScore(); bumpScore(); sfx.ok(); card.className = 'wcard ok'; popAtEl(card, '+1', $('wordgame'));
    setTarget('Bravo !', w.word, 'ok');
    if(S.level.free){ S.todo = S.todo.filter(x => x !== w.word); setFreeProgress(); if(!S.todo.length){ later(endFree, 900); return; } }   // tous les mots sont réussis : fin
    later(nextWord, 700);
  } else {
    S.wrong++; sfx.ko(); card.className = 'wcard ko'; renderSlots(true);
    if(S.level.free){ S.todo = S.todo.filter(x => x !== w.word); S.todo.splice(Math.min(2, S.todo.length), 0, w.word); }   // le mot raté reviendra dans quelques mots
    setTarget('Presque ! C’est', w.word, 'ko'); later(nextWord, 2000);
  }
}
function setFreeProgress(){                         // niveau sans limite : à la place du chrono, les mots qu'il reste à écrire
  $('timeIcon').textContent = '📝'; $('time').textContent = S.todo.length; $('timePill').title = 'Mots qu’il reste à écrire';
  $('barFill').style.width = (S.pool.length - S.todo.length) / S.pool.length * 100 + '%'; $('bar').className = 'bar'; $('timePill').classList.remove('danger');
}
function endFree(){
  S.elapsed = Math.round((performance.now() - S.t0) / 1000);   // durée de la partie, mesurée à la réussite du dernier mot
  S.running = false; S.locked = true; stopSpeech(); sfx.end();
  setTarget('🎉 Bravo !', 'Tous les mots sont écrits');
  later(showEnd, 900);
}
function wPress(ch){                               // dictée : une lettre tapée
  if(!S.running || S.locked || !isWord() || S.game.id !== 'dic') return;
  const w = S.w; if(w.typed.length >= w.letters.length) return;
  w.typed.push(ch); sfx.key(); renderSlots();
  if(w.typed.length === w.letters.length) wResult(w.typed.join('') === w.letters.join(''));
}
function wBack(){
  if(!S.running || S.locked || !isWord()) return;
  const w = S.w;
  if(S.game.id === 'dic' && w.typed.length){ w.typed.pop(); renderSlots(); }
  else if(S.game.id === 'mel' && w.placed.length) melRemove(w.placed.length - 1);
}
function melSync(){
  const w = S.w;
  w.typed = w.placed.map(t => w.tiles[t]);
  [...$('wTiles').children].forEach((b, t) => b.classList.toggle('used', w.placed.includes(t)));
  renderSlots();
}
function melPlace(t){
  if(!S.running || S.locked || !isWord() || S.game.id !== 'mel') return;
  const w = S.w; if(w.placed.includes(t) || w.placed.length >= w.letters.length) return;
  w.placed.push(t); sfx.key(); melSync();
  if(w.placed.length === w.letters.length) wResult(w.typed.join('') === w.letters.join(''));
}
function melRemove(i){
  if(!S.running || S.locked || !isWord() || S.game.id !== 'mel') return;
  S.w.placed.splice(i, 1); melSync();
}
function lacPick(b){
  if(!S.running || S.locked || !isWord() || S.game.id !== 'lac') return;
  const w = S.w, ok = b.dataset.l === w.right;
  [...$('wTiles').children].forEach(x => { if(x.dataset.l === w.right) x.classList.add('ok'); });
  if(!ok) b.classList.add('ko');
  w.fill = w.right; wResult(ok);
}
function bonPick(b){
  if(!S.running || S.locked || !isWord() || S.game.id !== 'bon') return;
  const w = S.w, ok = b.dataset.w === w.right;
  [...$('wTiles').children].forEach(x => { if(x.dataset.w === w.right) x.classList.add('ok'); });
  if(!ok) b.classList.add('ko');
  wResult(ok);
}
// Fausses lettres : les accents d'une même lettre d'abord (e é è ê), puis des lettres du même genre (voyelle / consonne)
const ACC = ['eéèêë', 'aàâ', 'uùû', 'iîï', 'oôœ', 'cç'];
function lookalikes(ch){
  const fam = ACC.find(f => f.includes(ch)) || '', out = shuffle([...fam].filter(x => x !== ch)).slice(0, 2);
  const cls = 'aeiouyàâéèêëîïôœùû'.includes(ch) ? 'aeiouy' : 'bcdfghjklmnpqrstvz';
  shuffle([...cls].filter(x => x !== ch && !out.includes(x))).forEach(x => { if(out.length < 3) out.push(x); });
  return out;
}
// Fausses écritures : lettres inversées ou oubliées, consonne doublée, accent changé, sons qu'on confond (c/s, an/en, ou/on…)
// Fausses écritures du « bon mot » : de VRAIES fautes d'orthographe d'élève, jamais des fautes de frappe. Fabriquées par règles :
// accents oubliés ou changés (école → ecole), sons écrits autrement (c/s, an/en, é/er, au/eau/o, ph/f…), consonnes doublées ou oubliées (ballon → balon),
// lettres muettes oubliées ou changées (grand → grant, chat → cha). Pas de dictionnaire : la prononciation n'est pas vérifiée.
const VOY = 'aeiouyàâéèêëîïôœùû', isVoy = c => !!c && VOY.includes(c), isCons = c => !!c && isL(c) && !VOY.includes(c);
const NX = (w, i, f, set) => set.includes(w[i + f.length] || '-');        // la lettre qui suit est dans « set »
const FIN = (w, i, f) => i + f.length === w.length;                      // à la fin du mot
const FAUTES = [   // [famille, bonne écriture, [fausses écritures], condition(mot, position, bonne écriture)]
  ['acc', 'é', ['e', 'è']], ['acc', 'è', ['e', 'é']], ['acc', 'ê', ['e', 'è']], ['acc', 'à', ['a']], ['acc', 'â', ['a']], ['acc', 'ô', ['o']], ['acc', 'î', ['i']],
  ['acc', 'û', ['u']], ['acc', 'ù', ['u']], ['acc', 'ë', ['e']], ['acc', 'ï', ['i']], ['acc', 'ç', ['c', 'ss']],
  ['son', 'c', ['s'], (w, i, f) => NX(w, i, f, 'eiy')], ['son', 's', ['c'], (w, i, f) => NX(w, i, f, 'ei') && !isVoy(w[i - 1])], ['son', 'c', ['k'], (w, i, f) => NX(w, i, f, 'aou')],
  ['son', 'qu', ['k']], ['son', 'g', ['j'], (w, i, f) => NX(w, i, f, 'ei')], ['son', 'j', ['g'], (w, i, f) => NX(w, i, f, 'ei')],
  ['son', 'ph', ['f']], ['son', 'th', ['t']], ['son', 'ien', ['ian']],
  ['son', 'an', ['en'], (w, i) => isCons(w[i + 2])], ['son', 'en', ['an'], (w, i) => !'ié'.includes(w[i - 1] || '-') && isCons(w[i + 2])],
  ['son', 'am', ['em'], (w, i, f) => NX(w, i, f, 'bp')], ['son', 'em', ['am'], (w, i, f) => NX(w, i, f, 'bp')], ['son', 'm', ['n'], (w, i, f) => NX(w, i, f, 'bp')],
  ['son', 'in', ['ain', 'ein'], (w, i) => !'ae'.includes(w[i - 1] || '-') && !isVoy(w[i + 2])], ['son', 'ain', ['ein', 'in']], ['son', 'ein', ['ain']],
  ['son', 'eau', ['o', 'au']], ['son', 'au', ['o', 'eau'], (w, i) => w[i - 1] !== 'e'], ['son', 'o', ['au', 'eau'], (w, i, f) => FIN(w, i, f) && isCons(w[i - 1])],
  ['son', 'oi', ['oa']], ['son', 'œu', ['eu']], ['son', 'œ', ['oe']], ['son', 'y', ['i']],
  ['son', 'ai', ['è', 'é', 'e', 'ei'], (w, i, f) => !'nm'.includes(w[i + 2] || '-')], ['son', 'è', ['ai']], ['son', 'ê', ['ai']],
  ['son', 'é', ['er', 'ez'], FIN], ['son', 'er', ['é', 'ez'], FIN], ['son', 'ez', ['er', 'é'], FIN], ['son', 'ée', ['é'], FIN],
  ['son', 'tion', ['sion']], ['son', 's', ['z'], (w, i) => isVoy(w[i - 1]) && isVoy(w[i + 1])],
  ['dbl', 'll', ['l']], ['dbl', 'mm', ['m']], ['dbl', 'nn', ['n']], ['dbl', 'tt', ['t']], ['dbl', 'pp', ['p']], ['dbl', 'rr', ['r']], ['dbl', 'ff', ['f']],
  ['mute', 'h', [''], (w, i) => i === 0], ['mute', 'e', [''], (w, i, f) => FIN(w, i, f) && isCons(w[i - 1]) && w.length > 3], ['mute', 'eil', ['eille'], FIN], ['mute', 'nt', ['nd'], FIN], ['mute', 'nd', ['nt'], FIN], ['mute', 'ail', ['aille'], FIN], ['mute', 'x', ['s'], FIN],
  ['mute', 't', ['', 's'], (w, i, f) => FIN(w, i, f) && isVoy(w[i - 1])],
  ['pl', 's', [''], (w, i, f) => FIN(w, i, f) && w.length > 3]
];
function misspell(word, n = 2){                    // renvoie n fausses écritures de familles différentes (accent, son, consonne double, lettre muette…)
  const cands = [];
  const add = (f, s) => { if(s && s !== word && /[aeiouyàâéèêëîïôœùû]/.test(s) && !cands.some(c => c.s === s)) cands.push({f, s}); };
  FAUTES.forEach(([f, from, tos, ok]) => {
    for(let i = word.indexOf(from); i >= 0; i = word.indexOf(from, i + 1))
      if(!ok || ok(word, i, from)) tos.forEach(t => add(f, word.slice(0, i) + t + word.slice(i + from.length)));
  });
  for(let i = 1; i < word.length - 1; i++)         // consonne simple entre deux voyelles : doublée par erreur (animal → annimal)
    if('lmnprtfbdg'.includes(word[i]) && isVoy(word[i - 1]) && (isVoy(word[i + 1]) || word.slice(i + 1) === 'le' || word.slice(i + 1) === 're')) add('dbl', word.slice(0, i + 1) + word.slice(i));   // et table → tabble
  if(cands.length < n && !/[sxz]$/.test(word)) add('pl', word + 's');    // « s » du pluriel ajouté à tort, seulement si on manque de fautes
  if(cands.length < n && !word.endsWith('e')) add('gen', word + 'e');       // « e » muet ajouté à la fin (fleur → fleure)
  if(cands.length < n) for(let i = 0; i < word.length - 1; i++)          // dernier recours : une consonne oubliée dans un groupe (arbre → abre), sauf ch, ph, th, qu…
    if(isCons(word[i]) && isCons(word[i + 1]) && word[i] !== word[i + 1] && !['ch', 'ph', 'th', 'gn', 'qu', 'sh'].includes(word[i] + word[i + 1])) add('gen', word.slice(0, i) + word.slice(i + 1));
  const byFam = {}; shuffle(cands).forEach(c => (byFam[c.f] = byFam[c.f] || []).push(c.s));
  const picked = []; shuffle(Object.keys(byFam)).forEach(f => { if(picked.length < n) picked.push(byFam[f].shift()); });   // une faute de chaque famille d'abord
  shuffle(Object.values(byFam).flat()).forEach(s => { if(picked.length < n) picked.push(s); });
  if(!picked.length) picked.push(word + word[word.length - 1]);          // mot sans faute classique (très rare) : dernière lettre doublée
  return picked;
}
(function buildKeys(){                             // clavier de la dictée : AZERTY + lettres accentuées
  const box = $('wKeys');
  ['azertyuiop', 'qsdfghjklm', 'wxcvbn⌫', 'éèêëàâù', 'çûîïôœ'].forEach(row => {
    const r = el('div', 'row');
    [...row].forEach(k => {
      const b = el('button', k === '⌫' ? 'del' : '', k); b.dataset.k = k;
      if(k === '⌫') b.setAttribute('aria-label', 'Effacer');
      r.appendChild(b);
    });
    box.appendChild(r);
  });
  box.addEventListener('pointerdown', e => {
    const b = e.target.closest('button'); if(!b) return;
    e.preventDefault();
    if(b.dataset.k === '⌫') wBack(); else wPress(b.dataset.k);
  });
})();
$('wListen').addEventListener('click', () => { if(S.running && !S.locked && isWord() && S.w) sayWord(S.w, S.game.id !== 'dic'); });
document.addEventListener('keydown', e => {
  if(!$('game').classList.contains('active') || !isWord() || !S.running || S.locked || e.ctrlKey || e.metaKey || e.altKey) return;
  const id = S.game.id;
  if(e.key === 'Backspace'){ e.preventDefault(); wBack(); return; }
  if(e.key.length !== 1 || !isL(e.key)) return;
  const ch = e.key.toLowerCase();
  if(id === 'dic'){ e.preventDefault(); wPress(ch); }
  else if(id === 'mel'){ const t = S.w.tiles.findIndex((x, k) => x === ch && !S.w.placed.includes(k)); if(t >= 0){ e.preventDefault(); melPlace(t); } }
  else if(id === 'lac'){ const b = [...$('wTiles').children].find(x => x.dataset.l === ch); if(b){ e.preventDefault(); lacPick(b); } }
});

/* ===== Grammaire : exercices écrits à la main (data/grammaire.json, fabriqué par scripts/build-grammaire.py) ===== */
const GHINT = {mju:'Quel mot va dans la phrase ?', plu:'Comment s’écrit le mot ?', nat:'Quelle est la nature du mot en couleur ?', phr:'Touche les mots dans le bon ordre',
  tps:'Choisis le bon temps', cnj:'Conjugue le verbe', lex:'Choisis la bonne réponse'};
const SUJQ = {sujet:'Touche le sujet : qui fait l’action ?', verbe:'Touche le verbe', COD:'Touche le COD : quoi ? qui ?', COI:'Touche le COI : à qui ? de quoi ?',
  attribut:'Touche l’attribut du sujet : comment est-il ?', lieu:'Touche le complément de lieu : où ?', temps:'Touche le complément de temps : quand ?'};
function gramPool(G, L){
  const a = ((GRAM[G.id] || {})[L.k] || []);
  return G.id === 'phr' ? a.map(s => ({s, t: s.split(' ')})) : a.slice();
}
function nextGram(){
  if(!S.queue.length) S.queue = shuffle(S.pool);
  let i = S.queue.length - 1;
  if(S.queue[i] === S.cur && S.queue.length > 1) i = 0;       // jamais deux fois de suite le même exercice
  S.cur = S.queue.splice(i, 1)[0];
  const id = S.game.id, it = S.cur, g = S.w = {item: it, placed: [], tiles: [], blank: null};
  const box = $('wordgame'), tiles = $('wTiles'), sent = $('wSent');
  $('wcard').className = 'wcard'; box.dataset.g = id; box.dataset.f = 'gram';
  $('wTip').textContent = ''; $('wSlots').textContent = ''; $('wHint').textContent = it.h || (id === 'suj' ? SUJQ[it.q] : GHINT[id]); tiles.textContent = ''; sent.textContent = '';
  setTarget(S.game.name, S.game.emoji);
  if(id === 'phr'){
    let t, tries = 0;
    do{ t = shuffle(it.t); tries++; }while(t.join(' ') === it.s && tries < 20);
    g.tiles = t;
    t.forEach((w, k) => { const b = el('button', 'wt', w); b.addEventListener('click', () => phrPlace(k)); tiles.appendChild(b); });
    renderSent();
  } else if(id === 'suj'){                                    // les mots de la phrase sont les boutons
    it.t.forEach((w, k) => { const b = el('button', 'wtk', w); b.dataset.k = k; b.addEventListener('click', () => sujPick(b)); sent.appendChild(b); });
  } else {
    let choices;
    const m = it.s.match(/^(.*?)\*(.+?)\*(.*)$/);
    if(id === 'nat'){ sent.append(m[1], el('span', 'wtarget', m[2]), m[3]); choices = (GRAM.natc || {})[S.level.k] || ['nom', 'verbe', 'adjectif']; }
    else {
      if(it.s.indexOf('___') >= 0){ const p = it.s.split('___'); g.blank = el('span', 'wblank'); sent.append(p[0], g.blank, p[1]); }
      else if(m) sent.append(m[1], el('span', 'wtarget', m[2]), m[3]);
      else sent.append(it.s);
      choices = shuffle([it.r].concat(it.w));
    }
    choices.forEach(c => { const b = el('button', 'wt', c); b.dataset.v = c; b.addEventListener('click', () => gramPick(b)); tiles.appendChild(b); });
  }
  S.locked = false;
}
function gramResult(ok, right, tipKey, tp){
  S.locked = true; const card = $('wcard');
  if(ok){
    S.score++; setScore(); bumpScore(); sfx.ok(); card.className = 'wcard ok'; popAtEl(card, '+1', $('wordgame'));
    setTarget('Bravo !', right, 'ok'); later(nextGram, 700);
  } else {
    S.wrong++; sfx.ko(); card.className = 'wcard ko';
    const tip = tp || (GRAM.tips || {})[tipKey]; if(tip) $('wTip').textContent = '💡 ' + tip;
    setTarget('Presque ! C’est', right, 'ko'); later(nextGram, 2800);       // le temps de lire l'astuce
  }
}
function gramPick(b){                                // mot juste, pluriel, nature : un bouton de réponse
  if(!S.running || S.locked || !S.game || S.game.mode !== 'gram' || S.game.id === 'phr' || S.game.id === 'suj') return;
  const g = S.w, it = g.item, ok = b.dataset.v === it.r;
  [...$('wTiles').children].forEach(x => { if(x.dataset.v === it.r) x.classList.add('ok'); });
  if(!ok) b.classList.add('ko');
  if(g.blank) g.blank.textContent = it.r;
  gramResult(ok, it.r, it.k, it.tp);
}
function sujPick(b){                                    // sujet, verbe, compléments : un mot de la phrase
  if(!S.running || S.locked || !S.game || S.game.id !== 'suj') return;
  const it = S.w.item, ok = it.g.indexOf(+b.dataset.k) >= 0;
  [...$('wSent').children].forEach((x, i) => { if(it.g.indexOf(i) >= 0) x.classList.add('ok'); });
  if(!ok) b.classList.add('ko');
  gramResult(ok, it.g.map(i => it.t[i]).join(' ').replace(/[.,;!?]+$/, ''), it.k);
}
function renderSent(reveal){                         // phrase en ordre : les mots déjà placés (un clic en retire un)
  const g = S.w, sent = $('wSent'); sent.textContent = '';
  const words = reveal ? g.item.t : g.placed.map(k => g.tiles[k]);
  words.forEach((w, i) => {
    const c = el('span', 'wchip', w);
    if(!reveal) c.addEventListener('click', () => phrRemove(i));
    sent.appendChild(c);
  });
  if(!reveal) for(let k = words.length; k < g.item.t.length; k++) sent.appendChild(el('span', 'wchip empty', '   '));
}
function phrSync(){
  const g = S.w;
  [...$('wTiles').children].forEach((b, k) => b.classList.toggle('used', g.placed.includes(k)));
  renderSent();
}
function phrPlace(k){
  if(!S.running || S.locked || !S.game || S.game.id !== 'phr') return;
  const g = S.w; if(g.placed.includes(k) || g.placed.length >= g.item.t.length) return;
  g.placed.push(k); sfx.key(); phrSync();
  if(g.placed.length === g.item.t.length){
    const ok = g.placed.map(x => g.tiles[x]).join(' ') === g.item.s;
    if(!ok) renderSent(true);
    gramResult(ok, g.item.s, 'phr');
  }
}
function phrRemove(i){
  if(!S.running || S.locked || !S.game || S.game.id !== 'phr') return;
  S.w.placed.splice(i, 1); phrSync();
}

/* ---------- Page « Mes mots » : saisie des mots à apprendre ---------- */
function initWords(){
  const inp = $('wmInput'), msg = $('wmMsg');
  if(HASH === '#vide') $('wmTag').textContent = 'Ajoute d’abord quelques mots, puis tu pourras jouer !';
  function render(){
    const m = wMine(), tabs = $('wmTabs'); tabs.textContent = '';
    m.lists.forEach((l, i) => {
      const b = el('button', 'tab' + (i === m.cur ? ' on' : ''), l.n + ' (' + l.w.length + ')');
      b.addEventListener('click', () => { const x = wMine(); x.cur = i; wSave(x); msg.textContent = ''; render(); });
      tabs.appendChild(b);
    });
    if(m.lists.length < 8){ const b = el('button', 'tab', '➕ Nouvelle liste'); b.addEventListener('click', newList); tabs.appendChild(b); }
    const words = m.lists[m.cur].w, box = $('wmList'); box.textContent = '';
    words.forEach((w, i) => {
      const sp = splitDet(w), chip = el('span', 'wmword'), x = el('button', null, '✕');
      if(sp.det) chip.append(el('span', 'wmdet', sp.det + (sp.det.endsWith("'") ? '' : ' ')), sp.base); else chip.append(w);
      x.setAttribute('aria-label', 'Retirer ' + w);
      x.addEventListener('click', () => { const y = wMine(); y.lists[y.cur].w.splice(i, 1); wSave(y); msg.textContent = ''; render(); });
      chip.appendChild(x); box.appendChild(chip);
    });
    $('wmCount').textContent = words.length ? words.length + (words.length > 1 ? ' mots' : ' mot') : 'Aucun mot pour l’instant';
    $('wmDel').textContent = m.lists.length > 1 ? '🗑️ Supprimer cette liste' : '🗑️ Vider la liste';
  }
  function add(){
    const {words, skipped, merged} = parseWords(inp.value);
    if(!words.length){ msg.textContent = inp.value.trim() ? 'Je ne peux pas lire ça : écris des mots avec des lettres.' : 'Écris d’abord un mot !'; inp.focus(); return; }
    const m = wMine(), l = m.lists[m.cur]; let n = 0;
    words.forEach(w => { if(!l.w.includes(w) && l.w.length < 200){ l.w.push(w); n++; } });
    wSave(m); inp.value = ''; audio(); if(n) sfx.ok();
    msg.textContent = n ? '✅ ' + n + (n > 1 ? ' mots ajoutés' : ' mot ajouté') + (skipped ? ' (' + skipped + ' ignoré' + (skipped > 1 ? 's' : '') + ')' : '') + (merged ? ' · le déterminant sera déjà écrit dans les jeux' : '') : 'Ces mots sont déjà dans la liste.';
    render(); inp.focus();
  }
  function newList(){
    const m = wMine(), name = (prompt('Nom de la nouvelle liste ?', 'Liste ' + (m.lists.length + 1)) || '').trim().slice(0, 18);
    if(!name) return;
    m.lists.push({n: name, w: []}); m.cur = m.lists.length - 1; wSave(m); msg.textContent = ''; render(); inp.focus();
  }
  $('wmAdd').addEventListener('click', add);
  inp.addEventListener('keydown', e => { if(e.key === 'Enter' && !e.shiftKey){ e.preventDefault(); add(); } });
  $('wmDel').addEventListener('click', () => {
    const m = wMine();
    if(!confirm(m.lists.length > 1 ? 'Supprimer la liste « ' + m.lists[m.cur].n + ' » ?' : 'Retirer tous les mots de la liste ?')) return;
    if(m.lists.length > 1){ m.lists.splice(m.cur, 1); m.cur = 0; } else m.lists[0].w = [];
    wSave(m); msg.textContent = ''; render();
  });
  render();
}

/* ---------- Quitter / fin de partie ---------- */
$('btnQuit').addEventListener('click', () => {
  S.runId++; clearInterval(S.timerId); S.running = false; hideTip(); stopSpeech();
  S.explore = false; $('game').classList.remove('explore');
  $('count').classList.remove('show'); unmark();
  toMenu();
});
function endGame(){
  clearInterval(S.timerId); S.running = false; S.locked = true; $('btnSkip').disabled = true;
  unmark(); hideTip(); stopSpeech(); sfx.end();
  setTarget('⏰ Temps écoulé !', fmt(S.score) + ' ' + (S.score > 1 ? S.game.many : S.game.one));
  later(showEnd, 1000);
}
function msgFor(n){
  if(n === 0) return 'Pas de panique, on s’entraîne !';
  if(n < 5)  return 'C’est un bon début, continue !';
  if(n < 10) return 'Pas mal du tout !';
  if(n < 20) return 'Super ! Tu es rapide !';
  return 'Incroyable ! Champion ! 🏆';
}
function showEnd(){
  const G = S.game, L = S.level, prev = bestOf(G.id, L.k);
  $('endwrap').classList.remove('boardonly');
  if(L.free){                                          // niveau sans limite : bilan + classement des temps (à part, jamais dans les scores globaux)
    const sec = S.elapsed, n = S.pool.length;
    $('endTitle').textContent = '🎉 Tous les mots !';
    $('endScore').textContent = n;
    $('endUnit').textContent = (n > 1 ? 'mots écrits sans faute' : 'mot écrit sans faute') + ' · ' + L.e + ' ' + L.n;
    $('endErr').textContent = (S.wrong === 0 ? 'Aucune erreur 👏' : S.wrong === 1 ? '1 erreur en chemin' : S.wrong + ' erreurs en chemin') + ' · ⏱ ' + (sec >= 60 ? Math.floor(sec / 60) + ' min ' + (sec % 60) + ' s' : sec + ' s');
    $('endMsg').textContent = S.wrong === 0 ? 'Parfait ! Tous les mots du premier coup !' : 'Bravo, tu connais maintenant tous tes mots !';
    $('endRecord').hidden = true; $('btnMenu').textContent = '📋 Menu';
    const all = store.get(FKEY, {}), k = G.id + ':' + n, list = all[k] || [], entry = {n: player || 'Joueur', t: sec, w: n, e: S.wrong, d: Date.now()};
    list.push(entry); list.sort((a, b) => a.t - b.t || a.e - b.e || a.d - b.d); all[k] = list.slice(0, 30); store.set(FKEY, all);
    const rank = all[k].findIndex(x => x.d === entry.d);
    $('savedMsg').textContent = rank >= 0 ? '✅ Bien joué ' + entry.n + ' ! Tu es n°' + (rank + 1) + ' au classement des temps pour ' + n + (n > 1 ? ' mots.' : ' mot.') : '✅ Enregistré ! (hors du top 30 cette fois)';
    S.saved = true; S.entry = entry;
    renderBoard(G.id, L.k, entry); show('end'); return;
  }
  $('endTitle').textContent = '⏰ Temps écoulé !';
  $('endScore').textContent = fmt(S.score);
  $('endUnit').textContent = (S.score > 1 ? G.many : G.one) + ' · ' + (G.mode !== 'math' ? L.e + ' ' + L.n : G.emoji + ' ' + L.n);
  $('endErr').textContent = (S.wrong === 0 ? 'Aucune erreur 👏' : (S.wrong === 1 ? '1 erreur' : S.wrong + ' erreurs')) + (S.assist ? ' · 🤝 Mode aidé : points ÷ 2' : '');
  $('btnMenu').textContent = G.exit ? '← Anatomie' : '📋 Menu';
  $('endMsg').textContent = msgFor(S.score);
  const record = S.score > 0 && S.score > prev;
  $('endRecord').hidden = !record;
  if(record) fxTimer = setTimeout(() => recordFx(S.score > 1 ? G.many : G.one), 450);   // feu d'artifice + « Nouveau Record ! »
  $('savedMsg').textContent = S.score <= 0 ? 'Trouve au moins 1 point pour entrer au classement.' : '';
  S.saved = false; S.entry = null;
  saveScore();
  if(S.score <= 0) renderBoard(G.id, L.k, null);
  show('end');
}
function saveScore(){
  if(S.saved || S.score <= 0) return;
  const name = player || 'Joueur';
  const all = scores(), k = bkey(S.game.id, S.level.k), list = all[k] || [];
  const entry = {n:name, s:S.score, d:Date.now()};
  if(S.assist) entry.a = 1;
  list.push(entry);
  list.sort((a, b) => b.s - a.s || a.d - b.d);
  all[k] = list.slice(0, 30);
  store.set(KEY, all);
  S.saved = true; S.entry = entry;
  const rank = all[k].findIndex(e => e.d === entry.d);
  $('savedMsg').textContent = rank >= 0 ? '✅ Bien joué ' + name + ' ! Tu es n°' + (rank + 1) + ' au classement.' : '✅ Enregistré ! (hors du top 10 cette fois)';
  renderBoard(S.game.id, S.level.k, entry);
}
$('btnAgain').addEventListener('click', () => { audio(); startGame(S.game.id, S.level.k); });
$('btnMenu').addEventListener('click', toMenu);
$('btnHome').addEventListener('click', home);
$('btnBack').addEventListener('click', () => go(S.from));

/* ---------- Classements ---------- */
const BOARD_SHOWN = 15;                            // lignes affichées ; on en garde 30 par niveau pour les totaux
const AGG = {                                      // classements « tous les jeux d'une famille »
  calc:   {id:'calc',   emoji:'🧮', short:'Tous les calculs',     games:['add','sub','mul']},
  geoall: {id:'geoall', emoji:'🌍', short:'Toute la géographie', games:['geo','fra','cap','eau']},
  anaall: {id:'anaall', emoji:'🦴', short:'Toute l’anatomie',    games:['org','cm2','os5','ske']},
  gramall: {id:'gramall', emoji:'📖', short:'Toute la grammaire',  games:['mju','plu','nat','phr','tps','cnj','suj','lex']},
  orthoall: {id:'orthoall', emoji:'✏️', short:'Toute l’orthographe', games:['dic','mel','lac','bon']}
};
let bGame = 'geo', bLevel = 'total';
// Classement d'un niveau : les meilleurs scores enregistrés. Classement « total » : pour chaque joueur,
// la somme de son meilleur score de chaque niveau (d'un jeu, ou de tous les calculs).
function boardRows(gid, lk){
  const all = scores();
  if(!AGG[gid] && lk !== 'total'){                // un même joueur peut revenir à des rangs différents, mais pas deux fois avec le même score
    const seen = new Set();
    return (all[bkey(gid, lk)] || []).filter(e => { const k = e.n + '\n' + e.s; if(seen.has(k)) return false; seen.add(k); return true; });
  }
  const best = {};
  (AGG[gid] ? AGG[gid].games : [gid]).forEach(g => GAMES[g].levels.forEach(l => {
    const mine = {};
    (all[bkey(g, l.k)] || []).forEach(e => { mine[e.n] = Math.max(mine[e.n] || 0, e.s); });
    Object.keys(mine).forEach(n => { best[n] = (best[n] || 0) + mine[n]; });
  }));
  return Object.keys(best).map(n => ({n, s:best[n]})).sort((x, y) => y.s - x.s || x.n.localeCompare(y.n));
}
// Podium : trois joueurs différents (leur meilleur score) ; s'il y en a moins de trois, on complète avec les scores suivants
const FKEY = KEY + '.free';                         // temps du niveau « sans limite » : { 'dic:12' : [{n, t (secondes), w (mots), e (erreurs), d}] }, à part des scores
const fmtTime = s => s >= 60 ? Math.floor(s / 60) + ' min ' + (s % 60) + ' s' : s + ' s';
function podiumRows(rows, asc){
  const top = [], names = new Set();
  rows.forEach(r => { if(top.length < 3 && !names.has(r.n)){ top.push(r); names.add(r.n); } });
  rows.forEach(r => { if(top.length < 3 && !top.includes(r)) top.push(r); });
  return top.sort((a, b) => asc ? a.s - b.s : b.s - a.s);
}
function renderPodium(all, f, asc){
  const rows = podiumRows(all, asc), pd = $('podium'); pd.textContent = ''; pd.hidden = !rows.length;
  const medals = ['🥇','🥈','🥉'];
  [1, 0, 2].filter(i => rows[i]).forEach(i => {                // ordre d'affichage : 2e, 1er, 3e
    const col = el('div', 'pod p' + (i + 1));
    col.append(el('div', 'pm', medals[i]), el('div', 'pn', rows[i].n + (rows[i].a ? ' 🤝' : '')), el('div', 'ps', f ? f(rows[i].s) : fmt(rows[i].s)), el('div', 'pb', String(i + 1)));
    pd.appendChild(col);
  });
}
function renderTimeBoard(gid, hl){                  // classement des temps du niveau sans limite : le plus rapide d'abord, pour la liste de même longueur
  const n = curWords().length, list = (store.get(FKEY, {})[gid + ':' + n] || []), ol = $('board'); ol.textContent = '';
  $('boardTitle').textContent = '⏱ Meilleurs temps · ' + n + (n > 1 ? ' mots' : ' mot');
  $('btnClear').hidden = !list.length;
  const rows = list.map(e => ({n: e.n, s: e.t, e: e.e, d: e.d}));
  renderPodium(rows, fmtTime, true);
  if(!rows.length){ const li = el('li', 'empty', 'Aucun temps pour l’instant. Sois le premier !'); li.style.display = 'block'; ol.appendChild(li); return; }
  const medals = ['🥇','🥈','🥉'];
  rows.slice(0, BOARD_SHOWN).forEach((e, i) => {
    const li = el('li', hl && e.d === hl.d ? 'me' : '');
    li.append(el('span', 'rk', medals[i] || (i + 1) + '.'), el('span', 'nm', e.n), el('span', 'sc', fmtTime(e.s) + ' · ' + (e.e ? e.e + (e.e > 1 ? ' erreurs' : ' erreur') : 'sans erreur')));
    ol.appendChild(li);
  });
}
function renderBoard(gid, lk, hl){
  const GG = GAMES[gid], hasFree = !!(GG && GG.levels.some(l => l.free)), only = GG ? GG.levels.filter(l => !l.free) : [];
  if(hasFree && lk === 'total' && only.length === 1) lk = only[0].k;   // un seul niveau chronométré : « Total » = ce niveau
  bGame = gid; bLevel = lk; $('boardTitle').textContent = '🏆 Meilleurs scores';
  const G = AGG[gid] || GAMES[gid], total = !!AGG[gid] || lk === 'total';
  // Onglets du haut : accueil = Géographie / Calcul ; page Calcul = Tous / Additions / Soustractions / Multiplications
  const family = a => [[a.id, a.emoji + ' ' + a.short]].concat(a.games.map(g => [g, GAMES[g].emoji + ' ' + GAMES[g].short]));
  const tops = PAGE === 'home' ? [['geoall', '🌍 Géographie'], ['calc', '🧮 Calcul'], ['anaall', '🦴 Anatomie'], ['orthoall', '✏️ Orthographe'], ['gramall', '📖 Grammaire']]
    : PAGE === 'calc' ? family(AGG.calc) : PAGE === 'geoh' ? family(AGG.geoall) : PAGE === 'anah' ? family(AGG.anaall) : PAGE === 'orth' ? family(AGG.orthoall) : PAGE === 'gram' ? family(AGG.gramall) : [];
  const gt = $('gtabs'); gt.textContent = '';
  tops.forEach(([g, label]) => {
    const b = el('button', 'tab' + (g === gid ? ' on' : ''), label);
    b.addEventListener('click', () => renderBoard(g, 'total', null));
    gt.appendChild(b);
  });
  gt.hidden = !tops.length;
  // Onglets de niveau : seulement sur la page d'un jeu (Total + un onglet par niveau)
  const tabs = $('tabs'); tabs.textContent = '';
  const lvls = G.levels ? G.levels.filter(l => !l.free) : [];   // le niveau sans limite n'a pas de score
  const tabList = lvls.length > 1 ? [{k:'total', e:'🏅', n:'Total'}].concat(lvls) : lvls.slice();
  if(hasFree) G.levels.filter(l => l.free).forEach(l => tabList.push({...l, n: 'Temps'}));
  if(GAMES[PAGE] && (lvls.length > 1 || hasFree)) tabList.forEach(l => {
    const b = el('button', 'tab' + (l.k === lk ? ' on' : ''), l.e + ' ' + l.n);
    b.addEventListener('click', () => renderBoard(gid, l.k, S.entry));
    tabs.appendChild(b);
  });
  tabs.hidden = !tabs.children.length;
  if(!AGG[gid] && hasFree && GG.levels.find(l => l.k === lk && l.free)){ renderTimeBoard(gid, hl); return; }
  $('btnClear').hidden = total;                       // on n'efface qu'un niveau, jamais un total
  const rows = boardRows(gid, lk), ol = $('board'); ol.textContent = '';
  renderPodium(rows);
  if(!rows.length){
    const li = el('li', 'empty', 'Aucun score pour l’instant. Sois le premier !'); li.style.display = 'block';
    ol.appendChild(li); return;
  }
  const medals = ['🥇','🥈','🥉'], unit = total ? ['point', 'points'] : [G.b1, G.bn];
  rows.slice(0, BOARD_SHOWN).forEach((e, i) => {
    const me = total ? e.n === player : hl && e.d === hl.d;
    const li = el('li', me ? 'me' : '');
    li.append(el('span', 'rk', medals[i] || (i + 1) + '.'), el('span', 'nm', e.n + (e.a ? ' 🤝' : '')), el('span', 'sc', fmt(e.s) + ' ' + (e.s > 1 ? unit[1] : unit[0])));
    ol.appendChild(li);
  });
}
function showBoardOnly(from, gid){
  S.entry = null; S.from = from;
  $('endwrap').classList.add('boardonly');
  renderBoard(gid, 'total', null);
  show('end');
}
$('btnBoardHome').addEventListener('click', () => showBoardOnly(PAGE, PAGE === 'calc' ? 'calc' : PAGE === 'anah' ? 'anaall' : PAGE === 'orth' ? 'orthoall' : PAGE === 'gram' ? 'gramall' : 'geoall'));
$('btnBoardGame').addEventListener('click', () => showBoardOnly('menu', PAGE));
$('btnClear').addEventListener('click', () => {
  const g = GAMES[bGame];
  if(g && g.levels.some(l => l.k === bLevel && l.free)){          // classement des temps : on n'efface que celui de la liste actuelle
    const n = curWords().length;
    if(!confirm('Effacer tous les temps pour ' + n + (n > 1 ? ' mots ?' : ' mot ?'))) return;
    const all = store.get(FKEY, {}); delete all[bGame + ':' + n]; store.set(FKEY, all);
    renderBoard(bGame, bLevel, null); return;
  }
  if(!confirm('Effacer tous les scores de ce niveau ?')) return;
  const all = scores(); delete all[bkey(bGame, bLevel)]; store.set(KEY, all);
  renderBoard(bGame, bLevel, null);
});

window.__jxStop = () => { stopSpeech(); stopFx(); clearTimeout(ghostTimer); clearTimeout(lightTimer); clearTimeout(musicTimer); clearTimeout(santaTimer); clearTimeout(xmusicTimer); clearInterval(S.timerId); clearTimeout(S.hintT); S.runId++; };
buildMenus();
buildPlayers();
if(PAGE === 'mots') initWords();
if(PAGE === 'orth'){ const n = curWords().length; $('orthCount').textContent = n ? '📝 ' + n + (n > 1 ? ' mots' : ' mot') + ' à apprendre' : 'Commence par écrire tes mots dans « Mes mots »'; }
if(GAMES[PAGE] && GAMES[PAGE].direct && player) startGame(PAGE, GAMES[PAGE].levels[0].k);   // anatomie : un seul niveau, on joue tout de suite
if(PAGE === 'home' && player && HASH === '#menu') enterHome();   // retour d'un jeu : on garde le joueur
// Appli installable (PWA) : le service worker met les pages en cache pour jouer hors ligne. Seulement en http(s) : en double-clic (file://) on s'en passe.
if('serviceWorker' in navigator && /^https?:$/.test(location.protocol)){
  const hadSW = !!navigator.serviceWorker.controller;           // première visite : rien à recharger
  let reloaded = false;
  navigator.serviceWorker.addEventListener('controllerchange', () => {   // une nouvelle version a pris la main : on recharge (jamais en pleine partie)
    if(!hadSW || reloaded) return;
    const go = () => { if(S && S.running) { setTimeout(go, 3000); return; } reloaded = true; location.reload(); };
    go();
  });
  navigator.serviceWorker.register('sw.js').then(reg => reg.update()).catch(() => {});
}
})();
