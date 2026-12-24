#!/usr/bin/env python3
"""Write the menu into assets/shared/header.html. Edit GROUPS, then run this file.

Phones and wide screens share this one list. The first link of a group is its overview page.
"""
import html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P, C, T, B = "pages/", "calculators/", "pages/test-tools/", "blog/"
GROUPS = [
    ("QR Codes", [("", "QR code generator"), (P + "wifi-qr-code-generator.html", "WiFi QR code"), (P + "vcard-qr-code-generator.html", "vCard QR code"),
                  (P + "qr-code-with-logo.html", "QR code with logo"), (P + "scan-qr.html", "Scan a QR code")]),
    ("Image", [(P + "image-tools.html", "All image tools"), (P + "compress-jpg.html", "Compress JPG"), (P + "compress-png.html", "Compress PNG"),
               (P + "image-resizer.html", "Resize image"), (P + "image-cropper.html", "Crop image"), (P + "convert-to-webp.html", "Convert to WebP"),
               (P + "webp-to-jpg.html", "WebP to JPG"), (P + "webp-to-png.html", "WebP to PNG"), (P + "png-to-jpg.html", "PNG to JPG"), (P + "jpg-to-png.html", "JPG to PNG")]),
    ("PDF", [(P + "pdf-tools.html", "All PDF tools"), (P + "merge-pdf.html", "Merge PDF"), (P + "split-pdf.html", "Split PDF"), (P + "organize-pdf.html", "Organize PDF"),
             (P + "rotate-pdf.html", "Rotate PDF"), (P + "delete-pdf-pages.html", "Delete PDF pages"), (P + "extract-pdf-pages.html", "Extract PDF pages")]),
    ("YouTube", [(P + "youtube-tools.html", "All YouTube tools"), (P + "youtube-thumbnail-downloader.html", "Thumbnail downloader"), (P + "youtube-title-checker.html", "Title length checker"),
                 (P + "youtube-tag-generator.html", "Tag generator"), (P + "youtube-hashtag-generator.html", "Hashtag generator"), (P + "youtube-channel-id.html", "Channel ID finder")]),
    ("Text & Web", [(P + "web-text-tools.html", "All text and web tools"), (P + "word-counter.html", "Word counter"), (P + "what-is-my-ip.html", "What is my IP"),
                    (P + "json-to-csv.html", "JSON to CSV"), (P + "meta-tag-generator.html", "Meta tag generator"), (P + "domain-age-checker.html", "Domain age checker"), (P + "uuid-generator.html", "UUID generator")]),
    ("Calculators", [(C, "All calculators"), (C + "scientific-calculator.html", "Scientific"), (C + "percentage-calculator.html", "Percentage"), (C + "mortgage-calculator.html", "Mortgage"),
                     (C + "loan-calculator.html", "Loan"), (C + "bmi-calculator.html", "BMI"), (C + "age-calculator.html", "Age")]),
    ("Device Tests", [(T, "All device tests"), (P + "test-keyboard/", "Keyboard test"), (T + "microphone-test.html", "Microphone test"), (T + "webcam-test.html", "Webcam test"),
                      (T + "speaker-test.html", "Speaker test"), (T + "mouse-test.html", "Mouse test"), (T + "dead-pixel-test.html", "Dead pixel test"), (T + "controller-tester.html", "Controller test")]),
    ("Guides", [(B, "All guides"), (B + "how-to-create-wifi-qr-code.html", "Create a WiFi QR code"), (B + "static-vs-dynamic-qr-codes.html", "Static vs dynamic QR codes"),
                (B + "png-vs-jpg-vs-webp.html", "PNG vs JPG vs WebP"), (B + "merge-pdf-without-signup.html", "Merge PDF files")]),
]
LINE = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
CHEVRON = f'<svg viewBox="0 0 24 24" {LINE}><path d="M6 9l6 6 6-6"/></svg>'


def href(path):
    return "{{ROOT_PATH}}" + path if path else "{{HOME_HREF}}"


def main():
    groups = []
    for i, (name, links) in enumerate(GROUPS, 1):
        items = "\n".join(f'                    <li{" class=" + chr(34) + "sh-all" + chr(34) if n == 0 else ""}><a href="{href(u)}">{html.escape(t)}</a></li>' for n, (u, t) in enumerate(links))
        groups.append(f"""            <li class="sh-group">
                <button type="button" aria-expanded="false" aria-controls="sh-panel-{i}">{html.escape(name)} {CHEVRON}</button>
                <div class="sh-panel" id="sh-panel-{i}"><ul>
{items}
                </ul></div>
            </li>""")
    for _, links in GROUPS:
        for u, _t in links:
            if u and not (ROOT / (u + "index.html" if u.endswith("/") else u)).exists():
                raise SystemExit(f"menu link has no page: {u}")
    menu = f"""<header class="sh">
    <div class="sh-bar">
        <a class="sh-logo" href="{{{{HOME_HREF}}}}">
            <svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><rect x="4" y="4" width="10" height="10" rx="2"/><rect x="18" y="4" width="10" height="10" rx="2"/><rect x="4" y="18" width="10" height="10" rx="2"/><rect x="18" y="18" width="4" height="4"/><rect x="24" y="18" width="4" height="4"/><rect x="18" y="24" width="4" height="4"/><rect x="24" y="24" width="4" height="4"/></svg>
            <span>Creator QR Code</span>
        </a>
        <button type="button" class="sh-icon" data-theme-toggle aria-label="Use dark mode">
            <svg class="sh-moon" viewBox="0 0 24 24" {LINE}><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>
            <svg class="sh-sun" viewBox="0 0 24 24" {LINE}><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
        </button>
        <button type="button" class="sh-icon sh-menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="sh-nav">
            <svg class="sh-open" viewBox="0 0 24 24" {LINE}><path d="M4 7h16M4 12h16M4 17h16"/></svg>
            <svg class="sh-close" viewBox="0 0 24 24" {LINE}><path d="M6 6l12 12M18 6L6 18"/></svg>
        </button>
        <nav class="sh-nav" id="sh-nav" aria-label="Main">
            <div class="sh-quick"><a href="{{{{HOME_HREF}}}}">Create QR code</a><a href="{{{{ROOT_PATH}}}}pages/scan-qr.html">Scan QR code</a></div>
            <div class="sh-app">
                <button type="button" data-install-app title="Install app"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 11l5 5 5-5M5 20h14"/></svg><span>Install app</span></button>
                <button type="button" data-add-favorite title="Add to favorites"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.5l2.6 5.3 5.9.9-4.2 4.1 1 5.8-5.3-2.8-5.3 2.8 1-5.8L3.5 9.7l5.9-.9z"/></svg><span>Add to favorites</span></button>
            </div>
            <ul class="sh-list">
{chr(10).join(groups)}
            </ul>
        </nav>
    </div>
</header>
"""
    path = ROOT / "assets/shared/header.html"
    text = path.read_text(encoding="utf-8")
    i = text.index("<body")
    i = text.index(">", i) + 1
    path.write_text(text[:i] + "\n" + menu, encoding="utf-8", newline="\n")
    print(sum(len(l) for _, l in GROUPS), "menu links written")


if __name__ == "__main__":
    main()
