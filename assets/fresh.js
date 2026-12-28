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
