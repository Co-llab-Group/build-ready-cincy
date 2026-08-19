# Porchlight AI Drawing Prompt Package

These prompts use the built-in image-generation tool in reference-image edit mode. The geometry reference is authoritative; the previously accepted AI drawing is style-only. Do not ask the model to invent a floor plan.

## Shared visual direction

```text
Use case: infographic-diagram
Asset type: professional architectural competition drawing for a 40 x 30 inch board
Style/medium: crisp orthographic architectural drawing, refined ink linework, warm white paper, dark charcoal wall/cut poche, restrained pale brick-red and muted teal accents, precise monospaced architectural annotation, publication-quality diagram.
Constraints: change drawing style only; preserve every reference wall, opening, door swing, window, tread, dimension, scale bar, title, and circulation connection; no perspective; no photorealism; no people; no logo; no watermark; no invented text; do not crop dimensions or titles.
```

## Level 1

Reference: `../reference-drawings/level-1-reference.png`

```text
Image 1 is the exact geometric reference and edit target, not loose inspiration. Redraw it in the shared visual direction.

Retain the 16 x 44 conditioned rectangle plus 6-foot full-width porch; rear bedroom with direct rear and side windows, closet, and interior door to rear hall; rear hall with direct patio door; central bath, laundry/mechanical closet, and continuous hall; open front living/kitchen/dining; completely enclosed straight private upper-unit stair at front-right, entered only from its separate porch door; two distinct porch entry doors; 36-inch clear stair pointing UP toward the rear.

Required text: "LEVEL 1 - LOWER FLAT"; "1 BR / 1 BA / APPROX. 650 SF"; "BEDROOM"; "REAR HALL TO PATIO"; "BATH"; "LAUNDRY / MECH"; "HALL"; "OPEN LIVING + KITCHEN / DINING"; "PRIVATE UPPER STAIR"; "36\" CLEAR"; "LOWER ENTRY"; "UPPER ENTRY"; "COVERED PORCH"; "NO-STEP"; "16'-0\""; "50'-0\" INCLUDING PORCH".

Avoid: any door from the private stair into the lower dwelling; exterior stair; added room; furniture.
```

Accepted output: `level-1.png`

Door correction iteration: the first accepted-style output contained a redundant second opening from the bedroom into the laundry/mechanical core. The final `level-1.png` removes that opening and keeps exactly one bedroom door in the right-hand wall to the rear hall. The earlier style pass remains `level-1-v1.png` for audit.

## Level 2

References: `../reference-drawings/level-2-reference.png` for geometry; `level-1.png` for style only.

```text
Redraw the exact Level 2 geometry in the shared visual direction and match the Level 1 style.

Retain the exact 16 x 44 exterior rectangle; rear bedroom with direct rear and side emergency-escape windows, closet, and interior door to hall; solid rear wall at top-right with no exterior door or landing; central full bath, powder room, laundry closet, and continuous hall; open front living/kitchen/dining; stacked internal stair at front-right, arriving from Level 1 and reversing direction UP toward the attic; 36-inch clear stair.

Required text: "LEVEL 2 - UPPER FLAT"; "LEVEL 1 OF UPPER / APPROX. 704 SF"; "BEDROOM 1"; "HALL / BED ACCESS"; "FULL BATH"; "POWDER"; "W/D CL."; "HALL"; "OPEN LIVING + KITCHEN / DINING"; "ENTRY FROM LEVEL 1"; "TO ATTIC"; "36\" CLEAR"; "16'-0\""; "44'-0\" CONDITIONED"; "STACKED WET CORE"; "ONE-HOUR UNIT SEPARATION".

Avoid: rear exterior door; exterior stair; balcony; outside landing; extra room; furniture.
```

Accepted output: `level-2.png`

Door correction iteration: the first accepted-style output contained a redundant second opening from the bedroom into the powder/laundry core. The final `level-2.png` removes that opening and keeps exactly one bedroom door in the right-hand wall to the hall. The earlier style pass remains `level-2-v1.png` for audit.

## Attic

