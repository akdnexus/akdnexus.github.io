# AkD Nexus নতুন design: build.py-এর শেষে চলে। golper chapter page (stories/) এ হাত দেয় না।
import os, re, json, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(R, *a)
rd = lambda f: open(f, encoding='utf-8').read()
def wr(f, s): open(f, 'w', encoding='utf-8').write(s)
j = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
D = json.loads(rd(P('assets', 'data.js')).split('window.AKD=', 1)[1].rstrip().rstrip(';'))
C = json.loads(rd(P('assets', 'characters.json')))
num = lambda u: int(re.findall(r'\d+', u.split('/')[-1])[-1])
CH = [{'v': c['vol'], 'n': num(c['url']), 't': c['bn'], 'd': c['day'], 'u': c['url']} for c in D['chapters']]
V = [{'r': v['roman'], 't': v['bn'], 'e': v['en'], 's': v['status']} for v in D['volumes']]
ALL = [[c['name'] + ' · ' + c['game'], 'characters/' + c['slug'] + '.html'] for c in C]
CAST = []
for slug in ['al-amin-khan-dipto-akd', 'lightning-claire-farron', 'gwyn', 'ultimecia', 'arlecchino', 'harley-quinn-dr-harleen-quinzel', 'joker']:
    c = next((x for x in C if x['slug'] == slug), None)
    im = glob.glob(P('images', 'characters', slug + '.*'))
    if c and im:
        f = dict((x[0], x[1]) for x in c['f'])
        CAST.append({'n': c['name'], 'g': c['game'], 'ty': c['type'], 'x': f.get('ORIGINAL STORY') or f.get('NEXUS CAREER', ''), 'i': 'images/characters/' + os.path.basename(im[0]), 's': slug})

# ── Game logo: images/game-<নাম>.png (বা jpg/webp/svg) রাখলেই নামের পাশে বসে ──
slugify = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
# Eco Site চরিত্রের আসল game গুলোও (residents.html-এর তালিকা থেকে)
ECO = [c['name'] for c in C if c['gid'].startswith('e')]
ORIG = {g.replace('\\', '') for n, g in re.findall(r"\['[^'\[\]]+','([^']+)','((?:\\.|[^'])+)'\]", rd(P('residents.html'))) if any(x.startswith(n) for x in ECO)}
GAMES = sorted({c['game'] for c in C if c['gid'].startswith('g')} | ORIG, key=lambda x: (-len(x), x.casefold()))
LOGOS = GAMES  # logo-র বদলে game-এর নামে আলো চলে
LOGOJS = '''(function(){var L=%s;var st=document.createElement('style');st.textContent='.gmn{font-weight:700;background:linear-gradient(90deg,#e2bd6b 30%%,#fff6d8 50%%,#e2bd6b 70%%) 0 0/250%% 100%%;-webkit-background-clip:text;background-clip:text;color:transparent!important;-webkit-text-fill-color:transparent;border-bottom:2px solid #e2bd6b66;animation:gmn 3s linear infinite}@keyframes gmn{from{background-position:100%% 0}to{background-position:-150%% 0}}@media(prefers-reduced-motion:reduce){.gmn{animation:none}}';document.head.appendChild(st);
function run(){[].forEach.call(document.querySelectorAll('.cg>h2,.gm,#info b,.fc small,.memory .c>div'),function(e){if(e.querySelector('.gmn'))return;var w=document.createTreeWalker(e,4),n;while(n=w.nextNode()){for(var i=0;i<L.length;i++){var k=n.data.indexOf(L[i]);if(k>-1){var m=n.splitText(k);m.splitText(L[i].length);var s=document.createElement('span');s.className='gmn';s.textContent=m.data;m.parentNode.replaceChild(s,m);return}}}})}
run();new MutationObserver(run).observe(document.body,{childList:true,subtree:true})})();'''

