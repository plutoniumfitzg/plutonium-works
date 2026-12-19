"""Writes the static pages of the Plutonium F site into the folder given as argv[1].
The output is plain HTML; this script is only a convenience for keeping the
header and footer the same on every page."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])
UPDATED = "19.12.2026"
TODO = lambda s: f'<span class="todo">[{s}]</span>'


def page(path, title, body, nav=None, desc="Plutonium F. Objects, materials and patterns, read as signs."):
    depth = len(path.split("/")) if path else 0
    up = "../" * depth
    full_title = "Plutonium F" if title is None else f"{title} · Plutonium F"
    cur = lambda n: ' aria-current="page"' if nav == n else ""
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="icon" href="{up}img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{up}fonts/instrument-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{up}fonts/ibm-plex-mono-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="band" aria-hidden="true"></div>
<div class="wrap">
<header class="site-head">
  <a class="site-name" href="{up or './'}">Plutonium F<span>Mumbai</span></a>
  <nav class="site-nav" aria-label="Main">
    <a href="{up or './'}"{cur('works')}>Works</a>
    <a href="{up}about/"{cur('about')}>About</a>
  </nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <span>&copy; 2026 Plutonium F</span>
  <span>Register updated {UPDATED}</span>
</footer>
</div>
</body>
</html>
"""
    target = OUT / path / "index.html" if path else OUT / "index.html"
    if path.endswith(".html"):
        target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html)


# ---------------------------------------------------------------- home
home = f"""<h1 class="lede">Objects, materials and patterns, read as signs.</h1>

<section aria-labelledby="reg">
  <h2 id="reg" class="sr-only">Register of works</h2>
  <div class="register-head" aria-hidden="true">
    <span>No.</span><span>Title</span><span>Year</span><span>Material</span><span>Status</span>
  </div>
  <ol class="register">
    <li>
      <a class="row" href="works/computationally-infeasible/">
        <span class="no">PF-2026-001</span>
        <span class="ttl">Computationally Infeasible</span>
        <span class="yr">2026</span>
        <span class="mat">{TODO('medium')}</span>
        <span class="st done">Finished</span>
      </a>
      <img class="preview" src="img/placeholder.svg" alt="" width="1600" height="2000" loading="lazy">
    </li>
    <li>
      <a class="row" href="works/the-right-to-know/">
        <span class="no">PF-2026-002</span>
        <span class="ttl">The Right to Know</span>
        <span class="yr">{TODO('year')}</span>
        <span class="mat">Three works, {TODO('medium')}</span>
        <span class="st done">Finished</span>
      </a>
      <img class="preview" src="img/placeholder.svg" alt="" width="1600" height="2000" loading="lazy">
    </li>
    <li class="forthcoming">
      <div class="row">
        <span class="no">PF-2026-003</span>
        <span class="ttl"><span class="bar" style="--w:13ch" role="img" aria-label="Title withheld"></span></span>
        <span class="yr">&mdash;</span>
        <span class="mat">Keycaps, aluminium</span>
        <span class="st">Forthcoming</span>
      </div>
    </li>
  </ol>
</section>"""
page("", None, home, nav="works")


# ---------------------------------------------------------------- work pages
def work(slug, no, title, label_rows, note, n_plates, prev=None, nxt=None):
    plates = "\n".join(
        f"""    <figure>
      <img src="../../img/placeholder.svg" alt="Image to come" width="1600" height="2000" loading="{'eager' if i == 1 else 'lazy'}">
      <figcaption>{no} &middot; view {i} &middot; {TODO('caption')}</figcaption>
    </figure>""" for i in range(1, n_plates + 1))
    dl = "\n".join(f"      <dt>{k}</dt><dd>{v}</dd>" for k, v in label_rows)
    pager = ""
    if prev or nxt:
        left = f'<a href="../{prev[0]}/">&larr; {prev[1]}</a>' if prev else "<span></span>"
        right = f'<a href="../{nxt[0]}/">{nxt[1]} &rarr;</a>' if nxt else "<span></span>"
        pager = f'<nav class="pager" aria-label="Works">{left}{right}</nav>'
    body = f"""<article>
  <header class="work-head">
    <p class="no">{no}</p>
    <h1>{title}</h1>
  </header>
  <div class="work-body">
    <div class="plates">
{plates}
    </div>
    <aside class="label" aria-label="Label">
      <dl>
{dl}
      </dl>
      <p class="note">{note}</p>
    </aside>
  </div>
  {pager}
  <a class="back" href="../../">&larr; Register</a>
</article>"""
    page(f"works/{slug}", title, body, nav="works", desc=f"{title} ({no}), Plutonium F.")


work("computationally-infeasible", "PF-2026-001", "Computationally Infeasible", [
    ("Number", "PF-2026-001"),
    ("Year", "2026"),
    ("Medium", TODO("medium")),
    ("Dimensions", TODO("dimensions")),
    ("Edition", "1/1"),
    ("Series", TODO("name of the security envelope pattern body of work")),
    ("Token", TODO("token link")),
    ("Collection", TODO("collector, or leave out")),
], TODO("A short text about the work, in your words."), 2,
    nxt=("the-right-to-know", "The Right to Know"))

work("the-right-to-know", "PF-2026-002", "The Right to Know", [
    ("Number", "PF-2026-002"),
    ("Year", TODO("year")),
    ("Medium", TODO("medium")),
    ("Dimensions", TODO("dimensions")),
    ("Edition", f"Three works, 1/1 each {TODO('confirm')}"),
    ("Series", TODO("name of the security envelope pattern body of work")),
    ("Tokens", TODO("token links")),
], TODO("A short text about the work, in your words."), 3,
    prev=("computationally-infeasible", "Computationally Infeasible"))


# ---------------------------------------------------------------- about
about = f"""<div class="about">
  <h2>About</h2>
  <p class="bio">{TODO('Short bio, 60 to 100 words, in your words.')} Any words you want hidden sit under a bar, <span class="redact" tabindex="0">like these here</span>, and show when someone hovers or taps.</p>

  <h2>CV</h2>
  <ul class="cv">
    <li><span class="yr">{TODO('year')}</span><span>{TODO('exhibition, residency, award or publication')}</span></li>
    <li><span class="yr">{TODO('year')}</span><span>{TODO('exhibition, residency, award or publication')}</span></li>
    <li><span class="yr">{TODO('year')}</span><span>{TODO('education')}</span></li>
  </ul>

  <h2>Contact</h2>
  <p class="contact">
    {TODO('email')}<br>
    {TODO('Instagram or other handles')}<br>
    plutoniumf.eth
  </p>
</div>"""
page("about", "About", about, nav="about")


