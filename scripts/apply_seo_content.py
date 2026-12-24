#!/usr/bin/env python3
"""Apply titles, descriptions, social tags, schema and guide copy to tool pages.

Copy lives in seo-content.txt and seo-qr-landing.txt. Safe to run again: each run
replaces the marked blocks. The generate-p1-*.py scripts overwrite whole pages, so
run this script after them.
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "pages"
BASE = "https://creatorqrcode.com/"
BRAND = "Creator QR Code"
CSS_VERSION = "20261224-8"
OG_IMAGE = BASE + "assets/images/og-creator-qr-code.png"
HEAD_RE = re.compile(r"\n?[ \t]*<!-- seo:head -->.*?<!-- /seo:head -->", re.S)
BODY_RE = re.compile(r"\n?[ \t]*<!-- seo:guide -->.*?<!-- /seo:guide -->", re.S)
OLD_NOTE = '\n<p class="mt-10 text-sm text-gray-500 text-center">Free · Private · No signup — processing stays in your browser when possible.</p>'


def load(name):
    pages, cur = {}, None
    for n, line in enumerate((Path(__file__).parent / name).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        if line.startswith("@"):
            cur = pages.setdefault(line[1:].strip(), [])
            continue
        key, sep, value = line.partition(": ")
        if not sep or len(key) != 1:
            raise SystemExit(f"{name}:{n}: cannot read {line!r}")
        cur.append((key, value.strip()))
    return pages


def one(items, key):
    return next(v for k, v in items if k == key)


def esc(text):
    """Escape for HTML text or attributes; copy may already contain entities."""
    return html.escape(html.unescape(text))


def page_name(slug):
    text = (PAGES / f"{slug}.html").read_text(encoding="utf-8")
    name = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S)[1]
    return " ".join(re.sub(r"<[^>]+>", "", name).split())


def guide(items):
    out = ["<!-- seo:guide -->", '<section class="tool-guide">', "<h2>How to use it</h2>", "<ol>"]
    out += [f"<li>{esc(v)}</li>" for k, v in items if k == "S"]
    out.append("</ol>")
    faq = False
    for k, v in items:
        if k == "H":
            out.append(f"<h2>{esc(v)}</h2>")
        elif k == "P":
            out.append(f"<p>{esc(v)}</p>")
        elif k == "Q":
            if not faq:
                out.append("<h2>Common questions</h2>")
                faq = True
            out.append(f"<h3>{esc(v)}</h3>")
        elif k == "A":
            out.append(f"<p>{esc(v)}</p>")
    out += ["<h2>Related tools</h2>", "<ul>"]
    out += [f'<li><a href="{s}.html">{page_name(s)}</a></li>' for s in one(items, "R").split()]
    out.append("</ul>")
    guides = [v.split("|") for k, v in items if k == "G"]
    if guides:
        out += ["<h2>Guides</h2>", "<ul>"] + [f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in guides] + ["</ul>"]
    out += ["</section>", "<!-- /seo:guide -->"]
    return "\n".join(out)


def head(slug, items, name):
    url = f"{BASE}pages/{slug}.html"
    title, desc = one(items, "T"), one(items, "D")
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "@id": url + "#app", "name": name, "url": url,
         "description": desc, "applicationCategory": "UtilitiesApplication",
         "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
         "isAccessibleForFree": True, "inLanguage": "en",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "publisher": {"@type": "Organization", "@id": BASE + "#organization", "name": BRAND, "url": BASE}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": name, "item": url}]}]}
    tags = [("property", "og:title", title), ("property", "og:description", desc),
            ("property", "og:type", "website"), ("property", "og:url", url),
            ("property", "og:site_name", BRAND), ("property", "og:image", OG_IMAGE),
            ("name", "twitter:card", "summary_large_image")]
    out = ["    <!-- seo:head -->"]
    out += [f'    <meta {a}="{n}" content="{esc(v)}">' for a, n, v in tags]
    out.append('    <script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + "</script>")
    out.append("    <!-- /seo:head -->")
    return "\n".join(out)


def apply(slug, items, text):
    text = BODY_RE.sub("", HEAD_RE.sub("", text)).replace(OLD_NOTE, "")
    top, rest = text.split("</head>", 1)
    top = re.sub(r'[ \t]*<meta (?:property="og:|name="twitter:)[^>]*>\n', "", top)
    top = re.sub(r'[ \t]*<meta name="keywords"[^>]*>\n', "", top)
    top, a = re.subn(r"<title>.*?</title>", lambda m: f"<title>{esc(one(items, 'T'))} | {BRAND}</title>", top, flags=re.S)
    top, b = re.subn(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{esc(one(items, "D"))}">', top)
    top = re.sub(r"style\.css\?v=[\w-]+", "style.css?v=" + CSS_VERSION, top)
    name = " ".join(re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", rest, re.S)[1]).split())
    if a != 1 or b != 1 or rest.count("</main>") != 1:
        raise SystemExit(f"{slug}: unexpected page structure ({a}, {b}, {rest.count('</main>')})")
    i = rest.index("</main>")
    rest = rest[:i].rstrip() + "\n" + guide(items) + "\n" + rest[i:]
    return top.rstrip() + "\n" + head(slug, items, html.unescape(name)) + "\n</head>" + rest


def landing(slug, items):
    """Build a QR page around the generator on the home page."""
    src = (ROOT / "index.html").read_text(encoding="utf-8")
    top = src[:src.index("</head>")]
    top = re.sub(r"[ \t]*<!-- Structured data.*?</script>\n?", "", top, flags=re.S)
    top = re.sub(r'(<link rel="canonical" href=")[^"]*', rf"\g<1>{BASE}pages/{slug}.html", top)
    top = top.replace('"assets/', '"../assets/')
    a = src.index('<section id="qr-generator"')
    tool = src[a:src.index("</section>", a) + len("</section>")]
    tool = tool.replace('href="pages/', 'href="')
    tool = re.sub(r'(<h1[^>]*>).*?(</h1>)', lambda m: m[1] + esc(one(items, "U")) + m[2], tool, flags=re.S)
    tool = re.sub(r'(<p class="home-qr-subtitle">).*?(</p>)', lambda m: m[1] + esc(one(items, "L")) + m[2], tool, flags=re.S)
    tab = "tab-" + one(items, "X")
    tool = re.sub(r'(<button data-target="[\w-]+" class="[^"]*?) bg-blue-600 text-white"', r'\1"', tool)
    tool, n = re.subn(rf'(<button data-target="{tab}" class="[^"]*)"', r'\1 bg-blue-600 text-white"', tool)
    tool = re.sub(r'class="([^"]*tab-content[^"]*?) active([^"]*)"', r'class="\1\2"', tool)
    def activate(m):
        return m[0].replace("tab-content", "tab-content active", 1)
    tool, k = re.subn(rf'<div [^>]*id="{tab}"[^>]*>', activate, tool)
    if n != 1 or k != 1 or tool.count("tab-content active") != 1:
        raise SystemExit(f"{slug}: could not select {tab} ({n}, {k})")
    if any(key == "O" for key, _ in items):
        tool = re.sub(r"<details(?=[ >])", "<details open", tool, count=1)
    return (top + '</head>\n<body class="page-body">\n    <main class="home-main max-w-7xl mx-auto px-4 py-8">\n        '
            + tool + "\n    </main>\n</body>\n</html>\n")


def write(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def main():
    qr = load("seo-qr-landing.txt")
    for slug, items in qr.items():
        write(PAGES / f"{slug}.html", landing(slug, items))
    everything = {**load("seo-content.txt"), **qr}
    done = {s: apply(s, i, (PAGES / f"{s}.html").read_text(encoding="utf-8")) for s, i in everything.items()}
    for slug, text in done.items():
        write(PAGES / f"{slug}.html", text)
    print(f"{len(done)} pages updated")
    import build_tool_hubs
    build_tool_hubs.main()


if __name__ == "__main__":
    main()
