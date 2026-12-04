"""
=============================================================================
build_pages.py — static article pages, the Library, and the sitemap
=============================================================================
WHY THIS EXISTS: the main pages (Analysis, Cryptologic Watch) build their
  content in the browser from JSON. People can use that fine, but search
  engines index plain HTML far more reliably, and readers need one place to
  browse everything. This script turns every PUBLISHED piece into:
    read/<id>.html   one static page per piece (title, summary, full text,
                     sources, related pieces, link to the interactive view)
    library.html     every piece, newest first, with type/topic filters and
                     a search box
    data/library.json  the same index, used by the "Latest" strip on the map
    sitemap.xml      list of pages for Google/Bing (submit it in Search Console)
  Drafts ("draft": true) are skipped, so nothing unpublished leaks out.
WHO RUNS IT: GitHub Actions on every push that changes the content JSON
  (.github/workflows/build-pages.yml), and you, any time:
      python3 scripts/build_pages.py
  Standard library only. Safe to re-run; output is fully regenerated.
=============================================================================
"""
import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://riznoj.github.io/evintir/"
OUT = ROOT / "read"


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def esc(s):
    return html.escape(str(s or ""), quote=True)


def live(x):
    return not x.get("draft")


def summary_of(text, n=158):
    text = re.sub(r"\s+", " ", str(text or "")).strip()
    if len(text) <= n:
        return text
    cut = text[:n].rsplit(" ", 1)[0]
    return cut.rstrip(",;:") + "…"


def first_sentences(text, k=2):
    parts = re.split(r"(?<=[.!?])\s+", str(text or "").strip())
    return " ".join(parts[:k])


def paras(text):
    return "".join(f"<p>{esc(p.strip())}</p>" for p in re.split(r"\n+", str(text or "")) if p.strip())


def sources_html(srcs):
    srcs = [s for s in (srcs or []) if live(s)]
    if not srcs:
        return ""
    items = "".join(f'<li><a href="{esc(s.get("url"))}" rel="noopener" target="_blank">{esc(s.get("label"))}</a></li>' for s in srcs)
    return f'<section><h2>Sources</h2><ol class="src">{items}</ol></section>'


