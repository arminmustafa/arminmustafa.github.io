import re, json, os
from html import escape as E
HERE=os.path.dirname(os.path.abspath(__file__))
S=open(os.path.join(HERE,'template.html')).read()
C=json.load(open(os.path.join(HERE,'content.json')))
OUT=os.path.dirname(HERE)+'/'
BASE='https://arminmustafa.github.io/'
head=re.search(r'<head>\n(.*?)</head>',S,re.S).group(1)
ld=re.findall(r'<script type="application/ld\+json">.*?</script>\n?',head,re.S)
head_noLD=head
for x in ld: head_noLD=head_noLD.replace(x,'')
hero=re.search(r'(<div class="wrap me">.*?)\n<section id="lab">',S,re.S).group(1)
hero=hero.replace('href="#research">My research','href="research.html">My research').replace('href="#publications">Publications','href="research.html#publications">Publications')
secs={m.group(1):m.group(0) for m in re.finditer(r'<section id="([\w-]+)".*?</section>',S,re.S)}
footer=re.search(r'<footer>.*?</footer>',S,re.S).group(0)
for a,b in [('#projects','lab.html#projects'),('#teaching','lab.html#teaching'),('#services','lab.html#services'),('#consultancy','contact.html#consultancy'),('#faq','contact.html#faq'),('#contact','contact.html')]:
    footer=footer.replace(f'href="{a}"',f'href="{b}"')

# trim toggles on dedicated pages
secs['publications']=re.sub(r'\s*<button class="btn btn-mint" id="toggle".*?</button>','',secs['publications'],flags=re.S)
secs['projects']=re.sub(r'\s*<div class="more"><button class="btn btn-line" id="projtoggle".*?</div>','',secs['projects'],flags=re.S)
secs['news']=re.sub(r'\s*<div class="more"><button class="btn btn-line" id="newstoggle".*?</div>','',secs['news'],flags=re.S)
secs['news']=secs['news'].replace('<h2>Latest <span class="ghost">from the lab</span></h2>','<h2>News <span class="ghost">from the lab</span></h2>')
latest='''<section id="latest" class="band">
  <div class="wrap">
    <div class="head"><div><p class="eyebrow">News</p><h2>Latest <span class="ghost">from the lab</span></h2></div></div>
    <div id="newspreview"></div>
    <div class="more"><a class="btn btn-line" href="news.html">All news</a></div>
  </div>
</section>'''

def A(text,href=None,cls=None):
    c=f' class="{cls}"' if cls else ''
    return f'<a{c} href="{E(href)}">{E(text)}</a>' if href else E(text)
g=lambda l,i:(l[i] if len(l)>i else '')
def r_pub(p):
    links=''
    if g(p,4): links+=A('Project page →' if 'github.io' in p[4] else 'Paper →',p[4],'go')
    if g(p,5): links+=A('Code →',p[5],'go')
    if g(p,6): links+=A('Dataset →',p[6],'go')
    return f'<div class="pub" data-theme="{E(p[0])}"><div class="v">{E(p[1])}</div><div><div class="t">{E(p[2])}</div><div class="a">{E(p[3])}</div></div><div class="plinks">{links}</div></div>'
def r_proj(p):
    role=f'<div class="role">{E(p[5])}</div>' if g(p,5) else ''
    return f'<div class="proj"><div class="y">{E(p[0])}</div><div><h3>{A(p[1],g(p,4))}</h3>{role}<div class="who">{E(p[2])}</div></div><p class="d">{E(p[3])}</p></div>'
def r_person(p):
    tp=f'<div class="tp">{A(p[1],g(p,2))}</div>' if g(p,1) else ''
    return f'<div class="person"><div class="nm">{E(p[0])}</div>{tp}</div>'
