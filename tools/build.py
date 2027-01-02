#!/usr/bin/env python3
"""AkD Nexus: অধ্যায় থেকে সাইটের সব তালিকা নিজে বানায়।
চালাতে: python tools/build.py   (শুধু Python 3 লাগে, আর কিছু না)
কী করে:
  1. stories/ফোল্ডারের প্রতিটা অধ্যায় পড়ে (নাম, ইংরেজি নাম, এক লাইন, দিন)
  2. assets/data.js, sitemap.xml, llms.txt নতুন করে লেখে
  3. প্রতিটা Volume-এর পেজ (volume-N.html) না থাকলে বানায়
  4. প্রতিটা অধ্যায়ে আইকন, গল্পের তথ্য, দর্শক গোনা আর নেভিগেশন স্ক্রিপ্ট বসায় (বারবার চালালেও একই ফল)
"""
import re, os, sys, json, html, glob, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def P(*a): return os.path.join(ROOT, *a)
def read(p): 
    with open(p, encoding='utf-8') as f: return f.read()
def write(p, s):
    with open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(s)
def tx(x): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(x))).strip()
ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV']
def roman_to_int(s):
    v = {'I': 1, 'V': 5, 'X': 10}; t = 0; s = s.upper()
    for i, c in enumerate(s):
        t += -v[c] if i + 1 < len(s) and v[c] < v[s[i + 1]] else v[c]
    return t
BN_DIG = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')
def bn(n): return str(n).translate(BN_DIG)

site = json.loads(read(P('assets', 'site.json')))
BASE = site['base']
if not BASE.endswith('/'): BASE += '/'
YT, IG, TOKEN = site['youtube'], site['instagram'], site.get('cloudflare_token', '')

# ------------------------------------------------------------ 1. অধ্যায় পড়া
def class_text(t, c):
    m = re.search(r'class="%s"[^>]*>(.*?)</' % c, t, re.S)
    return tx(m.group(1)) if m else ''

chapters = []
files = [f for f in os.listdir(P('stories')) if f.endswith('.html')]
def nat(f):
    m = re.search(r'(\d+)', f); return (int(m.group(1)) if m else 9999, f)
for f in sorted(files, key=nat):
    t = read(P('stories', f))
    m = re.search(r'<title>(.*?)</title>', t, re.S)
    title = tx(m.group(1)) if m else f
    mc = re.search(r'Chapter\s*(\d+)\s*[·\-–:|]\s*(.+)$', title)
    num = int(mc.group(1)) if mc else nat(f)[0]
    # নতুন নকশার অধ্যায়: নাম <h1>-এ, Volume/দিন <small>-এ লেখা থাকে
    mh = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
    sm = re.search(r'<small>\s*Volume\s+(\d+|[IVX]+)\b.*?</small>', t, re.S | re.I)
    md = re.search(r'Year\s*\d+\s*·\s*Day[^<]*', sm.group(0), re.I) if sm else None
    name = mc.group(2).strip() if mc else (class_text(t, 'bn') or (tx(mh.group(1)) if mh else title))
    mv = re.search(r'Volume\s+([IVX]+|\d+)', title)
    mm = re.search(r'<meta name="akd-volume" content="(\d+)"', t)
    ml = re.search(r'Volume\s+([IVX]+|\d+)', class_text(t, 'vol'), re.I)
    def _vnum(g): return roman_to_int(g) if g.isalpha() else int(g)
    if mm: vol = int(mm.group(1))
    elif mv: vol = _vnum(mv.group(1))
    elif ml: vol = _vnum(ml.group(1))
    elif sm: vol = _vnum(sm.group(1))
    else: vol = chapters[-1]['vol'] if chapters else 1   # কিছুই লেখা না থাকলে আগের অধ্যায়ের Volume-ই ধরা হয়
    day_raw = (tx(md.group(0)).upper() if md else '') or class_text(t, 'day')
    year = ''
    my = re.search(r'YEAR\s*(\d+)', day_raw)
    if my: year = my.group(1)
    day = re.sub(r'^YEAR\s*\d+\s*·\s*', '', day_raw).replace(' – DAY ', ' – ')
    _mb = re.search(r'<meta name="akd-volume-bn" content="([^"]*)"', t); _mt = re.search(r'<meta name="akd-volume-tag" content="([^"]*)"', t)
    chapters.append(dict(vol=vol, num=num, day=day, year=year, bn=name, en=class_text(t, 'en'),
                         tag=class_text(t, 'tag'), url='stories/' + f, _vbn=_mb.group(1) if _mb else '', _vtag=_mt.group(1) if _mt else ''))