# ---------------------------------------------------------------- collect
def collect():
    items = []
    notes = load("data/notes.json")
    for p in notes.get("posts", []):
        if not live(p) or str(p.get("title", "")).startswith("Placeholder") or str(p.get("reporting", "")).startswith("Placeholder"):
            continue
        body = ""
        if p.get("reporting"):
            body += f'<section><h2>What sources report</h2>{paras(p["reporting"])}</section>'
        if p.get("assessment"):
            body += f'<section><h2>Assessment</h2>{paras(p["assessment"])}</section>'
        if p.get("analysis"):
            body += f'<section><h2>Analysis</h2>{paras(p["analysis"])}</section>'
        if p.get("confidence"):
            body += f'<p class="conf">Overall confidence: {esc(p["confidence"])}</p>'
        if p.get("openQuestion"):
            body += f'<section class="oq"><h2>Open question</h2>{paras(p["openQuestion"])}</section>'
        lead = p.get("assessment") or first_sentences(p.get("analysis") or p.get("reporting"), 2)
        items.append(dict(id=p["id"], kind="Country analysis", where=p.get("country", ""), date=p.get("date", ""),
                          title=p["title"], lead=lead, body=body, sources=p.get("sources"),
                          live_url=f"analyst.html#post-{p['id']}"))

    cj = load("data/cryptologic.json")
    tracks = load("data/cryptologic-tracks.json")
    track_of = {}
    for t in tracks.get("tracks", []):
        for eid in t.get("entryIds", []):
            track_of[eid] = t
    for e in cj.get("entries", []):
        if not live(e):
            continue
        t = track_of.get(e["id"])
        if t is not None and not live(t):
            continue
        body = ""
        ups = sorted([u for u in e.get("updates", []) if live(u)], key=lambda u: u["date"], reverse=True)
        if ups:
            body += "<section><h2>Updates</h2>" + "".join(f'<p><b>{esc(u["date"])}</b> · {esc(u["text"])}</p>' for u in ups) + "</section>"
        if e.get("requires"):
            body += "<section><h2>What happened</h2><ul>" + "".join(f"<li>{esc(r)}</li>" for r in e["requires"]) + "</ul></section>"
        if e.get("strategicRead"):
            body += "<section><h2>Strategic read</h2>" + "".join(
                f'<p><b>{esc(s.get("head"))}</b> {esc(s.get("body"))} <span class="c">({esc(s.get("confidence"))})</span></p>' for s in e["strategicRead"]) + "</section>"
        if e.get("indicators"):
            body += "<section><h2>Indicators to watch</h2><ul>" + "".join(f"<li>{esc(i)}</li>" for i in e["indicators"]) + "</ul></section>"
        d = e.get("debate") or {}
        if d.get("positions"):
            body += f'<section><h2>The debate</h2><p>{esc(d.get("intro"))}</p>' + "".join(
                f'<p><b>{esc(x.get("position"))}</b> ({esc(x.get("heldBy"))}): {esc(x.get("argument"))}</p>' for x in d["positions"])
            if d.get("synthesis"):
                body += f'<p><i>{esc(d["synthesis"])}</i></p>'
            body += "</section>"
        if d.get("openQuestion"):
            body += f'<section class="oq"><h2>Open question</h2>{paras(d["openQuestion"])}</section>'
        if e.get("confidence"):
            body += f'<p class="conf">Confidence: {esc(e["confidence"])}</p>'
        last = max([e.get("date", "")] + [u["date"] for u in ups])
        items.append(dict(id=e["id"], kind="Cryptologic entry", where=(t or {}).get("name", e.get("topic", "")),
                          date=e.get("date", ""), updated=last, title=e["title"], lead=e.get("bottomLine", ""), body=body, sources=e.get("sources"),
                          live_url=f"cryptologic.html#{e['id']}"))

    for t in tracks.get("tracks", []):
        if not live(t):
            continue
        fds = t.get("foundations")
        fds = fds if isinstance(fds, list) else ([fds] if fds else [])
        for f in fds:
            if not f.get("sections") or not live(f) or not f.get("id"):
                continue
            body = "".join(f'<section><h2>{esc(s.get("head"))}</h2>{paras(s.get("body"))}</section>' for s in f["sections"])
            if f.get("confidence"):
                body += f'<p class="conf">Confidence: {esc(f["confidence"])}</p>'
            items.append(dict(id=f["id"], kind="Explainer", where=t.get("name", ""), date=f.get("date", ""), updated=f.get("updated", ""),
                              title=f["title"], lead=f.get("summary", ""), body=body, sources=f.get("sources"),
                              live_url=f"cryptologic.html#{f['id']}"))

    eco = load("data/cryptologic-ecosystem.json")
    for x in eco.get("deepDives", []):
        if not live(x):
            continue
        secs = [s for s in x.get("sections", []) if live(s)]
        body = "".join(f'<section><h2>{esc(s.get("head"))}</h2>{paras(s.get("body"))}'
                       + (f'<p class="c">Confidence: {esc(s["confidence"])}</p>' if s.get("confidence") else "") + "</section>" for s in secs)
        if x.get("openQuestion"):
            body += f'<section class="oq"><h2>Open question</h2>{paras(x["openQuestion"])}</section>'
        items.append(dict(id=x["id"], kind="Deep dive", where=f'{x.get("series", "")} · {x.get("n", "")}', date=x.get("date", ""), updated=x.get("updated", ""),
                          title=x["title"], lead=x.get("bottomLine", ""), body=body, sources=x.get("sources"),
                          live_url=f"cryptologic.html#{x['id']}"))
    items.sort(key=lambda i: (i["date"], i["id"]), reverse=True)
    return items


# ---------------------------------------------------------------- templates
CSS = """
:root{--bg:#0E151D;--panel:#151F2A;--line:#26364A;--ink:#D9E2EA;--muted:#7E8FA0;--brass:#C9A44C;--unclass:#1D7A3E;
--mono:"IBM Plex Mono",monospace;--sans:"IBM Plex Sans",sans-serif;--disp:"Barlow Condensed",sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.6}
a{color:var(--brass)}
.banner{background:var(--unclass);color:#fff;font-family:var(--mono);font-size:12px;font-weight:600;letter-spacing:.14em;text-align:center;padding:5px 10px;text-transform:uppercase}
header{padding:20px 28px 12px;border-bottom:1px solid var(--line)}
.wordmark{font-family:var(--disp);font-weight:700;font-size:34px;letter-spacing:.22em;color:var(--ink);text-decoration:none}
.wordmark span{color:var(--brass)}
nav.tabs{display:flex;flex-wrap:wrap;gap:2px;padding:0 28px;border-bottom:1px solid var(--line);background:var(--panel)}
nav.tabs a{font-family:var(--mono);font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);text-decoration:none;padding:12px 18px;border-bottom:2px solid transparent}
nav.tabs a:hover{color:var(--ink)} nav.tabs a.active{color:var(--brass);border-bottom-color:var(--brass)}
main{max-width:780px;margin:0 auto;padding:28px 20px 48px}
.kicker{font-family:var(--mono);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--brass)}
h1{font-family:var(--disp);font-size:40px;line-height:1.1;margin:8px 0 14px}
.lead{border-left:3px solid var(--brass);padding:4px 0 4px 14px;color:var(--ink);margin-bottom:18px}
h2{font-family:var(--mono);font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--brass);margin:28px 0 10px}
p{margin:0 0 12px} ul,ol{margin:0 0 12px 22px} li{margin-bottom:8px}
.conf,.c{font-family:var(--mono);font-size:12px;color:var(--muted)}
.oq{background:var(--panel);border:1px solid var(--line);padding:4px 16px 8px;margin-top:24px}
.src li{font-size:14px} .meta{font-family:var(--mono);font-size:12px;color:var(--muted);margin-bottom:16px}
.btn{display:inline-block;font-family:var(--mono);font-size:12px;letter-spacing:.08em;border:1px solid var(--brass);padding:6px 12px;text-decoration:none;margin:4px 0 8px}
.rel a{text-decoration:none} footer{border-top:1px solid var(--line);padding:18px 28px;font-family:var(--mono);font-size:12px;color:var(--muted)}
.lib-item{border-bottom:1px solid var(--line);padding:14px 0}
.lib-item h3{font-family:var(--sans);font-size:18px;margin:4px 0} .lib-item h3 a{color:var(--ink);text-decoration:none}
.lib-item h3 a:hover{color:var(--brass)} .lib-item p{color:var(--muted);font-size:14px;margin:0}
.controls{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 6px}
.controls input,.controls select{background:var(--panel);color:var(--ink);border:1px solid var(--line);padding:8px 10px;font-family:var(--mono);font-size:13px}
.controls input{flex:1;min-width:200px}
@media (max-width:600px){header,nav.tabs{padding-left:16px;padding-right:16px} h1{font-size:32px}}
"""
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">')


