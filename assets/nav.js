(()=>{
const D=window.AKD;if(!D)return;const path=location.pathname;const file=path.split('/').pop().replace('.html','');
const inSt=/\/stories\/[^\/]*$/.test(path),pre=inSt?'../':'';const pad=n=>String(n).padStart(2,'0');
const ls={set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
let prev=null,next=null,mid=null,cur='';
const mk=(href,label,sub,cls)=>href?'<a class="'+(cls||'')+'" href="'+href+'"><b>'+label+'</b>'+(sub?'<small>'+sub+'</small>':'')+'</a>':'<span class="off"><b>'+label+'</b>'+(sub?'<small>'+sub+'</small>':'')+'</span>';
let L,M,R;
const m=file.match(/^ch(\d+)$/);
if(inSt&&m){const n=+m[1],C=D.chapters,c=C[n-1];if(!c)return;ls.set('akd_last',n);
 const p=C[n-2],x=C[n];const ch=u=>u.replace('stories/','');
 prev=p?ch(p.url):null;next=x?ch(x.url):null;
 L=mk(prev,'‹ আগের',p?p.bn:'Volume I');M=mk(pre+'index.html#stories','⌂ হোম','অধ্যায় '+pad(n)+'/'+pad(C.length),'m');R=mk(next,'পরের ›',x?x.bn:'Volume I এখানে শেষ');}
else{const K=D.codex,i=K.findIndex(c=>c.key===file);if(i<0)return;
 prev=i>0?K[i-1].href:'index.html';next=i<K.length-1?K[i+1].href:'index.html#stories';
 L=mk(prev,'‹ আগের',i>0?K[i-1].roman+' · '+K[i-1].name:'হোম');M=mk('index.html','⌂ হোম','Nexus Codex '+K[i].roman+'/IV','m');R=mk(next,'পরের ›',i<K.length-1?K[i+1].roman+' · '+K[i+1].name:'গল্পে যাও');
 const nc=document.createElement('a');nc.className='akdnext';nc.href=next;
 nc.innerHTML=i<K.length-1?'<small>পরের নথি</small><b>'+K[i+1].roman+' · '+K[i+1].name.toUpperCase()+'</b><span>'+K[i+1].q+'</span>':'<small>এরপর</small><b>গল্পে যাও</b><span>সোনালি দরজার আগে · Volume I</span>';
 document.body.appendChild(nc);}
const st=document.createElement('style');
st.textContent='.akdbar{position:fixed;top:auto!important;right:auto!important;height:auto!important;margin:0!important;left:50%;bottom:calc(12px + env(safe-area-inset-bottom,0px));transform:translate(-50%,0);z-index:9999;display:flex;align-items:stretch;width:min(580px,calc(100vw - 24px));background:rgba(8,10,18,.86);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border:1px solid rgba(232,185,90,.5);border-radius:99px;box-shadow:0 12px 32px -12px #000;transition:transform .45s,opacity .45s;font-family:Cinzel,"Noto Serif Bengali",serif}.akdbar.h{transform:translate(-50%,170%);opacity:0}.akdbar a,.akdbar span{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:10px 8px;min-height:50px;color:#ece6d6;text-decoration:none;text-align:center}.akdbar b{font:600 12px/1 "Noto Serif Bengali",Cinzel,serif;letter-spacing:.04em}.akdbar small{font:500 10px/1.2 "Noto Serif Bengali",serif;opacity:.7;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.akdbar a:hover b{color:#e8b95a}.akdbar .m{color:#e8b95a;border-left:1px solid rgba(232,185,90,.3);border-right:1px solid rgba(232,185,90,.3)}.akdbar .m b{color:#e8b95a}.akdbar .off{opacity:.35}#am{bottom:calc(92px + env(safe-area-inset-bottom,0px))!important}.akdnext{display:block;max-width:760px;margin:70px auto 0;padding:26px 28px;border:1px solid rgba(232,185,90,.5);border-radius:14px;text-decoration:none;text-align:center;color:inherit;transition:.3s}.akdnext:hover{background:rgba(232,185,90,.1);transform:translateY(-3px)}.akdnext small{display:block;font:500 10px Cinzel,serif;letter-spacing:.28em;color:#b8893a}.akdnext b{display:block;font:700 22px Cinzel,serif;letter-spacing:.12em;margin:6px 0 4px}.akdnext span{opacity:.75;font-size:15px}.pn,.pn *{box-sizing:border-box}.pn{width:100%}.pn>*{min-width:0;overflow-wrap:anywhere}@media(max-width:480px){.akdbar small{font-size:9px}}';
document.head.appendChild(st);
const bar=document.createElement('div');bar.className='akdbar';bar.setAttribute('role','navigation');bar.setAttribute('aria-label','পেজ নেভিগেশন');bar.innerHTML=L+M+R;document.body.appendChild(bar);
const sp=document.createElement('div');sp.style.height='84px';document.body.appendChild(sp);
let ly=0;const upd=()=>{const y=scrollY,near=document.documentElement.scrollHeight-y-innerHeight<500;if(y<160||near||y<ly-6)bar.classList.remove('h');else if(y>ly+6)bar.classList.add('h');ly=y};
addEventListener('scroll',upd,{passive:true});upd();
document.addEventListener('keydown',e=>{if(e.altKey||e.ctrlKey||e.metaKey||e.shiftKey)return;const t=e.target;if(t&&(/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)||t.isContentEditable))return;
 if(e.key==='ArrowLeft'&&prev){location.href=prev}else if(e.key==='ArrowRight'&&next){location.href=next}});
})();
