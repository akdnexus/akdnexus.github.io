# Site er notun design. build.py er sheshe nije chole.
# MENU ar rong bodlate hole shudhu nicher MENU / CSS bodlao.
import json, os, re, html, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
MENU = [('গল্প','index.html#camp'),('চরিত্র','characters.html'),('জগৎ','atlas.html'),('নিয়ম','core.html'),('স্মৃতিঘর','legacy-hall.html'),('পরিচয়','about.html')]
CSS = """:root{--bg:#0c1116;--card:#141c24;--line:#2a3541;--tx:#f2ede0;--mu:#a9a79d;--gd:#e2bc66}
.v2{margin:0;background:var(--bg);color:var(--tx);font:16px/1.7 'Noto Serif Bengali',serif}.v2 *{box-sizing:border-box}.v2 a{color:inherit;text-decoration:none}
.v2 .w{max-width:1120px;margin:auto;padding:0 18px}.v2 header{position:sticky;top:0;z-index:9;background:#0c1116f2;border-bottom:1px solid var(--line)}
.v2 nav{display:flex;gap:18px;overflow-x:auto;white-space:nowrap;padding:12px 18px;max-width:1120px;margin:auto}.v2 nav b{color:var(--gd);margin-right:auto}
.v2 h1{font-size:clamp(28px,6vw,48px);line-height:1.35;margin:36px 0 8px}.v2 h2{margin:44px 0 14px;font-size:22px;border-left:4px solid var(--gd);padding-left:12px}
.v2 .mu{color:var(--mu)}.v2 .btn{display:inline-block;background:var(--gd);color:#15100a;padding:10px 24px;border-radius:8px;font-weight:700;margin:8px 8px 0 0}
.v2 .g{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}.v2 .l{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}
.v2 .c{display:block;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}.v2 .c:hover{border-color:var(--gd)}
.v2 .c img,.v2 .ph{display:block;width:100%;aspect-ratio:3/4;object-fit:cover}.v2 .ph{display:grid;place-items:center;font-size:48px;color:var(--gd)}
.v2 .c span{display:block;padding:8px 10px;line-height:1.45}.v2 small{display:block;color:var(--mu)}
.v2 input,.v2 select{width:100%;padding:11px;background:var(--card);color:var(--tx);border:1px solid var(--line);border-radius:8px;font:inherit}
.v2 .f{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:18px 0}.v2 [hidden]{display:none!important}
.v2 footer{margin-top:60px;border-top:1px solid var(--line);padding:24px;text-align:center;color:var(--mu)}
"""
CSS += """
.v2{background:radial-gradient(900px 500px at 50% -80px,#2a2414,transparent),#080b0f}
.v2 h1,.v2 h2,.v2 nav b{font-family:Cinzel,'Noto Serif Bengali',serif}
.v2 h1{background:linear-gradient(#fff3cf,#d8a948);-webkit-background-clip:text;color:transparent}
.v2 .hero{text-align:center;padding:40px 0 10px}.v2 .hero h1{margin-top:8px}
.v2 .cast{display:flex;justify-content:center;margin:0 auto 34px}.v2 .cast img{width:17%;max-width:150px;aspect-ratio:3/4;object-fit:cover;border:1px solid #e2bc6688;border-radius:10px;margin:0 -8px;box-shadow:0 14px 40px #000}
.v2 .cast img:nth-child(odd){transform:translateY(16px)}
.v2 .c{background:linear-gradient(160deg,#18222c,#0e141a);box-shadow:0 8px 24px #0006;transition:.25s}.v2 .c:hover{transform:translateY(-4px)}
.v2 .btn{background:linear-gradient(#f6dc94,#c9973a)}
.av{display:flex;flex-wrap:wrap;gap:6px;padding:0 10px 10px}.av img{width:34px;height:34px;border-radius:50%;object-fit:cover;object-position:top;border:1px solid #e2bc66}
.cast-strip{max-width:760px;margin:40px auto;padding:18px;border-top:1px solid #e2bc6666;text-align:center}.cast-strip a{display:inline-block;width:92px;margin:6px;vertical-align:top;font-size:12px;color:inherit;text-decoration:none}.cast-strip img{width:72px;height:72px;border-radius:50%;object-fit:cover;object-position:top;border:2px solid #e2bc66}
"""
def who(C, ch):
    first = {}
    for c in C: first.setdefault(c['name'].split()[0], []).append(c)
    out = {}
    for x in ch:
        t = re.sub(r'<script.*?</script>|<style.*?</style>|<!--akd:cast-->.*?<!--/akd:cast-->|<[^>]+>', ' ', read(x['url']), flags=re.S)
        hit = []
        for c in C:
            keys = [c['name'].split(' (')[0]]
            w = c['name'].split()[0]
            if len(first[w]) == 1 and len(w) > 3 and w not in ('The','Old','Snow','Little','Handsome','Peter'): keys.append(w)
            n = sum(len(re.findall(r'(?<![A-Za-z])%s(?![A-Za-z])' % re.escape(k), t)) for k in keys)
            if n: hit.append((n, c['order'], c))
        out[x['url']] = [c for n, o, c in sorted(hit, key=lambda h: (-h[0], h[1]))]
    return out

