"""Writes three design mockups into <site>/preview/<direction>/ (home + work page).
Run: python3 -I mockups.py /home/user/site"""
import sys, pathlib

SITE = pathlib.Path(sys.argv[1])
DIRS = [("envelope", "The envelope"), ("document", "The document"), ("inventory", "The inventory")]

BASE_CSS = """
@font-face{font-family:"Paper Mono";src:url("../assets/PaperMono-var.woff2") format("woff2");font-weight:100 800;font-display:swap}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:#0a0a0a;font:400 15px/1.6 "Paper Mono",ui-monospace,Menlo,monospace;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
a:hover,a:focus-visible{text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
:focus-visible{outline:1px solid #0a0a0a;outline-offset:3px}
img{display:block;max-width:100%;height:auto}
.wrap{max-width:1120px;margin:0 auto;padding:0 clamp(20px,5vw,56px)}
.grey{color:#6b6b68}
.ph{color:#9a9a96}
.mock{background:#f2f2f0;font-size:12px;color:#55554f;padding:8px 0}
.mock .wrap{display:flex;flex-wrap:wrap;gap:4px 18px}
.mock b{font-weight:600;color:#0a0a0a}
.mock a[aria-current]{color:#0a0a0a;text-decoration:underline;text-underline-offset:3px}
.redacted{display:inline-block;height:1.25em;width:var(--w,15ch);vertical-align:-.25em;
  background:url("../assets/pattern-black.png") 0 0/220px 220px;box-shadow:inset 0 0 0 1px #0a0a0a}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important}}
"""

ROWS = [
    dict(no="PF-2026-001", title="Computationally Infeasible", yr="2026", mat='<span class="ph">[medium]</span>', st="Finished", href="work.html"),
    dict(no="PF-2026-002", title="The Right to Know", yr='<span class="ph">[year]</span>', mat='Three works, <span class="ph">[medium]</span>', st="Finished", href="work.html"),
    dict(no="PF-2026-003", title=None, yr="&mdash;", mat="Keycaps, aluminium", st="Forthcoming", href=None),
]
LABEL = [("Number", "PF-2026-001"), ("Year", "2026"), ("Medium", '<span class="ph">[medium]</span>'),
         ("Dimensions", '<span class="ph">[dimensions]</span>'), ("Edition", "1/1"),
         ("Token", '<span class="ph">[token link]</span>')]


def ttl(r):
    return r["title"] if r["title"] else '<span class="redacted" role="img" aria-label="Title withheld"></span>'


def mockbar(slug, page):
    links = " ".join(
        f'<a href="../{s}/{"work.html" if page == "work" else ""}"{" aria-current=\"page\"" if s == slug else ""}>{i+1} {n}</a>'
        for i, (s, n) in enumerate(DIRS))
    other = '<a href="work.html">See work page</a>' if page == "home" else '<a href="./">See home</a>'
    return f'<div class="mock"><div class="wrap"><b>Mockup</b>{links}<span>&middot;</span>{other}</div></div>'


