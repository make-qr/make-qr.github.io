#!/usr/bin/env python3
"""Build the tool group pages and keep internal links in step.

The groups come from the "All tools" lists in index.html, so add a new tool there
first, then place it in a section below. apply_seo_content.py runs this at the end.
Safe to run again.
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES, BLOG = ROOT / "pages", ROOT / "blog"
BASE = "https://creatorqrcode.com/"
VERSION = "20261224-8"

HUBS = {
    "pdf-tools": {
        "home": "PDF tools", "name": "PDF Tools", "title": "Free Online PDF Tools",
        "desc": "Merge, split, rotate and reorder PDF files, or remove and extract pages. Six free tools that work in your browser with no upload.",
        "lead": "Six tools for joining, cutting and reordering PDF files. Your documents stay on your device.",
        "sections": [
            ("Join or divide files", ["merge-pdf", "split-pdf"]),
            ("Change the pages in one file", ["organize-pdf", "rotate-pdf", "delete-pdf-pages", "extract-pdf-pages"]),
        ],
        "guide": """
<h2>Which PDF tool do you need?</h2>
<ul>
<li><strong>Several files into one:</strong> use <a href="merge-pdf.html">Merge PDF</a>.</li>
<li><strong>One file into several:</strong> use <a href="split-pdf.html">Split PDF</a>.</li>
<li><strong>Keep only a few pages:</strong> <a href="extract-pdf-pages.html">extract those pages</a> into a new file.</li>
<li><strong>Drop a few pages:</strong> <a href="delete-pdf-pages.html">delete them</a> and keep the rest.</li>
<li><strong>Pages in the wrong order:</strong> move them with <a href="organize-pdf.html">Organize PDF</a>. If they are only sideways, <a href="rotate-pdf.html">rotate them</a>.</li>
</ul>
<h2>Working with large files</h2>
<p>The work happens on your device, so a long scanned document depends on its memory. If the page becomes slow, close other tabs or split the file first and work on the parts. Keep the original until you have checked the new file.</p>""",
        "guides": ["merge-pdf-without-signup", "how-to-split-pdf", "reorder-pdf-pages", "how-to-rotate-pdf-pages", "delete-pdf-pages-without-acrobat", "extract-pdf-pages"],
    },
    "image-tools": {
        "home": "Image tools", "name": "Image Tools", "title": "Free Online Image Tools",
        "desc": "Compress, resize, crop, rotate and convert JPG, PNG, WebP, GIF, BMP and ICO images. 24 free tools that keep your files on your device.",
        "lead": "Compress, convert, resize and edit pictures in your browser. Your images are not uploaded.",
        "sections": [
            ("Make the file smaller", ["compress-jpg", "compress-png", "convert-to-webp"]),
            ("Resize, crop and turn", ["image-resizer", "image-cropper", "image-enlarger", "rotate-image", "flip-image"]),
            ("Convert to JPG or PNG", ["png-to-jpg", "webp-to-jpg", "jpg-converter", "jpg-to-png", "webp-to-png"]),
            ("Convert to GIF, BMP and other formats", ["image-converter", "png-to-gif", "jpg-to-gif", "png-to-bmp", "jpg-to-bmp"]),
            ("Icons and favicons", ["png-to-ico", "jpg-to-ico", "ico-converter", "ico-to-png"]),
            ("Base64", ["image-to-base64", "base64-to-image"]),
        ],
        "guide": """
