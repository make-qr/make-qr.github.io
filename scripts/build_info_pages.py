"""Build the Privacy, About and Contact pages. Edit the text here, then run:
    python scripts/build_info_pages.py
Update UPDATED whenever the privacy text changes.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EMAIL = "creatorqrcode01@gmail.com"
UPDATED = "24 December 2026"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

PRIVACY = f"""
<p>Last updated: {UPDATED}</p>
<p>This policy explains what happens to your information when you use creatorqrcode.com. The site is run by Creator QR Code. For any privacy question, write to {MAIL}.</p>

<h2>What you type and the files you choose</h2>
<p>The QR code, image, PDF, text and calculator tools work inside your browser. We do not receive the text you type, the files you choose or the QR codes you make. There are no accounts on this site.</p>
<p>The camera and microphone tests, and the QR scanner, use your camera or microphone only after you allow it in your browser. The picture and sound are handled on your device and are not sent to us.</p>

<h2>Tools that ask an outside service</h2>
<p>A few tools cannot work without another service. When you use them, that service receives your IP address and the item listed here:</p>
<ul>
<li><strong>What Is My IP</strong> asks ipify for your public IP address when the page opens.</li>
<li><strong>HTTP Status Code Checker</strong> sends the web address you enter to AllOrigins.</li>
<li><strong>Domain Age Checker</strong> sends the domain name you enter to a public WHOIS service at who-dat.as93.net.</li>
<li><strong>YouTube tools</strong> send the video or channel you enter to YouTube, which belongs to Google.</li>
</ul>

<h2>Advertising and analytics</h2>
<p>We use Google AdSense to show ads and Google Analytics to count visits and see which pages are used. Both load when you open most pages. Google may set cookies or use similar technology, and it receives data such as your IP address, browser, device type and the page you are on.</p>
<p>Google and other ad companies may use cookies to show ads based on your earlier visits to this site and to other sites. You can control this:</p>
<ul>
<li>Turn off personalised ads in <a href="https://myadcenter.google.com/" rel="noopener">Google My Ad Center</a>.</li>
<li>Install the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out add-on</a>.</li>
<li>Block or delete cookies in your browser settings. The tools still work without them.</li>
</ul>
<p>Google explains its own use of this data in <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from sites that use its services</a>.</p>

<h2>Hosting, code and fonts</h2>
<p>The site is hosted on GitHub Pages and delivered through Cloudflare. Some pages also load code or fonts from cdnjs, jsDelivr and Google Fonts. As with any website, these companies receive your IP address and browser details when your browser asks them for a file.</p>

<h2>What is saved on your device</h2>
<p>We save a few settings in your browser so the site remembers them: light or dark theme, keyboard test, clock, timer and scientific calculator settings, a count of your visits so we do not show the install reminder too often, and a YouTube API key if you choose to save one. The site also keeps copies of its own files so pages open faster. None of this is sent to us. You can remove it by clearing the data for this site in your browser.</p>

<h2>When you email us</h2>
<p>We receive your email address and whatever you write. We use it to answer you. Our mailbox is provided by Gmail. You can ask us to delete your messages at any time.</p>

<h2>Your choices and rights</h2>
<p>Depending on where you live, you may have the right to see, correct or delete personal data, or to object to its use. Write to {MAIL}. We cannot look up a visitor by name, because the site has no accounts, so most requests will concern emails you sent us. For data held by Google, use the Google links above.</p>

<h2>Changes</h2>
<p>If the site starts using a new service, we will update this page and the date at the top.</p>
"""

ABOUT = f"""
<p>Creator QR Code is a free website for making QR codes and doing small everyday jobs with images, PDFs, text and numbers.</p>

<h2>What you can do here</h2>
<ul>
<li>Make a <a href="/">QR code</a> for a link, text, email, SMS, <a href="wifi-qr-code-generator.html">Wi-Fi network</a> or <a href="vcard-qr-code-generator.html">contact card</a>, and <a href="qr-code-with-logo.html">add your logo</a>.</li>
<li><a href="scan-qr.html">Scan a QR code</a> with your camera or from a screenshot.</li>
<li>Work with images and PDFs, for example <a href="compress-jpg.html">compress a JPG</a> or <a href="merge-pdf.html">merge PDF files</a>.</li>
<li>Use <a href="../calculators/">calculators</a> and <a href="test-tools/">device tests</a>.</li>
<li>Read practical <a href="../blog/">guides</a>.</li>
</ul>

