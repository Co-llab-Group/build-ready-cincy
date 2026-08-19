# CO-LLAB BuildReady Sample Plans

This folder contains six internal dimensional prototypes for testing a CAGIS-derived,
single-parcel plan-fit workflow before Cincinnati publishes its six final pre-approved plan sets.

These are sample plans only. They are **not City-authored, City-reviewed, pre-approved,
permit-ready, or construction documents**. They do not satisfy the application’s official City
catalog gate.

## Source and dimensional basis

- Competition brief: `../design-competition/BuildReady-Design-Competition-Brief-May2026.pdf`
- Supporting internal design studies: `../design-competition/asset-specs/`
- Operational application model:
  `/Users/hoff/dev/pre-dev-intel/app/web/features/underwriting/buildready-sample-plan-catalog.ts`
- Catalog manifest: `catalog.v1.json`

The competition brief’s maximum building envelopes are used as the family limits:

| Family | Target lot | Maximum building envelope | Maximum height |
|---|---:|---:|---:|
| 2-family | 25 × 100 ft | 16 × 50 ft | 35 ft |
| 3-family | 30 × 100 ft | 24 × 50 ft | 35 ft |
| 4-family | 40 × 100 ft | 28 × 50 ft | 35 ft |

Every modeled width/depth footprint includes the covered front porch. The full-depth variants use
the program assumptions documented in the current family asset specs. Compact variants are
CO-LLAB-authored dimensional studies and must remain labeled as internal estimates.

## Six-plan menu

| Code | Prototype | Family | Units | Stories | Fit footprint | Target lot |
|---|---|---:|---:|---:|---:|---:|
| CL-D2-A | Porchlight Duplex — Full Depth | 2-family | 2 | 2.5 | 16 × 50 ft | 25 × 100 ft |
| CL-D2-B | Porchlight Compact Duplex | 2-family | 2 | 2 | 16 × 44 ft | 25 × 100 ft |
| CL-T3-A | Three-Flat House — Full Depth | 3-family | 3 | 3 | 24 × 50 ft | 30 × 100 ft |
| CL-T3-B | Compact Three-Flat | 3-family | 3 | 3 | 22 × 46 ft | 30 × 100 ft |
| CL-F4-A | Four-Flat House — Full Depth | 4-family | 4 | 2.5 | 28 × 50 ft | 40 × 100 ft |
| CL-F4-B | Compact Four-Flat | 4-family | 4 | 2 | 26 × 46 ft | 40 × 100 ft |

## Governance

- The deployable app remains the canonical home for fit logic and validation.
- This project folder is the authoring and provenance packet, not a runtime dependency.
- Do not rename these records to P1–P6; those identifiers belong to archived concepts and could be
  mistaken for official City plan keys.
- When governed City drawings arrive, replace this preview lane through the official ingestion
  contract. Do not relabel these prototypes as pre-approved plans.