<h2>How to choose an image tool</h2>
<ul>
<li><strong>A photo is too big to send:</strong> <a href="image-resizer.html">reduce its width and height</a> first, then <a href="compress-jpg.html">compress the JPG</a>.</li>
<li><strong>A screenshot or logo is too big:</strong> <a href="convert-to-webp.html">convert it to WebP</a>. Re-saving a PNG often saves little.</li>
<li><strong>A program will not open a WebP file:</strong> <a href="webp-to-jpg.html">convert it to JPG</a>, or <a href="webp-to-png.html">to PNG</a> if it has a transparent background.</li>
<li><strong>You need a website icon:</strong> <a href="image-cropper.html">crop to a square</a>, then <a href="png-to-ico.html">make an ICO file</a>.</li>
</ul>
<h2>Two things that cannot be undone</h2>
<p>JPG has no transparency, so clear areas become white. Detail lost in a small or heavily compressed picture does not come back when you enlarge it or save it as PNG. Keep the original file and export copies from it.</p>""",
        "guides": ["png-vs-jpg-vs-webp", "compress-jpg-without-ruining-quality", "convert-images-to-webp"],
    },
    "youtube-tools": {
        "home": "YouTube tools", "name": "YouTube Tools", "title": "Free YouTube Tools",
        "desc": "26 free YouTube tools for titles, tags, hashtags, thumbnails, links and channel data. 13 work at once and 13 need your own free API key.",
        "lead": "Prepare a video, save a thumbnail, build a link or check channel data. Half of the tools work at once. The others need your own free API key.",
        "sections": [
            ("Titles and descriptions", ["youtube-title-generator", "youtube-title-checker", "youtube-video-title-capitalizer", "youtube-title-extractor", "youtube-description-generator"]),
            ("Tags and hashtags", ["youtube-tag-generator", "youtube-hashtag-generator", "youtube-hashtag-extractor"]),
            ("Thumbnails, links and earnings", ["youtube-thumbnail-downloader", "youtube-embed-code-generator", "youtube-timestamp-link-generator", "youtube-subscribe-link-generator", "youtube-money-calculator"]),
            ("Channel data (API key)", ["youtube-channel-id", "youtube-channel-search", "youtube-channel-statistics", "youtube-channel-age-checker", "youtube-video-count-checker", "youtube-channel-logo-downloader", "youtube-channel-banner-downloader"]),
            ("Video data (API key)", ["youtube-video-statistics", "youtube-views-ratio-calculator", "youtube-tag-extractor", "youtube-description-extractor", "youtube-region-restriction-checker", "youtube-comment-picker"]),
        ],
        "guide": """
<h2>Why some tools ask for an API key</h2>
<p>YouTube gives live channel and video data only to requests that carry a key. You can create a YouTube Data API v3 key in Google Cloud Console and paste it into the tool. If you save it, the key stays in your browser. The <a href="youtube-channel-id.html">channel ID finder</a> can also read an ID that is already in the link without a key.</p>
<h2>Preparing a new video</h2>
<ol>
<li>Start with a pattern from the <a href="youtube-title-generator.html">title generator</a>, rewrite it for your video and <a href="youtube-title-checker.html">check its length</a>.</li>
<li>Build the <a href="youtube-description-generator.html">description</a> and add a few <a href="youtube-hashtag-generator.html">hashtags</a>.</li>
<li>After you publish, make a <a href="youtube-timestamp-link-generator.html">link to an exact moment</a> or an <a href="youtube-embed-code-generator.html">embed code</a> for your website.</li>
</ol>
<p>To put a video link on a poster or packaging, turn it into a <a href="/">QR code</a>.</p>""",
        "guides": [],
    },
    "web-text-tools": {
        "home": "Text, web &amp; utilities", "name": "Text, Web & Utilities", "title": "Free Text, Web and Utility Tools",
        "desc": "Count words, convert CSV and JSON, encode Base64, create meta tags, check a domain or see your IP address. 19 free browser tools.",
        "lead": "Small jobs for writing, websites and data, from counting words to checking your IP address.",
        "sections": [
            ("Write and format text", ["word-counter", "lorem-ipsum-generator", "text-to-hashtags"]),
            ("Set up a website", ["meta-tag-generator", "robots-txt-generator", "privacy-policy-generator", "terms-and-condition-generator"]),
            ("Check a website", ["domain-age-checker", "http-status-code-checker"]),
            ("Your device and connection", ["what-is-my-ip", "what-is-my-browser", "what-is-my-user-agent", "what-is-my-screen-resolution"]),
            ("Data and encoding", ["json-to-csv", "csv-to-json", "base64-encode", "base64-decode", "md5-generator", "uuid-generator"]),
        ],
        "guide": """