r_news=lambda n:f'<div class="proj news"><div class="y">{E(n[0])}</div><p>{A(n[1],g(n,2))}</p></div>'
r_svc=lambda x:f'<div class="svc"><h3>{E(x[0])}</h3><ul>'+''.join(f'<li>{E(t)}</li>' for t in x[1])+'</ul></div>'
r_award=lambda a:f'<div class="award"><span class="y">{E(a[0])}</span><span>{A(a[1],g(a,2))}</span></div>'
THEMES=["All","3D/4D","Narrative","Video understanding","Generative","Applications"]
FILL={'pubs':''.join(map(r_pub,C['PUBS'])),'projlist':''.join(map(r_proj,C['PROJECTS'])),
 'people':''.join(map(r_person,C['PEOPLE'])),'alumni-list':''.join(map(r_person,C['ALUMNI'])),
 'newslist':''.join(map(r_news,C['NEWS'])),'newspreview':''.join(map(r_news,C['NEWS'][:3])),
 'servicelist':''.join(map(r_svc,C['SERVICE'])),'awards':''.join(map(r_award,C['AWARDS'])),
 'filters':''.join(f'<button type="button" data-theme="{E(t)}" aria-pressed="{str(t=="All").lower()}">{E(t)}</button>' for t in THEMES)}
def prerender(h):
    for k,v in FILL.items():
        h=re.sub(r'(<div[^>]*\bid="'+re.escape(k)+r'"[^>]*>)(</div>)',lambda m:m.group(1)+v+m.group(2),h)
    return h
explore=f'''<section id="explore" style="padding-top:24px">
  <div class="wrap">
    <div class="head"><div><p class="eyebrow">Explore</p><h2>Find <span class="ghost">your way in</span></h2></div></div>
    <div class="consult explore">
      <a class="ci reveal" href="research.html"><p class="code">Research</p><h3>Four themes, one question</h3><p>4D reconstruction and spatial AI, causal-temporal narrative, video understanding and generative humans: the questions the lab is trying to answer.</p><span class="xgo">Research →</span></a>
      <a class="ci reveal" href="research.html#publications"><p class="code">Publications</p><h3>Papers, with code and data</h3><p>CVPR, ICCV, NeurIPS, ICLR, IJCV and more, with project pages, code and datasets, filterable by theme.</p><span class="xgo">Publications →</span></a>
      <a class="ci reveal" href="impact.html"><p class="code">Impact</p><h3>Research that leaves the lab</h3><p>BBC pilots, light-field VR film, accessible video with SAIReco and AI for UK public services.</p><span class="xgo">Impact →</span></a>
      <a class="ci reveal" href="lab.html"><p class="code">Lab</p><h3>Join the lab</h3><p>Meet the team and alumni, and the funded programmes behind the lab. PhD applicants are welcome to get in touch.</p><span class="xgo">The lab →</span></a>
    </div>
  </div>
</section>'''
REDIRECT="""<script>(function(){var m={research:'research.html',publications:'research.html#publications',projects:'lab.html#projects',impact:'impact.html',news:'news.html',team:'lab.html',teaching:'lab.html#teaching',services:'lab.html#services','awards-section':'news.html#awards-section',consultancy:'contact.html#consultancy',faq:'contact.html#faq'};var h=location.hash.slice(1);if(m[h])location.replace(m[h]);})();</script>
"""

TMAP={'3D/4D Vision':'3D/4D','Narrative Understanding':'Narrative','Video Understanding':'Video understanding','Generative AI':'Generative'}
def addlinks(sec):
    def f(m):
        h3=m.group(1); th=TMAP.get(h3)
        if not th: return m.group(0)
        n=sum(1 for p in C['PUBS'] if p[0]==th)
        return m.group(0).replace('<div class="shot">',f'<a class="seepapers" href="#publications" data-filter="{E(th)}">See {n} papers →</a>\n        <div class="shot">',1)
    return re.sub(r'<article class="card reveal">\s*<h3>(.*?)</h3>.*?</article>',f,sec,flags=re.S)