chapters.sort(key=lambda c: (c['vol'], c['num']))
for _i, _c in enumerate(chapters):
    _c['no'] = int(re.findall(r'\d+', _c['url'].split('/')[-1])[0]) if re.search(r'ch\d+', _c['url']) else sum(1 for x in chapters[:_i + 1] if x['vol'] == _c['vol'])  # পাতার ভেতরের নম্বরের সাথে মিল

# আগের data.js থেকে ঐচ্ছিক yt (অধ্যায়ের নিজস্ব ভিডিও-লিংক) ধরে রাখা
old_yt = {}
try:
    od = json.loads(read(P('assets', 'data.js')).split('window.AKD=', 1)[1].rstrip().rstrip(';'))
    old_yt = {c['url']: c['yt'] for c in od.get('chapters', []) if c.get('yt')}
except Exception:
    pass
for c in chapters:
    if c['url'] in old_yt: c['yt'] = old_yt[c['url']]

# ------------------------------------------------------------ Volume তথ্য (দিন-পরিসর নিজে হিসাব)
def daynums(s):
    out = []
    for a, b in re.findall(r'DAY\s*0*(\d+)|–\s*0*(\d+)', s):
        out.append(int(a or b))
    return out
# Volume site.json-এ যোগ করতে ভুলে গেলেও site যেন না ভাঙে: অধ্যায়ের লেখা থেকে নিজে বানাই (_auto_vol)
for _vid in sorted({c['vol'] for c in chapters} - {v['id'] for v in site['volumes']}):
    _lab = ''
    for _c in chapters:
        if _c['vol'] == _vid:
            _lab = class_text(read(P(_c['url'])), 'vol'); break
    _en = (_lab.split('·', 1)[1].strip() if '·' in _lab else '').title()
    _first = next(c for c in chapters if c['vol'] == _vid)
    # নতুন নকশা: header-এ <p>বাংলা নাম<br><span class="en">English</span></p> থাকলে সেটাই Volume-এর নাম
    _nm = re.search(r'<header\b.*?<p>([^<]+)<br\s*/?>\s*<span class="en">([^<]+)</span>\s*</p>.*?</header>', read(P(_first['url'])), re.S)
    if _nm:
        _first['_vbn'] = _first['_vbn'] or tx(_nm.group(1))
        _en = _en or tx(_nm.group(2))
    site['volumes'].append({'id': _vid, 'roman': ROMAN[_vid] if _vid < len(ROMAN) else str(_vid), 'bn': _first['_vbn'] or _en or ('Volume %d' % _vid), 'en': _en,
                            'tag': _first['_vtag'] or 'নতুন Volume-এর গল্প চলছে।', '_auto_vol': True})
    print('নোট: Volume %d নিজে বানানো হলো (অধ্যায়ের লেখা থেকে)।' % _vid)
_last_active = max([c['vol'] for c in chapters] or [1])
# Volume-এর নাম প্রথম অধ্যায়ের header থেকে নেওয়া: <p>বাংলা নাম<br><span class="en">English</span></p>
for v in site['volumes']:
    _cs = [c for c in chapters if c['vol'] == v['id']]
    if v.get('name_from_story') and _cs:
        _m = re.search(r'<header\b.*?<p>([^<]+)<br\s*/?>\s*<span class="en">([^<]+)</span>\s*</p>', read(P(_cs[0]['url'])), re.S)
        if _m: v['bn'], v['en'] = tx(_m.group(1)), tx(_m.group(2))
for v in site['volumes']:
    if not v.get('status'): v['status'] = 'চলমান' if v['id'] >= _last_active else 'সমাপ্ত'