<h2>What stays in your browser</h2>
<p>Text, data and encoding tools work on your device. Three tools need an outside service: <a href="what-is-my-ip.html">What Is My IP</a>, the <a href="domain-age-checker.html">domain age checker</a> and the <a href="http-status-code-checker.html">HTTP status checker</a>. The <a href="privacy-policy.html">privacy policy</a> says what each one receives.</p>
<h2>Launching a small website</h2>
<ol>
<li>Write the title and description with the <a href="meta-tag-generator.html">meta tag generator</a>.</li>
<li>Create a <a href="robots-txt-generator.html">robots.txt file</a> that points to your sitemap.</li>
<li>Start your legal pages from the <a href="privacy-policy-generator.html">privacy policy</a> and <a href="terms-and-condition-generator.html">terms</a> templates, then adapt them to what your site does.</li>
<li>Make a <a href="png-to-ico.html">favicon</a> and <a href="compress-jpg.html">compress your photos</a> before you upload them.</li>
</ol>
<h2>Asking for technical help</h2>
<p>Send the results of <a href="what-is-my-browser.html">What Is My Browser</a> and <a href="what-is-my-screen-resolution.html">What Is My Screen Resolution</a> with your message. They answer the first questions a support team usually asks.</p>""",
        "guides": [],
    },
}

# One line for tools that have no copy in seo-content.txt, or need a shorter one.
CARD = {
    "merge-pdf": "Join PDF files and images into one document, in the order you choose.",
    "split-pdf": "Cut one PDF into separate files by page or range.",
    "organize-pdf": "Move the pages of a PDF into a new order.",
    "rotate-pdf": "Turn sideways or upside-down pages the right way up.",
    "delete-pdf-pages": "Remove the pages you do not need and keep the rest.",
    "extract-pdf-pages": "Save only the pages you choose as a new PDF.",
    "convert-to-webp": "Turn JPG and PNG images into smaller WebP files for the web.",
    "webp-to-png": "Convert WebP to PNG and keep the transparent background.",
    "http-status-code-checker": "See the response code a web address returns, such as 200, 301 or 404.",
    "youtube-channel-id": "Find the channel ID from a channel link, @handle or video link.",
}

# Related tools for pages that have no copy in seo-content.txt.
RELATED = {
    "merge-pdf": "split-pdf organize-pdf rotate-pdf",
    "split-pdf": "extract-pdf-pages delete-pdf-pages merge-pdf",
    "organize-pdf": "rotate-pdf delete-pdf-pages merge-pdf",
    "rotate-pdf": "organize-pdf merge-pdf rotate-image",
    "delete-pdf-pages": "extract-pdf-pages organize-pdf split-pdf",
    "extract-pdf-pages": "split-pdf delete-pdf-pages merge-pdf",
    "convert-to-webp": "webp-to-jpg webp-to-png compress-jpg image-resizer",
    "webp-to-png": "webp-to-jpg convert-to-webp compress-png",
    "http-status-code-checker": "domain-age-checker robots-txt-generator meta-tag-generator",
    "scan-qr": "wifi-qr-code-generator vcard-qr-code-generator qr-code-with-logo",
}

# Articles: tool button, guides to read next, and links inside the text.
QR, SC = "/", "/pages/scan-qr.html"
ARTICLES = {
    "how-to-create-wifi-qr-code": {"cta": "/pages/wifi-qr-code-generator.html", "more": ["best-qr-code-size-for-print", "static-vs-dynamic-qr-codes", "how-to-create-vcard-qr-code"],
        "text": [('<a href="/#qr-generator">Creator QR Code generator</a> and choose the <strong>WiFi</strong> type', '<a href="/pages/wifi-qr-code-generator.html">WiFi QR code generator</a>. The <strong>WiFi</strong> type is already selected'),
                 ("If you add a logo, use High", 'If you <a href="how-to-make-qr-code-with-logo.html">add a logo</a>, use High')]},
    "how-to-create-vcard-qr-code": {"cta": "/pages/vcard-qr-code-generator.html", "more": ["best-qr-code-size-for-print", "how-to-make-qr-code-with-logo", "static-vs-dynamic-qr-codes"],
        "text": [('Open the <a href="/">generator</a> and choose <strong>vCard</strong>.', 'Open the <a href="/pages/vcard-qr-code-generator.html">vCard QR code generator</a>.'),
                 ("Keep the code at least ~2×2 cm.", 'Keep the code at least ~2×2 cm. See the <a href="best-qr-code-size-for-print.html">print size guide</a>.')]},
    "how-to-make-qr-code-with-logo": {"cta": "/pages/qr-code-with-logo.html", "more": ["qr-code-color-mistakes", "best-qr-code-size-for-print", "how-to-create-vcard-qr-code"],
        "text": [('Open the <a href="/">generator</a> and enter', 'Open the <a href="/pages/qr-code-with-logo.html">QR code generator with logo</a> and enter'),
                 ("Keep dark modules on a light background even with brand colors.", 'Keep dark modules on a light background even with brand colors. These <a href="qr-code-color-mistakes.html">color mistakes</a> break scans.')]},
    "best-qr-code-size-for-print": {"more": ["how-to-create-vcard-qr-code", "how-to-create-wifi-qr-code", "qr-code-color-mistakes"],
        "text": [("<td>Business card</td>", '<td><a href="how-to-create-vcard-qr-code.html">Business card</a></td>'),
                 ("Generate at 512×512 or 1024×1024 PNG", 'Generate a <a href="/">QR code</a> at 512×512 or 1024×1024 PNG')]},
    "how-to-create-email-sms-qr-code": {"more": ["how-to-create-vcard-qr-code", "static-vs-dynamic-qr-codes", "best-qr-code-size-for-print"],
        "text": [("Both formats are static —", 'Both formats are <a href="static-vs-dynamic-qr-codes.html">static</a> —')]},
    "qr-code-color-mistakes": {"more": ["how-to-make-qr-code-with-logo", "best-qr-code-size-for-print", "how-to-scan-qr-code-on-pc"],
        "text": [("extreme shapes plus a huge logo.", 'extreme shapes plus a huge logo. See how to <a href="how-to-make-qr-code-with-logo.html">add a logo that still scans</a>.')]},
    "how-to-scan-qr-code-on-pc": {"more": ["qr-code-color-mistakes", "how-to-create-wifi-qr-code", "static-vs-dynamic-qr-codes"], "tool": (QR, "Free QR code generator")},
    "static-vs-dynamic-qr-codes": {"more": ["how-to-create-wifi-qr-code", "best-qr-code-size-for-print", "how-to-create-email-sms-qr-code"],
        "text": [("For packaging, signs, guest WiFi and business cards, choose", 'For packaging, signs, <a href="/pages/wifi-qr-code-generator.html">guest WiFi</a> and <a href="/pages/vcard-qr-code-generator.html">business cards</a>, choose')]},
    "png-vs-jpg-vs-webp": {"cta": "/pages/image-tools.html", "more": ["compress-jpg-without-ruining-quality", "convert-images-to-webp"], "tool": ("/pages/image-converter.html", "Image Converter")},
    "compress-jpg-without-ruining-quality": {"more": ["png-vs-jpg-vs-webp", "convert-images-to-webp"], "tool": ("/pages/image-resizer.html", "Image Resizer"),
        "text": [("see our WebP guide.", 'see our <a href="convert-images-to-webp.html">WebP guide</a>.')]},
    "convert-images-to-webp": {"more": ["png-vs-jpg-vs-webp", "compress-jpg-without-ruining-quality"], "tool": ("/pages/webp-to-jpg.html", "WebP to JPG")},
    "merge-pdf-without-signup": {"more": ["how-to-split-pdf", "reorder-pdf-pages", "how-to-rotate-pdf-pages"]},
    "how-to-split-pdf": {"more": ["extract-pdf-pages", "delete-pdf-pages-without-acrobat", "merge-pdf-without-signup"]},
    "extract-pdf-pages": {"more": ["how-to-split-pdf", "delete-pdf-pages-without-acrobat", "merge-pdf-without-signup"]},
    "delete-pdf-pages-without-acrobat": {"more": ["extract-pdf-pages", "reorder-pdf-pages", "how-to-split-pdf"]},
    "reorder-pdf-pages": {"more": ["merge-pdf-without-signup", "how-to-rotate-pdf-pages", "delete-pdf-pages-without-acrobat"]},
    "how-to-rotate-pdf-pages": {"more": ["reorder-pdf-pages", "merge-pdf-without-signup", "extract-pdf-pages"]},
    "how-to-test-microphone-in-browser": {"more": ["device-checks-before-meeting", "keyboard-test-checklist"]},
    "keyboard-test-checklist": {"more": ["device-checks-before-meeting", "how-to-test-microphone-in-browser"]},
    "device-checks-before-meeting": {"more": ["how-to-test-microphone-in-browser", "keyboard-test-checklist"]},
    "percentage-calculator-discounts-tips": {"more": ["loan-mortgage-payment-calculator", "scientific-calculator-deg-rad-tips", "bmi-calculator-meaning"]},
    "loan-mortgage-payment-calculator": {"more": ["percentage-calculator-discounts-tips", "scientific-calculator-deg-rad-tips"]},
    "bmi-calculator-meaning": {"more": ["percentage-calculator-discounts-tips", "scientific-calculator-deg-rad-tips"]},
    "scientific-calculator-deg-rad-tips": {"more": ["percentage-calculator-discounts-tips", "loan-mortgage-payment-calculator"]},
}
TOPIC = {"PDF": ("/pages/pdf-tools.html", "All PDF tools"), "Image": ("/pages/image-tools.html", "All image tools"),
         "Calculators": ("/calculators/", "All calculators"), "Device Test": ("/pages/test-tools/", "All device tests"),
         "QR Code": (QR, "Free QR code generator")}


def read(p):
    return p.read_text(encoding="utf-8")


def write(p, text):
    p.write_text(text, encoding="utf-8", newline="\n")


def esc(t):
    return html.escape(html.unescape(t))


def h1(path):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", read(path), re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", m[1])).split())


def home_groups():
    """Heading -> {slug: link text}, from the home page lists."""
    src = read(ROOT / "index.html")
    out = {}
    for block in src.split('<div class="home-tools-category">')[1:]:
        head = re.search(r"<h3>(?:<a [^>]*>)?(.*?)(?:</a>)?</h3>", block)[1]
        out[head] = dict(re.findall(r'href="pages/([\w-]+)\.html" class="home-tool-link">(.*?)</a>', block))
    return out


def descriptions():
    out, slug = {}, None
    for line in read(ROOT / "scripts/seo-content.txt").splitlines():
        if line.startswith("@"):
            slug = line[1:].strip()
        elif line.startswith("D: "):
            out[slug] = re.split(r"(?<=[.!?]) (?=[A-Z])", line[3:].strip())[0]
    return {**out, **CARD}


def crumbs_json(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]}


def dump(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + "</script>"


def crumbs_html(items, last):
    links = "".join(f'<li><a href="{u}">{esc(n)}</a></li>' for n, u in items)
    return f'<!-- crumbs --><nav class="breadcrumb" aria-label="Breadcrumb"><ol>{links}<li aria-current="page">{esc(last)}</li></ol></nav><!-- /crumbs -->'


def hub_page(slug, hub, names, desc):
    url = f"{BASE}pages/{slug}.html"
    tools = [s for _, group in hub["sections"] for s in group]
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": hub["title"], "description": hub["desc"], "inLanguage": "en",
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(tools), "itemListElement": [
             {"@type": "ListItem", "position": i, "name": html.unescape(names[s]), "url": f"{BASE}pages/{s}.html"} for i, s in enumerate(tools, 1)]}},
        crumbs_json([("Home", BASE), (hub["name"], url)])]}
    body = []
    for title, group in hub["sections"]:
        body.append(f'<h2 class="tool-hub-title">{esc(title)}</h2>\n<ul class="tool-hub-grid">')
        body += [f'<li><a href="{s}.html">{names[s]}</a><p>{esc(desc[s])}</p></li>' for s in group]
        body.append("</ul>")
    guide = hub["guide"].strip()
    if hub["guides"]:
        guide += "\n<h2>Guides</h2>\n<ul>\n" + "\n".join(f'<li><a href="/blog/{g}.html">{esc(h1(BLOG / (g + ".html")))}</a></li>' for g in hub["guides"]) + "\n</ul>"
    others = [(k, v["name"]) for k, v in HUBS.items() if k != slug]
    guide += "\n<h2>Other tools</h2>\n<ul>\n" + "\n".join(f'<li><a href="{k}.html">{esc(n)}</a></li>' for k, n in others)
    guide += '\n<li><a href="/">QR code generator</a></li>\n<li><a href="/calculators/">Calculators</a></li>\n<li><a href="/pages/test-tools/">Device tests</a></li>\n</ul>'
    title, d = esc(hub["title"]), esc(hub["desc"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4151519079019358" crossorigin="anonymous"></script>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | Creator QR Code</title>
    <meta name="description" content="{d}">
    <meta name="author" content="Creator QR Code">
    <link rel="canonical" href="{url}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{d}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{url}">
    <meta property="og:site_name" content="Creator QR Code">
    <meta property="og:image" content="{BASE}assets/images/og-creator-qr-code.png">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" href="../assets/images/app-icon.svg" type="image/svg+xml">
    <link href="../assets/css/tailwind.min.css" rel="stylesheet">
    <link href="../assets/css/style.css?v={VERSION}" rel="stylesheet">
    <link href="../assets/css/site-header.css?v=20261224-8" rel="stylesheet">
    <script src="../assets/js/template-loader.js?v={VERSION}" defer></script>
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-257SVV94KB"></script>
    <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-257SVV94KB');
    </script>
    {dump(data)}
</head>
<body class="page-body">
<main class="max-w-6xl mx-auto px-4 py-8">
{crumbs_html([("Home", "/")], hub["name"])}
<div class="text-center mb-8">
  <h1 class="text-3xl md:text-4xl font-bold text-gray-900 mb-3">{title}</h1>
  <p class="text-lg text-gray-600">{esc(hub["lead"])}</p>
</div>
{chr(10).join(body)}
<section class="tool-guide">
{guide}
</section>
</main>
</body>
</html>
"""


