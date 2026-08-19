#!/usr/bin/env python3
"""Generate the coordinated Porchlight submission drawings.

All drawings derive from the same geometric invariants. Dimensions are
schematic and are not a substitute for permit or construction documents.
"""

from __future__ import annotations

from html import escape
from pathlib import Path


HERE = Path(__file__).resolve().parent
FT = 12
INK = "#20201f"
MUTED = "#69645c"
BRICK = "#9c3b2e"
TEAL = "#35635f"
GLASS = "#b9d8e3"
PAPER = "#fff"


STYLE = """
<style>
  .wall { fill:none; stroke:#20201f; stroke-width:8; stroke-linejoin:miter; }
  .iw { fill:none; stroke:#20201f; stroke-width:3; }
  .thin { fill:none; stroke:#77736c; stroke-width:1.5; }
  .dash { fill:none; stroke:#77736c; stroke-width:1.5; stroke-dasharray:7 5; }
  .window { fill:none; stroke:#6f9baa; stroke-width:2; }
  .room { font:600 11px ui-monospace,'SF Mono',Menlo,monospace; fill:#393733; letter-spacing:.55px; }
  .note { font:9px ui-monospace,'SF Mono',Menlo,monospace; fill:#69645c; letter-spacing:.25px; }
  .tiny { font:8px ui-monospace,'SF Mono',Menlo,monospace; fill:#69645c; }
  .dim { font:9px ui-monospace,'SF Mono',Menlo,monospace; fill:#69645c; }
  .title { font:700 14px ui-monospace,'SF Mono',Menlo,monospace; fill:#20201f; letter-spacing:.5px; }
  .subtitle { font:9px ui-monospace,'SF Mono',Menlo,monospace; fill:#9c3b2e; letter-spacing:.65px; }
  .zone-lower { fill:#9c3b2e; fill-opacity:.08; }
  .zone-upper { fill:#35635f; fill-opacity:.08; }
  .wet { fill:#b9d8e3; fill-opacity:.22; }
  .stair { fill:#35635f; fill-opacity:.12; stroke:#35635f; stroke-width:1.5; }
  .storage { fill:#9c3b2e; fill-opacity:.06; }
</style>
"""


def svg_open(width: int, height: int, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="svg-title">'
        f'<title id="svg-title">{escape(title)}</title>{STYLE}'
        f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" '
        'markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{TEAL}"/></marker></defs>'
        f'<rect width="{width}" height="{height}" fill="{PAPER}"/>'
    )


def txt(x: float, y: float, value: str | list[str], cls: str = "note", anchor: str = "middle", gap: float = 12) -> str:
    lines = value if isinstance(value, list) else [value]
    spans = "".join(
        f'<tspan x="{x:g}" dy="{0 if i == 0 else gap:g}">{escape(line)}</tspan>'
        for i, line in enumerate(lines)
    )
    return f'<text x="{x:g}" y="{y:g}" class="{cls}" text-anchor="{anchor}">{spans}</text>'


def line(x1: float, y1: float, x2: float, y2: float, cls: str = "iw", extra: str = "") -> str:
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" class="{cls}" {extra}/>'


def rect(x: float, y: float, w: float, h: float, cls: str = "thin", extra: str = "") -> str:
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" class="{cls}" {extra}/>'


def door_h(x: float, y: float, width: float = 30, swing: int = 1) -> str:
    """Door in a horizontal wall, hinged at x and swinging vertically."""
    end_y = y + swing * width
    sweep = 1 if swing > 0 else 0
    return (
        line(x - 2, y, x + width + 2, y, "thin", f'stroke="white" stroke-width="6"')
        + line(x, y, x, end_y, "thin")
        + f'<path d="M {x:g} {end_y:g} A {width:g} {width:g} 0 0 {sweep} {x + width:g} {y:g}" class="thin"/>'
    )


