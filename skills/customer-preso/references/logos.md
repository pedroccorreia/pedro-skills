# Co-brand logos: customer + presenter organisation

When co-branding, decks carry both logos in one lockup: customer logo, thin divider, presenter organisation logo. The lockup appears large on the title slide and small in the top bar of the other slides (Appendix slides use that space for the back pill). Both `--customer-logo` and `--host-logo` are optional in `scripts/new_deck.py`: pass both for a co-brand lockup, one for a single-logo header, or neither for a clean typographic header.

## Getting the logos

- **Customer and host organisation logos**: use official brand/press kit files or clean SVG logos. Prefer SVG with a transparent background, then transparent PNG. If a brand has a light-on-dark variant, pass `--customer-logo-on-dark` or `--host-logo-on-dark`.
- Logos are used as supplied: real files, original proportions. When no usable logo file is available, ask the user for one rather than drawing a fake logo.

## Choosing the logo mode

`new_deck.py --logo-mode` sets a class on `<body>`, so switching later is a one-word edit (`logos-colour`, `logos-gray`, `logos-mono`).

| Mode | Result | Use when |
| :--- | :--- | :--- |
| `colour` | Both logos in brand colours | Default. The two logos sit cleanly together on the deck's light and dark backgrounds |
| `gray` | Both logos in grayscale, tones kept | The colours clash and the logos still read cleanly in gray |
| `mono` | Both logos as one flat ink: dark on light slides, white on dark slides | The colours clash and `gray` loses contrast, typically on dark slides |

Decide by looking:

1. Build with `--logo-mode colour`, export with `scripts/export_pdf.py --preview-pages 1,2`, and read the two preview PNGs (title slide is dark, intro slide is light).
2. The colours clash when the two logos fight visually or lose contrast against the slide background. Switch to `gray`, and `mono` if `gray` is still weak.
3. Both logos always share one mode. When the call is close, pick `gray` and tell the user which mode was chosen and why.

`mono` flattens the whole image to a silhouette, so it needs a transparent background. A logo on an opaque box becomes a solid rectangle - get a transparent version first.

## Palette

`--brand-primary` is the primary accent colour, typically taken from the customer's brand page. `new_deck.py` derives `--brand-dark` and `--brand-accent` from it unless you pass `--brand-dark` or `--brand-accent` explicitly. A pale primary colour reads poorly as small text on white: check the kicker on the intro preview and darken `--brand-primary` if needed.

## Sizing

The lockup scales from one CSS variable, `--logo-h` (34px in the top bar, 56px on the title slide). The host logo scales slightly smaller (`0.72 * --logo-h`) so wordmarks balance optically. For a very tall or very wide logo, adjust `--logo-h` on `.lockup` and check both preview slides again.

## Secondary & ecosystem logos

When a slide shows third-party, partner, or secondary logos alongside the main focus, dial them back consistently so they do not compete for attention: reduce opacity, switch them to grayscale, or place them behind a subtle light/dark veil matching the slide surface.

## Sourcing icons, illustrations & photos

Pull from clean vector libraries rather than drawing generic shapes from scratch. For self-contained external decks, every asset must be **inlined as SVG** or **embedded as a base64 `data:` URI** (never linked to private URLs):

| Need | Source | Notes |
| :--- | :--- | :--- |
| UI & concept icons | Material Symbols, Lucide, Heroicons | Download SVG and inline with `fill="currentColor"` or `stroke="currentColor"` so icons adapt to light/dark slides |
| Editorial illustrations | unDraw, custom clean SVGs | Stick to one visual style per deck |
| Stock photography | Unsplash, Pexels (check licence) | Verify licensing/attribution before external sharing and embed as base64 |
| Chart type selection | DataViz Project | Reference catalogue for matching data shape to SVG chart type |
