---
name: customer-preso
description: >-
  Builds, refines, and exports single-file 1920x1080 HTML customer and
  technical presentations: starts decks from a wired template, applies slide
  standards (clean title, presenter intro, configurable co-brand logo lockup,
  click-to-reveal pacing), and produces sanitised external HTML and verified
  16:9 PDF copies. Use when creating or editing a customer or technical deck
  as HTML, adding an intro slide or co-brand logos, sanitising a deck for
  external sharing, or exporting a deck to PDF. Layers on design-studio or
  frontend-design for custom visual direction. Don't use for Google Slides,
  PowerPoint, or non-deck web apps.
---

# Customer presentations (`customer-preso`)

Customer decks are single-file HTML: a fixed 1920x1080 canvas, one `<section class="slide">` per slide, presenter notes in a JSON block, and external sharing via sanitised HTML or 16:9 PDF. This skill owns the slide standards, template mechanics, and export verification path. When a deck calls for custom visual direction beyond the default template, layer guidance from `design-studio` or `frontend-design` while keeping these standards.

## References

| Read | When |
| :--- | :--- |
| [references/story_and_slides.md](references/story_and_slides.md) | Writing or restructuring slides: standards, narrative patterns, customer-safe content, product naming |
| [references/logos.md](references/logos.md) | Placing co-brand logos, choosing colour/grayscale/mono, brand palette, sourcing icons/illustrations/photos |
| [references/deck_mechanics.md](references/deck_mechanics.md) | Editing deck HTML, click-to-reveal, speaker notes, or exporting PDFs |

## Workflow

1. **Start from the template.** For a new deck, run `scripts/new_deck.py` with the title, customer/audience name, optional customer/host logos, presenter info, and brand colour. It writes a working deck with the title slide, presenter intro, section break, reveal steps, Appendix jump links, and print CSS already wired. For an existing deck, keep its design and add only what [references/deck_mechanics.md](references/deck_mechanics.md) says it lacks.
2. **Set the logos.** When co-branding, keep both logos in one lockup, colour by default. Export previews of the title and intro slides and switch both logos to `gray` or `mono` when colours clash ([references/logos.md](references/logos.md)).
3. **Write the story.** Apply the standards on every deck and the narrative patterns where their trigger matches ([references/story_and_slides.md](references/story_and_slides.md)). Keep internal or demo-environment detail in presenter notes after `[Demo Ref:`.
4. **Verify by rendering.** Run `scripts/export_pdf.py <deck> <check>.pdf --preview-pages <every slide you added or changed>` and inspect each preview PNG. The script checks notes and jump-link integrity, flags dense slides or small text, and verifies page count equals slide count.
5. **Share externally only through the sanitiser.** Run `scripts/sanitise_external.py` with every project ID, account ID, resource ID, internal URL, and (when adapting a customer deck) customer-origin metric or product term as `--deny`, then export the final PDF from the sanitised copy. A `FAIL` means the source deck needs fixing first.

Report to the user: the files produced, the logo mode chosen and why, and anything the verification scripts flagged.