def door_v(x: float, y: float, width: float = 30, swing: int = 1) -> str:
    """Door in a vertical wall, hinged at y and swinging horizontally."""
    end_x = x + swing * width
    sweep = 0 if swing > 0 else 1
    return (
        line(x, y - 2, x, y + width + 2, "thin", f'stroke="white" stroke-width="6"')
        + line(x, y, end_x, y, "thin")
        + f'<path d="M {end_x:g} {y:g} A {width:g} {width:g} 0 0 {sweep} {x:g} {y + width:g}" class="thin"/>'
    )


def window_h(x: float, y: float, width: float) -> str:
    return (
        line(x, y, x + width, y, "thin", 'stroke="white" stroke-width="10"')
        + line(x, y - 2, x + width, y - 2, "window")
        + line(x, y + 2, x + width, y + 2, "window")
    )


def window_v(x: float, y: float, height: float) -> str:
    return (
        line(x, y, x, y + height, "thin", 'stroke="white" stroke-width="10"')
        + line(x - 2, y, x - 2, y + height, "window")
        + line(x + 2, y, x + 2, y + height, "window")
    )


def stair(x: float, y: float, w: float, h: float, up: str) -> str:
    parts = [rect(x, y, w, h, "stair")]
    steps = 12
    for i in range(1, steps):
        yy = y + h * i / steps
        parts.append(line(x, yy, x + w, yy, "thin"))
    if up == "rear":
        parts.append(line(x + w / 2, y + h - 12, x + w / 2, y + 15, "thin", 'stroke="#35635f" marker-end="url(#arrow)"'))
        parts.append(txt(x + w / 2, y + h - 18, "UP", "note"))
    else:
        parts.append(line(x + w / 2, y + 12, x + w / 2, y + h - 15, "thin", 'stroke="#35635f" marker-end="url(#arrow)"'))
        parts.append(txt(x + w / 2, y + 18, "UP", "note"))
    return "".join(parts)


def dim_h(x1: float, x2: float, y: float, label: str) -> str:
    return (
        line(x1, y, x2, y, "thin") + line(x1, y - 5, x1, y + 5, "thin")
        + line(x2, y - 5, x2, y + 5, "thin") + txt((x1 + x2) / 2, y - 6, label, "dim")
    )


def dim_v(x: float, y1: float, y2: float, label: str) -> str:
    return (
        line(x, y1, x, y2, "thin") + line(x - 5, y1, x + 5, y1, "thin")
        + line(x - 5, y2, x + 5, y2, "thin")
        + f'<text x="{x + 10:g}" y="{(y1 + y2) / 2:g}" class="dim" transform="rotate(90 {x + 10:g} {(y1 + y2) / 2:g})" text-anchor="middle">{escape(label)}</text>'
    )


def scale_bar(x: float, y: float, scale: float = FT) -> str:
    length = 10 * scale
    return (
        line(x, y, x + length, y, "thin", 'stroke="#20201f" stroke-width="2"')
        + line(x, y - 5, x, y + 5, "thin") + line(x + length / 2, y - 5, x + length / 2, y + 5, "thin")
        + line(x + length, y - 5, x + length, y + 5, "thin")
        + txt(x, y + 15, "0", "tiny") + txt(x + length / 2, y + 15, "5", "tiny")
        + txt(x + length, y + 15, "10 FT", "tiny")
    )


def title_block(width: int, y: float, title: str, subtitle: str) -> str:
    return txt(35, y, title, "title", "start") + txt(width - 35, y + 18, subtitle, "subtitle", "end")


def plan_base(title: str, subtitle: str, include_porch: bool) -> tuple[list[str], tuple[float, float, float, float]]:
    width, height = 360, 760
    x, rear_y = 84, 74
    body_w, body_h = 16 * FT, 44 * FT
    front_y = rear_y + body_h
    parts = [svg_open(width, height, title)]
    if include_porch:
        parts.append(rect(x, front_y, body_w, 6 * FT, "thin", 'fill="#9c3b2e" fill-opacity=".05"'))
        parts.append(txt(x + body_w / 2, front_y + 36, "COVERED PORCH", "room"))
        parts.append(txt(x + body_w / 2, front_y + 50, "6'-0\" DEEP", "note"))
        for cx in (x + 18, x + body_w - 18):
            parts.append(f'<circle cx="{cx:g}" cy="{front_y + 61:g}" r="5" fill="{INK}"/>')
    parts.append(rect(x, rear_y, body_w, body_h, "wall"))
    parts.append(dim_h(x, x + body_w, rear_y - 25, "16'-0\""))
    parts.append(dim_v(x + body_w + 27, rear_y, front_y + (6 * FT if include_porch else 0), "50'-0\" INCLUDING PORCH" if include_porch else "44'-0\" CONDITIONED"))
    parts.append(title_block(width, 714, title, subtitle))
    parts.append(scale_bar(35, 690))
    return parts, (x, rear_y, body_w, body_h)


