# বাড়তি সুবিধা: পড়ার tool, চরিত্র↔অধ্যায়, share-এর ছবি, home screen icon
import os, re, glob, json, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(R, *a)
rd = lambda f: open(f, encoding='utf-8').read()
def wr(f, s): open(f, 'w', encoding='utf-8').write(s)
SITE = 'https://akdnexus.github.io/'
def put(f, tag, block, end='</body>'):
    s = re.sub(r'<!--%s-->.*?<!--/%s-->' % (tag, tag), '', rd(f), flags=re.S)
    if end in s: wr(f, s.replace(end, '<!--%s-->%s<!--/%s-->%s' % (tag, block, tag, end), 1))

TOOLS = '''<style>#rp{position:fixed;left:0;top:0;height:3px;width:0;background:#e2bd6b;z-index:99999}
#rt{position:fixed;right:10px;bottom:calc(env(safe-area-inset-bottom,0px) + 86px);z-index:9998;display:flex;flex-direction:column;gap:8px}
#rt button{width:36px;height:36px;opacity:.65;border-radius:50%;border:1px solid #e2bd6b88;background:#0c1228e6;color:#e2bd6b;font:600 14px sans-serif;cursor:pointer}</style>
<div id="rp"></div><div id="rt"><button data-z="0.1" aria-label="লেখা বড় করো">A+</button><button data-z="-0.1" aria-label="লেখা ছোট করো">A−</button><button id="sh" aria-label="share">⤴</button></div>
<script>(function(){var m=document.querySelector('main')||document.body,z=1;try{z=+localStorage.getItem('akd-zoom')||1}catch(e){}
function set(){m.style.zoom=z;try{localStorage.setItem('akd-zoom',z)}catch(e){}}set();
[].forEach.call(document.querySelectorAll('#rt [data-z]'),function(b){b.onclick=function(){z=Math.min(1.5,Math.max(.8,Math.round((z+ +b.dataset.z)*10)/10));set()}});
document.getElementById('sh').onclick=function(){var b=this;if(navigator.share)navigator.share({title:document.title,url:location.href}).catch(function(){});else if(navigator.clipboard)navigator.clipboard.writeText(location.href).then(function(){b.textContent='✓';setTimeout(function(){b.textContent='⤴'},1500)})};
function p(){var h=document.documentElement.scrollHeight-innerHeight;document.getElementById('rp').style.width=(h>0?scrollY/h*100:0)+'%'}addEventListener('scroll',p,{passive:true});p()})();</script>'''

stories = sorted(glob.glob(P('stories', '*.html')), key=lambda f: int(re.findall(r'\d+', os.path.basename(f))[-1]))
text = []
for f in stories:
    s = re.sub(r'<!--(rt)-->.*?<!--/rt-->', '', rd(f), flags=re.S)
    body = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', s[s.find('<body'):], flags=re.S)
    h = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    text.append((os.path.basename(f), int(re.findall(r'\d+', os.path.basename(f))[-1]),
                 re.sub(r'<[^>]+>', '', h.group(1)).strip() if h else '', html.unescape(re.sub(r'<[^>]+>', ' ', body))))
    put(f, 'rt', TOOLS)

C = json.loads(rd(P('assets', 'characters.json')))
base = lambda n: re.sub(r'\s*\(.*?\)', '', n).strip()
first = {}
for c in C: first[base(c['name']).split()[0]] = first.get(base(c['name']).split()[0], 0) + 1
SKIP = {'The', 'Old', 'Mr.', 'Mrs.', 'Dr.', 'Big', 'Little', 'Uncle', 'Agent', 'Father', 'Captain'}
n_linked = 0
for c in C:
    f = P('characters', c['slug'] + '.html')
    if not os.path.exists(f): continue
    names = [base(c['name'])]
    w = names[0].split()[0]
    if len(w) > 3 and first[w] == 1 and w not in SKIP: names.append(w)
    if c['slug'].startswith('al-amin'): names.append('AkD')
    rx = re.compile(r'(?<![A-Za-z])(?:%s)(?![A-Za-z])' % '|'.join(map(re.escape, names)))
    hit = [t for t in text if rx.search(t[3].replace('AkD Nexus', ''))]
    if not hit: continue
    n_linked += 1
    links = ''.join('<a href="../stories/%s">%d · %s</a>' % (u, n, html.escape(t)) for u, n, t, _ in hit)
    put(f, 'ap', '<style>.ap{position:relative;z-index:1;max-width:820px;margin:24px auto;padding:0 18px}.ap h2{font-size:20px;color:#e2bd6b}.ap div{display:flex;flex-wrap:wrap;gap:8px}.ap a{border:1px solid #e2bd6b55;border-radius:30px;padding:7px 14px;color:#f3ecda;text-decoration:none;font-size:14px}</style><section class="ap"><h2>যেসব অধ্যায়ে আছে (%d)</h2><div>%s</div></section>' % (len(hit), links), '</main>')