secs['research']=addlinks(secs['research']).replace('<p class="eyebrow">Research</p>','<p class="eyebrow">Research and publications</p>',1)
def r_highlights():
    g=lambda l,i:(l[i] if len(l)>i else '')
    by={p[2]:p for p in C['PUBS']}
    cards=[]
    for t,lead,summ in C.get('HIGHLIGHTS',[]):
        p=by[t]
        links=''
        if g(p,4): links+=A('Project page →' if 'github.io' in p[4] else 'Paper →',p[4],'go')
        if g(p,5): links+=A('Code →',p[5],'go')
        if g(p,6): links+=A('Dataset →',p[6],'go')
        cards.append(f'<div class="ci reveal"><p class="code">{E(p[1])}</p><h3>{A(p[2],g(p,4))}</h3><p class="lead-by">Led by {E(lead)}</p><p>{E(summ)}</p>'+(f'<div class="plinks">{links}</div>' if links else '')+'</div>')
    return f"""<section id="highlights">
  <div class="wrap">
    <div class="head"><div><p class="eyebrow">Highlights</p><h2>Recent work <span class="ghost">from the lab</span></h2></div>
      <p class="lead">Papers led by students in the lab, across its four research themes.</p></div>
    <div class="consult hl">
      {''.join(cards)}
    </div>
    <div class="more"><a class="btn btn-line" href="research.html#publications">All publications</a></div>
  </div>
</section>"""
def r_stats():
    items=''.join(f'<div class="stat"><p class="num">{E(n)}</p><p class="lbl">{E(l)}</p></div>' for n,l in C.get('STATS',[]))
    return f'<section id="figures" class="figures"><div class="wrap"><div class="stats reveal" aria-label="Key figures">{items}</div></div></section>'
NAV=[('research.html','Research &amp; Publications'),('impact.html','Impact'),('news.html','News'),('lab.html','Lab')]
def nav(cur):
    h=['    <nav class="links" id="links" aria-label="Main">']
    for f,t in NAV:
        h.append(f'      <a href="{f}"'+(' aria-current="page"' if f==cur else '')+f'>{t}</a>')
    h.append('      <a class="btn btn-mint" href="contact.html"'+(' aria-current="page"' if cur=='contact.html' else '')+'>Contact</a>')
    h.append('    </nav>')
    hd=re.search(r'<header class="nav">.*?</header>',S,re.S).group(0)
    hd=re.sub(r'    <nav class="links".*?</nav>','\n'.join(h),hd,flags=re.S)
    return hd.replace('class="brand" href="#top"','class="brand" href="./"')

def firstify(sec):
    sec=re.sub(r'(<section id="[\w-]+"(?: class="[^"]*")?) style="padding-top:24px"',r'\1',sec,count=1)
    return re.sub(r'<h2>(.*?)</h2>',r'<h1 class="ph">\1</h1>',sec,count=1)

def setmeta(h,title,desc,url):
    h=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',h)
    h=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',h)
    h=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{url}">',h)
    h=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{title}">',h)
    h=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{desc}">',h)
    h=re.sub(r'<meta property="og:url" content="[^"]*">',f'<meta property="og:url" content="{url}">',h)
    return h

# publications structured data
pubs=C['PUBS']
def publd():
    items=[]
    for i,p in enumerate(pubs):
        art={"@type":"ScholarlyArticle","headline":p[2],"author":[{"@type":"Person","name":a.strip()} for a in p[3].split(',')],"isPartOf":p[1],"datePublished":re.search(r'\d{4}',p[1]).group(0)}
        if p[4]: art["url"]=p[4]
        items.append({"@type":"ListItem","position":i+1,"item":art})
    return {"@type":"ItemList","name":"Publications by Armin Mustafa","itemListElement":items}

