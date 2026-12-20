# চরিত্রের ছবি নিজে ঠিক করে নেয়: যেকোনো মাপ, যেকোনো ধরনের ফাইল (JPG, PNG, WEBP, HEIC, JFIF, AVIF, GIF, BMP, TIFF ...)।
# ছবি রাখো  images/characters/  বা  images/characters-src/  যেকোনো একটায়। শেষে সবই ৬০০×৮০০ ছোট webp হয়ে images/characters/-এ যায়।
# ফাইলের নাম = চরিত্রের নাম বা slug। বড়/ছোট হাতের অক্ষর, space, _, (1), -copy ইত্যাদি ধরে না।
import os, re, json, unicodedata, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(R, 'images', 'characters')
DIRS = [os.path.join(R, 'images', 'characters-src'), OUT]
SKIP = ('.txt', '.md', '.json', '.html', '.py', '.db', '.ini')
W, H = 600, 800

def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def clean(stem):
    s = norm(stem)
    s = re.sub(r'-(copy|final|edit|edited|new|img|image|photo|\d{1,3})$', '', s)
    s = re.sub(r'^(img|image|photo)-', '', s)
    return s

def run():
    try:
        from PIL import Image, ImageOps, ImageFilter
    except ImportError:
        print('! Pillow নেই: ছবি ঠিক করা গেল না'); return 0
    try:
        import pillow_heif; pillow_heif.register_heif_opener()
    except Exception: pass
    Image.MAX_IMAGE_PIXELS = None
    C = json.load(open(os.path.join(R, 'assets', 'characters.json'), encoding='utf-8'))
    exact = {}
    for c in C: exact[c['slug']] = c['slug']; exact[norm(c['name'])] = c['slug']
    slugs = [c['slug'] for c in C]
    def find(stem):
        for k in (norm(stem), clean(stem)):
            if k in exact: return exact[k]
        k = clean(stem)
        if len(k) >= 4:
            hit = [s for s in slugs if s.startswith(k + '-') or s == k]
            if len(hit) == 1: return hit[0]
        return None
    ci = bool(os.environ.get('GITHUB_ACTIONS'))
    n = 0; done = set()
    for d in DIRS:
        if not os.path.isdir(d): continue
        for f in sorted(os.listdir(d)):
            fp = os.path.join(d, f); stem, ext = os.path.splitext(f)
            if not os.path.isfile(fp) or f.startswith('.') or ext.lower() in SKIP: continue
            slug = find(stem)
            if not slug:
                print('! নাম মেলেনি, বাদ গেল:', f, '(নাম-তালিকা.txt দেখো)'); continue
            if slug in done and not (d == OUT and f == slug + '.webp'): continue
            out = os.path.join(OUT, slug + '.webp'); same = os.path.abspath(fp) == os.path.abspath(out)
            try:
                im = Image.open(fp)
                if same and im.size == (W, H): done.add(slug); continue
                if (not same) and os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(fp) and Image.open(out).size == (W, H): done.add(slug); continue
                im.seek(0) if getattr(im, 'is_animated', False) else None
                im = ImageOps.exif_transpose(im)
                if im.mode in ('RGBA', 'LA', 'P'):
                    im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (13, 18, 17, 255)); bg.alpha_composite(im); im = bg
                im = im.convert('RGB')
                r = im.width / im.height
                if abs(r - W / H) <= 0.05:  # প্রায় ৩:৪ হলে সামান্য (৬%-এর কম) কেটে ফ্রেম ভরে
                    res = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(0.5, 0.2))
                else:  # অন্য যেকোনো মাপ: কিছুই না কেটে পুরো ছবি বসাই, পেছনে ছবিরই ঝাপসা ছায়া
                    res = ImageOps.fit(im, (W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(24))
                    res = Image.eval(res, lambda v: int(v * 0.45))
                    fit = ImageOps.contain(im, (W, H), Image.LANCZOS)
                    res.paste(fit, ((W - fit.width) // 2, (H - fit.height) // 2))
                os.makedirs(OUT, exist_ok=True)
                res.save(out, 'WEBP', quality=82, method=6); n += 1; done.add(slug)
                if ci and not same and d == OUT: os.remove(fp)  # build-এর কপি থেকে বড় আসল ছবি বাদ (repo-তে থাকে)
            except Exception as e:
                print('! এই ফাইল খোলা গেল না:', f, '-', str(e)[:80])
    if n: print(n, 'টা ছবি ঠিক করে বসানো হলো')
    return n
if __name__ == '__main__': run()