# ── Home ──
old = rd(P('index.html'))
meta = '\n'.join(re.findall(r'<meta (?:name="(?:description|google-site-verification|twitter:[^"]+|theme-color)"|property="og:[^"]+")[^>]*>|<link rel="(?:canonical|icon|apple-touch-icon|manifest)"[^>]*>', old))
h = rd(P('tools', 'nexus_home.html'))
if 'data-nx-home' not in old:
    h = h.replace('__META__', meta + '<meta data-nx-home>')
    for k, v in (('__ALL__', ALL), ('__CH__', CH), ('__VOL__', V), ('__CAST__', CAST)):
        h = h.replace(k, j(v), 1)
    h = h.replace("P.forEach(function(c){var b", "if(/^#v[12]$/.test(location.hash)){pick(+location.hash[2]-1);$('story').scrollIntoView()}\nP.forEach(function(c){var b", 1)
    h = h.replace('</body>', '<script>' + LOGOJS % j(LOGOS) + '</script></body>', 1)
    wr(P('index.html'), h)

# ── বাকি সব পাতা ──
S = json.loads(rd(P('tools', 'nexus_shell.json')))
CSS = S['css'] + '''
:root{--g:#e2bd6b;--l:#26304f;--ink:#f3ecda}
html body{background:#070b18!important;padding-top:58px!important;padding-bottom:70px!important}
.nxh,.nxfab,.akdbar,nav.bar,#bar,.nx-old{display:none!important}
body>nav:not(.nxn):not(.tabs):not(.arch):not(#nv):not(.vs){display:none!important}
nav.nxn{top:0!important;bottom:auto!important;flex-direction:row;width:auto;height:auto;margin:0;transform:none!important}
#nv{top:57px!important}
.nxrv{opacity:0;transform:translateY(26px);transition:opacity .7s,transform .7s}.nxrv.on{opacity:1;transform:none}
main .card,main .cc,main .chg,.prn>div{border-color:#e2bd6b55!important;border-radius:18px!important;transition:transform .3s,box-shadow .3s}
main .card:hover,main .cc:hover{transform:translateY(-4px);box-shadow:0 0 26px #e2bd6b44}
.nxfold>h2{cursor:pointer}.nxfold>h2::after{content:" −";color:var(--g)}.nxfold.shut>h2::after{content:" +"}.nxfold.shut>*:not(h2):not(.sec){display:none!important}
#nxsky{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0;opacity:.6}
@media(prefers-reduced-motion:reduce){.nxrv{opacity:1;transform:none;transition:none}}'''
JS = r'''(function(){var S=window.NXP,$=function(i){return document.getElementById(i)},A=window.NXALL;
document.querySelector('nav.nxn')||0;
[['Home','index.html'],['Stories','index.html#story'],['Volume I','volume-1.html'],['Volume II','volume-2.html'],['Characters','characters.html'],['World Atlas','world.html'],['The Code','canon.html'],['Hall of Memory','memory.html'],['About','about.html'],['Disclaimer','legal.html']].forEach(function(m){var a=document.createElement('a');a.textContent=m[0];a.href=S+m[1];$('nx-menu').appendChild(a)});
function tog(id){var o=$(id).hidden;$('nx-menu').hidden=$('nx-find').hidden=true;$(id).hidden=!o;if(o&&id=='nx-find')$('nx-q').focus()}
$('nx-mb').onclick=function(){tog('nx-menu')};$('nx-sb').onclick=function(){tog('nx-find')};
$('nx-q').oninput=function(){var q=this.value.trim().toLowerCase(),r=$('nx-res');r.innerHTML='';if(!q)return;A.filter(function(x){return x[0].toLowerCase().indexOf(q)>-1}).slice(0,12).forEach(function(x){var a=document.createElement('a');a.textContent=x[0];a.href=S+x[1];r.appendChild(a)});if(!r.children.length)r.textContent='কিছু পাওয়া যায়নি'};
$('nx-lg').onclick=$('nx-home').onclick=function(){location.href=S+'index.html'};
$('nx-back').onclick=function(){if(history.length>1)history.back();else location.href=S+'index.html'};
function run(){
var io=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}})});
document.querySelectorAll('main .card,main .cc,main section>h2,main .prn>div').forEach(function(e){e.classList.add('nxrv');io.observe(e)});
var secs=[].filter.call(document.querySelectorAll('main#m>section[id]'),function(s){return s.querySelector(':scope>h2')});
if(secs.length>3){secs.forEach(function(s,i){s.classList.add('nxfold');s.classList.remove('rv');s.style.opacity=1;s.style.transform='none';if(i&&'#'+s.id!=location.hash)s.classList.add('shut');s.querySelector(':scope>h2').onclick=function(){s.classList.toggle('shut')}});
var open=function(){var t=location.hash&&document.getElementById(location.hash.slice(1));var s=t&&t.closest('.nxfold');if(s){s.classList.remove('shut');t.scrollIntoView()}};addEventListener('hashchange',open);document.addEventListener('click',function(e){if(e.target.closest('a[href^="#"]'))setTimeout(open,0)});open()}
[].forEach.call(document.querySelectorAll('body>*'),function(e){if(!e.matches('.nxn,.tabs,.pan,canvas,script')&&getComputedStyle(e).position=='fixed'&&e.querySelector('a[href*="index.html"],button')&&e.offsetHeight<90)e.classList.add('nx-old')})}
addEventListener('load',function(){setTimeout(run,300)});
var c=$('nxsky'),x=c.getContext('2d'),P=[];function sz(){c.width=innerWidth;c.height=innerHeight}sz();addEventListener('resize',sz);for(var i=0;i<45;i++)P.push([Math.random(),Math.random(),Math.random()*1.6+.4,Math.random()+.3]);
var still=matchMedia('(prefers-reduced-motion:reduce)').matches;(function f(){x.clearRect(0,0,c.width,c.height);x.fillStyle='#e2bd6b';P.forEach(function(d){d[1]-=d[3]*.0005;if(d[1]<0)d[1]=1;x.globalAlpha=d[3]*.55;x.beginPath();x.arc(d[0]*c.width,d[1]*c.height,d[2],0,7);x.fill()});if(!still)requestAnimationFrame(f)})();
})();'''
wr(P('assets', 'nx-shell.js'), 'window.NXALL=' + j([['অধ্যায় %d · %s' % (c['n'], c['t']), c['u']] for c in CH] + ALL) + ';\n' + JS)
# ── Codex: নতুন তিনটা পাতা (লেখা থাকে tools/codex.json-এ) ──
import html as _h
X = json.loads(rd(P('tools', 'codex.json')))
es = lambda s: _h.escape(s)
def pic(name):
    c = next((x for x in C if x['name'] == name or x['name'].startswith(name + ' (')), None)
    im = glob.glob(P('images', 'characters', c['slug'] + '.*')) if c else []
    return '<img src="images/characters/%s" alt="" loading="lazy" style="width:84px;height:84px;border-radius:50%%;object-fit:cover;object-position:top;border:2px solid var(--a)">' % os.path.basename(im[0]) if im else ''