def link_tool(slug, hub_slug, hub):
    """Breadcrumb at the top of a tool page, on screen and in structured data."""
    path = PAGES / f"{slug}.html"
    text = re.sub(r"\n?<!-- crumbs -->.*?<!-- /crumbs -->", "", read(path), flags=re.S)
    text = re.sub(r"\n?[ \t]*<!-- crumbs-data -->.*?<!-- /crumbs-data -->", "", text, flags=re.S)
    url, hub_url, name = f"{BASE}pages/{slug}.html", f"{BASE}pages/{hub_slug}.html", h1(path)
    trail = crumbs_json([("Home", BASE), (hub["name"], hub_url), (name, url)])
    m = re.search(r'(<!-- seo:head -->.*?<script type="application/ld\+json">)(.*?)(</script>)', text, re.S)
    if m:
        data = json.loads(m[2])
        data["@graph"] = [trail if x["@type"] == "BreadcrumbList" else x for x in data["@graph"]]
        text = text[:m.start(2)] + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + text[m.end(2):]
    else:
        block = f'    <!-- crumbs-data -->{dump({"@context": "https://schema.org", **trail})}<!-- /crumbs-data -->\n'
        text = text.replace("</head>", block + "</head>", 1)
    text, n = re.subn(r"(<main\b[^>]*>)", lambda x: x[1] + "\n" + crumbs_html([("Home", "/"), (hub["name"], hub_slug + ".html")], name), text, count=1)
    text = re.sub(r"style\.css\?v=[\w-]+", "style.css?v=" + VERSION, text)
    if n != 1:
        raise SystemExit(f"{slug}: no <main>")
    write(path, text)