volumes = []
for v in sorted(site['volumes'], key=lambda x: x['id']):
    cs = [c for c in chapters if c['vol'] == v['id']]
    nums = [n for c in cs for n in daynums(c['day'])]
    yr = next((c['year'] for c in cs if c['year']), '01')
    days = ('YEAR %s · DAY %03d – %03d' % (yr, min(nums), max(nums)) if min(nums) != max(nums) else 'YEAR %s · DAY %03d' % (yr, min(nums))) if nums else 'YEAR %s' % yr
    vv = dict(v); vv['days'] = days; vv['page'] = 'volume-%d.html' % v['id']
    volumes.append(vv)
known = {v['id'] for v in site['volumes']}
for vid in sorted({c['vol'] for c in chapters} - known):
    print('সতর্কতা: অধ্যায়ে Volume %d আছে, কিন্তু assets/site.json-এ নেই। site.json-এ volumes-এ যোগ করো।' % vid)

# চরিত্রের আসল সংখ্যা characters.json থেকে
_nc = len(json.loads(read(P('assets', 'characters.json'))))
_bd = str(_nc).translate(str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯'))
site['stats']['cards'] = _nc
for _v in site['codex']:
    for _k in list(_v) if isinstance(_v, dict) else []:
        if isinstance(_v[_k], str): _v[_k] = _v[_k].replace('১৩১ কার্ড', _bd + ' কার্ড')

# ------------------------------------------------------------ 2. data.js
export = []
for c in chapters:
    e_ = {k: c[k] for k in ('vol', 'day', 'bn', 'en', 'tag', 'url')}
    if c.get('yt'): e_['yt'] = c['yt']
    export.append(e_)
data = dict(youtube=YT, instagram=IG, stats=site['stats'], volumes=volumes, chapters=export, codex=site['codex'])
header = '/* এই ফাইল নিজে তৈরি হয় (tools/build.py)। হাতে বদলিও না। লিংক বদলাতে assets/site.json খোলো। */\n'
write(P('assets', 'data.js'), header + 'window.AKD=' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')

# ------------------------------------------------------------ হোমের তালিকা (JS ছাড়া পাঠকের জন্য)
def rc(c, i, last):
    return ('<a class="rc" href="%s" data-i="%d">%s<span class="no">%02d</span><div class="d">%s</div><h4>%s</h4><em>%s</em><p>%s</p></a>'
            % (c['url'], i, '<span class="nw">সর্বশেষ</span>' if last else '', c['no'], html.escape(c['day']), c['bn'], c['en'], c['tag']))
idx_of = {c['url']: i + 1 for i, c in enumerate(chapters)}
latest_vol = volumes[-1]
LC = [c for c in chapters if c['vol'] == latest_vol['id']]
show = LC if len(LC) <= 12 else LC[-8:]
rail = ''.join(rc(c, idx_of[c['url']], c is LC[-1]) for c in show)
rail += '<a class="rc all" href="%s"><span class="no">▸</span><h4>সব অধ্যায়</h4><em>%s অধ্যায়</em><p>%s</p></a>' % (latest_vol['page'], bn(len(LC)), latest_vol['bn'])
def sub_marker(text, name, new):
    pat = re.compile(r'<!--akd:%s-->.*?<!--/akd:%s-->' % (name, name), re.S)
    if pat.search(text): return pat.sub(lambda m: '<!--akd:%s-->%s<!--/akd:%s-->' % (name, new, name), text)
    return text
if os.path.exists(P('index.html')):
    t = read(P('index.html'))
    t = sub_marker(t, 'rail', rail)
    t = re.sub(r'data-to="\d+" id="nch"', 'data-to="%d" id="nch"' % len(chapters), t)
    # Keep the no-JavaScript/initial HTML fallback in sync with generated data.
    t = re.sub(r'(<div class="k" id="vk">).*?(</div>)',
               lambda m: m.group(1) + 'VOLUME %s · %s <span class="bn">· %s</span>' %
               (latest_vol['roman'], html.escape(latest_vol.get('days', '')), html.escape(latest_vol.get('status', ''))) + m.group(2), t, count=1, flags=re.S)
    t = re.sub(r'(<span id="pgt">).*?(</span>)',
               lambda m: m.group(1) + '০/%s অধ্যায় পড়া হয়েছে' % bn(len(LC)) + m.group(2), t, count=1, flags=re.S)
    write(P('index.html'), t)

# ------------------------------------------------------------ Volume পেজ
def vol_head(v):
    cs = [c for c in chapters if c['vol'] == v['id']]
    title = 'AkD Nexus · Volume %s · %s (%s) — সব অধ্যায়' % (v['roman'], v['bn'], v['en'])
    desc = 'Volume %s: %s। %s%s, %sটা অধ্যায়, একটা সুতো ধরে পড়ো।' % (v['roman'], v['bn'], v['days'], (' · ' + v['status']) if v.get('status') else '', bn(len(cs)))
    url = BASE + v['page']
    ld = {"@context": "https://schema.org", "@type": "CreativeWorkSeries", "name": '%s · %s' % (v['bn'], v['en']),
          "alternateName": 'AkD Nexus · Volume %s' % v['roman'], "inLanguage": "bn", "url": url,
          "author": {"@type": "Person", "name": "Al-Amin Khan Dipto", "alternateName": "AkD", "sameAs": [YT, IG]},
          "hasPart": [{"@type": "Chapter", "position": i + 1, "name": c['bn'], "alternateName": c['en'], "url": BASE + c['url']} for i, c in enumerate(cs)]}
    e = html.escape
    return ('<title>%s</title><meta name="description" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
            '<meta property="og:url" content="%s"><link rel="canonical" href="%s"><script type="application/ld+json">%s</script>'
            % (e(title), e(desc), e(title), e(desc), url, url, json.dumps(ld, ensure_ascii=False)))
def vol_list(v):
    cs = [c for c in chapters if c['vol'] == v['id']]
    return '<div class="th">' + ''.join('<a class="nd" href="%s"><span class="no">%02d</span><div class="tt"><div class="d">CHAPTER %02d · %s</div><h4>%s</h4><em>%s</em></div><p>%s</p></a>'
            % (c['url'], c['no'], c['no'], html.escape(c['day']), c['bn'], c['en'], c['tag']) for c in cs) + '</div>'
# প্রতিটা Volume-এর পেজ একই নকশা-ছাঁচ (tools/volume_tpl.html) থেকে বানানো: নতুন Volume-ও একই চেহারা পায়
vtpl = read(P('tools/volume_tpl.html'))
for v in volumes:
    cs = [c for c in chapters if c['vol'] == v['id']]
    static = ''.join('<li><a href="%s">%s</a> · %s</li>' % (c['url'], c['bn'], html.escape(c['day'])) for c in cs) or '<li>শীঘ্রই আসছে</li>'
    s = vtpl
    for k, val in {'ID': str(v['id']), 'ROMAN': v['roman'], 'BN': html.escape(v.get('bn', '')), 'EN': html.escape(v.get('en', '')), 'TAG': html.escape(v.get('tag', '')),
                   'DAYS': html.escape(v.get('days', '')), 'STATUS': html.escape(v.get('status', '')), 'COUNT': bn(len(cs)), 'STATIC': static}.items():
        s = s.replace('%%' + k + '%%', val)
    s = sub_marker(s, 'vhead', vol_head(v))
    write(P(v['page']), s)

# ------------------------------------------------------------ 3. অধ্যায়ের পেজে স্ক্রিপ্ট ও তথ্য বসানো
ICONS = ('<link rel="icon" href="../favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="../favicon-32.png">'
         '<link rel="icon" type="image/png" sizes="192x192" href="../favicon-192.png"><link rel="apple-touch-icon" href="../apple-touch-icon.png">')
CF = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
      "data-cf-beacon='{\"token\": \"%s\"}'></script><!-- End Cloudflare Web Analytics -->" % TOKEN) if TOKEN else ''
def strip_block(t, name): return re.sub(r'<!--akd:%s-->.*?<!--/akd:%s-->' % (name, name), '', t, flags=re.S)
for i, c in enumerate(chapters):
    p = P(c['url']); t = read(p)
    t = strip_block(t, 'head'); t = strip_block(t, 'body')
    v = next(v for v in volumes if v['id'] == c['vol'])
    url = BASE + c['url']; e = html.escape
    extra = ''
    if 'name="description"' not in t: extra += '<meta name="description" content="%s">' % e(c['tag'])
    if 'rel="canonical"' not in t: extra += '<link rel="canonical" href="%s">' % url
    if 'og:image' not in t:
        ttl = 'AkD Nexus · %s · Chapter %02d · %s' % ('Volume ' + v['roman'], c['no'], c['bn'])
        extra += ('<meta property="og:type" content="article"><meta property="og:site_name" content="AkD Nexus"><meta property="og:title" content="%s">'
                  '<meta property="og:description" content="%s"><meta property="og:image" content="%sog-image.jpg"><meta property="og:url" content="%s">'
                  '<meta name="twitter:card" content="summary_large_image">' % (e(ttl), e(c['tag']), BASE, url))
    ld = {"@context": "https://schema.org", "@type": "Chapter", "name": c['bn'], "alternateName": c['en'], "position": c['no'], "inLanguage": "bn",
          "url": url, "description": c['tag'],
          "isPartOf": {"@type": "CreativeWorkSeries", "name": '%s · %s' % (v['bn'], v['en']), "url": BASE + v['page']},
          "author": {"@type": "Person", "name": "Al-Amin Khan Dipto", "alternateName": "AkD", "sameAs": [YT, IG]}}
    head = '<!--akd:head-->' + ICONS + '<link rel="stylesheet" href="../assets/nexus.css"><link rel="stylesheet" href="../assets/premium.css"><style>html,body{overflow-x:clip}body.st{opacity:1!important;visibility:visible!important;transform:none!important;animation:none!important;filter:none!important}header.nxh{min-height:0!important;height:auto!important;display:block!important;padding:0!important;text-align:left!important;overflow:visible!important}</style>' + extra + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script><!--/akd:head-->'
    body = '<!--akd:body--><script src="../assets/data.js"></script><script src="../assets/chapter.js"></script><script src="../assets/premium.js"></script>' + CF + '<!--/akd:body-->'
    t = t.replace('</head>', head + '</head>', 1).replace('</body>', body + '</body>', 1)
    write(p, t)

# ------------------------------------------------------------ 3b. shared design layer (assets/nexus.css)
CODEX_PAGES = {'core.html', 'atlas.html', 'residents.html', 'legacy-hall.html'}
for f in sorted(glob.glob(P('*.html'))):
    n = os.path.basename(f)
    if n.startswith('google'): continue
    t = read(f)
    if 'assets/nexus.css' not in t:
        t = t.replace('</head>', '<link rel="stylesheet" href="assets/nexus.css"></head>', 1)
    def _html_tag(m):
        a = m.group(1)
        if 'data-nx' not in a:
            fl = (['home'] if n == 'index.html' else []) + (['grain'] if 'feTurbulence' in t else [])
            if fl: a += ' data-nx="%s"' % ' '.join(fl)
        if n in CODEX_PAGES and 'data-theme' not in a: a += ' data-theme="dark"'
        return '<html' + a + '>'
    t = re.sub(r'<html\b([^>]*)>', _html_tag, t, count=1)
    write(f, t)

# ------------------------------------------------------------ 4. sitemap, llms.txt
static = ['', 'about.html', 'legal.html', 'core.html', 'atlas.html', 'residents.html', 'legacy-hall.html'] + [v['page'] for v in volumes]
urls = [u for u in static if u == '' or os.path.exists(P(u))] + [c['url'] for c in chapters]
write(P('sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('<url><loc>%s%s</loc></url>\n' % (BASE, u) for u in urls) + '</urlset>\n')
L = ['# AkD Nexus · The Eternal Convergence', '',
     '> AkD Nexus is an original Bangla-language creative universe founded by Al-Amin Khan Dipto (AkD). Characters from many games live peaceful lives here after their original stories end. Tagline: One Universe. Infinite Legacies. Nothing is rewritten. Nothing is forgotten. Every story continues. The site is a fan-made, non-profit project; the stories, world structure and design are original.', '', '## Stories']
for v in volumes:
    cs = [c for c in chapters if c['vol'] == v['id']]
    L.append('- [Volume %s · %s (%s)](%s%s): %d chapters so far, %s.' % (v['roman'], v['en'], v['bn'], BASE, v['page'], len(cs), v['days']))
for c in chapters:
    L.append('- [Chapter %02d · %s (%s)](%s%s): %s' % (c['no'], c['en'], c['bn'], BASE, c['url'], c['tag']))
L += ['', '## Nexus Codex (the world reference)']
for k in site['codex']:
    L.append('- [%s · %s](%s%s): %s' % (k['roman'], k['name'], BASE, k['href'], k['stat']))
L += ['', '## About', '- [About and contact](%sabout.html)' % BASE, '- [Disclaimer and privacy](%slegal.html)' % BASE, '', '## Optional', '- [YouTube channel](%s)' % YT, '- [Instagram](%s)' % IG, '']
write(P('llms.txt'), '\n'.join(L))
# সব page-এ একই design: নতুন page বা অধ্যায়েও নিজে থেকে বসবে
import glob as _g, os as _o
_FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,700;1,500&family=Noto+Serif+Bengali:wght@400;600;800&display=swap">'
for _f in _g.glob(P('*.html')) + _g.glob(P('stories/*.html')):
    if _o.path.basename(_f) == '404.html' or _o.path.basename(_f).startswith('google'): continue
    _h = open(_f, encoding='utf-8').read()
    if 'assets/nx.css' in _h and 'assets/nx.js' in _h: continue
    _d = '../' if _o.path.basename(_o.path.dirname(_f)) == 'stories' else ''
    if 'assets/nx.css' not in _h: _h = _h.replace('</head>', _FONT + '<link rel="stylesheet" href="%sassets/nx.css"></head>' % _d, 1)
    if 'assets/nx.js' not in _h: _h = _h.replace('</body>', '<script src="%sassets/nx.js"></script></body>' % _d, 1)
    write(_f, _h)

# premium layer (search, video, cursor light): nx.css / nx.js-র পরে, সব root পেজে। অধ্যায়ে এটা akd:head/akd:body ব্লক বসায়।
for _f in _g.glob(P('*.html')):
    _n = _o.path.basename(_f)
    if _n == '404.html' or _n.startswith('google'): continue
    _h = open(_f, encoding='utf-8').read()
    if 'assets/premium.css' not in _h: _h = _h.replace('</head>', '<link rel="stylesheet" href="assets/premium.css"></head>', 1)
    if 'assets/premium.js' not in _h: _h = _h.replace('</body>', '<script src="assets/premium.js"></script></body>', 1)
    write(_f, _h)

import importlib.util as _iu0
_s0=_iu0.spec_from_file_location("cimg",P("tools/images.py"));_m0=_iu0.module_from_spec(_s0);_s0.loader.exec_module(_m0);_m0.run()
import importlib.util as _iu
_s=_iu.spec_from_file_location("chars",P("tools/characters.py"));_m=_iu.module_from_spec(_s);_s.loader.exec_module(_m);_m.run()

# হোমপেজে সাধারণ HTML-এ অধ্যায়ের তালিকা (JavaScript ছাড়াও পড়া যায়)
import json as _j
_t = open(P('index.html'), encoding='utf-8').read()
_D = _j.loads(open(P('assets/data.js'), encoding='utf-8').read().split('window.AKD=',1)[1].rsplit(';',1)[0])
_C = _D['chapters']
_V = _D['volumes']
_li = ''
for _v in _V:
    _cs = [x for x in _C if x['vol'] == _v['id']]
    _li += '<h3><a href="%s">Volume %s · %s</a></h3><ol>' % (_v['page'], _v['roman'], _v['bn'])
    _li += ''.join('<li><a href="%s">%s</a></li>' % (x['url'], x['bn']) for x in _cs) if _cs else '<li>শীঘ্রই আসছে</li>'
    _li += '</ol>'
_hx = ''.join('<li><a href="%s"><i>%02d</i><span>%s</span><small>%s</small></a></li>' % (x['url'], k + 1, x['bn'], x['day']) for k, x in enumerate(_C[:5]))
_c0 = _C[0] if _C else None
_v0 = next((v for v in _V if _c0 and v['id'] == _c0['vol']), _V[-1] if _V else None)
if _c0 and _v0:
    _n0 = len([x for x in _C if x['vol'] == _v0['id']])
    _t = re.sub(r'(<p class="cn" id="cn">).*?(</p>)', lambda m: m.group(1) + '<b>০১</b> / %s · %s' % (bn(_n0), html.escape(_c0['day'])) + m.group(2), _t, count=1, flags=re.S)
    _t = re.sub(r'(<h2 class="ct" id="ct">).*?(</h2>)', lambda m: m.group(1) + html.escape(_c0['bn']) + m.group(2), _t, count=1, flags=re.S)
    _t = re.sub(r'(<p class="ce" id="ce">).*?(</p>)', lambda m: m.group(1) + html.escape(_c0['en']) + m.group(2), _t, count=1, flags=re.S)
    _t = re.sub(r'(<p class="cq" id="cq">).*?(</p>)', lambda m: m.group(1) + html.escape(_c0['tag']) + m.group(2), _t, count=1, flags=re.S)
    _t = re.sub(r'(<p class="vt" id="vt">).*?(</p>)', lambda m: m.group(1) + html.escape(_v0.get('tag', '')) + m.group(2), _t, count=1, flags=re.S)
_t = re.sub(r'<!--hl-->.*?<!--/hl-->', '<!--hl-->' + _li + '<!--/hl-->', _t, flags=re.S)
_t = re.sub(r'<!--hx-->.*?<!--/hx-->', '<!--hx-->' + _hx + '<!--/hx-->', _t, flags=re.S)
write(P('index.html'), _t)

# ── গোছানো layout: তৈরি হওয়া পাতায় ছোট style/script বসায় ──
_TIDY = """<!--tidy--><style>
#lv.tidy,#lv{display:flex!important;flex-direction:column;gap:0}
#lv a.ct{display:flex!important;flex-direction:row;align-items:center;gap:14px;min-height:52px!important;height:auto!important;padding:10px 12px!important;margin:0 0 6px!important}
#lv a.ct>b{font-size:18px;margin:0;min-width:28px}
#lv a.ct>h3,#lv a.ct>span{margin:0;font-size:15px;flex:1}
#lv a.ct>small{order:3;margin:0;font-size:10px}
#lv a.ct>em,#lv a.ct>p{display:none}
#lv a.ct>i{position:static!important}
#lv a.ct.off{display:none!important}
#camp #rgs,#camp details.all{display:none!important}
@media(min-width:701px){#roster #tl>button:nth-of-type(n+13){display:none}
#roster .pv{min-height:0!important;height:auto!important}
#roster .pv .pi{height:300px!important;min-height:0!important}
#roster .pv .pi img{width:100%;height:100%!important;object-fit:contain}
#video .trl{display:block;max-width:640px;margin-left:auto;margin-right:auto}
#camp,#roster,#video{padding-top:48px!important;padding-bottom:24px!important}}
#worlds,#founder{display:none!important}
#lv details>summary{min-height:48px;display:flex;align-items:center;justify-content:space-between;cursor:pointer;border-bottom:1px solid #c9a24b55;margin-bottom:8px;font-weight:700}
#lv details>summary::after{content:"+";color:#d9b66a}
#lv details[open]>summary::after{content:"−"}
@media(max-width:700px){
#camp #rgs{display:none!important}
#roster .pv{display:flex!important;flex-direction:row;min-height:0!important;height:auto!important}
#roster .pv .pi{width:120px;flex:none;height:170px!important;min-height:0!important}
#roster .pv .pi img{width:100%;height:100%!important;object-fit:cover}
#roster .pv .pt{display:none}
#roster .pv .pd{height:auto!important;padding:10px!important}
#roster .pv .pd p{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;font-size:13px}
#roster #tl{display:flex!important;flex-wrap:nowrap;overflow-x:auto;height:auto!important;max-height:none!important;gap:8px}
#roster #tl>button{flex:0 0 78px;height:100px}
#roster #tl>button:nth-of-type(n+11){display:none}
#roster .ros{display:block!important}
#roster .ros>div{min-width:0}
#video .qk{display:grid!important;grid-template-columns:1fr 1fr;gap:8px}
#video .qk a{min-height:0!important;height:auto!important;padding:12px!important}
#video .qk a svg{display:none}
#video .nums{display:grid!important;grid-template-columns:repeat(4,1fr);gap:4px}
#video .ab{display:none}
.chp .cgrid{grid-template-columns:1fr 1fr!important;gap:10px!important}
.chp .cc{padding:8px!important}
.chp .cc p{display:none}
.chp .cc .cp,.chp .cc .cp img{height:auto!important;aspect-ratio:3/4;object-fit:cover}
}
</style><script>
document.addEventListener('DOMContentLoaded',function(){
var lv=document.getElementById('lv');if(!lv)return;var home=!!document.getElementById('camp');
var bn=function(s){return String(s)};
function tidy(){ob.disconnect();
 var rows=[].filter.call(lv.children,function(e){return e.matches('a.ct')});
 rows.forEach(function(e){var m=(e.getAttribute('href')||'').match(/ch(\\d+)/),b=e.querySelector('b');if(m&&b)b.textContent=m[1];});
 if(home&&rows.length){var i=rows.findIndex(function(e){return e.classList.contains('c')});var s=Math.max(0,Math.min(i<0?0:i-2,rows.length-5));
  rows.forEach(function(e,k){e.classList.toggle('off',k<s||k>=s+5)});
  var pa=document.getElementById('pa');if(pa)pa.textContent='সব অধ্যায় দেখুন ▸';}
 else if(rows.length>10){var cur=rows.findIndex(function(e){return e.classList.contains('c')});
  for(var g=0;g<rows.length;g+=10){var part=rows.slice(g,g+10),d=document.createElement('details'),m=document.createElement('summary');
   d.name='arc';d.open=g===Math.max(0,Math.floor(cur/10)*10);
   var n=function(e){var b=e.querySelector('b');return b?b.textContent.trim():''};
   m.textContent='অধ্যায় '+n(part[0])+' – '+n(part[part.length-1]);d.appendChild(m);
   part.forEach(function(e){d.appendChild(e)});lv.appendChild(d);}}
 ob.observe(lv,{childList:true});}
var ob=new MutationObserver(tidy);tidy();});
</script><!--/tidy-->"""
import glob as _g
for _f in [P('index.html'), P('characters.html')] + _g.glob(P('volume-*.html')):
    _h = re.sub(r'<!--tidy-->.*?<!--/tidy-->', '', read(_f), flags=re.S)
    if 'volume-' in _f: _h = re.sub(r'\bPER ?= ?20\b', 'PER=1000', _h)  # একটাই তালিকা, ১০টা করে ভাঁজ
    write(_f, _h.replace('</body>', _TIDY + '</body>', 1))

print('ঠিক আছে: %d অধ্যায়, %d Volume। data.js, sitemap.xml, llms.txt তৈরি।' % (len(chapters), len(volumes)))

# নতুন design (stories বাদে সব পাতা)
import runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "nexus_theme.py"))

# Canonical sitemap after the new theme and character pages have been generated.
import xml.etree.ElementTree as _ET
_base = BASE if BASE.endswith('/') else BASE + '/'
_static = ['', 'about.html', 'legal.html', 'canon.html', 'world.html', 'characters.html', 'memory.html']
_static += [v['page'] for v in volumes]
_story = [c['url'] for c in chapters]
_chars = json.loads(read(P('assets', 'characters.json')))
_profile = ['characters/%s.html' % c['slug'] for c in _chars]
_urls = list(dict.fromkeys(_static + _story + _profile))
_sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
_sitemap += ''.join('<url><loc>%s%s</loc></url>\n' % (_base, u) for u in _urls)
_sitemap += '</urlset>\n'
write(P('sitemap.xml'), _sitemap)


# বাড়তি সুবিধা
import runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "extras.py"))