def read(p): return open(os.path.join(R,p),encoding='utf-8').read()
def write(p,s): open(os.path.join(R,p),'w',encoding='utf-8').write(s)
def card(c):
    pic = '<img src="%s" alt="%s" loading="lazy">'%(c['img'],e(c['name'])) if c.get('img') else '<div class="ph">%s</div>'%e(c['name'][:1])
    return '<a class="c" href="characters/%s.html" data-t="%s" data-g="%s" data-q="%s">%s<span>%s<small>%s</small></span></a>'%(c['slug'],c['type'],c['gid'],e((c['name']+' '+c['game']).lower()),pic,e(c['name']),e(c['game']))
def page(name, body, title):
    old = read(name)
    head = ''.join(re.findall(r'<title>.*?</title>|<meta (?:name|property)=[^>]*>|<link rel="(?:canonical|icon|apple-touch-icon)"[^>]*>|<script type="application/ld\+json">.*?</script>', old.split('</head>')[0], re.S))
    if '<title>' not in head: head += '<title>%s</title>'%title
    if 'viewport' not in head: head += '<meta name="viewport" content="width=device-width,initial-scale=1">'
    tok = json.loads(read('assets/site.json')).get('cloudflare_token','')
    cf = "<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\":\"%s\"}'></script>"%tok if tok else ''
    nav = '<header><nav><b><a href="index.html">AkD NEXUS</a></b>%s</nav></header>'%''.join('<a href="%s">%s</a>'%(u,n) for n,u in MENU)
    write(name,'<!doctype html><html lang="bn"><head><meta charset="utf-8">%s<link rel="stylesheet" href="assets/fonts.css"><link rel="stylesheet" href="assets/v2.css"></head><body class="v2">%s<main class="w">%s</main><footer>Nothing is rewritten. Nothing is forgotten. · <a href="legal.html">Disclaimer</a></footer>%s</body></html>'%(head,nav,body,cf))

