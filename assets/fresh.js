(function(){
var P=window.NXP||'',$=function(s){return document.querySelector(s)},all=function(s){return [].slice.call(document.querySelectorAll(s))};
var last=0;addEventListener('scroll',function(){var y=scrollY,near=innerHeight+y>document.body.scrollHeight-80;all('.tabs').forEach(function(t){t.classList.toggle('off',y>last&&y>120&&!near)});last=y},{passive:true});
/* home: চারটা দরজা */
var w=$('.wc');
if(w){var s=w.closest('section'),D=[['👥','চরিত্র','characters.html',[['সব চরিত্র','characters.html']]],['🗺️','World Atlas','world.html',[['আটটা অঞ্চল','world.html'],['মানচিত্র','world.html#map']]],['📜','The Code','canon.html',[['নিয়ম ও শব্দকোষ','canon.html']]],['🕯️','স্মৃতিঘর','memory.html',[['Hall of Memory','memory.html']]]];
s.innerHTML='<h2>চার দরজার ওপারে</h2><div class="doors">'+D.map(function(d){return '<div class="nxdoor"><i>'+d[0]+'</i><h3>'+d[1]+'</h3>'+d[3].map(function(l){return '<a href="'+l[1]+'">'+l[0]+' →</a>'}).join('')+'</div>'}).join('')+'</div>';}
var f=$('main footer')||(w&&$('footer'));
if(f&&/Forgotten/i.test(f.textContent)){f.className='end';f.innerHTML='<div class="arch"></div><p>Nothing is rewritten. Nothing is forgotten.<br>Every story continues.</p><a href="'+P+'index.html#story">গল্প</a><a href="'+P+'characters.html">চরিত্র</a><a href="'+P+'legal.html">Disclaimer</a>';}
/* atlas: মানচিত্র ও পরিবহন */
if(document.body.classList.contains('world')){
var tabs=all('.tb button'),secs=all('.sc');
var R=[['Rajshahi',130,100],['Sylhet',470,80],['Dhaka',300,165],['Khulna',170,260],['Chattogram',410,260],['Khagrachari',520,210],['Bandarban',525,310],['Nexus Haven',340,345]];
secs[0].insertAdjacentHTML('afterbegin','<svg class="map" id="map" viewBox="0 0 620 390" aria-label="সাজানো মানচিত্র">'+R.map(function(r){return (r[0]!='Dhaka'?'<path d="M300 165L'+r[1]+' '+r[2]+'" stroke="#6fd6d066" stroke-dasharray="4 7" fill="none"/>':'')}).join('')+R.map(function(r){return '<g data-n="'+r[0]+'" tabindex="0" role="button"><circle cx="'+r[1]+'" cy="'+r[2]+'" r="9"/><text x="'+r[1]+'" y="'+(r[2]+28)+'" text-anchor="middle">'+r[0]+'</text></g>'}).join('')+'</svg>');
all('.map g').forEach(function(g){g.onclick=g.onkeydown=function(){tabs.forEach(function(b){if(b.textContent.trim()==g.dataset.n)b.click()})}});
secs.forEach(function(s){var h=s.querySelector('h2');if(!h||h.textContent.indexOf('পরিবহন')<0)return;
var V=[['✈️','আকাশ পথ',40,9],['🚁','Helicopter',85,13],['🚗','সড়ক',130,7],['🚢','নৌ পথ',175,18]];
h.insertAdjacentHTML('afterend','<svg class="road" viewBox="0 0 620 200" aria-hidden="true">'+V.map(function(v){return '<path d="M20 '+v[2]+'H600" stroke="#6fd6d055" stroke-dasharray="8 8"/><text x="20" y="'+(v[2]-10)+'">'+v[1]+'</text><text style="font-size:28px" y="'+(v[2]+8)+'">'+v[0]+'<animate attributeName="x" from="-40" to="640" dur="'+v[3]+'s" repeatCount="indefinite"/></text>'}).join('')+'</svg>')});}
})();
(function(){
var P=window.NXP||'',$=function(s){return document.querySelector(s)},all=function(s){return [].slice.call(document.querySelectorAll(s))};
/* তিন দরজা: পুরো box-ই link */
all('.doors .nxdoor').forEach(function(d){var l=d.querySelector('a');if(l.getAttribute('href')=='characters.html'){d.remove();return}
var a=document.createElement('a');a.className='nxdoor';a.href=l.getAttribute('href');a.innerHTML='<i>'+d.querySelector('i').textContent+'</i><h3>'+d.querySelector('h3').textContent+'</h3><span>ভিতরে যাও →</span>';d.replaceWith(a)});
var dh=$('.doors');if(dh)dh.previousElementSibling.textContent='তিন দরজার ওপারে';
var p=$('#people');if(p){var h=p.querySelector('h2');h.textContent='কারা থাকে এখানে';h.insertAdjacentHTML('afterend','<p>২৮টা game-এর চেনা মুখ, Nexus Core আর Eco Site-এর Architect।</p>');var btn=p.querySelector('a.btn');if(btn)btn.textContent=(window.ALL?String(window.ALL.length).replace(/\d/g,function(d){return '০১২৩৪৫৬৭৮৯'[d]})+' জনের ':'')+'সবাইকে দেখো →'}
/* চার পাতার মধ্যে যাতায়াত */
var N=[['চরিত্র','characters.html'],['World Atlas','world.html'],['The Code','canon.html'],['স্মৃতিঘর','memory.html']];
var file=location.pathname.split('/').pop().replace('.html',''),i=N.map(function(n){return n[1].replace('.html','')}).indexOf(file),m=$('main');
if(i>=0&&m){var mk=function(t,u,c){return '<a class="'+(c||'')+'" href="'+P+u+'">'+t+'</a>'},a=N[(i+3)%4],z=N[(i+1)%4];
m.insertAdjacentHTML('afterbegin','<nav class="sw">'+N.map(function(n,k){return mk(n[0],n[1],k==i?'on':'')}).join('')+'</nav>');
m.insertAdjacentHTML('beforeend','<nav class="sw">'+mk('‹ আগে: '+a[0],a[1])+mk('⌂ হোম','index.html')+mk('পরে: '+z[0]+' ›',z[1])+'</nav>')}
/* মূল জিনিস highlight */
all('.sc .c h3').forEach(function(h){var t=h.textContent,e=t.match(/^([^A-Za-z0-9\u0980-\u09FF(]+)\s*/),icon='';if(e){icon=e[1];t=t.slice(e[0].length)}
var x=t.split(' · ');if(!icon&&x.length<2)return;h.textContent='';
var add=function(c,v){var s=document.createElement('span');s.className=c;s.textContent=v;h.appendChild(s)};
if(icon)add('em',icon);if(x.length>1){add('who',x.shift());add('what',x.join(' · '))}else add('what',t)});
all('.sc p,.sc .c div').forEach(function(el){if(el.children.length)return;var s=el.textContent.replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]});el.innerHTML=s.replace(/AkD Nexus|Nexus Haven|AkD Sanctuary|Lightning|AkD/,'<b class="nm">$&</b>')});
})();
/* → দিয়ে জোড়া ধাপগুলো এক সারিতে */
[].slice.call(document.querySelectorAll('.sc>p')).forEach(function(p){if(p.textContent.trim()!='→')return;var a=p.previousElementSibling,b=p.nextElementSibling;if(!a||!b)return;
var f=a.classList.contains('flow')?a:null;if(!f){if(!a.classList.contains('g'))return;f=document.createElement('div');f.className='flow';a.before(f);f.appendChild(a)}f.appendChild(p);f.appendChild(b)});