References: `../reference-drawings/attic-reference.png` for geometry; `level-2.png` for style only.

```text
Redraw the exact attic geometry in the shared visual direction and match the Level 2 style.

Preserve the 16 x 32 roof footprint; dashed knee walls 3 feet in from each long side, yielding a 10-foot usable center zone; private rear bedroom with directly operable rear-gable emergency-escape window; closet within bedroom; real privacy door separating bedroom from landing/hall; stair opening at front-right; side stair dormer directly above the complete stair and landing/headroom zone; side dormer window only in the dormer.

Required text: "ATTIC HALF-STORY - UPPER FLAT"; "BEDROOM 2 / APPROX. 278 USABLE SF"; "BEDROOM 2"; "REAR-GABLE EGRESS WINDOW"; "CLOSET 3' x 5'"; "LANDING / PRIVACY HALL"; "SIDE STAIR DORMER ABOVE"; "6'-8\" MIN HEADROOM"; "KNEE-WALL STORAGE"; "16'-0\" ROOF WIDTH"; "10'-0\" BETWEEN 3' KNEE WALLS"; "32'-0\" USABLE LENGTH"; "ATTIC USABLE AREA"; "10' x 32' = 320 SF"; "LESS 42 SF STAIR OPENING"; "APPROX. 278 SF".

Avoid: front dormer; bathroom; exterior stair; balcony; furniture.
```

Accepted output: `attic.png`

## Site

References: `../reference-drawings/site-reference.png` for geometry; `level-1.png` for style only.

```text
Redraw the exact site geometry in the shared visual direction and match the Level 1 style.

Preserve the exact 25 x 100 dashed lot; centered 16 x 50 building envelope with 4'-6\" side yards; front 6 feet as covered porch and remaining 16 x 44 as conditioned body; building front at 15-foot setback; 35-foot rear yard; 10 x 12 rear patio; four-cart trash/recycle area at rear; level walk from sidewalk to porch; public sidewalk and street at bottom; both unit entries at the front porch.

Required text: "SITE PLAN"; "25' x 100' TEST LOT / 16' x 50' ENVELOPE"; "25'-0\" LOT"; "100'-0\" LOT"; "TWO-FAMILY"; "16' x 44' CONDITIONED"; "6' COVERED PORCH"; "15' FRONT SETBACK"; "4'-6\""; "10' x 12' REAR PATIO"; "4 CARTS TRASH + RECYCLE"; "LEVEL WALK"; "PUBLIC SIDEWALK"; "STREET"; "NO DRIVEWAY"; "INTERNAL STAIR ONLY"; "BOTH ENTRIES AT PORCH"; "N".

Avoid: exterior stair; driveway; parking; garage; side projection; second building; cars.
```

Accepted output: `site.png`

## Stair and roof sections

References: `../reference-drawings/section-reference.png` for geometry; `attic.png` for style only.

```text
Redraw the two-part section in the shared visual direction. Keep A-A PRIVATE STAIR SECTION at left and B-B ROOF / HEADROOM SECTION at right.

Left diagram: two straight stair flights stacked in the same 13'-6\" run and reversing direction at Level 2. The lower flight rises from Level 1 at left to the Level 2 landing at right. The upper flight rises back from the Level 2 landing at right to the attic landing at left, forming a clear zigzag. Keep Level 1 at slab, Level 2 at 9'-6\", attic at 18'-6\". Show the side stair dormer above the full upper flight/landing and a 6'-8\" minimum headroom check.

Right diagram: 16-foot transverse 12:12 gable; attic floor at 18'-6\"; eaves at attic floor; ridge at 26'-6\"; 3-foot knee walls yielding 10-foot usable width; stair dormer at right; 6'-8\" clearance; actual roof midpoint 22'-6\" below the 35-foot maximum. Show one-hour horizontal unit separation.

Required text: "A-A PRIVATE STAIR SECTION"; "B-B ROOF / HEADROOM SECTION"; "SIDE STAIR DORMER"; "STAIR DORMER"; "L1 -> L2"; "13'-6\" RUN"; "36\" CLEAR"; "L2 -> ATTIC"; "REVERSED FLIGHT"; "6'-8\" MIN"; "9'-6\" FLOOR TO FLOOR"; "9'-0\" FLOOR TO FLOOR"; "1-HOUR UNIT SEPARATION"; "SLAB ON GRADE"; "ATTIC FLOOR"; "ATTIC BEDROOM"; "UPPER FLAT"; "LOWER FLAT"; "3' KNEE"; "10'-0\" USABLE WIDTH"; "16'-0\" BUILDING WIDTH"; "18'-6\" TO ATTIC FLOOR"; "26'-6\" RIDGE"; "22'-6\" ACTUAL ROOF MIDPOINT"; "< 35'-0\" MAX"; "STAIR + ROOF SECTIONS"; "SCHEMATIC - NOT FOR CONSTRUCTION"; "INVARIANTS: 36\" CLEAR / 6'-8\" MIN HEADROOM / 8-1/4\" MAX RISER / 9\" MIN TREAD / 36\" LANDINGS".
```

