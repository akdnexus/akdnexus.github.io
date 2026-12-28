# চরিত্রের page আর নথির তালিকা বানায় assets/characters.json থেকে। build.py এটা চালায়।
# ছবি: images/characters/<slug>.webp (বা .jpg/.png) রাখলেই নিজে বসে যায়। না থাকলে আদ্যক্ষর-ফ্রেম।
import json, os, html, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://akdnexus.github.io'
e = html.escape
FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,700;1,500&family=Noto+Serif+Bengali:wght@400;600;800&display=swap">'
TYPE_BN = {'MAIN': 'প্রধান', 'SUPPORT': 'সহায়ক', 'ARCHITECT': 'স্থপতি', 'STORY': 'গল্পের', 'FUTURE': 'ভবিষ্যৎ', 'MYSTERY': 'রহস্যময়'}

def img_of(slug):
    for x in ('webp', 'jpg', 'jpeg', 'png'):
        if os.path.exists(os.path.join(R, 'images', 'characters', slug + '.' + x)):
            return 'images/characters/%s.%s' % (slug, x)
    return None

def head(title, desc, url, img, pre, extra=''):
    og = SITE + '/' + (img or 'og-image.jpg')
    return ('<!doctype html><html lang="bn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">'
            '<meta property="og:type" content="website"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
            '<meta property="og:image" content="%s"><meta property="og:url" content="%s"><meta name="twitter:card" content="summary_large_image">'
            '%s%s<link rel="stylesheet" href="%sassets/nexus.css"><link rel="stylesheet" href="%sassets/nx.css"><link rel="stylesheet" href="%sassets/premium.css"></head><body>'
            % (e(title), e(desc), url, e(title), e(desc), og, url, FONT, extra, pre, pre, pre))

def ph(c, big=False):
    im = img_of(c['slug'])
    pre = '../' if big else ''
    if im:
        return '<img src="%s%s" alt="%s, %s" loading="lazy" width="600" height="800">' % (pre, im, e(c['name']), e(c['game']))
    return '<div class="chph" aria-hidden="true"><span>%s</span></div>' % e(c['name'][:1].upper())

def snip(c):
    def g(k):
        for l, v, f in c['f']:
            if l.startswith(k): return v
        return ''
    v = g('ORIGINAL STORY') or g('ORIGIN DREAM') or g('NEXUS CAREER') or g('ECO CAREER') or g('ORIGIN LOCATION')
    return v if len(v) < 96 else v[:94].rsplit(' ', 1)[0] + '…'

def origin(c):
    # Eco Site চরিত্রের আসল game: residents.html-এর T2/T3 তালিকা থেকে
    if not c['gid'].startswith('e'): return ''
    t = open(os.path.join(R, 'residents.html'), encoding='utf-8').read()
    for n, g in re.findall(r"\['[^'\[\]]+','([^']+)','((?:\\.|[^'])+)'\]", t):
        if c['name'].startswith(n): return g.replace('\\', '')
    return ''

def card(c):
    im = img_of(c['slug'])
    pic = '<div class="cp"><img src="%s" alt="%s" loading="lazy"></div>' % (im, e(c['name'])) if im else ''
    return ('<a class="cc%s" href="characters/%s.html"><span class="no">NX-%03d</span>%s<b>%s</b><small>%s</small><p>%s</p></a>'
            % (' hi' if im else '', c['slug'], c['order'] + 1, pic, e(c['name']), e(c['type'] + (' · ' + origin(c) if origin(c) else '')), e(snip(c))))

