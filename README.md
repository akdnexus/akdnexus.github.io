# AkD Nexus · The Eternal Convergence (চূড়ান্ত সংস্করণ)

সব ফাইল সরাসরি GitHub Pages-এ আপলোড করলেই সাইট চালু হবে। কোনো claude.ai লিংক নেই।
সাইটের ঠিকানা: https://akdnexus.github.io/

## আপলোডের আগে (জরুরি)
পুরোনো সাইটে এমন ফাইল থাকতে পারে যেগুলো এই ZIP-এ নেই। সেগুলো রয়ে গেলে নতুন সাইটের সাথে মিশে গোলমাল হবে।
সবচেয়ে নিরাপদ উপায়:
1. **ব্যাকআপ:** পুরোনো রিপোজিটরিতে Code → Download ZIP চেপে একটা কপি রেখে দাও।
2. রিপোজিটরির Settings → একদম নিচে **Delete this repository**।
3. নতুন **Public** রিপোজিটরি বানাও, নাম ঠিক `akdnexus.github.io`।
4. ZIP **খুলে** ভেতরের সব ফাইল আর ফোল্ডার (`index.html`, `assets`, `images`, `stories` সহ) টেনে এনে আপলোড করো, **Commit changes**।
5. Settings → Pages → Source: **Deploy from a branch**, Branch: **main**, folder: **/ (root)**, Save।
6. ১-২ মিনিট পর https://akdnexus.github.io/ খোলো।

## নতুন অধ্যায় যোগ করার নিয়ম
1. নতুন অধ্যায়ের ফাইল `stories/` ফোল্ডারে রাখো (যেমন `ch15.html`)।
2. `assets/data.js` ফাইলে `chapters`-এর শেষে একটা লাইন যোগ করো। হোম পেজের তালিকা, গোনা সংখ্যা আর "চালিয়ে যাও" নিজে থেকে বদলে যাবে।
3. `sitemap.xml`-এ নতুন পেজের লাইন যোগ করো।
4. আগের অধ্যায়ের শেষের "পরের অধ্যায়" বোতাম এখনো হাতে বদলাতে হবে। গল্পের পেজ আলাদা করে গোছানোর সময় এটা সহজ করা হবে।

## Google-এ আনা
1. search.google.com/search-console খোলো, **URL prefix** দিয়ে https://akdnexus.github.io/ যোগ করো।
2. ভেরিফাই করো (HTML ফাইল আপলোডের পদ্ধতিটা সহজ)।
3. **Sitemaps** মেনুতে `sitemap.xml` জমা দাও।
4. সার্চে আসতে কয়েক দিন থেকে কয়েক সপ্তাহ লাগতে পারে।
