#!/usr/bin/env python3
"""Export a single-file HTML deck to a 16:9 PDF with headless Chrome and verify the result.

Headless Chrome in offline or restricted networks can hang on external font
requests, so the export renders a temporary copy with the stylesheet downloaded
and embedded. If the fonts cannot be downloaded, it removes the font links
instead and says so, because the PDF then uses fallback fonts.

Verifies with pdfinfo: page count equals the number of slides, and every page
is 16:9. Exits 1 if either check fails. Scratch files live in a temp directory
and are deleted afterwards.

Usage:
  export_pdf.py deck_external.html deck.pdf [--preview-pages 1,2] [--timeout 40]
"""

import argparse
import base64
import html as html_mod
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request

SLIDE_RE = re.compile(r'<section\b[^>]*\bclass="[^"]*\bslide\b', re.I)
EXTERNAL_LINK_RE = re.compile(r'<link\b[^>]*\bhref="https?://[^"]*"[^>]*>\s*', re.I)
FONT_CSS_LINK_RE = re.compile(r'<link\b[^>]*\bhref="(https://fonts\.googleapis\.com/css[^"]*)"[^>]*>', re.I)
FONT_FACE_RE = re.compile(r"(?:/\*\s*([\w-]+)\s*\*/\s*)?(@font-face\s*\{[^}]*\})")
FONT_URL_RE = re.compile(r"url\((https://fonts\.gstatic\.com/[^)]+)\)")
# A browser user agent makes the font stylesheet return woff2 files.
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=15) as response:
        return response.read()


def embed_web_fonts(source: str) -> str:
    """Return source with web font stylesheets replaced by embedded Latin @font-face rules."""
    links = FONT_CSS_LINK_RE.findall(source)
    if not links:
        return EXTERNAL_LINK_RE.sub("", source)
    cache: dict[str, str] = {}

    def embed(match: re.Match) -> str:
        url = match.group(1)
        if url not in cache:
            cache[url] = "data:font/woff2;base64," + base64.b64encode(fetch(url)).decode("ascii")
        return f"url({cache[url]})"

    rules = []
    for link in links:
        css = fetch(link.replace("&amp;", "&")).decode("utf-8")
        faces = FONT_FACE_RE.findall(css)
        latin = [rule for subset, rule in faces if subset == "latin"]
        rules += [FONT_URL_RE.sub(embed, rule) for rule in (latin or [rule for _, rule in faces])]
    if not rules:
        raise ValueError("no @font-face rules found in the web font stylesheet")
    without_links = EXTERNAL_LINK_RE.sub("", source)
    return without_links.replace("</head>", "<style>\n" + "\n".join(rules) + "\n</style>\n</head>", 1)


def run_chrome(chrome: str, html_path: pathlib.Path, pdf_path: pathlib.Path, profile: pathlib.Path, timeout: int) -> bool:
    cmd = [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
           f"--user-data-dir={profile}", f"--print-to-pdf={pdf_path}",
           "--no-pdf-header-footer", "--print-to-pdf-no-header", html_path.as_uri()]
    try:
        subprocess.run(cmd, timeout=timeout, capture_output=True, check=False)
    except subprocess.TimeoutExpired:
        return False
    return pdf_path.exists() and pdf_path.stat().st_size > 0