def nav(prefix, active):
    links = [("index.html", "Situation Map"), ("analyst.html", "Analysis"), ("techwatch.html", "Tech Watch"),
             ("cryptologic.html", "Cryptologic Watch"), ("library.html", "Library")]
    act = ' class="active"'
    return '<nav class="tabs">' + "".join(
        f'<a href="{prefix}{h}"{act if t == active else ""}>{t}</a>' for h, t in links) + "</nav>"


def page(prefix, path, title, desc, body, active="", og_type="website", jsonld=None, extra_head=""):
    url = SITE + path
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:site_name" content="Evintir">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(url)}">
<meta name="twitter:card" content="summary">
{FONTS}
<style>{CSS}</style>
{ld}{extra_head}
</head>
<body>
<div class="banner">Unclassified // Public sources only</div>
<header><a class="wordmark" href="{prefix}index.html"><span>E</span>vintir</a></header>
{nav(prefix, active)}
<main>
{body}
</main>
<footer>Evintir · public-source strategic monitor and personal learning project · public, unclassified sources only · <a href="{prefix}library.html">Library</a></footer>
</body>
</html>
"""


KNOWN = set()
ID_RE = re.compile(r"\b(p\d{1,3}|[a-z]{2,4}-\d{3}|eco-\d{2}|off-\d{2}|fd-[a-z0-9]+(?:-[a-z0-9]+)*)\b")


def link_ids(body, prefix=""):
    def sub_text(t):
        return ID_RE.sub(lambda m: f'<a href="{prefix}{m.group(1)}.html">{m.group(1)}</a>' if m.group(1) in KNOWN else m.group(1), t)
    parts = re.split(r"(<[^>]+>)", body)
    return "".join(pt if pt.startswith("<") else sub_text(pt) for pt in parts)


def plain(body):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body))).strip()


def article_page(it, items):
    related = [o for o in items if o["id"] != it["id"] and (o["where"] == it["where"])][:5]
    if len(related) < 3:
        related += [o for o in items if o["id"] != it["id"] and o["kind"] == it["kind"] and o not in related][:3]
    rel = ""
    if related:
        rel = '<section class="rel"><h2>Related on Evintir</h2><ul>' + "".join(
            f'<li><a href="{esc(o["id"])}.html">{esc(o["title"])}</a> <span class="c">{esc(o["kind"])} · {esc(o["date"])}</span></li>' for o in related[:5]) + "</ul></section>"
    body = (f'<div class="kicker">{esc(it["kind"])} · {esc(it["where"])}</div>'
            f'<h1>{esc(it["title"])}</h1>'
            f'<div class="meta">{esc(it["date"])}{(" · updated " + esc(it["updated"])) if it.get("updated") and it["updated"] > it["date"] else ""} · <a href="../{esc(it["live_url"])}">Open in the interactive view</a></div>'
            f'<div class="lead">{link_ids(esc(it["lead"]))}</div>'
            f'{link_ids(it["body"])}{sources_html(it["sources"])}{rel}')
    desc = summary_of(it["lead"])
    jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": it["title"][:110],
              "description": desc, "datePublished": it["date"], "dateModified": max(it["date"], it.get("updated") or ""),
              "mainEntityOfPage": SITE + f'read/{it["id"]}.html', "publisher": {"@type": "Organization", "name": "Evintir"},
              "author": {"@type": "Organization", "name": "Evintir"}}
    return page("../", f'read/{it["id"]}.html', f'{it["title"]} — Evintir', desc, body, og_type="article", jsonld=jsonld)


LIB_JS = """
<script>
(function(){
  var q=document.getElementById('q'), k=document.getElementById('kind'), w=document.getElementById('where'), n=document.getElementById('count');
  var rows=[].slice.call(document.querySelectorAll('.lib-item'));
  function run(){var t=q.value.toLowerCase().trim(), kv=k.value, wv=w.value, c=0;
    rows.forEach(function(r){var ok=(!kv||r.dataset.kind===kv)&&(!wv||r.dataset.where===wv)&&(!t||r.dataset.text.indexOf(t)>-1);
      r.style.display=ok?'':'none'; if(ok)c++;}); n.textContent=c+' of '+rows.length+' pieces';}
  [q,k,w].forEach(function(el){el.addEventListener('input',run);});
  var p=new URLSearchParams(location.search); if(p.get('q')){q.value=p.get('q');} run();
})();
</script>"""


def library_page(items):
    kinds = sorted({i["kind"] for i in items})
    wheres = sorted({i["where"] for i in items})
    opts_k = "".join(f'<option value="{esc(x)}">{esc(x)}</option>' for x in kinds)
    opts_w = "".join(f'<option value="{esc(x)}">{esc(x)}</option>' for x in wheres)
    rows = "".join(
        f'<div class="lib-item" data-kind="{esc(i["kind"])}" data-where="{esc(i["where"])}" '
        f'data-text="{esc((i["title"] + " " + i["lead"] + " " + i["where"] + " " + i["kind"] + " " + i["id"] + " " + plain(i["body"])[:6000]).lower())}">'
        f'<div class="kicker">{esc(i["kind"])} · {esc(i["where"])} · {esc(i["date"])}</div>'
        f'<h3><a href="read/{esc(i["id"])}.html">{esc(i["title"])}</a></h3><p>{esc(summary_of(i["lead"], 220))}</p></div>'
        for i in items)
    body = (f'<div class="kicker">Library</div><h1>Everything on Evintir</h1>'
            f'<p>Every published country analysis, Cryptologic Watch entry, explainer and deep dive, newest first. '
            f'Search by keyword, or filter by type and by country or track.</p>'
            f'<div class="controls"><input id="q" type="search" placeholder="Search: e.g. post-quantum, Taiwan, ARTEX" aria-label="Search the library">'
            f'<select id="kind" aria-label="Type"><option value="">All types</option>{opts_k}</select>'
            f'<select id="where" aria-label="Country or track"><option value="">All countries and tracks</option>{opts_w}</select></div>'
            f'<div class="meta" id="count"></div>{rows}')
    desc = "Every Evintir country analysis, Cryptologic Watch entry, explainer and deep dive in one searchable list. Public, unclassified sources."
    jsonld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Evintir", "url": SITE,
              "potentialAction": {"@type": "SearchAction", "target": SITE + "library.html?q={search_term_string}",
                                  "query-input": "required name=search_term_string"}}
    return page("", "library.html", "Library — Evintir", desc, body + LIB_JS, active="Library", jsonld=jsonld)


def sitemap(items):
    today = date.today().isoformat()
    urls = [(SITE, today), (SITE + "analyst.html", today), (SITE + "cryptologic.html", today),
            (SITE + "techwatch.html", today), (SITE + "library.html", today)]
    urls += [(SITE + f'read/{i["id"]}.html', max(i["date"], i.get("updated") or "") or today) for i in items]
    body = "".join(f"<url><loc>{esc(u)}</loc><lastmod>{esc(d[:10])}</lastmod></url>" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}</urlset>\n'


def main():
    items = collect()
    KNOWN.update(i["id"] for i in items)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for it in items:
        (OUT / f'{it["id"]}.html').write_text(article_page(it, items), encoding="utf-8")
    (ROOT / "library.html").write_text(library_page(items), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(items), encoding="utf-8")
    lib = [{"id": i["id"], "kind": i["kind"], "where": i["where"], "date": i["date"], "title": i["title"],
            "lead": summary_of(i["lead"], 200), "url": f'read/{i["id"]}.html'} for i in items]
    (ROOT / "data" / "library.json").write_text(json.dumps({"note": "Generated by scripts/build_pages.py. Do not edit by hand.", "items": lib},
                                                           ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"build_pages: {len(items)} pages in read/, library.html, sitemap.xml, data/library.json")


if __name__ == "__main__":
    main()