<h2>How the QR codes work</h2>
<p>The QR codes are static. Your link or text is stored in the pattern itself, so a code does not expire and does not pass through our site when someone scans it. It also means you cannot change the content after printing. If a code points to a web page, it works for as long as that page exists.</p>

<h2>Your files</h2>
<p>Image and PDF tools work inside your browser, so your files are not uploaded to us. A few lookup tools need an outside service. The <a href="privacy-policy.html">privacy policy</a> lists them.</p>

<h2>How the site is paid for</h2>
<p>The tools are free and need no account. The site shows ads through Google AdSense.</p>

<h2>Tell us about a problem</h2>
<p>If a tool gives a wrong result, write to {MAIL} or see the <a href="contact.html">contact page</a>.</p>
"""

CONTACT = f"""
<p>Write to us at {MAIL}.</p>

<h2>Reporting a problem with a tool</h2>
<p>These details help us find the cause:</p>
<ul>
<li>The address of the page.</li>
<li>What you did, what you expected and what happened.</li>
<li>Your device and browser, for example iPhone with Safari.</li>
<li>A screenshot, if you can share one.</li>
</ul>
<p>Please do not send passwords, Wi-Fi passwords or private documents.</p>

<h2>Before you write</h2>
<ul>
<li><strong>Lost a QR code?</strong> We cannot send it again, because we never receive the codes you make. Enter the same content to create a new one.</li>
<li><strong>Want to change a printed code?</strong> The content is fixed in the pattern, so you need to make and print a new code.</li>
<li><strong>Privacy question?</strong> Read the <a href="privacy-policy.html">privacy policy</a> first, then email us if something is missing.</li>
</ul>
"""

PAGES = [
    ("privacy-policy", "Privacy Policy",
     "What Creator QR Code collects, which outside services it uses, what is saved on your device, and how to control ads and analytics.", PRIVACY),
    ("about", "About Creator QR Code",
     "Creator QR Code is a free site for QR codes, image and PDF tools, calculators and device tests. See how it works and how it is paid for.", ABOUT),
    ("contact", "Contact Us",
     "Email Creator QR Code to report a problem with a tool, ask a question or make a privacy request.", CONTACT),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="author" content="Creator QR Code">
    <link rel="canonical" href="https://creatorqrcode.com/pages/{slug}.html">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="https://creatorqrcode.com/pages/{slug}.html">
    <meta property="og:site_name" content="Creator QR Code">
    <meta property="og:image" content="https://creatorqrcode.com/assets/images/og-creator-qr-code.png">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" href="../assets/images/app-icon.svg" type="image/svg+xml">
    <link href="../assets/css/tailwind.min.css" rel="stylesheet">
    <link href="../assets/css/style.css?v=20261224-8" rel="stylesheet">
    <link href="../assets/css/site-header.css?v=20261224-8" rel="stylesheet">
    <script src="../assets/js/template-loader.js?v=20261224-8" defer></script>
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-257SVV94KB"></script>
    <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-257SVV94KB');
    </script>
</head>
<body class="page-body">
<main class="max-w-4xl mx-auto px-4 py-8">
<div class="text-center">
  <h1 class="text-3xl md:text-4xl font-bold text-gray-900">{h1}</h1>
</div>
<section class="tool-guide">
{body}
</section>
</main>
</body>
</html>
"""

for slug, h1, desc, body in PAGES:
    title = h1 if "Creator QR Code" in h1 else f"{h1} | Creator QR Code"
    page = TEMPLATE.format(slug=slug, h1=escape(h1), title=escape(title), desc=escape(desc), body=body.strip())
    (ROOT / "pages" / f"{slug}.html").write_text(page, encoding="utf-8", newline="\n")
print(len(PAGES), "pages written")
