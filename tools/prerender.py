# Master File আর তালিকা-page (যাদের লেখা JavaScript দিয়ে আঁকা হয়) থেকে সাধারণ লেখা তুলে <noscript>-এ বসায়,
# যাতে Google, AI আর JavaScript-ছাড়া যেকোনো পাঠক পুরো লেখা পায়। লেখা বদলালে আবার চালাও:  python tools/prerender.py
# (দরকার: pip install playwright && playwright install chromium)
import asyncio, os, re, html, functools, http.server, threading
from playwright.async_api import async_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['core.html', 'atlas.html', 'residents.html', 'legacy-hall.html', 'volume-1.html']
JS = """()=>{const o=[];document.querySelectorAll('body h1,body h2,body h3,body h4,body p,body li,body tr').forEach(e=>{
 if(e.closest('script,style,noscript,.nxh,.nxs,.nxf,.akdbar,nav,button,#q,svg'))return;
 const t=e.innerText.replace(/\\s+/g,' ').trim();if(t.length<2)return;
 const tag=e.tagName.toLowerCase();if(tag==='tr')o.push(['li',[...e.children].map(c=>c.innerText.replace(/\\s+/g,' ').trim()).filter(Boolean).join(' | ')]);
 else if(e.closest('tr'))return;else if(tag==='li'&&e.querySelector('li,p'))return;else o.push([tag,t])});return o}"""
async def main():
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=R); H.log_message = lambda *a: None
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 8791), H); threading.Thread(target=s.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.route('**/*fonts.g*', lambda r: r.abort())
        for f in PAGES:
            await pg.goto('http://127.0.0.1:8791/' + f); await pg.wait_for_timeout(2500)
            items = await pg.evaluate(JS); seen = set(); out = []
            for tag, t in items:
                if (tag, t) in seen: continue
                seen.add((tag, t)); out.append('<%s>%s</%s>' % (tag, html.escape(t), tag))
            blk = '<!--ssr--><noscript><div class="ssr">%s</div></noscript><!--/ssr-->' % ''.join(out)
            fp = os.path.join(R, f); t = open(fp, encoding='utf-8').read()
            t = re.sub(r'<!--ssr-->.*?<!--/ssr-->', '', t, flags=re.S)
            t = t.replace('</body>', blk + '</body>', 1)
            open(fp, 'w', encoding='utf-8').write(t); print(f, len(items), 'টা অংশ,', len(blk) // 1000, 'KB')
        await b.close()
asyncio.run(main())