def doc(slug, page, title, css, body, script=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{title} · Mockup · Plutonium F</title>
<link rel="preload" href="../assets/PaperMono-var.woff2" as="font" type="font/woff2" crossorigin>
<style>{BASE_CSS}{css}</style>
</head>
<body>
{mockbar(slug, page)}
{body}
{script}
</body>
</html>
"""


def write(slug, page, html):
    p = SITE / "preview" / slug / ("index.html" if page == "home" else "work.html")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html)


# =============================================================== 1. ENVELOPE
ENV_CSS = """
.band{height:34px;position:relative}
.band::before{content:"";position:absolute;inset:0;background:url("../assets/pattern-black.png") 0 0/220px 220px;opacity:.28}
.head{display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding:26px 0 0}
.name{font-weight:600;letter-spacing:.01em}
.nav{display:flex;gap:22px}
.nav a[aria-current]{text-decoration:underline;text-underline-offset:3px}
main{padding:clamp(64px,11vw,128px) 0 96px}
.lede{font-weight:300;font-size:clamp(22px,3vw,30px);line-height:1.3;letter-spacing:-.01em;max-width:30ch;margin:0 0 clamp(56px,8vw,96px)}
.cols,.row{display:grid;grid-template-columns:9.5rem minmax(0,1.5fr) 4.5rem minmax(0,1.2fr) 8rem;column-gap:22px;align-items:center}
.cols{font-size:11px;letter-spacing:.06em;color:#6b6b68;padding-bottom:10px;border-bottom:1px solid #0a0a0a}
ol{list-style:none;margin:0;padding:0}
li{position:relative;border-bottom:1px solid #dcdcd8;isolation:isolate}
li::before{content:"";position:absolute;inset:0;z-index:-1;background:url("../assets/pattern-black.png") 0 0/220px 220px;opacity:0;transition:opacity .25s}
li.f::before{display:none}
li:hover::before,li:focus-within::before{opacity:.22}
.row{padding:18px 0}
a.row:hover{text-decoration:none}
.row .t{font-size:17px;justify-self:start;padding:4px 10px;margin-left:-11px;border:1px solid transparent;border-radius:4px;transition:background .25s,border-color .25s}
li:not(.f):hover .t,li:focus-within .t{background:#fff;border-color:#0a0a0a}
.row .m{color:#6b6b68}
.foot{border-top:1px solid #0a0a0a;padding:10px 0 40px;font-size:11px;color:#6b6b68}
.micro{font-size:5.5px;line-height:1;letter-spacing:.08em;white-space:nowrap;overflow:hidden;color:#0a0a0a;opacity:.55;margin-bottom:12px}
.fine{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 24px}
/* work page */
.no{font-size:13px;margin:0 0 16px}
h1{font-weight:300;font-size:clamp(30px,5.4vw,58px);line-height:1.05;letter-spacing:-.03em;margin:0 0 clamp(36px,6vw,64px);max-width:18ch}
.wb{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:clamp(28px,5vw,72px);align-items:start}
.env{position:relative;padding:28px;isolation:isolate}
.env::before{content:"";position:absolute;inset:0;z-index:-1;background:url("../assets/pattern-black.png") 0 0/220px 220px;opacity:.22}
.win{background:#fff;border:1px solid #0a0a0a;border-radius:6px;padding:16px 18px}
dl{display:grid;grid-template-columns:6.5rem 1fr;gap:8px 12px;margin:0;font-size:13px}
dt{color:#6b6b68}dd{margin:0}
@media (max-width:760px){
 .cols{display:none}
 ol{border-top:1px solid #0a0a0a}
 .row{grid-template-columns:1fr auto;grid-template-areas:"n s" "t t" "m y";row-gap:6px}
 .row .n{grid-area:n}.row .s{grid-area:s}.row .t{grid-area:t}.row .m{grid-area:m}.row .y{grid-area:y;text-align:right}
 .wb{grid-template-columns:1fr}
}
"""


def env_head(cur):
    return f"""<div class="band" aria-hidden="true"></div>
<div class="wrap">
<header class="head"><a class="name" href="./">Plutonium F</a>
<nav class="nav"><a href="./"{' aria-current="page"' if cur=='works' else ''}>Works</a><a href="#">About</a></nav></header>"""


ENV_FOOT = """<footer class="foot">
<div class="micro" aria-hidden="true">""" + "PLUTONIUM·F·OBJECTS·MATERIALS·SIGNS·" * 40 + """</div>
<div class="fine"><span>If undelivered, please return to Plutonium F, Mumbai, India</span><span>&copy; 2026</span></div>
</footer>
</div>"""

rows = "\n".join(
    (f'<li><a class="row" href="{r["href"]}">' if r["href"] else '<li class="f"><div class="row">') +
    f'<span class="n">{r["no"]}</span><span class="t">{ttl(r)}</span><span class="y">{r["yr"]}</span><span class="m">{r["mat"]}</span><span class="s">{r["st"]}</span>' +
    ('</a></li>' if r["href"] else '</div></li>') for r in ROWS)

write("envelope", "home", doc("envelope", "home", "The envelope", ENV_CSS, f"""{env_head('works')}
<main><h1 class="lede">Objects, materials and patterns, read as signs.</h1>
<div class="cols" aria-hidden="true"><span>NO.</span><span>TITLE</span><span>YEAR</span><span>MATERIAL</span><span>STATUS</span></div>
<ol>{rows}</ol></main>
{ENV_FOOT}"""))

dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in LABEL)
write("envelope", "work", doc("envelope", "work", "Computationally Infeasible", ENV_CSS, f"""{env_head('works')}
<main><p class="no">PF-2026-001</p><h1>Computationally Infeasible</h1>
<div class="wb"><img src="../assets/placeholder.svg" alt="Image to come" width="1600" height="2000">
<div class="env"><div class="win"><dl>{dl}</dl></div></div></div></main>
{ENV_FOOT}"""))


# =============================================================== 2. DOCUMENT
DOC_CSS = """
.top{display:flex;justify-content:space-between;flex-wrap:wrap;gap:4px 20px;font-size:11px;color:#6b6b68;padding:14px 0 10px;border-bottom:3px double #0a0a0a}
.head{display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding:18px 0}
.name{font-weight:600}
.nav{display:flex;gap:22px}
.nav a[aria-current]{text-decoration:underline;text-underline-offset:3px}
main{padding:clamp(48px,9vw,104px) 0 80px}
.lede{font-weight:300;font-size:clamp(22px,3vw,30px);line-height:1.3;max-width:30ch;margin:0 0 clamp(48px,7vw,80px)}
.sec{font-size:11px;letter-spacing:.06em;margin:0 0 8px}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{border:1px solid #0a0a0a;padding:12px 12px;text-align:left;vertical-align:middle}
th{font-weight:400;font-size:10.5px;color:#6b6b68;letter-spacing:.04em;padding:6px 12px}
th b{color:#0a0a0a;font-weight:500;margin-right:4px}
tr.w{position:relative;cursor:pointer}
tr.w td:nth-child(2) a{font-size:16px}
tr.w:hover td{background:#fafaf8}
td.s{position:relative}
.stamp{position:absolute;right:8px;top:50%;transform:translateY(-50%) rotate(-7deg) scale(1.25);opacity:0;pointer-events:none;
 border:2px solid #0a0a0a;border-radius:3px;padding:1px 8px;font-size:11px;font-weight:700;letter-spacing:.12em;white-space:nowrap;background:#fff;
 transition:opacity .12s,transform .12s}
tr.w:hover .stamp,tr.w:focus-within .stamp{opacity:.9;transform:translateY(-50%) rotate(-7deg) scale(1)}
.receipt{margin:72px 0 48px auto;width:min(100%,300px);font-size:11.5px;line-height:1.55;border-top:1px dashed #0a0a0a;padding-top:14px}
.receipt .r{display:flex;justify-content:space-between;gap:12px}
.receipt hr{border:0;border-top:1px dashed #0a0a0a;margin:10px 0}
.receipt svg{display:block;width:100%;height:44px;margin-top:10px}
.receipt .c{text-align:center}
/* work page */
.no{font-size:13px;margin:0 0 16px}
h1{font-weight:300;font-size:clamp(30px,5.4vw,58px);line-height:1.05;letter-spacing:-.03em;margin:0 0 clamp(36px,6vw,64px);max-width:18ch}
.wb{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:clamp(28px,5vw,72px);align-items:start}
.form{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid #0a0a0a;border-left:1px solid #0a0a0a}
.form div{border-right:1px solid #0a0a0a;border-bottom:1px solid #0a0a0a;padding:6px 10px 10px}
.form div.full{grid-column:1/-1}
.form small{display:block;font-size:10px;color:#6b6b68;letter-spacing:.04em}
@media (max-width:760px){
 table,tbody,tr,td{display:block}thead{display:none}
 tr.w,tr.f{border:1px solid #0a0a0a;margin-bottom:-1px;padding:6px 0}
 td{border:0;padding:4px 12px}
 td::before{content:attr(data-l);display:inline-block;width:6.5rem;font-size:10.5px;color:#6b6b68}
 .stamp{right:12px}
 .wb{grid-template-columns:1fr}
}
"""


def doc_head(ref, cur):
    return f"""<div class="wrap">
<div class="top"><span>Form PF/W-1 &middot; Register of works</span><span>Ref. <b>{ref}</b> &middot; Page 1 of 1</span></div>
<header class="head"><a class="name" href="./">Plutonium F</a>
<nav class="nav"><a href="./"{' aria-current="page"' if cur=='works' else ''}>Works</a><a href="#">About</a></nav></header>"""


def receipt(items):
    return f"""<footer class="receipt" aria-label="Receipt">
<div class="c">PLUTONIUM F<br>MUMBAI, INDIA</div><hr>
<div class="r"><span>Visit</span><span id="vt">&nbsp;</span></div>
<div class="r"><span>Page</span><span id="vp">&nbsp;</span></div>
<div class="r"><span>Items listed</span><span>{items}</span></div><hr>
<div class="r"><span>&copy; 2026</span><span>No refunds on meaning</span></div>
<svg id="bc" aria-hidden="true" preserveAspectRatio="none"></svg>
</footer>
</div>"""


DOC_SCRIPT = """<script>
{
const d=new Date(),p=n=>String(n).padStart(2,'0');
const ds=p(d.getDate())+'.'+p(d.getMonth()+1)+'.'+d.getFullYear();
const vt=document.getElementById('vt');if(vt)vt.textContent=ds+' '+p(d.getHours())+':'+p(d.getMinutes());
const path=location.pathname.replace(/\\/+$/,'/').split('/').filter(Boolean).slice(-2).join('/')||'home';
const vp=document.getElementById('vp');if(vp)vp.textContent=path;
const mon=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'][d.getMonth()];
document.querySelectorAll('.stamp').forEach(s=>s.textContent='SEEN '+p(d.getDate())+' '+mon+' '+d.getFullYear());
const bc=document.getElementById('bc');
if(bc){let x=0,out='';const s='*'+location.pathname+'*';
 for(const ch of s){let c=ch.charCodeAt(0);for(let i=0;i<7;i++){const w=1+((c>>i)&1)*2;if(i%2===0)out+=`<rect x="${x}" y="0" width="${w}" height="40"/>`;x+=w}x+=2}
 bc.setAttribute('viewBox',`0 0 ${x} 40`);bc.innerHTML=out}
document.querySelectorAll('tr.w').forEach(r=>r.addEventListener('click',e=>{if(e.target.tagName!=='A')location.href=r.dataset.href}));
}
</script>"""

trs = "\n".join(
    (f'<tr class="w" data-href="{r["href"]}">' if r["href"] else '<tr class="f">') +
    f'<td data-l="1. No.">{r["no"]}</td>'
    f'<td data-l="2. Title">{"<a href=" + chr(34) + r["href"] + chr(34) + ">" + r["title"] + "</a>" if r["href"] else ttl(r)}</td>'
    f'<td data-l="3. Year">{r["yr"]}</td><td data-l="4. Material">{r["mat"]}</td>'
    f'<td class="s" data-l="5. Status">{r["st"]}{"<span class=stamp aria-hidden=true></span>" if r["href"] else ""}</td></tr>'
    for r in ROWS)

write("document", "home", doc("document", "home", "The document", DOC_CSS, f"""{doc_head('PF/2026/000', 'works')}
<main><h1 class="lede">Objects, materials and patterns, read as signs.</h1>
<p class="sec">SECTION A &middot; WORKS ON RECORD</p>
<table><thead><tr><th><b>1.</b>No.</th><th><b>2.</b>Title</th><th><b>3.</b>Year</th><th><b>4.</b>Material</th><th><b>5.</b>Status</th></tr></thead>
<tbody>{trs}</tbody></table></main>
{receipt(3)}""", DOC_SCRIPT))

form = "".join(f'<div{" class=full" if k in ("Medium","Token") else ""}><small>{i+1}. {k}</small>{v}</div>' for i, (k, v) in enumerate(LABEL))
write("document", "work", doc("document", "work", "Computationally Infeasible", DOC_CSS, f"""{doc_head('PF/2026/001', 'works')}
<main><p class="no">PF-2026-001</p><h1>Computationally Infeasible</h1>
<div class="wb"><img src="../assets/placeholder.svg" alt="Image to come" width="1600" height="2000">
<div><p class="sec">SECTION B &middot; PARTICULARS</p><div class="form">{form}</div></div></div></main>
{receipt(1)}""", DOC_SCRIPT))


# =============================================================== 3. INVENTORY
INV_CSS = """
.head{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:28px 0 0}
.name{font-weight:600}
.nav{display:flex;gap:10px}
.key{display:inline-block;min-width:4.6em;text-align:center;font-size:13px;padding:6px 12px 5px;border:1px solid #0a0a0a;border-radius:7px;
 background:#fff;box-shadow:0 3px 0 #0a0a0a;transform:translateY(0);transition:transform .08s,box-shadow .08s}
.key:hover,.key:focus-visible{text-decoration:none;transform:translateY(2px);box-shadow:0 1px 0 #0a0a0a}
.key:active{transform:translateY(3px);box-shadow:0 0 0 #0a0a0a}
.key[aria-current]{background:#0a0a0a;color:#fff}
main{padding:clamp(64px,11vw,128px) 0 96px}
.lede{font-weight:300;font-size:clamp(22px,3vw,30px);line-height:1.3;max-width:30ch;margin:0 0 clamp(56px,8vw,96px)}
.cnt{display:flex;justify-content:space-between;font-size:11px;letter-spacing:.06em;color:#6b6b68;padding-bottom:10px;border-bottom:1px solid #0a0a0a}
ol{list-style:none;margin:0;padding:0}
li{border-bottom:1px solid #dcdcd8}
.row{display:grid;grid-template-columns:64px 9rem minmax(0,1.5fr) 4.5rem minmax(0,1.2fr) 7.5rem;column-gap:20px;align-items:center;padding:12px 0}
a.row:hover{text-decoration:none}
a.row:hover .t{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
.th{width:64px;aspect-ratio:4/5;object-fit:cover;transition:filter .2s}
.th.none{background:url("../assets/pattern-black.png") 0 0/160px 160px;box-shadow:inset 0 0 0 1px #0a0a0a}
.row:hover .th:not(.none),.scan:hover{filter:url(#xray)}
.row .t{font-size:17px}.row .m{color:#6b6b68}
.q{font-size:11px;color:#6b6b68}
.foot{border-top:1px solid #0a0a0a;padding:12px 0 40px;font-size:11.5px;color:#6b6b68;display:grid;grid-template-columns:9rem 1fr;gap:4px 20px}
.foot b{font-weight:500;color:#0a0a0a}
/* work page */
.no{font-size:13px;margin:0 0 16px}
h1{font-weight:300;font-size:clamp(30px,5.4vw,58px);line-height:1.05;letter-spacing:-.03em;margin:0 0 clamp(36px,6vw,64px);max-width:18ch}
.wb{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:clamp(28px,5vw,72px);align-items:start}
.scan{transition:filter .2s}
.cap{font-size:11px;color:#6b6b68;margin-top:8px}
.tag{border:1px solid #0a0a0a;border-radius:10px 10px 10px 10px;padding:22px 18px 18px;position:relative}
.tag::before{content:"";position:absolute;top:10px;left:50%;width:12px;height:12px;margin-left:-6px;border:1px solid #0a0a0a;border-radius:50%}
.tag h2{font-size:11px;font-weight:500;letter-spacing:.08em;margin:12px 0 12px;text-align:center}
dl{display:grid;grid-template-columns:6.5rem 1fr;gap:8px 12px;margin:0;font-size:13px}
dt{color:#6b6b68}dd{margin:0}
@media (max-width:760px){
 .row{grid-template-columns:56px 1fr auto;grid-template-areas:"i n s" "i t t" "i m y";row-gap:4px;align-items:start}
 .th{width:56px;grid-area:i}.row .n{grid-area:n}.row .s{grid-area:s}.row .t{grid-area:t}.row .m{grid-area:m}.row .y{grid-area:y;text-align:right}
 .foot{grid-template-columns:1fr}
 .wb{grid-template-columns:1fr}
}
"""

XRAY = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="xray" color-interpolation-filters="sRGB">
<feColorMatrix type="matrix" values="0.3 0.59 0.11 0 0  0.3 0.59 0.11 0 0  0.3 0.59 0.11 0 0  0 0 0 1 0"/>
<feComponentTransfer><feFuncR type="table" tableValues="0.05 0.1 1 1"/><feFuncG type="table" tableValues="0.15 0.65 0.55 1"/><feFuncB type="table" tableValues="0.75 0.3 0.05 1"/></feComponentTransfer>
</filter></svg>"""


def inv_head(cur):
    return f"""{XRAY}<div class="wrap">
<header class="head"><a class="name" href="./">Plutonium F</a>
<nav class="nav"><a class="key" href="./"{' aria-current="page"' if cur=='works' else ''}>Works</a><a class="key" href="#">About</a></nav></header>"""


INV_FOOT = """<footer class="foot">
<b>Materials</b><span>HTML, CSS, 1 typeface (Paper Mono), 1 pattern, 0 cookies, 0 trackers</span>
<b>Weight</b><span id="wt">measuring&hellip;</span>
<b>Origin</b><span>Mumbai, India &middot; &copy; 2026 Plutonium F</span>
</footer>
</div>
<script>
{
const show=()=>{let b=0;for(const e of performance.getEntriesByType('resource').concat(performance.getEntriesByType('navigation')))b+=e.encodedBodySize||e.transferSize||0;
 const el=document.getElementById('wt');if(el)el.textContent=b?(b/1024).toFixed(1)+' KB, this page as delivered':'under 200 KB'};
addEventListener('load',()=>setTimeout(show,300));
}
</script>"""

lis = "\n".join(
    (f'<li><a class="row" href="{r["href"]}"><img class="th" src="../assets/placeholder.svg" alt="" width="64" height="80">' if r["href"]
     else '<li><div class="row"><span class="th none" role="img" aria-label="Withheld"></span>') +
    f'<span class="n">{r["no"]}<br><span class="q">Qty {3 if "Three" in r["mat"] else 1}</span></span><span class="t">{ttl(r)}</span><span class="y">{r["yr"]}</span><span class="m">{r["mat"]}</span><span class="s">{r["st"]}</span>' +
    ('</a></li>' if r["href"] else '</div></li>') for r in ROWS)

write("inventory", "home", doc("inventory", "home", "The inventory", INV_CSS, f"""{inv_head('works')}
<main><h1 class="lede">Objects, materials and patterns, read as signs.</h1>
<div class="cnt"><span>INVENTORY</span><span>3 ITEMS &middot; 2 FINISHED &middot; 1 FORTHCOMING</span></div>
<ol>{lis}</ol></main>
{INV_FOOT}"""))

write("inventory", "work", doc("inventory", "work", "Computationally Infeasible", INV_CSS, f"""{inv_head('works')}
<main><p class="no">PF-2026-001</p><h1>Computationally Infeasible</h1>
<div class="wb"><figure style="margin:0"><img class="scan" src="../assets/placeholder.svg" alt="Image to come" width="1600" height="2000">
<figcaption class="cap">Hover to scan</figcaption></figure>
<div class="tag"><h2>ITEM PF-2026-001</h2><dl>{dl}</dl></div></div></main>
{INV_FOOT}"""))

# index of the three
idx = "".join(f'<li><a href="{s}/">{i+1}. {n}</a></li>' for i, (s, n) in enumerate(DIRS))
(SITE / "preview" / "index.html").write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Mockups · Plutonium F</title><style>{BASE_CSS} main{{padding:80px 0}} li{{margin:8px 0;font-size:18px}}</style></head><body><main class="wrap"><p class="grey">Three mockups</p><ol>{idx}</ol></main></body></html>""")
print("written")