PAGES=[
 ('index.html',None,None,['__hero','lab','__explore','__latest','contact']),
 ('research.html','Research and publications | Armin Mustafa, N4D Lab, University of Surrey','Research themes and papers of the N4D Lab at the University of Surrey: 4D reconstruction and spatial AI, causal-temporal narrative, video understanding and generative AI, with papers at CVPR, ICCV, NeurIPS, ICLR and IJCV, code and datasets.',['research','publications']),
 ('impact.html','Impact | Armin Mustafa, N4D Lab, University of Surrey','How N4D Lab research is used: BBC pilots, light-field VR film, accessible video with SAIReco, a body-worn video review prototype and AI evaluation for UK public services.',['impact']),
 ('news.html','News and awards | Armin Mustafa, N4D Lab, University of Surrey','Latest news, papers and awards from Armin Mustafa and the N4D Lab at the University of Surrey.',['news','awards-section']),
 ('lab.html','Team, programmes and teaching | N4D Lab, University of Surrey','Meet the N4D Lab team and alumni at CVSSP, University of Surrey, the funded programmes behind the lab since 2013, and Armin Mustafa\u2019s teaching, supervision and service roles.',['__stats','projects','team','teaching','services']),
 ('contact.html','Contact and consultancy | Armin Mustafa, N4D Lab','Contact Armin Mustafa about PhD study in the N4D Lab, research collaboration or AI consultancy: feasibility studies, evaluation, prototyping and R&amp;D strategy.',['consultancy','faq','contact']),
]
GA=re.search(r'<script data-goatcounter.*?</script>',S).group(0)
for fn,title,desc,parts in PAGES:
    if fn=='index.html':
        h=REDIRECT+head.replace([x for x in ld if 'FAQPage' in x][0],'')
    else:
        url=BASE+fn
        h=setmeta(head_noLD,title,desc,url)
        typ='ContactPage' if fn=='contact.html' else 'CollectionPage' if fn in('research.html','news.html') else 'WebPage'
        g=[{"@type":typ,"@id":url+"#page","url":url,"name":title,"description":desc.replace('&amp;','&'),"isPartOf":{"@type":"WebSite","url":BASE,"name":"Armin Mustafa"},"about":{"@id":BASE+"#armin"},
            "breadcrumb":{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":title.split(' |')[0],"item":url}]}}]
        if fn=='research.html': g.append(publd())
        if fn=='contact.html': h+=[x for x in ld if 'FAQPage' in x][0]
        h+='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)+'</script>\n'
    body=[]; first_done=False
    for i,p in enumerate(parts):
        if p=='__hero': body.append(hero)
        elif p=='__latest': body.append(latest)
        elif p=='__explore': body.append(explore)
        elif p=='__stats': body.append(r_stats())
        elif p=='__highlights': body.append(r_highlights())
        else:
            s=secs[p]
            if fn!='index.html' and not first_done: s=firstify(s); first_done=True
            body.append(s)
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
{h}</head>
<body>
<a class="skip" href="#top">Skip to content</a>

{nav(fn)}

<main id="top" tabindex="-1">

'''+prerender('\n\n'.join(body))+f'''

</main>

{footer}

<script src="assets/site.js"></script>
{GA}
</body>
</html>
'''
    open(OUT+fn,'w').write(html)

JS=r'''// Page behaviour. Content lives in _build/content.json; run python3 _build/build.py to rebuild the pages.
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
'''
open(OUT+'assets/site.js','w').write(JS)

# ---------- 404 page (GitHub Pages serves 404.html for any missing path) ----------
h404=setmeta(head_noLD,'Page not found | Armin Mustafa, N4D Lab','This page could not be found.',BASE)
h404=re.sub(r'<meta name="robots" content="[^"]*">','<meta name="robots" content="noindex">',h404)
h404=re.sub(r'\s*<link rel="canonical"[^>]*>','',h404)
nf_main=f"""<section id="notfound">
  <div class="wrap">
    <div class="close">
      <p class="eyebrow">Error 404</p>
      <h1 class="ph">This page has moved <span class="ghost">or does not exist</span></h1>
      <p class="lead" style="margin:18px auto 0;max-width:52ch">The site was recently reorganised into separate pages. Try one of these:</p>
      <div class="cta">
        <a class="btn btn-ink" href="./">Home</a>
        <a class="btn btn-line" href="research.html">Research</a>
        <a class="btn btn-line" href="research.html#publications">Publications</a>
        <a class="btn btn-line" href="contact.html">Contact</a>
      </div>
    </div>
  </div>
</section>"""
open(OUT+'404.html','w').write(f"""<!DOCTYPE html>
<html lang="en">
<head>
<base href="/">
{h404}</head>
<body>
<a class="skip" href="#top">Skip to content</a>

{nav(None)}

<main id="top" tabindex="-1">

{nf_main}

</main>

{footer}

<script src="assets/site.js"></script>
{GA}
</body>
</html>
""")

open(OUT+'publications.html','w').write("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Publications moved | Armin Mustafa</title>
<link rel="canonical" href="https://arminmustafa.github.io/research.html">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url=research.html#publications">
<script>location.replace('research.html#publications')</script>
</head>
<body><p>Publications are now on the <a href="research.html#publications">Research and publications</a> page.</p></body>
</html>
""")
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for fn,*_ in PAGES:
    sm+=f'  <url><loc>{BASE}{"" if fn=="index.html" else fn}</loc><lastmod>2026-12-01</lastmod></url>\n'
open(OUT+'sitemap.xml','w').write(sm+'</urlset>\n')
print('ok',len(pubs),'pubs')
