// Page behaviour. Content lives in _build/content.json; run python3 _build/build.py to rebuild the pages.
const $=id=>document.getElementById(id);
const fb=$('filters');
if(fb)fb.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const t=b.dataset.theme;
  [...fb.children].forEach(x=>x.setAttribute('aria-pressed',x===b));
  document.querySelectorAll('#pubs .pub').forEach(p=>{p.hidden=!(t==='All'||p.dataset.theme===t)})});
document.querySelectorAll('a[data-filter]').forEach(a=>a.addEventListener('click',()=>{
  const b=fb&&fb.querySelector('button[data-theme="'+a.dataset.filter+'"]');if(b)b.click()}));
// mobile menu
const menu=$('menu'),links=$('links');
menu.onclick=()=>{const o=links.classList.toggle('open');menu.setAttribute('aria-expanded',o)};
links.addEventListener('click',e=>{if(e.target.tagName==='A'){links.classList.remove('open');menu.setAttribute('aria-expanded',false)}});
// result clips: play only while on screen; respect reduced-motion
const calm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const vo=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){const p=v.play();if(p)p.catch(()=>{v.controls=true})}else v.pause()}),{threshold:.3});
document.querySelectorAll('video.clip').forEach(v=>{if(calm){v.controls=true}else vo.observe(v)});
// contact: address assembled here so it is not sitting in the page for scrapers
const addr=['armin.mustafa','surrey.ac.uk'].join('@');
const mb=$('mailbtn');
if(mb){mb.href='mailto:'+addr;mb.title=addr;
  const cb=$('copybtn'),cs=$('copystatus');
  cb.addEventListener('click',async()=>{
    try{await navigator.clipboard.writeText(addr);cb.textContent='Copied: '+addr;cs.textContent='Email address copied'}
    catch(e){cb.textContent=addr;cs.textContent=addr}
    setTimeout(()=>{cb.textContent='Copy email address'},4000)})}
// HumanMoveVQA tile: reveal the answer during the window the question asks about
const mc=$('motionclip'),ma=$('motionans');
if(mc&&ma){if(calm){ma.classList.add('on')}else{mc.addEventListener('timeupdate',()=>{ma.classList.toggle('on',mc.currentTime>=7.3&&mc.currentTime<=14.9)})}}
// reveal on scroll
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(x=>io.observe(x));
$('yr').textContent=new Date().getFullYear();
