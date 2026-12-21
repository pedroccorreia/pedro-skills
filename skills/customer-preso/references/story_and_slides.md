# Story, slide standards and customer-safe content

Standards apply to every deck. Patterns apply when the content matches their trigger.

## Standards (every deck)

- **Slide 01, title**: optional co-brand lockup, a short kicker, the headline. The headline carries the slide alone, so pills, lead paragraphs and KPI cards start on later slides.
- **Slide 02, presenter intro**: keep the template's layout - portrait or initials monogram left (`new_deck.py` falls back to a clean initials monogram when `--presenter-photo` is omitted), then presenter name, role, optional organisation, and the `Built From` pills (`Thoughts & experiments`, `Official documentation`, `AI-assisted`). When co-presenting, switch to equal circular headshot or monogram cards and update the pill to `Our thoughts & experiments`.
- **Slide density & readability**: target `<= 60` words per content slide (`<= 40` + diagram on pattern slides, `<= 80` for comparison tables, `<= 25` on section breaks) and `>= 20px` rendered text (`>= 15px` inside `640px`-wide SVGs). Apply the **3-second test**: a viewer should grasp the slide's main takeaway in 3 seconds or less. Put one pattern per slide with a visual diagram; move prose and worked examples (labelled *illustrative*) into presenter notes.
- **Section breaks**: a dark slide per major part with the part label, the question that part answers, and one framing sentence.
- **One concept per slide**: when a slide makes two points, split it into two lighter slides.
- **Results arrive once**: overview, agenda and section-break slides state the question or goal. Winners, percentages and savings first appear on the slide that reveals them.
- **Appendix for depth**: raw data and code deep-dives sit at the end of the deck, reached by a jump pill from the slide that mentions them, with a `← Back to ...` pill to return.
- **Close**: end on what the customer can reuse, then one concrete next step written in their terms.
- **Voice**: keep slide copy plain, active, and concise (` - ` instead of em-dashes).

## Patterns (when the content fits)

| Trigger | Pattern |
| :--- | :--- |
| Comparing versions, models or experiments | **Suspense arc** over three slides: (1) ask the room how they expect the options to rank and build the intuitive curve, no real numbers. (2) Show where intuition broke and why, still without the scorecard. (3) Show the full curve, with the metrics table on the final click. |
| Showing a multi-service stack | **Focus badge**: put the one or two services the session is about in a `.card.focus` (badged `★ Today's Focus`). Use `.card.accent` (plain border, no badge) for general emphasis on KPI or comparison cards. |
| The deck demos several approaches | **Approaches recap** as the closing slide: what each approach is and when to use it. Demo-specific numbers stay on the results slides. |
| A slide builds an argument in stages | **Click-to-reveal** with `data-step` (see [deck_mechanics.md](deck_mechanics.md)). Title, intro, section-break and reference slides stay static. |
| Pitching a vision, solution or roadmap | **6-beat pitch arc**: `Windup` (quick summary) -> `Vision` (future state) -> `Hurdle` (the problem) -> `Options` (paths to the vision) -> `Close` (recommendation) -> `Fine Print` (details/logistics parked in Appendix). |

## Customer-safe content

Slides show what the audience would see in their own environment. Everything that identifies a specific staging or demo environment lives in the presenter notes, at the end of that slide's note, after the marker `[Demo Ref:`. `scripts/sanitise_external.py` cuts each note at that marker for external copies.

Demo-environment detail means: project IDs and account numbers, storage bucket names and URIs, resource IDs (agents, monitors, dashboards, alert policies), staging addresses, repo and local paths, and internal-only links.

On slides, name demo resources generically: "the staging project", "an object storage bucket", "the online monitor". Public product names stay - the customer needs them. Images embed as base64 or load from a verified public HTTPS URL, because private or intranet-hosted images do not load externally.

- **Metric & jargon scrub**: when adapting a customer deck, strip customer-origin numbers (baseline latencies, acceptance targets, gold-set counts) and customer-specific UI terms alongside brand names, and pass them as `--deny` terms to `sanitise_external.py`.
- **Source verification**: verify every external benchmark and URL against a live public source (HTTP `200` + matching figure) before keeping it on a slide or in notes; drop unverified rows.

## Product naming hygiene

Verify any vendor or cloud product name against live public documentation before placing it on a slide so recently renamed services are never presented under stale labels.