# share-এর ছবি আর home screen icon
for f in glob.glob(P('*.html')) + glob.glob(P('characters', '*.html')) + stories:
    s = rd(f)
    if 'http-equiv="refresh"' in s or '</head>' not in s: continue
    pre = '' if os.path.dirname(f) == R else '../'
    s2 = re.sub(r'<!--hd-->.*?<!--/hd-->', '', s, flags=re.S)
    tag = '<link rel="manifest" href="%smanifest.webmanifest"><link rel="apple-touch-icon" href="%simages/icon-192.png">' % (pre, pre)
    if 'property="og:image"' not in s2: tag += '<meta property="og:image" content="%simages/video-poster.webp">' % SITE
    wr(f, s2.replace('</head>', '<!--hd-->' + tag + '<!--/hd--></head>', 1))
wr(P('manifest.webmanifest'), json.dumps({'name': 'AkD Nexus', 'short_name': 'AkD Nexus', 'start_url': './index.html', 'display': 'standalone', 'background_color': '#070b18', 'theme_color': '#070b18', 'icons': [{'src': 'images/icon-%d.png' % n, 'sizes': '%dx%d' % (n, n), 'type': 'image/png'} for n in (192, 512)]}))
print('বাড়তি সুবিধা: %d অধ্যায়ে পড়ার tool, %d চরিত্রে অধ্যায়ের link' % (len(stories), n_linked))

# ── Timeline আর খালি Volume ──
D = json.loads(rd(P('assets', 'data.js')).split('window.AKD=', 1)[1].rstrip().rstrip(';'))
body = ''
for v in D['volumes']:
    cs = [c for c in D['chapters'] if c['vol'] == v['id']]
    li = ''.join('<a href="%s"><small>%s</small><b>%d · %s</b></a>' % (c['url'], html.escape(c['day']), int(re.findall(r'\d+', c['url'])[-1]), html.escape(c['bn'])) for c in cs) or '<p>শীঘ্রই আসছে</p>'
    body += '<h2>Volume %s · %s</h2><div class="tl">%s</div>' % (v['roman'], html.escape(v['bn']), li)
nx = re.search(r'<!--nx-->.*?<!--/nx-->', rd(P('about.html')), re.S)
wr(P('timeline.html'), '<!doctype html><html lang="bn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Timeline · AkD Nexus</title><meta name="description" content="AkD Nexus-এর গল্প দিন ধরে"><style>body{margin:0;background:#070b18;color:#f3ecda;font:16px/1.7 sans-serif}main{max-width:720px;margin:auto;padding:20px 18px;position:relative;z-index:1}h1,h2{color:#e2bd6b}.tl{border-left:2px solid #e2bd6b88;margin-left:6px;padding-left:22px}.tl a{display:block;position:relative;padding:10px 0;color:inherit;text-decoration:none;border-bottom:1px solid #26304f}.tl a:before{content:"";position:absolute;left:-29px;top:20px;width:12px;height:12px;border-radius:50%%;background:#070b18;border:2px solid #e2bd6b}.tl small{display:block;color:#9fa8c3}</style></head><body><main><h1>Timeline</h1>%s</main>%s</body></html>' % (body, nx.group(0) if nx else '<a href="index.html">Home</a>'))
put(P('index.html'), 'tm', '<script>(function(){var w=document.getElementById("th"),m=document.getElementById("more");function f(){var t=document.getElementById("th");if(t&&!t.children.length){t.innerHTML="<p>শীঘ্রই আসছে</p>";m.hidden=true}else if(t&&!t.querySelector("p"))m.hidden=false}var v=document.getElementById("vols");if(v)v.addEventListener("click",function(){setTimeout(f)});var s=document.getElementById("story");if(s){var a=document.createElement("a");a.href="timeline.html";a.className="more";a.style.cssText="display:inline-block;margin-left:8px";a.textContent="Timeline";s.appendChild(a)}})();</script>')