CXCSS = '''*{box-sizing:border-box}:root{color-scheme:dark;--a:#e2bd6b}body{margin:0;color:#f3ecda;font:16px/1.8 'Hind Siliguri',sans-serif;background:#070b18}
h1,h2,h3{font-family:'Noto Serif Bengali',serif;line-height:1.45;margin:0}main{position:relative;z-index:1;max-width:820px;margin:auto;padding:0 18px 40px}
.top{text-align:center;padding:26px 0 18px}.top h1{font-size:clamp(28px,8vw,44px);color:var(--a)}.top p{margin:6px 0;color:#9fa8c3}
.emb{width:150px;height:150px;display:block;margin:0 auto 10px;fill:none;stroke:var(--a);stroke-width:1.6}
.spin{transform-origin:75px 75px;animation:sp 18s linear infinite}.rev{animation-direction:reverse;animation-duration:11s}.beat{transform-origin:75px 75px;animation:bt 3s ease-in-out infinite}
@keyframes sp{to{transform:rotate(360deg)}}@keyframes bt{50%{transform:scale(1.12);filter:drop-shadow(0 0 8px var(--a))}}
.tb{position:sticky;top:57px;z-index:5;display:flex;gap:8px;overflow-x:auto;padding:10px 0;background:#070b18f2}
.tb button{flex:0 0 auto;font:inherit;background:none;color:#f3ecda;border:1px solid #e2bd6b55;border-radius:30px;padding:6px 16px;cursor:pointer}.tb button[aria-selected=true]{background:var(--a);color:#14100a;border-color:var(--a);font-weight:600}
.sc[hidden]{display:none}.sc>h2{font-size:24px;margin-top:18px}.sc>small{color:var(--a)}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin:14px 0}
.c{background:#0f1732e6;border:1px solid #e2bd6b44;padding:16px;animation:up .6s both;transition:transform .3s,box-shadow .3s}.c:hover{transform:translateY(-4px);box-shadow:0 0 24px #e2bd6b44}
.c h3{font-size:17px;color:var(--a)}.c div{margin-top:4px}q{display:block;margin:18px 0;padding:8px 0 8px 14px;border-left:3px solid var(--a);font-style:italic;color:var(--a);quotes:none}
.nx{display:block;margin:20px auto;font:inherit;background:none;border:1px solid var(--a);color:var(--a);border-radius:30px;padding:10px 24px;cursor:pointer}
.canon .c{border-radius:4px;border-left:4px solid var(--a)}.world{--a:#6fd6d0}.world .c{border-radius:60px 8px 60px 8px;padding:20px 24px;border-color:#6fd6d044}.memory{--a:#f0a860}.memory .c{border-radius:130px 130px 10px 10px;text-align:center;padding:34px 18px 18px;border-color:#f0a86055}
@keyframes up{from{opacity:0;transform:translateY(24px) scale(.96)}}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}'''
CXJS = '''(function(){var S=[].slice.call(document.querySelectorAll('.sc')),B=[].slice.call(document.querySelectorAll('.tb button'));
function show(i,go){S.forEach(function(s,k){s.hidden=k!=i});B.forEach(function(b,k){b.setAttribute('aria-selected',k==i)});B[i].parentNode.scrollLeft=B[i].offsetLeft-60;if(go)document.querySelector('.tb').scrollIntoView()}
B.forEach(function(b,i){b.onclick=function(){show(i,1)}});[].forEach.call(document.querySelectorAll('.nx'),function(b){b.onclick=function(){show(+b.dataset.n,1)}});
var h=location.hash.slice(1),i=S.findIndex(function(s){return s.id==h});show(i<0?0:i)})();'''
EMB = {
 'canon': '<circle class="spin" cx="75" cy="75" r="68" stroke-dasharray="2 9"/><path class="beat" d="M75 30l34 14v26c0 26-16 40-34 50-18-10-34-24-34-50V44z"/><path d="M60 76l11 11 21-23"/>',
 'world': '<circle class="spin" cx="75" cy="75" r="68" stroke-dasharray="12 8"/><ellipse class="spin rev" cx="75" cy="75" rx="68" ry="26"/><circle cx="75" cy="75" r="36"/><path d="M39 75h72M75 39c-24 22-24 50 0 72M75 39c24 22 24 50 0 72"/><circle class="beat" cx="75" cy="75" r="6" fill="currentColor"/>',
 'memory': '<circle class="spin" cx="75" cy="75" r="68" stroke-dasharray="1 12" stroke-width="4"/><path class="beat" d="M75 26c22 26 20 50 0 56-20-6-22-30 0-56z"/><path d="M62 90h26v34H62zM48 124h54"/>'}