The first section output was rejected because it drew both flights rising in the same direction. The accepted correction is `section.png`; the audit copy is `section-v1-rejected.png`.

## Hero no-step correction

Edit target: `../renders/hero.jpg`

```text
Use case: precise-object-edit
Asset type: final photorealistic architectural competition hero rendering
Change only the front-yard grading and paved approach immediately in front of the porch. Remove the visible concrete step/risers. Create a broad, gently sloped, flush paved walk from the public sidewalk to the full porch edge so both existing porch doors have a credible no-step approach and flush threshold. Use subtle raised landscape grade along the walk edges so the slope feels natural and buildable, not like a separate accessibility ramp.

Preserve the house exactly: walls, windows, two wood doors, columns, porch roof, front gable, side stair dormers, roof form, siding colors, materials, camera angle, lighting, tree, neighbors, sidewalk, landscaping character, and crop.

Avoid: steps; risers; railings; switchback ramp; retaining wall; driveway; curb cut; vehicles; people; signs; text; logo; watermark.
```

Accepted output: `../renders/hero-no-step-v2.png`

## Streetscape no-step correction

Edit target: `../renders/streetscape.jpg`

```text
Use case: precise-object-edit
Asset type: final photorealistic architectural competition streetscape rendering
Change only the front-yard grading and paved porch approaches of the three prominent new gable houses. Remove every visible concrete step and riser. For each house, create a broad, gently sloped, flush paved walk from the public sidewalk to the porch edge, with subtle raised landscape grade along the walk so the no-step route feels natural and integrated rather than like a separate accessibility ramp.

Preserve all three houses exactly: massing, front gables, windows, doors, columns, porch roofs, siding, trim colors, roof forms, materials, spacing, camera angle, lighting, street, trees, background houses, planting character, and crop.

Avoid: steps; risers; railings; switchback ramps; retaining walls; driveways; curb cuts; cars; people; signs; text; logos; watermark.
```

Accepted output: `../renders/streetscape-no-step-v2.png`

## Streetscape paired-door correction

Edit target: `../renders/streetscape-no-step-v2.png`

```text
Use case: precise-object-edit
Asset type: final photorealistic architectural competition streetscape rendering
Change only the entry composition under the front porch of each of the three prominent new gable houses. Each house must visibly have exactly two distinct, full-height private entry doors: one for the lower flat and one adjacent or slightly offset door for the enclosed upper-unit stair. Add the missing second door beside the existing door on each house. Keep a front living-room window bank under each porch. Doors must have separate frames and a narrow wall/trim pier so they read as independent entrances, not paired double doors.

Preserve the broad, gently graded, flush no-step walk to each porch, plus all building masses, gables, upper windows, porch roofs, columns, materials, colors, spacing, camera, lighting, street, trees, background, landscaping, and crop.

Avoid: third doors; paired double doors; steps; railings; ramps; driveways; cars; people; signs; text; logo; watermark.
```

Accepted output: `../renders/streetscape-paired-doors-v3.png`
