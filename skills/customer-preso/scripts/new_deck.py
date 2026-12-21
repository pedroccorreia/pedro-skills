#!/usr/bin/env python3
"""Create a new single-file customer deck from assets/deck_template.html.

Fills the title, customer/host metadata, palette, optional co-brand lockup
(customer logo + host organisation logo), and presenter intro slide (photo or
initials monogram), so every deck starts from the same wired-up base.

Example:
  new_deck.py --customer "Acme" --host-org "Example Cloud" \
      --title "Agent Evaluation|in Production" --kicker "Technical deep-dive" \
      --customer-logo acme.svg --host-logo host.svg \
      --presenter-name "Alex Rivera" --presenter-role "Solutions Architect" \
      --brand-primary "#1D4ED8" --out /tmp/acme_deck.html

--brand-dark and --brand-accent derive from --brand-primary unless given.

"|" in --title becomes a line break. Run with --logo-mode colour first, look at
the title slide, and switch to gray or mono if the two logos clash.
"""

import argparse
import base64
import colorsys
import html
import json
import pathlib
import re
import struct
import sys

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
ASSETS = SKILL_DIR / "assets"
MIME = {".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp",
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}


def data_uri(data: bytes, suffix: str) -> str:
    mime = MIME.get(suffix.lower())
    if not mime:
        sys.exit(f"Unsupported image type {suffix!r}. Use SVG, PNG, WebP, or JPEG.")
    return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"


def aspect_ratio(path: pathlib.Path, data: bytes) -> float:
    """Return width / height of an SVG or PNG logo."""
    suffix = path.suffix.lower()
    if suffix == ".png" and data[:8] == b"\x89PNG\r\n\x1a\n":
        width, height = struct.unpack(">II", data[16:24])
        return width / height
    if suffix == ".svg":
        text = data.decode("utf-8", "replace")
        tag = re.search(r"<svg\b[^>]*>", text, re.S)
        if tag:
            view_box = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', tag.group(0))
            if view_box:
                return float(view_box.group(1)) / float(view_box.group(2))
            width = re.search(r'\bwidth="([\d.]+)', tag.group(0))
            height = re.search(r'\bheight="([\d.]+)', tag.group(0))
            if width and height:
                return float(width.group(1)) / float(height.group(1))
    sys.exit(f"Cannot read the size of {path}. Pass --customer-logo-ratio or --host-logo-ratio WIDTH/HEIGHT (for example 3.2).")


