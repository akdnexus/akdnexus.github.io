# images/characters-src/ ফোল্ডারে যেকোনো মাপের ছবি ফেললেই এখানে ৬০০×৮০০ ছোট webp হয়ে images/characters/-এ যায়।
# ছবির নাম: চরিত্রের slug (franklin-clinton) বা পুরো নাম ("Franklin Clinton") — বড়/ছোট হাতের অক্ষর, space, _ কিছুই ধরে না।
import os, re, json, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(R, 'images', 'characters-src'); OUT = os.path.join(R, 'images', 'characters')
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
def run():
    if not os.path.isdir(SRC): return 0
    try:
        from PIL import Image, ImageOps
    except ImportError:
        print('! Pillow নেই: ছবি ছোট করা গেল না (pip install pillow)'); return 0
    C = json.load(open(os.path.join(R, 'assets', 'characters.json'), encoding='utf-8'))
    names = {}
    for c in C: names[c['slug']] = c['slug']; names[norm(c['name'])] = c['slug']
    os.makedirs(OUT, exist_ok=True); n = 0
    for f in sorted(os.listdir(SRC)):
        stem, ext = os.path.splitext(f)
        if ext.lower() not in ('.jpg', '.jpeg', '.png', '.webp', '.avif', '.bmp', '.tif', '.tiff'): continue
        slug = names.get(norm(stem))
        if not slug: print('! নাম মেলেনি, বাদ গেল:', f, '(নাম-তালিকা.txt দেখো)'); continue
        o = os.path.join(OUT, slug + '.webp')
        if os.path.exists(o) and os.path.getmtime(o) >= os.path.getmtime(os.path.join(SRC, f)): continue
        im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, f))).convert('RGB')
        im = ImageOps.fit(im, (600, 800), Image.LANCZOS, centering=(0.5, 0.25))  # মুখ ধরে রাখতে একটু উপরের দিক
        im.save(o, 'WEBP', quality=82, method=6); n += 1
    if n: print(n, 'টা ছবি ছোট করে বসানো হলো')
    return n
if __name__ == '__main__': run()