/* ── গোছানো ধাপ ২ ── */
(function(){
var P=window.NXP||'',all=function(s){return [].slice.call(document.querySelectorAll(s))};
/* চরিত্র: game ধরে ভাঁজ; খোঁজা বা filter করলে সব খোলা */
var G=all('.cg');
if(G.length){G.forEach(function(g,i){var h=g.querySelector('h2');if(!h)return;if(i&&'#'+g.id!=location.hash)g.classList.add('shut');h.onclick=function(){g.classList.toggle('shut')}});
var q=document.querySelector('main input'),kind=false,set=function(){document.body.classList.toggle('filtering',kind||!!(q&&q.value.trim()))};
if(q)q.addEventListener('input',set);
all('main button').forEach(function(b){b.addEventListener('click',function(){kind=!/^সব/.test(b.textContent.trim());set()})});
addEventListener('hashchange',function(){var g=location.hash&&document.getElementById(location.hash.slice(1));if(g)g.classList.remove('shut')})}
/* একটাই footer */
if(!document.querySelector('footer.end')){var f=document.createElement('footer');f.className='end';f.innerHTML='<div class="arch"></div><p>Nothing is rewritten. Nothing is forgotten.<br>Every story continues.</p>'+[['গল্প','index.html#story'],['চরিত্র','characters.html'],['World Atlas','world.html'],['The Code','canon.html'],['স্মৃতিঘর','memory.html'],['About','about.html'],['YouTube','https://www.youtube.com/@AkDNexus'],['Instagram','https://www.instagram.com/alamin_dipto'],['Disclaimer','legal.html']].map(function(l){return '<a href="'+(l[1].indexOf('http')?P:'')+l[1]+'">'+l[0]+'</a>'}).join('');document.body.appendChild(f)}
/* মানচিত্রে ঢাকা থেকে গাড়ি */
var map=document.querySelector('.map');
if(map&&!matchMedia('(prefers-reduced-motion:reduce)').matches){all('.map path').forEach(function(p,i){var d=p.getAttribute('d');if(!d)return;var t=document.createElementNS('http://www.w3.org/2000/svg','text');t.textContent=['🚗','🚌','🚆','🚕','🚙','✈️','🚢'][i%7];t.setAttribute('text-anchor','middle');t.setAttribute('y','5');t.style.pointerEvents='none';
var m=document.createElementNS('http://www.w3.org/2000/svg','animateMotion');m.setAttribute('path',d);m.setAttribute('dur',(4+i%4)+'s');m.setAttribute('repeatCount','indefinite');t.appendChild(m);map.appendChild(t)})}
/* স্মৃতিঘর: ছুঁলে মোমবাতি জ্বলে */
all('.memory .c').forEach(function(c){c.tabIndex=0;c.onclick=function(){c.classList.toggle('lit')};c.onkeydown=function(e){if(e.key=='Enter')c.click()}});
})();