def check_deck_integrity(source: str, slide_count: int) -> None:
    """Fail on broken presenter notes or jump links; warn on dense slides or small text."""
    errors: list[str] = []
    for req_id in ("notes-drawer", "notes-slide-num", "notes-body"):
        if f'id="{req_id}"' not in source:
            errors.append(f'missing required element id="{req_id}"')

    notes_m = re.search(r'<script[^>]*id="speaker-notes"[^>]*>(.*?)</script>', source, re.S)
    if not notes_m:
        errors.append('missing <script type="application/json" id="speaker-notes">')
    else:
        try:
            notes = json.loads(notes_m.group(1))
            if not isinstance(notes, list) or len(notes) != slide_count:
                errors.append(f"speaker-notes count ({len(notes) if isinstance(notes, list) else 'not a list'}) != {slide_count} slides")
        except json.JSONDecodeError as err:
            errors.append(f"speaker-notes JSON invalid: {err}")

    sections = re.findall(r'<section\b[^>]*data-screen-label="([^"]+)"[^>]*>(.*?)</section>', source, re.S)
    labels = [lbl for lbl, _ in sections]
    if len(labels) != len(set(labels)):
        dups = sorted({x for x in labels if labels.count(x) > 1})
        errors.append(f"duplicate data-screen-label(s): {', '.join(dups)}")

    label_set = set(labels)
    for target in re.findall(r'data-jump-label="([^"]+)"', source):
        if target not in label_set:
            errors.append(f'unresolved data-jump-label="{target}"')

    if errors:
        sys.exit("FAIL (deck integrity): " + "; ".join(errors))

    warnings: list[str] = []
    for lbl, body in sections:
        if "appendix" in lbl.lower():
            continue
        body_nf = re.sub(r'<div class="slide-footer">.*?</div>', "", body, flags=re.S)
        svgs = re.findall(r"<svg\b.*?</svg>", body_nf, re.S)
        for svg in svgs:
            svg_fs = [float(x) for x in re.findall(r'font-size="([\d.]+)"', svg)]
            if svg_fs and min(svg_fs) < 15:
                warnings.append(f"{lbl}: SVG font-size {min(svg_fs):g}px (<15px)")
        nosvg = re.sub(r"<svg\b.*?</svg>", "", body_nf, flags=re.S)
        nosvg = re.sub(r"<img\b[^>]*>", "", nosvg)
        html_fs = [float(x) for x in re.findall(r"font-size:\s*([\d.]+)px", nosvg)]
        if html_fs and min(html_fs) < 20:
            warnings.append(f"{lbl}: inline font-size {min(html_fs):g}px (<20px)")
        words = len(html_mod.unescape(re.sub(r"<[^>]+>", " ", nosvg)).split())
        limit = 85 if "<table" in nosvg else 65
        if words > limit:
            warnings.append(f"{lbl}: {words} words (target <={limit})")

    for w in warnings:
        print(f"WARNING (readability): {w}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("src", type=pathlib.Path)
    parser.add_argument("pdf", type=pathlib.Path)
    parser.add_argument("--timeout", type=int, default=40, help="Seconds allowed for Chrome")
    parser.add_argument("--preview-pages", default="", help="Comma-separated pages to render as PNG next to the PDF")
    args = parser.parse_args()

    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    for tool, path in (("google-chrome", chrome), ("pdfinfo", shutil.which("pdfinfo"))):
        if not path:
            sys.exit(f"{tool} not found on PATH")

    source = args.src.read_text(encoding="utf-8")
    slide_count = len(SLIDE_RE.findall(source))
    if not slide_count:
        sys.exit(f'No <section class="slide"> elements found in {args.src}')
    if "@media print" not in source:
        sys.exit("The deck has no @media print block. Copy it from assets/deck_template.html first.")
    check_deck_integrity(source, slide_count)

    size_mib = args.src.stat().st_size / 2**20
    if size_mib > 2.5:
        print(f"WARNING: {args.src.name} is {size_mib:.1f} MiB (recommended max 2.5 MiB for fast single-file sharing). Compress its images.")

    out = args.pdf.resolve()
    with tempfile.TemporaryDirectory(prefix="customer-preso-pdf-") as tmp:
        tmp_dir = pathlib.Path(tmp)
        tmp_pdf = tmp_dir / "deck.pdf"
        render_copy = tmp_dir / "deck.html"
        try:
            render_copy.write_text(embed_web_fonts(source), encoding="utf-8")
            fonts = "web fonts"
        except Exception as err:  # network or parsing failure: still produce a PDF, and say what changed
            render_copy.write_text(EXTERNAL_LINK_RE.sub("", source), encoding="utf-8")
            fonts = f"FALLBACK fonts (could not download web fonts: {err})"
        if not run_chrome(chrome, render_copy, tmp_pdf, tmp_dir / "profile", args.timeout):
            sys.exit(f"FAIL: Chrome did not produce a PDF within {args.timeout}s.")
        shutil.copyfile(tmp_pdf, out)

    info = subprocess.run(["pdfinfo", str(out)], capture_output=True, text=True, check=True).stdout
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
    size = re.search(r"^Page size:\s+([\d.]+) x ([\d.]+)", info, re.M)
    width, height = float(size.group(1)), float(size.group(2))
    print(f"{out}: {pages} pages, {width:g} x {height:g} pts, rendered with {fonts}")

    problems = []
    if pages != slide_count:
        problems.append(f"page count {pages} does not match {slide_count} slides (a slide is overflowing or clipped)")
    if abs(width / height - 16 / 9) > 0.01:
        problems.append(f"page size is not 16:9 ({width:g} x {height:g})")
    if problems:
        sys.exit("FAIL: " + "; ".join(problems))

    if args.preview_pages:
        if not shutil.which("pdftoppm"):
            sys.exit("pdftoppm not found on PATH, so no previews were rendered")
        for page in [p.strip() for p in args.preview_pages.split(",") if p.strip()]:
            prefix = out.with_name(f"{out.stem}_p{page}")
            subprocess.run(["pdftoppm", "-png", "-singlefile", "-f", page, "-l", page,
                            "-scale-to-x", "1280", "-scale-to-y", "720", str(out), str(prefix)], check=True)
            print(f"Preview: {prefix}.png")
    print("PASS: page count and 16:9 size verified. Look at the previews before sending.")


if __name__ == "__main__":
    main()
