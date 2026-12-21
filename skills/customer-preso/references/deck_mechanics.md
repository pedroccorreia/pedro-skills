# Deck mechanics: template conventions and export

The deck is one self-contained HTML file. [../assets/deck_template.html](../assets/deck_template.html) holds the working CSS and JS. Read it for the exact markup. This file explains the conventions the scripts and the deck engine depend on.

## Conventions

| Convention | What depends on it |
| :--- | :--- |
| One `<section class="slide">` per slide on a fixed 1920x1080 canvas. `class="slide dark"` for dark slides | Navigation, and the PDF page-count check |
| `data-screen-label="NN Name"` is unique per slide | Jump links find their target by this label |
| `class="reveal-step" data-step="N"` | Click `N` reveals every element with that step number together. Stepping back unwinds reveals before changing slide. Print shows everything |
| `data-jump-label="<target's data-screen-label>"` on a `button.pill` | One-click jump to an Appendix slide and back |
| `<script type="application/json" id="speaker-notes">`: a JSON array, one string per slide, in slide order | Notes drawer (`N` key). Adding or removing a slide means adding or removing its note |
| Bottom controls: `⏮`, `← Prev`, editable `[ N ] / total` input, `Next →`, `⏭`, `Grid (G)`, `Notes (N)` | Direct jump via First/Last, inline slide number input, keyboard digits + `Enter`, or `G` slide overview grid |
| Internal detail goes last in a note, after `[Demo Ref:` | `sanitise_external.py` cuts each note from that marker to its end |
| `<span class="slide-num">` in the footer | Numbered automatically, so inserting a slide needs no renumbering |
| Palette lives in the first `:root` block (`--brand-dark`, `--brand-primary`, `--brand-accent`) | Every colour derives from these three |
| Images are embedded as base64 `data:` URIs | The file works offline without external assets. Aim to keep the file under 2.5 MiB for fast sharing |

## Editing a deck made by `new_deck.py`

- Slides 01 and 02 are finished. Slides 03 to 06 and their notes are samples of each slide type: replace them with the real slides, reusing their markup.
- Every content slide carries the lockup block in its top bar when logos are supplied. Copy it from a sample slide. Appendix slides carry the back pill there instead.
- An Appendix is for depth worth parking. A short deck with none needs no Appendix.
- Embedded `data:` URIs make some lines very long. Edit with targeted replacements or a small script that swaps whole `<section>` blocks, and check afterwards that slide labels are unique, jump labels resolve, and the notes array has one entry per slide.

## Editing an older deck

A deck that predates the template keeps its own design. Bring over only what it lacks: the whole `@media print` block and, if wanted, the lockup CSS. The print block matters most. Without `position: static` on `.canvas`, PDF pages come out off-centre and clipped.

## Export

The scripts run from any directory. Give them absolute paths, and write outputs beside the deck (never inside the skill folder). `--help` lists all options.

1. **Customer-safe copy**: `scripts/sanitise_external.py deck.html deck_external.html --deny <project-id> --deny <account-id> ...`
   Pass every demo-environment identifier as `--deny`. The script checks generic patterns (`gs://`, `s3://`, `az://`, `project=`, private hosts, local paths, API key prefixes), so project IDs and resource IDs are caught only when listed. On any hit it prints the lines and writes nothing. Fix the source deck, then rerun. If a hit is ordinary wording that happens to look like an internal link, reword it and inform the user.
2. **PDF**: `scripts/export_pdf.py deck_external.html deck.pdf --preview-pages 1,2,<a dense slide>`
   It embeds the web fonts into a temporary copy, prints with headless Chrome, and checks the page count against the slide count and the 16:9 page size. Previews are named `<pdf name>_p<N>.png` beside the PDF, so a second export to the same PDF name replaces them. A page-count mismatch means a slide overflows 1080px - shorten that slide. If the output says `FALLBACK fonts`, inform the user that the PDF typography differs from the live deck.
3. **Look**: read the preview PNGs before sharing. The scripts confirm structure, visual inspection confirms layout.

Share the sanitised HTML file itself for a clickable version. It has no external dependencies apart from the web font link, and falls back to system fonts offline.
