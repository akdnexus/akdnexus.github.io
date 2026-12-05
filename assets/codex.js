(()=>{const K={core:['I','Canon'],atlas:['II','Atlas'],residents:['III','Residents'],'legacy-hall':['IV','Legacy Hall']};
const k=location.pathname.split('/').pop().replace('.html','')||'';try{localStorage.setItem('akd_codex_'+k,'1')}catch(e){}
const n=K[k];if(!n)return;const s=document.createElement('style');
s.textContent='.crumb{position:absolute;top:0;left:0;right:0;z-index:8;background:none!important;border:0!important;overflow:visible!important;display:flex;flex-wrap:wrap;gap:10px;justify-content:center;padding:calc(14px + env(safe-area-inset-top,0px)) 16px 0;font:500 10px Cinzel,serif;letter-spacing:.24em;color:var(--mu,#8a8578)}.crumb a{color:inherit;text-decoration:none}.crumb a:hover{color:var(--gd,#c9a24a)}.crumb b{color:var(--gd,#c9a24a);font-weight:600}.crumb i{opacity:.5;font-style:normal}';
document.head.appendChild(s);const c=document.createElement('div');c.className='crumb';c.setAttribute('role','navigation');c.setAttribute('aria-label','breadcrumb');
c.innerHTML='<a href="index.html">AKD NEXUS</a><i>/</i><a href="index.html#codex">NEXUS CODEX</a><i>/</i><b>'+n[0]+' · '+n[1]+'</b>';document.body.prepend(c)})();