def run():
    C = json.load(open(os.path.join(R, 'assets', 'characters.json'), encoding='utf-8'))
    _chg = False
    for c in C:
        i = img_of(c['slug']) or ''
        if c.get('img', None) != i: c['img'] = i; _chg = True
    if _chg: json.dump(C, open(os.path.join(R, 'assets', 'characters.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    os.makedirs(os.path.join(R, 'characters'), exist_ok=True)
    keep = set()
    by = {}
    for c in C: by.setdefault(c['gid'], []).append(c)
    for i, c in enumerate(C):
        grp = by[c['gid']]; k = grp.index(c)
        prev_c = grp[k - 1] if k else None; next_c = grp[k + 1] if k + 1 < len(grp) else None
        title = '%s · %s | AkD Nexus' % (c['name'], c['game'])
        first = next((v for l, v, f in c['f'] if l.startswith('ORIGINAL STORY')), '') or (c['f'][0][1] if c['f'] else '')
        desc = ('%s: %s' % (c['name'], first))[:200]
        im = img_of(c['slug'])
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': c['name'], 'description': desc, 'url': SITE + '/characters/%s.html' % c['slug'],
                         'isPartOf': {'@type': 'WebSite', 'name': 'AkD Nexus', 'url': SITE}, 'about': {'@type': 'Person', 'name': c['name']}}, ensure_ascii=False)
        rows = ''.join('<div class="kv"><dt>%s</dt><dd>%s%s</dd></div>' % (e(l.title()), e(v), ' <span class="fut">FUTURE</span>' if f else '') for l, v, f in c['f'])
        nav = ''.join(x for x in (
            '<a href="%s.html">‹ %s</a>' % (prev_c['slug'], e(prev_c['name'])) if prev_c else '',
            '<a class="r" href="%s.html">%s ›</a>' % (next_c['slug'], e(next_c['name'])) if next_c else ''))
        page = (head(title, desc, SITE + '/characters/%s.html' % c['slug'], ('images/characters/' + os.path.basename(im)) if im else None, '../',
                     '<script type="application/ld+json">%s</script>' % ld) +
                '<main class="chp"><nav class="bc" aria-label="পথ"><a href="../index.html">হোম</a> / <a href="../characters.html">চরিত্র</a> / <span>%s</span></nav>'
                '<article class="chg"><figure class="chf">%s</figure><div><span class="eb">%s · %s</span><h1>%s</h1><p class="gm"><a href="../characters.html#%s">%s</a>%s</p><dl>%s</dl></div></article>'
                '<nav class="chn" aria-label="পাশের চরিত্র">%s<a class="c" href="../characters.html">সব চরিত্র</a><a href="../index.html">⌂ হোম</a></nav></main></body></html>'
                % (e(c['name']), ph(c, True), e(c['type']), e(TYPE_BN.get(c['type'], '')), e(c['name']), e(c['gid']), e(c['game'] + (' · ' + origin(c) if origin(c) else '')),
                   (' · ' + e(c['main'])) if c['main'] else '', rows, nav))
        page = page.replace('</body>', '<script src="../assets/nx.js"></script><script src="../assets/premium.js"></script></body>')
        fn = os.path.join(R, 'characters', c['slug'] + '.html'); keep.add(fn)
        open(fn, 'w', encoding='utf-8').write(page)
    for f in os.listdir(os.path.join(R, 'characters')):
        fp = os.path.join(R, 'characters', f)
        if fp not in keep and f.endswith('.html'): os.remove(fp)
    # তালিকা-page
    types = sorted(set(c['type'] for c in C))
    sec = ''
    for gid, grp in by.items():
        g = grp[0]
        cards = ''.join(card(c) for c in grp)
        sec += '<section class="cg" id="%s"><h2>%s <small>%s</small></h2><div class="cgrid">%s</div></section>' % (e(gid), e(g['game']), e(g['main']), cards)
    chips = '<button type="button" class="on" data-t="">সব · %d</button>' % len(C) + ''.join('<button type="button" data-t="%s">%s</button>' % (e(t), e(t.title())) for t in types)
    items = ''.join('<li><a href="characters/%s.html">%s</a> · %s</li>' % (c['slug'], e(c['name']), e(c['game'])) for c in C)
    lst = head('চরিত্রের নথি · %s টা চরিত্র | AkD Nexus' % str(len(C)).translate(str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')), 'AkD Nexus-এর সব চরিত্র: %d জন, game অনুযায়ী সাজানো, প্রত্যেকের নিজের পাতা।' % len(C), SITE + '/characters.html', None, '') + \
        '<main class="chp"><span class="eb">The Files</span><h1>চরিত্রের নথি</h1><p class="gm">%d টা চরিত্র: ২৮টা game, Nexus Core, Eco Site ও রহস্য চরিত্র</p>' \
        '<div class="chs"><input id="q" type="search" placeholder="নাম বা game খোঁজো" aria-label="খোঁজো"><div id="ch" role="group" aria-label="ধরন">%s</div></div>%s' \
        '<noscript><ul>%s</ul></noscript></main>' % (len(C), chips, sec, items)
    lst += ('<script>(function(){var q=document.getElementById("q"),t="",cs=[].slice.call(document.querySelectorAll(".cc"));'
            'function f(){var v=q.value.trim().toLowerCase();cs.forEach(function(c){var ok=(!t||c.querySelector("small").textContent.split(" · ")[0]==t)&&(!v||c.textContent.toLowerCase().indexOf(v)>-1||c.closest("section").querySelector("h2").textContent.toLowerCase().indexOf(v)>-1);c.hidden=!ok});'
            '[].forEach.call(document.querySelectorAll(".cg"),function(s){s.hidden=!s.querySelector(".cc:not([hidden])")})}'
            'q.oninput=f;document.getElementById("ch").onclick=function(e){var b=e.target.closest("button");if(!b)return;t=b.dataset.t;[].forEach.call(this.children,function(x){x.classList.toggle("on",x==b)});f()}})()</script><script src="assets/nx.js"></script><script src="assets/premium.js"></script></body></html>')
    open(os.path.join(R, 'characters.html'), 'w', encoding='utf-8').write(lst.replace('</body></html>', '', 1) if False else lst)
    # sitemap + llms
    sm = os.path.join(R, 'sitemap.xml')
    s = open(sm, encoding='utf-8').read()
    if 'characters.html' not in s:
        add = ''.join('<url><loc>%s/%s</loc></url>' % (SITE, u) for u in ['characters.html'] + ['characters/%s.html' % c['slug'] for c in C])
        s = s.replace('</urlset>', add + '</urlset>'); open(sm, 'w', encoding='utf-8').write(s)
    ll = os.path.join(R, 'llms.txt')
    t = open(ll, encoding='utf-8').read()
    if 'characters.html' not in t:
        t += '\n\n## Characters (%d)\n' % len(C) + ''.join('- [%s](%s/characters/%s.html): %s\n' % (c['name'], SITE, c['slug'], c['game']) for c in C)
        open(ll, 'w', encoding='utf-8').write(t)
    return len(C)
if __name__ == '__main__': print(run(), 'চরিত্রের page তৈরি')