def build_floor_1() -> str:
    parts, (x, y, w, h) = plan_base("LEVEL 1 - LOWER FLAT", "1 BR / 1 BA / APPROX. 650 SF", True)
    front = y + h
    core_top = y + 150
    core_bottom = y + 252
    hall_x = x + 132
    stair_x = x + 138
    stair_y = y + 366
    stair_w = 48
    stair_h = 162

    parts += [
        rect(x + 4, y + 4, 128, 146, "zone-lower", 'stroke="none"'),
        rect(x + 4, core_top, w - 8, core_bottom - core_top, "zone-lower", 'stroke="none"'),
        line(hall_x, y, hall_x, core_top, "iw"),
        line(x, core_top, hall_x, core_top, "iw"),
        line(x, core_bottom, x + w, core_bottom, "iw"),
        line(x + 60, core_top, x + 60, core_bottom, "iw"),
        line(x + 120, core_top, x + 120, core_bottom, "iw"),
        rect(x + 4, core_top + 4, 56, core_bottom - core_top - 8, "wet", 'stroke="none"'),
        rect(x + 60, core_top + 4, 60, core_bottom - core_top - 8, "wet", 'stroke="none"'),
        stair(stair_x, stair_y, stair_w, stair_h, "rear"),
        line(stair_x, stair_y, stair_x, front, "iw"),
        txt(x + 62, y + 62, ["BEDROOM", "11'-0\" x 12'-6\""], "room"),
        txt(x + 162, y + 68, ["REAR HALL", "TO PATIO"], "note"),
        txt(x + 30, core_top + 42, ["BATH", "5' x 8'-6\""], "room"),
        txt(x + 90, core_top + 40, ["LAUNDRY", "/ MECH"], "room"),
        txt(x + 156, core_top + 44, "HALL", "room"),
        txt(x + 82, core_bottom + 82, ["OPEN LIVING", "+ KITCHEN / DINING"], "room"),
        txt(stair_x + stair_w / 2, stair_y + 92, ["PRIVATE", "UPPER STAIR", "36\" CLEAR"], "tiny"),
        txt(x + 62, front - 35, "LOWER ENTRY", "note"),
        txt(stair_x + 24, front + 66, "UPPER ENTRY", "note"),
        txt(x + 60, front + 58, "NO-STEP", "subtitle"),
        window_h(x + 42, y, 48),
        window_v(x, y + 55, 42),
        window_v(x + w, y + 55, 42),
        window_h(x + 35, front, 48),
        door_h(x + 45, front, 32, -1),
        door_h(stair_x + 8, front, 32, -1),
        door_h(x + 143, y, 32, 1),
        door_v(hall_x, y + 105, 30, -1),
        door_h(x + 18, core_bottom, 28, 1),
        door_h(x + 75, core_bottom, 28, 1),
        door_h(x + 145, core_bottom, 28, 1),
        rect(x + 8, core_top - 37, 42, 34, "thin"),
        txt(x + 29, core_top - 16, "CLOSET", "tiny"),
    ]
    parts.append("</svg>")
    return "".join(parts)


