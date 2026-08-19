# Courtstack AI generation record

Mode: Codex built-in image generation, reference-image edit workflow.

The SVGs in `../drawings/` are the authoritative geometry. Their PNG renders in
`../reference-drawings/` were always supplied as Image 1 and treated as the edit
target. Previously accepted drawings were supplied only to hold the graphic style.
The Midjourney image at
`../renders/midjourney/combined-reference-hero-concepts/courtstack-combined-hero-3.jpeg`
was used as exterior style reference, not as plan geometry.

## Locked invariants

- 40 x 100-foot lot; 28 x 50-foot envelope; two 6-foot side yards.
- Exactly four front porch doors, read as two mirrored pairs.
- Inner doors serve the ground flats; outer doors start two enclosed private
  upper-unit stairs.
- No shared interior circulation and no exterior stair.
- No driveway, garage, parking apron, or curb cut.
- Flat 1 has a continuous no-step route from sidewalk to rear exit.
- The lower flats have real rear halls and direct rear exits.
- The upper stairs continue privately to complete attic landings.
- Side dormers protect every landing at 6 feet 8 inches minimum headroom.
- Areas: two lower flats at approximately 550 SF each; two upper homes at
  approximately 1,036 gross SF each; approximately 3,172 gross SF total.

## Drawing prompt template

> Use case: infographic-diagram. Asset type: professional architectural
> competition [site plan / floor plan / attic plan / building section]. Image 1
> is the exact Courtstack geometry reference and edit target. Image 2 is
> style-only. Restyle Image 1 in a refined architectural presentation language.
> Preserve every wall, party wall, door, door swing, stair tread, arrow, landing,
> window, room, dimension, note, title, scale bar, and area exactly. Do not add or
> remove geometry or text. Keep all labels legible and inside the sheet. Use
> charcoal ink, pale brick-red and blue-gray unit washes, muted teal
> stairs/glazing, warm white paper, and monospaced annotations. Entire drawing in
> frame. No perspective, furniture, people, logo, watermark, or invented text.

The site prompt explicitly preserved the 15-foot front setback, four porch doors,
two walks, center party wall, 16 x 16-foot rear court, and space for eight bikes or
cargo carts. The section was corrected in a targeted edit to remove porch steps
and add the note `NO-STEP ROUTE TO FLAT 1` while preserving the private internal
stair.

Accepted drawing outputs:

- `level-1.png`
- `level-2.png`
- `attic.png`
- `site.png`
- `section.png`

## Hero prompt

> Create a refined Cincinnati four-family infill house: a single compact
> 28-foot-wide, two-and-a-half-story building with exactly two equal front
> gables, a full-width covered porch, and exactly four clearly visible full-height
> entry doors arranged left-to-right as outer stair door, ground-flat door,
> ground-flat door, outer stair door. Show two gently sloped, step-free walks
> meeting the porch. Absolutely no porch steps, exterior stairs, driveway,
> garage, or parking apron. Align the upper windows and paired attic gables with
> the mirrored two-stack plan. Use muted sage and warm-white clapboard,
> cedar-shingle gable accents, off-white trim, masonry porch base, simple columns,
> native planting, and mature Cincinnati trees. Eye-level architectural
> photography, natural daylight, realistic buildable detailing. No text, people,
> vehicles, extra doors, or fantasy geometry.

Accepted exterior output: `../renders/hero.png`.

## Streetscape prompt and iteration rule

> Repeat the accepted Courtstack facade as three houses on adjacent lots. Each
> house must retain exactly two gables, a full-width porch, exactly four visible
> wood entry doors in two pairs, and two step-free walks. Vary only muted facade
> colors. Preserve identical windows, doors, porch columns, gable accents, roof,
> and proportions. No steps, exterior stairs, driveways, garages, vehicles,
> people, text, or logos. Count before rendering: House 1 = 4 doors; House 2 = 4
> doors; House 3 = 4 doors.

The first streetscape pass showed only three doors per house and was rejected.
Targeted edits added the missing doors and then removed an extra center door from
the middle house. Accepted exterior output: `../renders/streetscape.png`.