def run():
    write('assets/v2.css', CSS)
    C = json.loads(read('assets/characters.json'))
    D = json.loads(read('assets/data.js').split('window.AKD=',1)[1].rsplit(';',1)[0])
    ch = D['chapters']; last = ch[-1]
    W = who(C, ch)
    av = lambda u: '<div class="av">%s</div>'%''.join('<img src="%s" alt="%s" title="%s" loading="lazy">'%(c['img'],e(c['name']),e(c['name'])) for c in W.get(u,[])[:6] if c['img'])
    story = lambda c: '<a class="c" href="%s"><span>%s<small>%s</small></span>%s</a>'%(c['url'],e(c['bn']),e(c['day']),av(c['url']))
    link = lambda x,t: '<a class="c" href="%s"><span>%s<small>%s</small></span></a>'%(x,e(t[0]),e(t[1]))
    vols = ''
    for v in D['volumes']:
        cs = [c for c in ch if c['vol']==v['id']]
        vols += '<details %s><summary class="c"><span>Volume %s · %s<small>%d অধ্যায় · %s</small></span></summary><div class="g l" style="margin:12px 0">%s</div></details>'%('open' if v['id']==last['vol'] else '',v['roman'],e(v['bn']),len(cs),e(v.get('status','')),''.join(map(story,cs)))
    top = sorted([c for c in C if c['img']], key=lambda c: -sum(c in v for v in W.values()))
    page('index.html','<section class="hero"><div class="cast">'+''.join('<img src="%s" alt="%s">'%(c['img'],e(c['name'])) for c in top[:5])+'</div><h1>যে গল্পের শেষ নেই,<br>তার ঠিকানা এখানে।</h1><p class="mu">বিভিন্ন গেমের অসমাপ্ত গল্পের মানুষগুলোর একটাই সংরক্ষণাগার।</p>'
        '<a class="btn" href="%s">প্রথম থেকে পড়ো</a><a class="btn" href="%s">নতুন অধ্যায়: %s</a>'%(ch[0]['url'],last['url'],e(last['bn']))
        +'</section><h2>গল্পের মানুষ</h2><div class="g">%s</div><h2 id="camp">গল্প</h2>'%''.join(map(card,top[:6]))+vols+'<h2 id="roster">চরিত্র</h2><a class="btn" href="characters.html">সব %d জন দেখো</a>'%len(C)
        +'<h2 id="codex">জগৎ</h2><div class="g l">%s</div>'%''.join(link(k['href'],(k['name'],k['q'])) for k in D['codex']),'AkD Nexus')
    games = {c['gid']:c['game'] for c in C}
    opt = lambda pairs: ''.join('<option value="%s">%s</option>'%(k,e(v)) for k,v in pairs)
    page('characters.html','<h1>চরিত্রের নথি</h1><div class="f"><input id="q" type="search" placeholder="নাম বা game খোঁজো"><select id="g"><option value="">সব game</option>%s</select><select id="t"><option value="">সব ধরন</option>%s</select></div><p class="mu" id="n"></p><div class="g">%s</div>'%(opt(games.items()),opt((t,t.title()) for t in sorted({c['type'] for c in C})),''.join(map(card,C)))
        +"<script>var q=document.getElementById('q'),g=document.getElementById('g'),t=document.getElementById('t');function f(){var k=0;document.querySelectorAll('.c').forEach(function(c){var d=c.dataset,ok=(!g.value||d.g==g.value)&&(!t.value||d.t==t.value)&&d.q.indexOf(q.value.trim().toLowerCase())>-1;c.hidden=!ok;k+=ok});document.getElementById('n').textContent=k+' জন'}q.oninput=g.onchange=t.onchange=f;g.value=location.hash.slice(1);if(g.selectedIndex<0)g.value='';f()</script>",'চরিত্রের নথি')
    for x in ch:
        t = re.sub(r'<!--akd:cast-->.*?<!--/akd:cast-->', '', read(x['url']), flags=re.S)
        if not W[x['url']]: continue
        box = '<!--akd:cast--><link rel="stylesheet" href="../assets/v2.css"><section class="cast-strip"><h3>এই অধ্যায়ের মানুষ</h3>%s</section><!--/akd:cast-->' % ''.join('<a href="../characters/%s.html"><img src="../%s" alt="" loading="lazy"><br>%s</a>' % (c['slug'], c['img'], e(c['name'])) for c in W[x['url']] if c['img'])
        mark = '<!--akd:body-->' if '<!--akd:body-->' in t else '</body>'
        write(x['url'], t.replace(mark, box + mark, 1))
    for c in C:
        p = 'characters/%s.html' % c['slug']
        seen = [x for x in ch if c in W[x['url']]]
        if seen:
            box = '<section class="cast-strip"><link rel="stylesheet" href="../assets/v2.css"><h2>যে গল্পে আছে</h2>%s</section>' % ''.join('<p><a style="width:auto" href="../%s">%s · %s</a></p>' % (x['url'], e(x['bn']), e(x['day'])) for x in seen)
            write(p, read(p).replace('<nav class="chn"', box + '<nav class="chn"', 1))
    print('cast:', sum(map(bool, W.values())), 'of', len(ch))
    # Old Lady (ebong onno) chobi: build er por shob .webp hoye jay
    write('residents.html', re.sub(r"(images/characters/[\w-]+)\.(?:jpg|jpeg|png)", r"\1.webp", read('residents.html')))