def build_floor_2() -> str:
    parts, (x, y, w, h) = plan_base("LEVEL 2 - UPPER FLAT", "LEVEL 1 OF UPPER / APPROX. 704 SF", False)
    front = y + h
    core_top = y + 150
    core_bottom = y + 252
    hall_x = x + 132
    stair_x = x + 138
    stair_y = y + 366
    stair_w = 48
    stair_h = 162

    parts += [
        rect(x + 4, y + 4, w - 8, h - 8, "zone-upper", 'stroke="none"'),
        line(hall_x, y, hall_x, core_top, "iw"),
        line(x, core_top, hall_x, core_top, "iw"),
        line(x, core_bottom, x + w, core_bottom, "iw"),
        line(x + 60, core_top, x + 60, core_bottom, "iw"),
        line(x + 102, core_top, x + 102, core_bottom, "iw"),
        line(x + 132, core_top, x + 132, core_bottom, "iw"),
        rect(x + 4, core_top + 4, 56, core_bottom - core_top - 8, "wet", 'stroke="none"'),
        rect(x + 60, core_top + 4, 42, core_bottom - core_top - 8, "wet", 'stroke="none"'),
        rect(x + 102, core_top + 4, 30, core_bottom - core_top - 8, "wet", 'stroke="none"'),
        stair(stair_x, stair_y, stair_w, stair_h, "front"),
        line(stair_x, stair_y, stair_x, front, "iw"),
        door_v(stair_x, stair_y + 5, 30, -1),
        txt(x + 62, y + 62, ["BEDROOM 1", "11'-0\" x 12'-6\""], "room"),
        txt(x + 162, y + 64, ["HALL", "BED ACCESS"], "note"),
        txt(x + 30, core_top + 42, ["FULL BATH", "5' x 8'-6\""], "room"),
        txt(x + 81, core_top + 38, ["POWDER", "3'-6\""], "room"),
        txt(x + 117, core_top + 38, ["W/D", "CL."], "room"),
        txt(x + 156, core_top + 42, "HALL", "room"),
        txt(x + 82, core_bottom + 82, ["OPEN LIVING", "+ KITCHEN / DINING"], "room"),
        txt(stair_x + stair_w / 2, stair_y + 90, ["TO ATTIC", "36\" CLEAR"], "tiny"),
        txt(x + 104, stair_y + 4, ["ENTRY FROM", "LEVEL 1"], "tiny"),
        window_h(x + 42, y, 48),
        window_v(x, y + 55, 42),
        window_v(x + w, y + 55, 42),
        window_h(x + 42, front, 46),
        window_h(x + 102, front, 46),
        door_v(hall_x, y + 105, 30, -1),
        door_h(x + 18, core_bottom, 28, 1),
        door_h(x + 67, core_bottom, 26, 1),
        door_h(x + 104, core_bottom, 24, 1),
        door_h(x + 145, core_bottom, 28, 1),
        rect(x + 8, core_top - 37, 42, 34, "thin"),
        txt(x + 29, core_top - 16, "CLOSET", "tiny"),
        txt(35, 653, ["STACKED WET CORE", "ALIGNS WITH LEVEL 1", "ONE-HOUR UNIT SEPARATION"], "tiny", "start", 10),
    ]
    parts.append("</svg>")
    return "".join(parts)