PAGES = [('canon', 'core', 'The Code of Nexus', 'নিয়ম, নীতি আর শব্দকোষ: যে কথায় এই জগৎ দাঁড়িয়ে'),
         ('world', 'atlas', 'World Atlas', 'আটটা অঞ্চল, তাদের পথ আর আগামী দিনের মানচিত্র'),
         ('memory', 'legacy-hall', 'Hall of Memory', 'যাঁদের, যা কিছু আর যে ফিরে আসা ভোলা হবে না')]
for new, old_, title, sub in PAGES:
    secs = X[old_]
    out = []
    for i, s in enumerate(secs):
        body, cards = '', []
        def flush():
            global body, cards
            if cards: body += '<div class="g">%s</div>' % ''.join(cards); cards = []
        g = {'body': '', 'cards': []}
        for it in s['items']:
            if it['k'] == 'c':
                g['cards'].append('<div class="c" style="animation-delay:%.2fs">%s<h3>%s</h3>%s</div>' % (min(len(g['cards']), 8) * .07, pic(it['t']), es(it['t']), ''.join('<div>%s</div>' % es(x) for x in it['l'])))
                continue
            if g['cards']: g['body'] += '<div class="g">%s</div>' % ''.join(g['cards']); g['cards'] = []
            tag = {'q': 'q', 'h': 'h3'}.get(it['k'], 'p'); g['body'] += '<%s>%s</%s>' % (tag, es(it['t']), tag)
        if g['cards']: g['body'] += '<div class="g">%s</div>' % ''.join(g['cards'])
        nxt = '<button class="nx" data-n="%d">পরের অংশ: %s ▸</button>' % (i + 1, es(secs[i + 1]['t'])) if i + 1 < len(secs) else ''
        out.append('<section class="sc" id="%s"><h2>%s</h2><small>%s</small>%s%s</section>' % (s['id'] or 's%d' % (i + 1), es(s['t']), es(s['s']), g['body'], nxt))
    tabs = ''.join('<button>%s</button>' % es(s['t']) for s in secs)
    wr(P(new + '.html'), '<!doctype html><html lang="bn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>%s · AkD Nexus</title><meta name="description" content="%s"><link rel="canonical" href="https://akdnexus.github.io/%s.html"><link href="https://fonts.googleapis.com/css2?family=Noto+Serif+Bengali:wght@400;700&family=Hind+Siliguri:wght@400;600&display=swap" rel="stylesheet"><style>%s</style></head><body class="%s"><main><div class="top"><svg class="emb" viewBox="0 0 150 150" style="color:var(--a)" aria-hidden="true">%s</svg><h1>%s</h1><p>%s</p></div><div class="tb">%s</div>%s</main><script>%s</script></body></html>' % (title, sub, new, CXCSS, new, EMB[new], title, sub, tabs, ''.join(out), CXJS))
