# Stackhouse AI generation record

Mode: Codex built-in image generation, reference-image edit workflow.

The SVGs in `../drawings/` are the authoritative geometry. Their PNG renders in
`../reference-drawings/` were always supplied as Image 1 and treated as the edit
target. Previously accepted drawings were supplied only to hold the graphic style.
The Midjourney image at
`../renders/midjourney/combined-reference-hero-concepts/stackhouse-combined-hero-1.jpeg`
was used as exterior style reference, not as plan geometry.

## Locked invariants

- 30 x 100-foot lot; 24 x 50-foot envelope; two 3-foot side yards.
- Exactly two front porch doors: Flat A and the enclosed shared stair.
- No driveway, garage, parking apron, or exterior stair.
- Flat A has a no-step entry and a direct hall route to its rear exit.
- Levels 1 and 2 have real rear halls between the bedrooms.
- Private Flat B and Flat C doors occur at stair landings.
- All stairs and complete landings remain inside the envelope.
- Minimum clear stair headroom is 6 feet 8 inches.
- Areas: Flat A approximately 870 SF; Flat B approximately 900 SF; Flat C
  approximately 640 usable SF; approximately 2,410 SF total.

## Drawing prompt template

> Use case: infographic-diagram. Asset type: professional architectural
> competition [site plan / floor plan / building section]. Image 1 is the exact
> Stackhouse geometry reference and edit target. Image 2 is style-only. Restyle
> Image 1 in a refined architectural presentation language. Preserve every wall,
> door, door swing, stair tread, arrow, landing, window, room, dimension, note,
> title, scale bar, and area exactly. Do not add or remove geometry or text. Keep
> all labels legible and inside the sheet. Use charcoal ink, pale brick-red and
> blue-gray unit washes, muted teal stairs/glazing, warm white paper, and
> monospaced annotations. Entire drawing in frame. No perspective, furniture,
> people, logo, watermark, or invented text.

Each run appended the relevant locked invariants above. Level 2 was corrected in
a targeted edit to show exactly `UP TO L3`, `SHARED STAIR`, and `DN TO L1`.
Level 3 was corrected in targeted edits to preserve `THREE FLATS TOTAL - APPROX.
2,410 SF` and `6'-8" MIN`.

Accepted drawing outputs:

- `level-1.png`
- `level-2.png`
- `level-3.png`
- `site.png`
- `section.png`

## Hero prompt

> Create a photoreal Cincinnati three-family infill house on a 30-foot lot:
> compact 24-foot-wide, three-story front-gable mass, covered porch, and exactly
> two clearly visible full-height front doors. The first door is the no-step Flat
> A entry and the second is the enclosed shared stair entry. Show a level walk
> meeting the porch. No porch steps, exterior stairs, driveway, garage, curb cut,
> or parking apron. Use fiber-cement lap siding, cedar-shingle gable accent,
> off-white trim, simple porch columns, realistic windows, native planting, and
> mature Cincinnati street trees. Eye-level architectural photography, natural
> daylight, buildable detailing. No text, people, vehicles, extra doors, or
> fantasy geometry.

Accepted exterior output: `../renders/hero.png`.

## Streetscape prompt

> Repeat the accepted Stackhouse facade as three narrow-lot Cincinnati houses.
> Every house retains one front gable, one full porch, and exactly two visible
> entry doors with a level no-step walk. Vary only muted facade colors while
> preserving the windows, door positions, materials, proportions, and roof.
> Continuous sidewalk, trees, and native gardens. No porch steps, exterior
> stairs, driveways, garages, vehicles, people, text, or logos.

Accepted exterior output: `../renders/streetscape.png`.