def derive(hex_colour: str, lightness: float, max_saturation: float) -> str:
    """Return hex_colour's hue at the given lightness, as #RRGGBB."""
    r, g, b = (int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    hue, _, saturation = colorsys.rgb_to_hls(r, g, b)
    rgb = colorsys.hls_to_rgb(hue, lightness, min(saturation, max_saturation))
    return "#" + "".join(f"{round(c * 255):02X}" for c in rgb)


def name_initials(name: str) -> str:
    parts = [p for p in re.split(r"[\s-]+", name.strip()) if p]
    if not parts:
        return "PR"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def json_inner(text: str) -> str:
    """Return text escaped for embedding inside a JSON string literal."""
    return json.dumps(text, ensure_ascii=False)[1:-1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--customer", default="", help="Customer or audience name shown on slides")
    parser.add_argument("--host-org", default="", help="Presenter organisation name shown on slides")
    parser.add_argument("--title", required=True, help='Title slide headline. "|" becomes a line break')
    parser.add_argument("--kicker", default="", help="Small line above the headline")
    parser.add_argument("--customer-logo", type=pathlib.Path,
                        help="Customer logo for light slides (SVG preferred; optional)")
    parser.add_argument("--customer-logo-on-dark", type=pathlib.Path,
                        help="Customer logo for dark slides. Defaults to --customer-logo")
    parser.add_argument("--customer-logo-ratio", type=float, help="Customer logo width / height, if it cannot be read")
    parser.add_argument("--host-logo", type=pathlib.Path,
                        help="Presenter organisation logo for light slides (SVG preferred; optional)")
    parser.add_argument("--host-logo-on-dark", type=pathlib.Path,
                        help="Presenter organisation logo for dark slides. Defaults to --host-logo")
    parser.add_argument("--host-logo-ratio", type=float, help="Host logo width / height, if it cannot be read")
    parser.add_argument("--logo-mode", choices=["colour", "gray", "mono"], default="colour",
                        help="colour = brand colours, gray = grayscale, mono = single ink (white on dark slides)")
    parser.add_argument("--brand-primary", default="#1A73E8", help="Primary brand colour (accent on light slides)")
    parser.add_argument("--brand-dark", help="Dark slide background. Default: near-black in the brand hue")
    parser.add_argument("--brand-accent", help="Accent on dark slides. Default: light tint of the brand hue")
    parser.add_argument("--presenter-name", default="Presenter Name", help="Presenter display name for intro slide")
    parser.add_argument("--presenter-role", default="Solutions Architect", help="Presenter role line for intro slide")
    parser.add_argument("--presenter-photo", type=pathlib.Path,
                        help="Optional presenter headshot (PNG/JPEG/WebP/SVG). Falls back to initials monogram")
    parser.add_argument("--out", required=True, type=pathlib.Path)
    args = parser.parse_args()

    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", args.brand_primary):
        sys.exit(f"Palette values must be #RRGGBB, got {args.brand_primary!r}")
    args.brand_dark = args.brand_dark or derive(args.brand_primary, lightness=0.09, max_saturation=0.35)
    args.brand_accent = args.brand_accent or derive(args.brand_primary, lightness=0.74, max_saturation=1.0)
    for colour in (args.brand_dark, args.brand_primary, args.brand_accent):
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", colour):
            sys.exit(f"Palette values must be #RRGGBB, got {colour!r}")
    if args.out.exists():
        sys.exit(f"{args.out} already exists. Choose a new --out so an edited deck is never overwritten.")

    def esc(val: str) -> str:
        return html.escape(html.unescape(val.strip()))

    title_lines = [esc(part) for part in args.title.split("|")]
    title_text = " ".join(title_lines)
    customer_clean = esc(args.customer)
    host_clean = esc(args.host_org)
    presenter_name = esc(args.presenter_name)
    presenter_role = esc(args.presenter_role)

    if customer_clean and host_clean:
        brand_label = f"{customer_clean} × {host_clean}"
        meta_title = f"{brand_label} - {title_text}"
    elif customer_clean or host_clean:
        brand_label = customer_clean or host_clean
        meta_title = f"{title_text} | {brand_label}"
    else:
        brand_label = title_text
        meta_title = title_text

    audience_label = customer_clean or "your team"
    slug = re.sub(r"[^a-z0-9]+", "-", f"{customer_clean or host_clean or 'deck'}-{args.title}".lower()).strip("-")

    if args.customer_logo:
        c_bytes = args.customer_logo.read_bytes()
        c_dark = args.customer_logo_on_dark or args.customer_logo
        c_ratio = args.customer_logo_ratio or aspect_ratio(args.customer_logo, c_bytes)
        cust_uri = data_uri(c_bytes, args.customer_logo.suffix)
        cust_dark_uri = data_uri(c_dark.read_bytes(), c_dark.suffix)
    else:
        c_ratio, cust_uri, cust_dark_uri = 1.0, "", ""

    if args.host_logo:
        h_bytes = args.host_logo.read_bytes()
        h_dark = args.host_logo_on_dark or args.host_logo
        h_ratio = args.host_logo_ratio or aspect_ratio(args.host_logo, h_bytes)
        host_uri = data_uri(h_bytes, args.host_logo.suffix)
        host_dark_uri = data_uri(h_dark.read_bytes(), h_dark.suffix)
    else:
        h_ratio, host_uri, host_dark_uri = 1.0, "", ""

    if args.presenter_photo:
        p_uri = data_uri(args.presenter_photo.read_bytes(), args.presenter_photo.suffix)
        presenter_media_html = f'<img src="{p_uri}" alt="{presenter_name}">'
    else:
        initials = esc(name_initials(args.presenter_name))
        presenter_media_html = f'<div class="intro-monogram" role="img" aria-label="{presenter_name}">{initials}</div>'

    presenter_org_html = f'<div class="intro-org">{host_clean}</div>' if host_clean else ""
    presenter_org_at = f" at {args.host_org.strip()}" if args.host_org.strip() else ""

    values = {
        "CUSTOMER": customer_clean or "Customer",
        "HOST_ORG": host_clean or "Presenter Organisation",
        "DECK_TITLE_META": meta_title,
        "DECK_FOOTER_BRAND": brand_label,
        "AUDIENCE_LABEL": audience_label,
        "TITLE_HTML": "<br>".join(title_lines),
        "KICKER": esc(args.kicker),
        "BRAND_DARK": args.brand_dark,
        "BRAND_PRIMARY": args.brand_primary,
        "BRAND_ACCENT": args.brand_accent,
        "LOGO_MODE": args.logo_mode,
        "CUSTOMER_LOGO_URI": cust_uri,
        "CUSTOMER_LOGO_ON_DARK_URI": cust_dark_uri,
        "CUSTOMER_LOGO_RATIO": f"{c_ratio:.4f}",
        "HOST_LOGO_URI": host_uri,
        "HOST_LOGO_ON_DARK_URI": host_dark_uri,
        "HOST_LOGO_RATIO": f"{h_ratio:.4f}",
        "PRESENTER_MEDIA_HTML": presenter_media_html,
        "PRESENTER_NAME": presenter_name,
        "PRESENTER_ROLE": presenter_role,
        "PRESENTER_ORG_HTML": presenter_org_html,
        "PRESENTER_NAME_JSON": json_inner(args.presenter_name.strip()),
        "PRESENTER_ROLE_JSON": json_inner(args.presenter_role.strip()),
        "PRESENTER_ORG_AT_JSON": json_inner(presenter_org_at),
        "STORAGE_KEY": f"{slug}-slide-index",
    }

    deck = (ASSETS / "deck_template.html").read_text(encoding="utf-8")
    deck = re.sub(r"\{\{([A-Z0-9_]+)\}\}", lambda m: values[m.group(1)], deck)

    if not args.customer_logo and not args.host_logo:
        deck = re.sub(r'\s*<div class="lockup[^"]*">.*?</div>', "", deck, flags=re.S)
    elif not args.customer_logo:
        deck = re.sub(
            r'\s*<span class="logo logo-customer"[^>]*></span>\s*\n\s*<span class="lockup-divider"></span>',
            "",
            deck,
        )
    elif not args.host_logo:
        deck = re.sub(
            r'\s*<span class="lockup-divider"></span>\s*\n\s*<span class="logo logo-host"[^>]*></span>',
            "",
            deck,
        )

    args.out.write_text(deck, encoding="utf-8")
    print(f"Wrote {args.out} ({len(deck) // 1024} KB, logo mode: {args.logo_mode}, "
          f"palette: {args.brand_primary} / {args.brand_dark} / {args.brand_accent})")
    if (args.customer_logo and not args.customer_logo_on_dark) or (args.host_logo and not args.host_logo_on_dark):
        if args.logo_mode == "colour":
            print("Check the dark slides: the same light-background logo is used on dark slides.\n"
                  "If contrast is low, pass --customer-logo-on-dark / --host-logo-on-dark or use --logo-mode mono.")


if __name__ == "__main__":
    main()
