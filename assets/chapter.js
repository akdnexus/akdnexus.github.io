/* অধ্যায়ের পেজে: আগের/পরের/হোম বোতাম নিজে বসে, শেষের নেভিগেশন তালিকা থেকে নিজে বদলায়, পড়ার জায়গা মনে থাকে। */
(()=>{try{
const D=window.AKD;if(!D)return;
const here=location.pathname.split('/').slice(-2).join('/');
const C=D.chapters,i=C.findIndex(c=>c.url===here);if(i<0)return;
const c=C[i],p=C[i-1],n=C[i+1],V=(D.volumes||[]).find(v=>v.id===c.vol)||{page:'index.html',bn:'সব অধ্যায়'};
const rel=u=>u.replace('stories/','');
const ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
ls.set('akd_last',i+1);const rd=(ls.get('akd_read')||'').split(',').filter(Boolean);if(!rd.includes(String(i+1))){rd.push(i+1);ls.set('akd_read',rd.join(','))}
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
/* ওপরের বোতাম */
const st=document.createElement('style');
st.textContent='.cb{font:inherit;font-size:.8rem;color:var(--ink,#ece6d6);background:#09090ccc;border:1px solid var(--ln,#ffffff22);border-radius:.4rem;padding:.2rem .6rem;opacity:.8;text-decoration:none;display:inline-flex;align-items:center;transition:opacity .3s,border-color .3s;line-height:1.5}.cb:hover{opacity:1;border-color:var(--gold,#e8b95a)}.cb.off{opacity:.28;pointer-events:none}.nv0{position:fixed;z-index:10;top:calc(.6rem + env(safe-area-inset-top,0px));right:.7rem;display:flex;gap:.3rem;transition:opacity .6s}.nv0.x{opacity:0;pointer-events:none}.nv .soon{opacity:.6}';
document.head.appendChild(st);
const btn=(href,txt,tip,label)=>href?'<a class="cb" href="'+href+'" title="'+esc(tip)+'" aria-label="'+esc(label)+'">'+txt+'</a>':'<span class="cb off" aria-hidden="true">'+txt+'</span>';
const PV=btn(p&&rel(p.url),'‹','আগের: '+(p?p.bn:''),'আগের অধ্যায়'),NX=btn(n&&rel(n.url),'›','পরের: '+(n?n.bn:''),'পরের অধ্যায়'),HM=btn('../index.html','⌂ হোম','হোম','হোমে যাও'),HM2=btn('../index.html','⌂','হোম','হোমে যাও');
const g=document.createElement('div');g.className='nv0';g.innerHTML=PV+HM+NX;document.body.appendChild(g);
const f=()=>g.classList.toggle('x',scrollY>60);addEventListener('scroll',f,{passive:true});f();
const ctl=document.querySelector('.ctl');if(ctl){ctl.insertAdjacentHTML('afterbegin',PV+HM2);ctl.insertAdjacentHTML('beforeend',NX)}
/* শেষের নেভিগেশন */
const nv=document.querySelector('.nv');
if(nv){nv.innerHTML=(n?'<a class="nx" href="'+rel(n.url)+'">পরের অধ্যায় · '+esc(n.bn)+' ›</a>':'<span class="nx soon">পরের অধ্যায় · শীঘ্রই আসছে</span>')+(p?'<a href="'+rel(p.url)+'">‹ আগের অধ্যায়</a>':'')+'<a href="../'+V.page+'">☰ সব অধ্যায়</a>'}
}catch(e){}})();