def build_attic() -> str:
    width, height = 420, 650
    x, y = 92, 70
    roof_w, usable_w, length = 16 * FT, 10 * FT, 32 * FT
    usable_x = x + 3 * FT
    front = y + length
    bedroom_end = y + 230
    parts = [svg_open(width, height, "Attic half-story plan")]
    parts += [
        rect(x, y, roof_w, length, "thin"),
        rect(x, y, 3 * FT, length, "storage", 'stroke="none"'),
        rect(usable_x + usable_w, y, 3 * FT, length, "storage", 'stroke="none"'),
        line(usable_x, y, usable_x, front, "dash"),
        line(usable_x + usable_w, y, usable_x + usable_w, front, "dash"),
        txt(x + 18, y + 190, ["KNEE-WALL", "STORAGE"], "tiny"),
        txt(x + roof_w - 18, y + 190, ["KNEE-WALL", "STORAGE"], "tiny"),
        line(usable_x, bedroom_end, usable_x + usable_w, bedroom_end, "iw"),
        door_h(usable_x + 47, bedroom_end, 30, 1),
        rect(usable_x + 76, y + 242, 44, front - y - 242, "stair"),
        stair(usable_x + 78, y + 252, 40, front - y - 254, "front"),
        rect(usable_x + 70, y + 232, 86, front - y - 220, "thin", 'fill="#35635f" fill-opacity=".04" stroke="#35635f"'),
        txt(usable_x + 113, y + 246, ["SIDE STAIR", "DORMER ABOVE"], "subtitle"),
        txt(usable_x + usable_w / 2, y + 92, ["BEDROOM 2", "REAR-GABLE EGRESS WINDOW"], "room"),
        txt(usable_x + 37, y + 171, ["CLOSET", "3' x 5'"], "tiny"),
        rect(usable_x + 6, y + 142, 36, 60, "thin"),
        txt(usable_x + 32, y + 286, ["LANDING /", "PRIVACY HALL"], "room"),
        txt(usable_x + 60, y + 324, "6'-8\" MIN HEADROOM", "subtitle"),
        window_h(usable_x + 34, y, 52),
        window_v(x + roof_w, y + 278, 55),
        dim_h(x, x + roof_w, y - 23, "16'-0\" ROOF WIDTH"),
        dim_h(usable_x, usable_x + usable_w, front + 22, "10'-0\" BETWEEN 3' KNEE WALLS"),
        dim_v(x + roof_w + 28, y, front, "32'-0\" USABLE LENGTH"),
        txt(35, 500, ["ATTIC USABLE AREA", "10' x 32' = 320 SF", "LESS 42 SF STAIR OPENING", "APPROX. 278 SF"], "note", "start", 12),
        title_block(width, 594, "ATTIC HALF-STORY - UPPER FLAT", "BEDROOM 2 / APPROX. 278 USABLE SF"),
        scale_bar(35, 568),
    ]
    parts.append("</svg>")
    return "".join(parts)


def build_site() -> str:
    width, height = 390, 940
    scale = 7
    lot_x, lot_y = 105, 65
    lot_w, lot_h = 25 * scale, 100 * scale
    building_w, building_h = 16 * scale, 50 * scale
    building_x = lot_x + 4.5 * scale
    building_front = lot_y + lot_h - 15 * scale
    building_y = building_front - building_h
    porch_h = 6 * scale
    body_h = 44 * scale
    parts = [svg_open(width, height, "Porchlight site plan")]
    parts += [
        rect(lot_x, lot_y, lot_w, lot_h, "dash"),
        rect(building_x, building_y, building_w, body_h, "thin", 'fill="#35635f" fill-opacity=".08" stroke="#20201f" stroke-width="2.5"'),
        rect(building_x, building_y + body_h, building_w, porch_h, "thin", 'fill="#9c3b2e" fill-opacity=".10" stroke="#20201f" stroke-width="2"'),
        txt(building_x + building_w / 2, building_y + body_h / 2, ["TWO-FAMILY", "16' x 44' CONDITIONED"], "room"),
        txt(building_x + building_w / 2, building_y + body_h + 27, "6' COVERED PORCH", "tiny"),
        line(lot_x, building_front, lot_x + lot_w, building_front, "dash"),
        txt(lot_x + lot_w + 12, building_front - 4, "15' FRONT SETBACK", "tiny", "start"),
        rect(building_x + 14, building_y - 74, building_w - 28, 62, "thin", 'fill="#9c3b2e" fill-opacity=".04"'),
        txt(building_x + building_w / 2, building_y - 42, "10' x 12' REAR PATIO", "tiny"),
        rect(lot_x + 5, building_y - 70, 42, 56, "thin", 'fill="#35635f" fill-opacity=".05"'),
        txt(lot_x + 26, building_y - 49, ["4 CARTS", "TRASH +", "RECYCLE"], "tiny"),
        line(building_x + building_w / 2, building_front + 4, building_x + building_w / 2, lot_y + lot_h + 38, "thin", 'stroke="#9c3b2e" stroke-width="7" stroke-opacity=".32"'),
        txt(building_x + building_w / 2 + 14, lot_y + lot_h + 27, "LEVEL WALK", "tiny", "start"),
        rect(lot_x - 18, lot_y + lot_h + 12, lot_w + 36, 35, "thin", 'fill="#d9d5cc" stroke="none"'),
        txt(lot_x + lot_w / 2, lot_y + lot_h + 34, "PUBLIC SIDEWALK", "note"),
        rect(lot_x - 18, lot_y + lot_h + 49, lot_w + 36, 38, "thin", 'fill="#77736c" fill-opacity=".16" stroke="none"'),
        txt(lot_x + lot_w / 2, lot_y + lot_h + 73, "STREET", "room"),
        dim_h(lot_x, lot_x + lot_w, lot_y - 24, "25'-0\" LOT"),
        dim_v(lot_x - 25, lot_y, lot_y + lot_h, "100'-0\" LOT"),
        dim_h(lot_x, building_x, building_y + 205, "4'-6\""),
        dim_h(building_x + building_w, lot_x + lot_w, building_y + 205, "4'-6\""),
        line(330, 105, 330, 55, "thin", 'stroke="#20201f" marker-end="url(#arrow)"'),
        txt(330, 123, "N", "title"),
        txt(70, 550, ["NO DRIVEWAY", "INTERNAL STAIR ONLY", "BOTH ENTRIES AT PORCH"], "subtitle", "middle", 11),
        title_block(width, 905, "SITE PLAN", "25' x 100' TEST LOT / 16' x 50' ENVELOPE"),
        scale_bar(220, 860, scale),
    ]
    parts.append("</svg>")
    return "".join(parts)