# পুরোনো ঠিকানা নতুন পাতায় পাঠায়
for o, n in (('core', 'canon'), ('atlas', 'world'), ('legacy-hall', 'memory'), ('residents', 'characters')):
    wr(P(o + '.html'), '<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=%s.html"><link rel="canonical" href="https://akdnexus.github.io/%s.html"><script>location.replace("%s.html"+location.hash)</script><a href="%s.html">AkD Nexus</a>' % (n, n, n, n))

files = [f for f in glob.glob(P('*.html')) + glob.glob(P('characters', '*.html')) if os.path.basename(f) != 'index.html' and not os.path.basename(f).startswith('google')]
for f in files:
    s = rd(f)
    if '</body>' not in s or 'http-equiv="refresh"' in s: continue
    pre = '../' if os.path.dirname(f) != R else ''
    s = re.sub(r'<!--nx-->.*?<!--/nx-->', '', s, flags=re.S)
    nav = S['nav'].replace('<nav>', '<nav class="nxn">').replace('src="' + S['logo'], 'src="' + pre + S['logo']).replace('href="about.html', 'href="' + pre + 'about.html').replace('href="#story"', 'href="%sindex.html#story"' % pre).replace('href="#people"', 'href="%scharacters.html"' % pre).replace('href="world.html', 'href="%sworld.html' % pre)
    s = s.replace('</body>', '<!--nx--><style>%s</style><canvas id="nxsky"></canvas>%s<script>window.NXP="%s"</script><script src="%sassets/nx-shell.js"></script><script>%s</script><!--/nx--></body>' % (CSS, nav, pre, pre, LOGOJS % j(LOGOS)), 1)
    wr(f, s)
print('নতুন design: home + %d পাতা' % len(files))

# ── Fresh design layer (assets/fresh.css, assets/fresh.js) ──
for f in glob.glob(P('*.html')) + glob.glob(P('characters', '*.html')):
    s = rd(f)
    if os.path.basename(f).startswith('google') or 'http-equiv="refresh"' in s or 'assets/fresh.js' in s: continue
    pre = '../' if os.path.dirname(f) != R else ''
    s = s.replace('</body>', '<link rel="stylesheet" href="%sassets/fresh.css?v=3"><script src="%sassets/fresh.js?v=3"></script></body>' % (pre, pre), 1)
    wr(f, s)
