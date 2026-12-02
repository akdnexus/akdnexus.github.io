(()=>{const D=document,H=D.documentElement,R=H.dataset.root||'',N=window.NX||{ch:[]},P=location.pathname.split('/').pop()||'index.html',L=localStorage;
const F=[['core.html','01','Nexus Core','পরিচয়, নীতি, Canon Rules','#e9b85b'],['atlas.html','02','World Atlas','Region, জায়গা, পরিবহন','#7fa6d8'],['residents.html','03','Residents','২৮টা game-এর character','#e08a6a'],['legacy-hall.html','04','Legacy Hall','Honored Spirits, Relics','#a58be0']];
const bn=n=>String(n).replace(/\d/g,d=>'০১২৩৪৫৬৭৮৯'[d]),cm=P.match(/^ch(\d\d)\.html$/),fi=F.findIndex(f=>f[0]==P),A=(h,c)=>(P==h?' aria-current="page"':'');
const ch=cm?+cm[1]:0,fc=fi>=0?F[fi][4]:'#e9b85b';H.style.setProperty('--nxc',fc);
const S=R+(cm?'':'');const U=p=>R+p,CU=n=>(cm?'':'stories/')+'ch'+String(n).padStart(2,'0')+'.html';
const hu=cm?'../':R;
const add=(t,h)=>{const e=D.createElement(t);e.innerHTML=h;return e};
const links='<a href="'+U('index.html')+'#stories">গল্প</a><a href="'+U('index.html')+'#file">Master File</a><a href="'+U('index.html')+'#founder">প্রতিষ্ঠাতা</a>';
D.body.append(add('header','<a class="hm" href="'+U('index.html')+'"><img src="'+U('images/logo-mark.png')+'" alt="">AkD Nexus</a><nav>'+links+'</nav>'));D.body.lastChild.id='nxb';
const t=add('button','<i></i><i></i>');t.id='nxt';t.setAttribute('aria-label','মেনু');t.setAttribute('aria-expanded','false');D.body.append(t);
const m=add('div','<div class="in"><div><h4>AkD Nexus</h4><a href="'+U('index.html')+'"'+A('index.html')+' style="--i:0"><b>⌂</b>Home</a><input id="nxq" type="search" placeholder="গল্পে খোঁজো…" aria-label="সার্চ"><div id="nxr"></div></div><div><h4>গল্প · Volume I</h4>'+N.ch.map((c,i)=>'<a href="'+CU(c[0])+'"'+(c[0]==ch?' aria-current="page"':'')+' style="--i:'+(i+1)+'"><b>'+bn(String(c[0]).padStart(2,'0'))+'</b><span>'+c[1]+'<small>'+c[3]+'</small></span></a>').join('')+'</div><div><h4>Master File</h4>'+F.map((f,i)=>'<a href="'+U(f[0])+'"'+A(f[0])+' style="--i:'+(i+2)+';--c:'+f[4]+'"><b>'+f[1]+'</b><span>'+f[2]+'<small>'+f[3]+'</small></span></a>').join('')+'</div></div>');m.id='nxm';D.body.append(m);
const tg=o=>{o=o??!m.classList.contains('o');m.classList.toggle('o',o);t.setAttribute('aria-expanded',o);if(o)setTimeout(()=>D.getElementById('nxq').blur(),0)};t.onclick=()=>tg();
addEventListener('keydown',e=>{if(e.key=='Escape'){tg(false);sh(false)}});m.addEventListener('click',e=>{if(e.target.closest('a'))tg(false)});
let ld=0;D.getElementById('nxq').addEventListener('input',e=>{const q=e.target.value.trim().toLowerCase(),o=D.getElementById('nxr');if(!q){o.innerHTML='';return}
const go=()=>{const r=[];for(const s of window.NXS){const i=s[2].toLowerCase().indexOf(q);if(i>=0||s[0].toLowerCase().includes(q)){r.push('<a href="'+U(s[1])+'">'+s[0]+'<small>'+s[2].slice(Math.max(0,i-30),i+70)+'</small></a>');if(r.length>7)break}}o.innerHTML=r.join('')||'<small>কিছু পাওয়া যায়নি</small>'};
if(window.NXS)go();else if(!ld){ld=1;const s=D.createElement('script');s.src=U('assets/search.js');s.onload=go;D.head.append(s)}});
let sb=D.createElement('div');sb.id='nxs';D.body.append(sb);const sh=o=>sb.classList.toggle('o',o);
let dk=null;const fs=()=>{const v=+L.getItem('nx-fs')||0;H.style.fontSize=(100+v*8)+'%'};
if(cm){fs();if(L.getItem('nx-calm'))H.classList.add('nx-calm');const p=ch>1?CU(ch-1).replace('stories/',''):'',n=ch<N.ch.length?CU(ch+1).replace('stories/',''):'';
dk=add('div',(p?'<a href="'+p+'">←</a>':'<a class="x">←</a>')+'<button id="nxo">সূচি</button><button id="nxa">Aa</button>'+(n?'<a href="'+n+'">→</a>':'<a class="x">→</a>'));
sb.innerHTML='<div class="rw">লেখার আকার<span><button data-f="-1">A−</button><button data-f="1">A+</button></span></div><div class="rw">সিনেমাটিক মোড<span><button id="nxc">'+(H.classList.contains('nx-calm')?'বন্ধ':'চালু')+'</button></span></div>';
sb.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.f){L.setItem('nx-fs',Math.max(-3,Math.min(5,(+L.getItem('nx-fs')||0)+ +b.dataset.f)));fs()}if(b.id=='nxc'){const c=H.classList.toggle('nx-calm');c?L.setItem('nx-calm','1'):L.removeItem('nx-calm');b.textContent=c?'বন্ধ':'চালু'}};
dk.querySelector('#nxo').onclick=()=>tg(true);dk.querySelector('#nxa').onclick=()=>sh(!sb.classList.contains('o'));
if(/resume=1/.test(location.search)){const f=JSON.parse(L.getItem('nx-last')||'{}');if(f.p==P)addEventListener('load',()=>scrollTo(0,f.y*(H.scrollHeight-innerHeight)))}
let tm;addEventListener('scroll',()=>{clearTimeout(tm);tm=setTimeout(()=>L.setItem('nx-last',JSON.stringify({p:P,y:scrollY/Math.max(1,H.scrollHeight-innerHeight)})),400)},{passive:true})}
else if(fi>=0){const p=F[(fi+3)%4],n=F[(fi+1)%4];dk=add('div','<a href="'+U(p[0])+'">← '+p[1]+'</a><button id="nxo">সূচি</button><a href="'+U(n[0])+'">'+n[1]+' →</a>');
const o=()=>{sb.innerHTML=[...D.querySelectorAll('main section h2')].map((h,i)=>{const s=h.closest('section');s.id=s.id||'nxs'+i;return'<a href="#'+s.id+'">'+h.textContent.slice(0,60)+'</a>'}).join('');sh(!sb.classList.contains('o'))};dk.querySelector('#nxo').onclick=o;sb.onclick=e=>{if(e.target.closest('a'))sh(false)};
const ft=D.querySelector('footer');if(ft){const w=add('section','<h3>Master File</h3>'+F.map(f=>'<a href="'+U(f[0])+'"'+A(f[0])+' style="--c:'+f[4]+'"><b>'+f[1]+' · '+f[2]+'</b><small>'+f[3]+'</small></a>').join(''));w.id='nxsw';ft.before(w)}}
if(dk){dk.id='nxd';D.body.append(dk)}
let y0=0;const sc=()=>{const y=scrollY,b=D.getElementById('nxb');b.classList.toggle('h',y>y0&&y>120&&!m.classList.contains('o'));y0=y;dk&&dk.classList.toggle('s',y>innerHeight*.7)};addEventListener('scroll',sc,{passive:true});sc();
D.addEventListener('click',e=>{const a=e.target.closest('a');if(!a||e.metaKey||e.ctrlKey||a.target||a.origin!=location.origin||a.hash&&a.pathname==location.pathname)return;e.preventDefault();H.classList.add('nx-out');setTimeout(()=>location.href=a.href,260)});
addEventListener('pageshow',e=>{if(e.persisted)H.classList.remove('nx-out')})})();
