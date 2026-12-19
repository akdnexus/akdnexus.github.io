(()=>{
const D=window.AKD;if(!D)return;const path=location.pathname;const inSt=/\/stories\//.test(path),pre=inSt?'../':'';
const pad=n=>String(n).padStart(2,'0');
const ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const mk=(href,label,sub,cls)=>href?'<a class="'+(cls||'')+'" href="'+href+'"><b>'+label+'</b>'+(sub?'<small>'+sub+'</small>':'')+'</a>':'<span class="off"><b>'+label+'</b>'+(sub?'<small>'+sub+'</small>':'')+'</span>';
const YT='<svg viewBox="0 0 24 17" width="22" height="15" aria-hidden="true" style="vertical-align:-2px;margin-right:8px"><rect width="24" height="17" rx="4.5" fill="#f00"/><path d="M9.6 4.6v7.8L16.4 8.5z" fill="#fff"/></svg>';
const C=D.chapters,here=path.split('/').slice(-2).join('/'),ci=C.findIndex(c=>c.url===here);
let prev=null,next=null,L,M,R,end=null;

/* ১. হেডারে 'পড়া চালিয়ে যাও' ব্যাজ যুক্ত করা (akd_last ডাটা থেকে) */
const lastIdx=parseInt(ls.get('akd_last')||'0',10)-1;
if(!inSt && lastIdx>=0 && C[lastIdx]){
  const lc=C[lastIdx],hdr=document.querySelector('.nxh .ln');
  if(hdr && !document.querySelector('.nx-resume')){
    const rb=document.createElement('a');
    rb.className='nx-resume';
    rb.href=pre+lc.url;
    rb.title='সর্বশেষ পড়া: '+lc.bn;
    rb.innerHTML='<span class="dot"></span><span class="lbl">পড়া চালিয়ে যাও ·</span> Ch '+pad(lastIdx+1);
    hdr.parentNode.insertBefore(rb,hdr);
  }
}

if(ci>=0){const c=C[ci],v=(D.volumes||[]).find(x=>x.id===c.vol)||{roman:'',bn:'সব অধ্যায়',page:'index.html'};
 const same=C.filter(x=>x.vol===c.vol),no=same.indexOf(c)+1;
 ls.set('akd_last',ci+1);const rd=(ls.get('akd_read')||'').split(',').filter(Boolean);if(!rd.includes(String(ci+1))){rd.push(ci+1);ls.set('akd_read',rd.join(','))}
 const p=C[ci-1],x=C[ci+1],ch=u=>u.replace('stories/','');
 prev=p?ch(p.url):null;next=x?ch(x.url):null;
 L=mk(prev,'‹ আগের',p?p.bn:'এটাই প্রথম');M=mk(pre+'index.html','⌂ হোম','Vol '+v.roman+' · '+pad(no)+'/'+pad(same.length),'m');R=mk(next,'পরের ›',x?x.bn:'নতুন অধ্যায়ের অপেক্ষায়');
 end='<div class="akdend"><div class="row">'+(p?'<a class="card" href="'+prev+'"><small>‹ আগের অধ্যায়</small><b>'+p.bn+'</b></a>':'<span class="card off"><small>শুরু</small><b>এটাই প্রথম অধ্যায়</b></span>')+(x?'<a class="card nx" href="'+next+'"><small>পরের অধ্যায় ›</small><b>'+x.bn+'</b></a>':'<span class="card nx off"><small>এখানে শেষ</small><b>নতুন অধ্যায়ের অপেক্ষায়</b></span>')+'</div><div class="links"><a href="'+pre+v.page+'">☰ '+v.bn+'-এর সব অধ্যায়</a><a href="'+(c.yt||D.youtube)+'" target="_blank" rel="noopener">'+YT+(c.yt?'এই অধ্যায়ের ভিডিও':'YouTube চ্যানেল')+'</a></div></div>';}
else{const file=path.split('/').pop().replace('.html',''),K=D.codex,i=K.findIndex(c=>c.key===file);if(i>=0){
 prev=i>0?K[i-1].href:'index.html';next=i<K.length-1?K[i+1].href:'index.html#stories';
 L=mk(prev,'‹ আগের',i>0?K[i-1].roman+' · '+K[i-1].name:'হোম');M=mk('index.html','⌂ হোম','Nexus Codex '+K[i].roman+'/IV','m');R=mk(next,'পরের ›',i<K.length-1?K[i+1].roman+' · '+K[i+1].name:'গল্পে যাও');
 const nc=document.createElement('a');nc.className='akdnext';nc.href=next;
 nc.innerHTML=i<K.length-1?'<small>পরের নথি</small><b>'+K[i+1].roman+' · '+K[i+1].name.toUpperCase()+'</b><span>'+K[i+1].q+'</span>':'<small>এরপর</small><b>গল্পে যাও</b><span>Stories</span>';
 document.body.appendChild(nc);}}

/* ২. স্টাইল ও গোল্ডেন গ্লো আপগ্রেড */
const st=document.createElement('style');
st.textContent='.akdbar{position:fixed;top:auto!important;right:auto!important;height:auto!important;margin:0!important;left:50%;bottom:calc(12px + env(safe-area-inset-bottom,0px));transform:translate(-50%,0);z-index:9999;display:flex;align-items:stretch;width:min(580px,calc(100vw - 24px));background:rgba(8,10,18,.88);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid rgba(232,185,90,.55);border-radius:99px;box-shadow:0 12px 32px -12px #000,0 0 20px rgba(232,185,90,.15);transition:transform .45s cubic-bezier(.22,1,.36,1),opacity .45s;font-family:Cinzel,"Noto Serif Bengali",serif}.akdbar.h{transform:translate(-50%,170%);opacity:0}.akdbar a,.akdbar span{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:10px 8px;min-height:50px;color:#ece6d6;text-decoration:none;text-align:center;transition:color .25s}.akdbar b{font:600 12px/1 "Noto Serif Bengali",Cinzel,serif;letter-spacing:.04em}.akdbar small{font:500 10px/1.2 "Noto Serif Bengali",serif;opacity:.7;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.akdbar a:hover b{color:#e8b95a}.akdbar .m{color:#e8b95a;border-left:1px solid rgba(232,185,90,.3);border-right:1px solid rgba(232,185,90,.3)}.akdbar .m b{color:#e8b95a}.akdbar .off{opacity:.35}#am{bottom:calc(92px + env(safe-area-inset-bottom,0px))!important}.akdnext{display:block;max-width:760px;margin:70px auto 0;padding:26px 28px;border:1px solid rgba(232,185,90,.5);border-radius:14px;text-decoration:none;text-align:center;color:inherit;transition:.35s cubic-bezier(.22,1,.36,1)}.akdnext:hover{background:rgba(232,185,90,.1);border-color:#e8b95a;box-shadow:0 12px 28px -8px rgba(232,185,90,.25);transform:translateY(-4px)}.akdnext small{display:block;font:500 10px Cinzel,serif;letter-spacing:.28em;color:#b8893a}.akdnext b{display:block;font:700 22px Cinzel,serif;letter-spacing:.12em;margin:6px 0 4px}.akdnext span{opacity:.75;font-size:15px}.pn{display:none!important}.akdend{max-width:760px;margin:64px auto 0;padding:0 1.1rem;box-sizing:border-box;font-family:"Noto Serif Bengali",serif;color:inherit}.akdend *{box-sizing:border-box}.akdend .row{display:flex;gap:12px}.akdend .card{flex:1 1 0;min-width:0;border:1px solid rgba(232,185,90,.5);border-radius:12px;padding:16px 18px;text-decoration:none;color:inherit;transition:.35s cubic-bezier(.22,1,.36,1)}.akdend a.card:hover{background:rgba(232,185,90,.1);border-color:#e8b95a;box-shadow:0 12px 28px -8px rgba(232,185,90,.25);transform:translateY(-4px)}.akdend .card.nx{text-align:right}.akdend .off{opacity:.45}.akdend small{display:block;font:500 10px Cinzel,serif;letter-spacing:.22em;color:#b8893a}.akdend .card b{display:block;font:600 17px/1.4 "Noto Serif Bengali",serif;margin-top:5px;overflow-wrap:anywhere}.akdend .links{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:16px}.akdend .links a{font:600 13px "Noto Serif Bengali",serif;text-decoration:none;color:inherit;border:1px solid rgba(232,185,90,.4);border-radius:99px;padding:9px 18px;transition:.3s}.akdend .links a:hover{border-color:#e8b95a;color:#e8b95a;box-shadow:0 0 14px rgba(232,185,90,.25)}@media(max-width:480px){.akdbar small{font-size:9px}.akdend .row{flex-direction:column}.akdend .card.nx{text-align:left}}';
document.head.appendChild(st);

if(L && M && R){
  if(end){const e=document.createElement('div');e.innerHTML=end;document.body.appendChild(e.firstChild)}
  const bar=document.createElement('div');bar.className='akdbar';bar.setAttribute('role','navigation');bar.setAttribute('aria-label','পেজ নেভিগেশন');bar.innerHTML=L+M+R;document.body.appendChild(bar);
  const sp=document.createElement('div');sp.style.height='84px';document.body.appendChild(sp);
  let ly=0;const upd=()=>{const y=scrollY,near=document.documentElement.scrollHeight-y-innerHeight<500;if(y<160||near||y<ly-6)bar.classList.remove('h');else if(y>ly+6)bar.classList.add('h');ly=y};
  addEventListener('scroll',upd,{passive:true});upd();
  document.addEventListener('keydown',e=>{if(e.altKey||e.ctrlKey||e.metaKey||e.shiftKey)return;const t=e.target;if(t&&(/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)||t.isContentEditable))return;
   if(e.key==='ArrowLeft'&&prev){location.href=prev}else if(e.key==='ArrowRight'&&next){location.href=next}});
}

/* ৩. স্ক্রল রিভিল ও ইউটিউব ভিডিও পপ-আপ মোডাল (সব পেজের জন্য) */
if(!matchMedia('(prefers-reduced-motion:reduce)').matches && 'IntersectionObserver' in window){
  const io=new IntersectionObserver(entries=>{
    entries.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}});
  },{threshold:0.08});
  document.querySelectorAll('.cc,.cg,section,.kv,.akdend').forEach(el=>{el.classList.add('nx-reveal');io.observe(el)});
}

document.addEventListener('click',e=>{
  const link=e.target.closest('a[href*="https://youtube.com"],a[href*="youtu.be/"]');
  if(!link)return;
  const url=link.href,m1=url.match(/[?&]v=([^&]+)/),m2=url.match(/youtu\.be\/([^?&]+)/);
  const vid=(m1&&m1[1])||(m2&&m2[1]);
  if(!vid)return;
  e.preventDefault();
  let modal=document.querySelector('.nx-modal');
  if(!modal){
    modal=document.createElement('div');modal.className='nx-modal';
    modal.innerHTML='<button class="nx-modal-close" aria-label="বন্ধ করো">×</button><div class="nx-modal-box"></div>';
    document.body.appendChild(modal);
    modal.addEventListener('click',ev=>{
      if(ev.target===modal||ev.target.closest('.nx-modal-close')){
        modal.classList.remove('open');modal.querySelector('.nx-modal-box').innerHTML='';
      }
    });
  }
  modal.querySelector('.nx-modal-box').innerHTML='<iframe src="https://youtube.com" allow="autoplay; encrypted-media" allowfullscreen></iframe>';
  requestAnimationFrame(()=>modal.classList.add('open'));
});
})();