def related_tools(slug, targets):
    path = PAGES / f"{slug}.html"
    text = re.sub(r"\n?<!-- related -->.*?<!-- /related -->", "", read(path), flags=re.S)
    items = "".join(f'<li><a href="{t}.html">{esc(h1(PAGES / (t + ".html")))}</a></li>' for t in targets.split())
    block = f'<!-- related --><nav class="blog-more" aria-label="Related tools"><h2>Related tools</h2><ul>{items}</ul></nav><!-- /related -->'
    if text.count("</main>") != 1:
        raise SystemExit(f"{slug}: unexpected page structure")
    i = len(text[:text.index("</main>")].rstrip())
    write(path, text[:i] + "\n" + block + text[i:])


def link_article(slug, conf):
    path = BLOG / f"{slug}.html"
    text = read(path)
    topic = re.search(r'blog-kicker"><a href="\./">Guides</a> · (?:<a [^>]*>)?([^<]+)', text)[1]
    hub_url, hub_label = TOPIC[topic]
    text = re.sub(r'(blog-kicker"><a href="\./">Guides</a> · )(?:<a [^>]*>)?[^<]+(?:</a>)?', rf'\g<1><a href="{hub_url}">{topic}</a>', text)
    if "cta" in conf:
        text = re.sub(r'(class="blog-cta-btn" href=")[^"]*', rf'\g<1>{conf["cta"]}', text)
    for old, new in conf.get("text", []):
        if new in text:
            continue
        if text.count(old) != 1:
            raise SystemExit(f"{slug}: text changed, cannot place link: {old[:60]}")
        text = text.replace(old, new)
    links = [(f"{s}.html", h1(BLOG / f"{s}.html")) for s in conf["more"]]
    links += ([conf["tool"]] if "tool" in conf else []) + ([(hub_url, hub_label)] if conf.get("tool", ("",))[0] != hub_url else [])
    items = "\n".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in links)
    text, n = re.subn(r'(<nav class="blog-more".*?<ul>\n).*?(\n\s*</ul>)', lambda m: m[1] + items + m[2], text, flags=re.S)
    text = text.replace("/index.html\"", "/\"")
    if n != 1:
        raise SystemExit(f"{slug}: no guide list")
    write(path, text)


def main():
    groups, desc, total = home_groups(), descriptions(), 0
    for slug, hub in HUBS.items():
        names = groups[hub["home"]]
        listed = [s for _, g in hub["sections"] for s in g]
        if sorted(listed) != sorted(names):
            raise SystemExit(f"{slug}: does not match the home page: {set(listed) ^ set(names)}")
        write(PAGES / f"{slug}.html", hub_page(slug, hub, names, desc))
        for s in listed:
            link_tool(s, slug, hub)
        total += len(listed)
    for s, targets in RELATED.items():
        related_tools(s, targets)
    posts = {p.stem for p in BLOG.glob("*.html")} - {"index"}
    if posts != set(ARTICLES):
        raise SystemExit(f"articles without a link plan: {posts ^ set(ARTICLES)}")
    for s, conf in ARTICLES.items():
        link_article(s, conf)
    print(f"{len(HUBS)} group pages, {total} tools and {len(ARTICLES)} articles linked")


if __name__ == "__main__":
    main()
