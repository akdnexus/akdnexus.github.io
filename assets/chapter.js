/* অধ্যায়ের পেজে: নিচে সবসময়-থাকা সারি (আগের · সব অধ্যায় · হোম · পরের), শেষের নেভিগেশন নিজে বদলানো, পড়ার জায়গা মনে রাখা। */
(()=>{try{
const D=window.AKD;if(!D)return;
const here=location.pathname.split('/').slice(-2).join('/');
const C=D.chapters,i=C.findIndex(c=>c.url===here);if(i<0)return;
const c=C[i],p=C[i-1],n=C[i+1],V=(D.volumes||[]).find(v=>v.id===c.vol)||{page:'index.html',bn:'সব অধ্যায়',roman:''};
const same=C.filter(x=>x.vol===c.vol),no=same.indexOf(c)+1;
const rel=u=>u.replace('stories/','');
const BN=s=>String(s).replace(/\d/g,d=>'০১২৩৪৫৬৭৮৯'[d]);
const ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
ls.set('akd_last',i+1);const rd=(ls.get('akd_read')||'').split(',').filter(Boolean);if(!rd.includes(String(i+1))){rd.push(i+1);ls.set('akd_read',rd.join(','))}
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
/* শেষের নেভিগেশন */
const nv=document.querySelector('.nv');
if(nv){nv.innerHTML=(n?'<a class="nx" href="'+rel(n.url)+'">পরের অধ্যায় · '+esc(n.bn)+' ›</a>':'<span class="nx soon" style="opacity:.6">পরের অধ্যায় · শীঘ্রই আসছে</span>')+(p?'<a href="'+rel(p.url)+'">‹ আগের অধ্যায়</a>':'')+'<a href="../'+V.page+'">☰ সব অধ্যায়</a>'}
/* নিচের সারি */
const st=document.createElement('style');
st.textContent='.akdbar{position:fixed;top:auto!important;right:auto!important;height:auto!important;margin:0!important;left:50%;bottom:calc(12px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:9999;display:flex;align-items:stretch;width:min(620px,calc(100vw - 20px));background:rgba(8,10,18,.88);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border:1px solid rgba(232,185,90,.5);border-radius:99px;box-shadow:0 12px 32px -12px #000;transition:opacity .4s,background .4s;font-family:"Noto Serif Bengali",Cinzel,serif;box-sizing:border-box}.akdbar *{box-sizing:border-box}.akdbar a,.akdbar span{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;padding:9px 6px;min-height:50px;color:#ece6d6;text-decoration:none;text-align:center;transition:min-height .35s,padding .35s}.akdbar b{font:600 12px/1.1 "Noto Serif Bengali",serif;letter-spacing:.02em;white-space:nowrap}.akdbar small{font:500 10px/1.2 "Noto Serif Bengali",serif;opacity:.7;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.akdbar a:hover b{color:#e8b95a}.akdbar .m b{color:#e8b95a}.akdbar .m{border-left:1px solid rgba(232,185,90,.25)}.akdbar .m+.m{border-right:1px solid rgba(232,185,90,.25)}.akdbar .off{opacity:.35}.akdbar.c{opacity:.78}.akdbar.c small{display:none}.akdbar.c a,.akdbar.c span{min-height:40px;padding:7px 6px}.akdbar:hover,.akdbar:focus-within{opacity:1}.tst{bottom:calc(84px + env(safe-area-inset-bottom,0px))!important}@media(max-width:420px){.akdbar b{font-size:11.5px}.akdbar small{font-size:9px}}';
document.head.appendChild(st);
const cell=(href,label,sub,mid)=>(href?'<a':'<span')+(mid?' class="m"':(href?'':' class="off"'))+(href?' href="'+href+'"':'')+'><b>'+label+'</b>'+(sub?'<small>'+esc(sub)+'</small>':'')+(href?'</a>':'</span>');
const bar=document.createElement('div');bar.className='akdbar';bar.setAttribute('role','navigation');bar.setAttribute('aria-label','অধ্যায় নেভিগেশন');
bar.innerHTML=cell(p&&rel(p.url),'‹ আগের',p?p.bn:'এটাই প্রথম')+cell('../'+V.page,'☰ সব অধ্যায়',BN(no)+'/'+BN(same.length),true)+cell('../index.html','⌂ হোম','',true)+cell(n&&rel(n.url),'পরের ›',n?n.bn:'শীঘ্রই আসছে');
document.body.appendChild(bar);
const sp=document.createElement('div');sp.style.height='84px';document.body.appendChild(sp);
let ly=0;const upd=()=>{const y=scrollY;if(y>ly+8&&y>200)bar.classList.add('c');else if(y<ly-8||y<200||document.documentElement.scrollHeight-y-innerHeight<600)bar.classList.remove('c');ly=y};
addEventListener('scroll',upd,{passive:true});upd();
}catch(e){}})();