def build_section() -> str:
    width, height = 780, 520
    parts = [svg_open(width, height, "Stair and roof sections")]

    # A-A: longitudinal section through the stacked private stair.
    gx, ground = 55, 408
    run = 13.5 * FT
    l2 = ground - 9.5 * FT
    attic = l2 - 9 * FT
    parts += [
        txt(55, 34, "A-A  PRIVATE STAIR SECTION", "title", "start"),
        line(gx, ground, gx + 310, ground, "iw"),
        line(gx + 38, l2, gx + 38 + 260, l2, "iw", 'stroke-width="7"'),
        line(gx + 38, attic, gx + 38 + 260, attic, "iw", 'stroke-width="7"'),
        line(gx + 80, ground, gx + 80 + run, l2, "iw", 'stroke="#35635f" stroke-width="4"'),
        line(gx + 80 + run, l2, gx + 80, attic, "iw", 'stroke="#35635f" stroke-width="4"'),
        line(gx + 80, ground, gx + 80, attic - 55, "iw"),
        line(gx + 80 + run, l2, gx + 80 + run, attic - 55, "iw"),
        line(gx + 55, attic - 55, gx + 80, attic - 78, "iw"),
        line(gx + 80, attic - 78, gx + 80 + run + 30, attic - 78, "iw"),
        line(gx + 80 + run + 30, attic - 78, gx + 80 + run, attic - 55, "iw"),
        txt(gx + 80 + run / 2, ground - 50, ["L1 -> L2", "13'-6\" RUN", "36\" CLEAR"], "note"),
        txt(gx + 80 + run / 2, l2 - 50, ["L2 -> ATTIC", "REVERSED FLIGHT"], "note"),
        txt(gx + 80 + run + 18, attic - 91, "SIDE STAIR DORMER", "subtitle"),
        line(gx + 80 + run - 8, attic - 78, gx + 80 + run - 8, attic + 2, "thin", 'stroke="#9c3b2e" stroke-width="2"'),
        txt(gx + 80 + run - 20, attic - 30, "6'-8\" MIN", "subtitle", "end"),
        dim_v(gx + 18, l2, ground, "9'-6\" FLOOR TO FLOOR"),
        dim_v(gx + 18, attic, l2, "9'-0\" FLOOR TO FLOOR"),
        txt(gx + 300, ground - 6, "SLAB ON GRADE", "note", "end"),
        txt(gx + 300, l2 - 9, "1-HOUR UNIT SEPARATION", "subtitle", "end"),
        txt(gx + 300, attic - 9, "ATTIC FLOOR", "note", "end"),
    ]

    # B-B: transverse gable and dormer/headroom check.
    bx, bground = 455, 408
    bw = 16 * FT
    bl2 = bground - 9.5 * FT
    battic = bl2 - 9 * FT
    ridge = battic - 8 * FT
    eave = battic
    midpoint = (ridge + eave) / 2
    knee_l, knee_r = bx + 3 * FT, bx + 13 * FT
    parts += [
        txt(430, 34, "B-B  ROOF / HEADROOM SECTION", "title", "start"),
        line(bx, bground, bx + bw, bground, "iw", 'stroke-width="7"'),
        line(bx, bl2, bx + bw, bl2, "iw", 'stroke-width="7"'),
        line(bx, battic, bx + bw, battic, "iw", 'stroke-width="7"'),
        f'<polyline points="{bx:g},{battic:g} {bx + bw / 2:g},{ridge:g} {bx + bw:g},{battic:g}" class="iw" style="stroke-width:6"/>',
        line(knee_l, battic, knee_l, battic - 3 * FT, "iw"),
        line(knee_r, battic, knee_r, battic - 3 * FT, "iw"),
        rect(knee_r - 44, battic - 88, 72, 88, "thin", 'fill="#35635f" fill-opacity=".04" stroke="#35635f" stroke-width="2"'),
        line(knee_r - 44, battic - 88, knee_r + 28, battic - 88, "iw"),
        txt(knee_r - 8, battic - 96, "STAIR DORMER", "subtitle"),
        line(knee_r - 30, battic, knee_r - 30, battic - 80, "thin", 'stroke="#9c3b2e" stroke-width="2"'),
        txt(knee_r - 35, battic - 42, "6'-8\"", "subtitle", "end"),
        dim_h(bx, bx + bw, bground + 27, "16'-0\" BUILDING WIDTH"),
        dim_h(knee_l, knee_r, battic + 24, "10'-0\" USABLE WIDTH"),
        dim_v(bx + bw + 34, battic, bground, "18'-6\" TO ATTIC FLOOR"),
        dim_v(bx + bw + 66, ridge, bground, "26'-6\" RIDGE"),
        line(bx + bw + 2, midpoint, bx + bw + 88, midpoint, "dash"),
        txt(width - 25, midpoint + 3, ["22'-6\" ACTUAL", "ROOF MIDPOINT", "< 35'-0\" MAX"], "subtitle", "end", 11),
        txt(bx + bw / 2, (battic + bl2) / 2, "UPPER FLAT", "room"),
        txt(bx + bw / 2, (bl2 + bground) / 2, "LOWER FLAT", "room"),
        txt(bx + bw / 2, battic - 18, "ATTIC BEDROOM", "room"),
        txt(bx + 17, battic - 18, "3' KNEE", "tiny"),
        txt(bx + bw - 17, battic - 18, "3' KNEE", "tiny"),
    ]
    parts += [
        line(35, 442, 745, 442, "thin"),
        txt(35, 466, "STAIR + ROOF SECTIONS", "title", "start"),
        txt(745, 466, "SCHEMATIC - NOT FOR CONSTRUCTION", "subtitle", "end"),
        txt(35, 490, "INVARIANTS: 36\" CLEAR / 6'-8\" MIN HEADROOM / 8-1/4\" MAX RISER / 9\" MIN TREAD / 36\" LANDINGS", "note", "start"),
    ]
    parts.append("</svg>")
    return "".join(parts)


def write(name: str, content: str) -> None:
    path = HERE / name
    path.write_text(content, encoding="utf-8")
    print(f"wrote {path}")


def main() -> None:
    write("site.svg", build_site())
    write("floor-1.svg", build_floor_1())
    write("floor-2.svg", build_floor_2())
    write("attic.svg", build_attic())
    write("section.svg", build_section())


if __name__ == "__main__":
    main()
