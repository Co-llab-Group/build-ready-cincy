#!/usr/bin/env python3
"""Generate coordinated reference drawings for Stackhouse and Courtstack.

The generated SVGs are the geometric source of truth for the AI presentation
passes.  They are schematic competition drawings, not permit documents.
"""

from __future__ import annotations

from html import escape
from pathlib import Path


HERE = Path(__file__).resolve().parent
FT = 10
INK = "#20201f"
MUTED = "#69645c"
BRICK = "#9c3b2e"
TEAL = "#35635f"
PAPER = "#fff"


STYLE = """
<style>
  .wall { fill:none; stroke:#20201f; stroke-width:8; stroke-linejoin:miter; }
  .party { fill:none; stroke:#20201f; stroke-width:10; }
  .iw { fill:none; stroke:#20201f; stroke-width:3; }
  .thin { fill:none; stroke:#77736c; stroke-width:1.5; }
  .dash { fill:none; stroke:#77736c; stroke-width:1.5; stroke-dasharray:7 5; }
  .window { fill:none; stroke:#6f9baa; stroke-width:2; }
  .room { font:600 11px ui-monospace,'SF Mono',Menlo,monospace; fill:#393733; letter-spacing:.45px; }
  .note { font:9px ui-monospace,'SF Mono',Menlo,monospace; fill:#69645c; letter-spacing:.2px; }
  .tiny { font:8px ui-monospace,'SF Mono',Menlo,monospace; fill:#69645c; }
  .dim { font:9px ui-monospace,'SF Mono',Menlo,monospace; fill:#69645c; }
  .title { font:700 14px ui-monospace,'SF Mono',Menlo,monospace; fill:#20201f; letter-spacing:.5px; }
  .subtitle { font:9px ui-monospace,'SF Mono',Menlo,monospace; fill:#9c3b2e; letter-spacing:.55px; }
  .flat-a { fill:#9c3b2e; fill-opacity:.075; }
  .flat-b { fill:#35635f; fill-opacity:.075; }
  .flat-c { fill:#b68a42; fill-opacity:.075; }
  .wet { fill:#b9d8e3; fill-opacity:.24; }
  .stair { fill:#35635f; fill-opacity:.13; stroke:#35635f; stroke-width:1.5; }
  .storage { fill:#9c3b2e; fill-opacity:.06; }
</style>
"""


def svg_open(width: int, height: int, title: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="svg-title">'
        f'<title id="svg-title">{escape(title)}</title>{STYLE}'
        '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" '
        'markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{TEAL}"/></marker></defs>'
        f'<rect width="{width}" height="{height}" fill="{PAPER}"/>'
    )


def txt(x: float, y: float, value: str | list[str], cls: str = "note", anchor: str = "middle", gap: float = 12) -> str:
    lines = value if isinstance(value, list) else [value]
    spans = "".join(
        f'<tspan x="{x:g}" dy="{0 if index == 0 else gap:g}">{escape(line)}</tspan>'
        for index, line in enumerate(lines)
    )
    return f'<text x="{x:g}" y="{y:g}" class="{cls}" text-anchor="{anchor}">{spans}</text>'


def line(x1: float, y1: float, x2: float, y2: float, cls: str = "iw", extra: str = "") -> str:
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" class="{cls}" {extra}/>'


def rect(x: float, y: float, width: float, height: float, cls: str = "thin", extra: str = "") -> str:
    return f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" class="{cls}" {extra}/>'


def door_h(x: float, y: float, width: float = 30, swing: int = 1) -> str:
    end_y = y + swing * width
    sweep = 1 if swing > 0 else 0
    return (
        line(x - 2, y, x + width + 2, y, "thin", 'stroke="white" stroke-width="7"')
        + line(x, y, x, end_y, "thin")
        + f'<path d="M {x:g} {end_y:g} A {width:g} {width:g} 0 0 {sweep} {x + width:g} {y:g}" class="thin"/>'
    )


def door_v(x: float, y: float, width: float = 30, swing: int = 1) -> str:
    end_x = x + swing * width
    sweep = 0 if swing > 0 else 1
    return (
        line(x, y - 2, x, y + width + 2, "thin", 'stroke="white" stroke-width="7"')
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


def stair_run(x: float, y: float, width: float, height: float, direction: str, label: str = "UP") -> str:
    parts = [rect(x, y, width, height, "stair")]
    steps = 13
    for index in range(1, steps):
        yy = y + height * index / steps
        parts.append(line(x, yy, x + width, yy, "thin"))
    if direction == "rear":
        parts.append(line(x + width / 2, y + height - 12, x + width / 2, y + 14, "thin", 'stroke="#35635f" marker-end="url(#arrow)"'))
        parts.append(txt(x + width / 2, y + height - 18, label, "tiny"))
    else:
        parts.append(line(x + width / 2, y + 12, x + width / 2, y + height - 14, "thin", 'stroke="#35635f" marker-end="url(#arrow)"'))
        parts.append(txt(x + width / 2, y + 20, label, "tiny"))
    return "".join(parts)


def dim_h(x1: float, x2: float, y: float, label: str) -> str:
    return (
        line(x1, y, x2, y, "thin") + line(x1, y - 5, x1, y + 5, "thin")
        + line(x2, y - 5, x2, y + 5, "thin") + txt((x1 + x2) / 2, y - 6, label, "dim")
    )


def dim_v(x: float, y1: float, y2: float, label: str) -> str:
    mid = (y1 + y2) / 2
    return (
        line(x, y1, x, y2, "thin") + line(x - 5, y1, x + 5, y1, "thin")
        + line(x - 5, y2, x + 5, y2, "thin")
        + f'<text x="{x + 10:g}" y="{mid:g}" class="dim" transform="rotate(90 {x + 10:g} {mid:g})" text-anchor="middle">{escape(label)}</text>'
    )


def scale_bar(x: float, y: float, scale: float = FT) -> str:
    length = 10 * scale
    return (
        line(x, y, x + length, y, "thin", 'stroke="#20201f" stroke-width="2"')
        + line(x, y - 5, x, y + 5, "thin")
        + line(x + length / 2, y - 5, x + length / 2, y + 5, "thin")
        + line(x + length, y - 5, x + length, y + 5, "thin")
        + txt(x, y + 15, "0", "tiny") + txt(x + length / 2, y + 15, "5", "tiny")
        + txt(x + length, y + 15, "10 FT", "tiny")
    )


def title_block(width: int, y: float, title: str, subtitle: str) -> str:
    return txt(35, y, title, "title", "start") + txt(width - 35, y + 18, subtitle, "subtitle", "end")


def north_arrow(x: float, y: float) -> str:
    return line(x, y + 48, x, y, "thin", 'stroke="#20201f" marker-end="url(#arrow)"') + txt(x, y + 67, "N", "title")


def stackhouse_plan_base(title: str, subtitle: str, depth_ft: int, porch: bool) -> tuple[list[str], tuple[float, float, float, float]]:
    width, height = 450, 650
    x, y = 98, 55
    w, h = 24 * FT, depth_ft * FT
    front = y + h
    parts = [svg_open(width, height, title), rect(x, y, w, h, "wall")]
    if porch:
        parts += [
            rect(x, front, w, 6 * FT, "thin", 'fill="#9c3b2e" fill-opacity=".05"'),
            txt(x + w / 2, front + 30, "COVERED PORCH", "room"),
        ]
        for column_x in (x + 18, x + w - 18):
            parts.append(f'<circle cx="{column_x:g}" cy="{front + 52:g}" r="5" fill="{INK}"/>')
    parts += [
        dim_h(x, x + w, y - 22, "24'-0\""),
        dim_v(x + w + 24, y, front + (6 * FT if porch else 0), f"{depth_ft + (6 if porch else 0)}'-0\" INCLUDING PORCH" if porch else f"{depth_ft}'-0\""),
        scale_bar(35, 598),
        title_block(width, 625, title, subtitle),
    ]
    return parts, (x, y, w, h)


def stackhouse_floor_1() -> str:
    parts, (x, y, w, h) = stackhouse_plan_base("LEVEL 1 - FLAT A", "2 BR / 1 BA / APPROX. 870 SF", 44, True)
    front = y + h
    stair_x, stair_y, stair_w, stair_h = x + 198, y + 272, 42, 168
    bed_line, core_line = y + 155, y + 270
    hall_l, hall_r = x + 102, x + 132
    parts += [
        rect(x + 4, y + 4, w - 8, h - 8, "flat-a", 'stroke="none"'),
        rect(stair_x, stair_y, stair_w, stair_h, "stair"),
        line(x, bed_line, x + w, bed_line, "iw"),
        line(hall_l, y, hall_l, bed_line, "iw"),
        line(hall_r, y, hall_r, bed_line, "iw"),
        line(x, core_line, stair_x, core_line, "iw"),
        line(hall_l, bed_line, hall_l, core_line, "iw"),
        line(hall_r, bed_line, hall_r, core_line, "iw"),
        line(x + 52, bed_line, x + 52, core_line, "iw"),
        rect(x + 4, bed_line + 4, 48, core_line - bed_line - 8, "wet", 'stroke="none"'),
        rect(x + 56, bed_line + 4, 46, core_line - bed_line - 8, "wet", 'stroke="none"'),
        stair_run(stair_x + 3, stair_y + 3, stair_w - 6, stair_h - 6, "rear"),
        txt(x + 51, y + 55, "BEDROOM 1", "room"), txt(x + 51, y + 75, "10'-2\" x 13'-0\"", "tiny"),
        txt(x + 186, y + 55, "BEDROOM 2", "room"), txt(x + 186, y + 75, "10'-8\" x 13'-0\"", "tiny"),
        txt((hall_l + hall_r) / 2, y + 72, ["REAR", "HALL"], "tiny"),
        txt(x + 26, bed_line + 46, ["BATH", "5' x 9'"], "room"),
        txt(x + 77, bed_line + 43, ["LAUNDRY", "/ MECH"], "room"),
        txt((hall_l + hall_r) / 2, bed_line + 55, "HALL", "tiny"),
        txt(x + 96, core_line + 90, ["OPEN LIVING", "+ KITCHEN / DINING"], "room"),
        txt(stair_x + stair_w / 2, stair_y + 93, ["ENCLOSED", "SHARED STAIR", "36\" CLEAR"], "tiny"),
        txt(x + 93, front - 25, "FLAT A ENTRY", "note"),
        txt(stair_x + stair_w / 2, front + 53, "UPPER FLATS", "note"),
        txt(x + 92, front + 53, "NO-STEP", "subtitle"),
        window_h(x + 25, y, 50), window_h(x + 145, y, 50),
        window_v(x, y + 45, 45), window_v(x + w, y + 45, 45),
        window_h(x + 35, front, 60), window_h(x + 112, front, 55),
        door_h(x + 78, front, 32, -1), door_h(stair_x + 5, front, 30, -1),
        door_h(x + 102, y, 32, 1),
        door_v(hall_l, y + 102, 28, -1), door_v(hall_r, y + 102, 28, 1),
        door_v(hall_l, bed_line + 58, 28, -1),
        door_v(hall_r, bed_line + 58, 28, 1),
        rect(x + 12, bed_line - 34, 42, 30, "thin"), rect(x + 186, bed_line - 34, 42, 30, "thin"),
        txt(x + 33, bed_line - 16, "CLOSET", "tiny"), txt(x + 207, bed_line - 16, "CLOSET", "tiny"),
        txt(35, 560, ["TWO DISTINCT PORCH DOORS", "FLAT A NEVER OPENS INTO STAIR", "REAR EXIT FROM COMMON HALL"], "subtitle", "start", 11),
    ]
    parts.append("</svg>")
    return "".join(parts)


def stackhouse_floor_2() -> str:
    parts, (x, y, w, h) = stackhouse_plan_base("LEVEL 2 - FLAT B", "2 BR / 1 BA / APPROX. 900 SF", 44, False)
    front = y + h
    stair_x, stair_y, stair_w, stair_h = x + 198, y + 272, 42, 168
    bed_line, core_line = y + 155, y + 270
    hall_l, hall_r = x + 102, x + 132
    parts += [
        rect(x + 4, y + 4, w - 8, h - 8, "flat-b", 'stroke="none"'),
        line(x, bed_line, x + w, bed_line, "iw"), line(hall_l, y, hall_l, bed_line, "iw"), line(hall_r, y, hall_r, bed_line, "iw"),
        line(x, core_line, stair_x, core_line, "iw"), line(hall_l, bed_line, hall_l, core_line, "iw"),
        line(hall_r, bed_line, hall_r, core_line, "iw"), line(x + 52, bed_line, x + 52, core_line, "iw"),
        rect(x + 4, bed_line + 4, 48, core_line - bed_line - 8, "wet", 'stroke="none"'),
        rect(x + 56, bed_line + 4, 46, core_line - bed_line - 8, "wet", 'stroke="none"'),
        stair_run(stair_x + 3, stair_y + 3, stair_w - 6, stair_h - 6, "front", "UP"),
        door_v(stair_x, stair_y + 2, 30, -1),
        txt(x + 51, y + 55, "BEDROOM 1", "room"), txt(x + 51, y + 75, "10'-2\" x 13'-0\"", "tiny"),
        txt(x + 186, y + 55, "BEDROOM 2", "room"), txt(x + 186, y + 75, "10'-8\" x 13'-0\"", "tiny"),
        txt((hall_l + hall_r) / 2, y + 72, ["REAR", "HALL"], "tiny"),
        txt(x + 26, bed_line + 46, ["BATH", "5' x 9'"], "room"),
        txt(x + 77, bed_line + 43, ["LAUNDRY", "/ STORAGE"], "room"),
        txt((hall_l + hall_r) / 2, bed_line + 55, "HALL", "tiny"),
        txt(x + 96, core_line + 90, ["OPEN LIVING", "+ KITCHEN / DINING"], "room"),
        txt(stair_x + stair_w / 2, stair_y + 93, ["SHARED STAIR", "DN TO L1", "UP TO L3"], "tiny"),
        window_h(x + 25, y, 50), window_h(x + 145, y, 50),
        window_v(x, y + 45, 45), window_v(x + w, y + 45, 45),
        window_h(x + 35, front, 58), window_h(x + 112, front, 58),
        door_v(hall_l, y + 102, 28, -1), door_v(hall_r, y + 102, 28, 1),
        door_v(hall_l, bed_line + 58, 28, -1), door_v(hall_r, bed_line + 58, 28, 1),
        rect(x + 12, bed_line - 34, 42, 30, "thin"), rect(x + 186, bed_line - 34, 42, 30, "thin"),
        txt(x + 33, bed_line - 16, "CLOSET", "tiny"), txt(x + 207, bed_line - 16, "CLOSET", "tiny"),
        txt(35, 560, ["PRIVATE FLAT B DOOR AT LANDING", "STACKED WET CORE", "DIRECT EGRESS WINDOWS IN BOTH BEDROOMS"], "subtitle", "start", 11),
    ]
    parts.append("</svg>")
    return "".join(parts)


def stackhouse_floor_3() -> str:
    width, height = 470, 620
    x, y, w, h = 105, 55, 24 * FT, 40 * FT
    front, usable_l, usable_r = y + h, x + 3 * FT, x + 21 * FT
    stair_x, stair_y, stair_w, stair_h = x + 198, y + 248, 42, 152
    bedroom_line, core_line = y + 160, y + 260
    parts = [svg_open(width, height, "Stackhouse Level 3")]
    parts += [
        rect(x, y, w, h, "thin"), rect(x, y, 3 * FT, h, "storage", 'stroke="none"'),
        rect(usable_r, y, 3 * FT, h, "storage", 'stroke="none"'),
        line(usable_l, y, usable_l, front, "dash"), line(usable_r, y, usable_r, front, "dash"),
        rect(usable_l + 4, y + 4, usable_r - usable_l - 8, h - 8, "flat-c", 'stroke="none"'),
        line(usable_l, bedroom_line, usable_r, bedroom_line, "iw"),
        line(usable_l, core_line, stair_x, core_line, "iw"),
        line(usable_l + 58, bedroom_line, usable_l + 58, core_line, "iw"),
        rect(usable_l + 4, bedroom_line + 4, 54, core_line - bedroom_line - 8, "wet", 'stroke="none"'),
        stair_run(stair_x + 3, stair_y + 3, stair_w - 6, stair_h - 6, "rear", "DN"),
        door_v(stair_x, stair_y + 3, 30, -1),
        txt((usable_l + usable_r) / 2, y + 72, ["BEDROOM", "REAR-GABLE EGRESS WINDOW"], "room"),
        txt(usable_l + 29, bedroom_line + 45, ["BATH", "5' x 8'"], "room"),
        txt(usable_l + 94, bedroom_line + 48, ["HALL", "+ STORAGE"], "room"),
        txt(usable_l + 88, core_line + 72, ["OPEN LIVING", "+ KITCHEN / DINING"], "room"),
        txt(stair_x + stair_w / 2, stair_y + 78, ["STAIR", "LANDING", "6'-8\" MIN"], "tiny"),
        txt(x + 15, y + 210, ["KNEE-WALL", "STORAGE"], "tiny"),
        txt(x + w - 15, y + 210, ["KNEE-WALL", "STORAGE"], "tiny"),
        rect(usable_l + 8, bedroom_line - 34, 44, 30, "thin"), txt(usable_l + 30, bedroom_line - 16, "CLOSET", "tiny"),
        door_h(usable_l + 74, bedroom_line, 30, 1), door_v(usable_l + 58, bedroom_line + 55, 28, 1),
        window_h(usable_l + 58, y, 62), window_h(usable_l + 36, front, 65),
        window_v(x + w, y + 300, 48),
        dim_h(x, x + w, y - 22, "24'-0\" ROOF WIDTH"),
        dim_h(usable_l, usable_r, front + 22, "18'-0\" BETWEEN 3' KNEE WALLS"),
        dim_v(x + w + 25, y, front, "40'-0\" ROOF LEVEL"),
        txt(35, 510, ["FLAT C - 1 BR / 1 BA / APPROX. 640 USABLE SF", "SIDE STAIR DORMER PROTECTS COMPLETE LANDING", "THREE FLATS TOTAL - APPROX. 2,410 SF"], "subtitle", "start", 11),
        scale_bar(35, 560), title_block(width, 588, "LEVEL 3 - FLAT C", "PARTLY WITHIN FRONT-GABLE ROOF"),
    ]
    parts.append("</svg>")
    return "".join(parts)


def stackhouse_site() -> str:
    width, height, scale = 430, 900, 7
    lot_x, lot_y = 110, 55
    lot_w, lot_h = 30 * scale, 100 * scale
    b_w, b_h = 24 * scale, 50 * scale
    b_x = lot_x + 3 * scale
    b_front = lot_y + lot_h - 15 * scale
    b_y = b_front - b_h
    parts = [svg_open(width, height, "Stackhouse site plan")]
    parts += [
        rect(lot_x, lot_y, lot_w, lot_h, "dash"),
        rect(b_x, b_y, b_w, 44 * scale, "thin", 'fill="#35635f" fill-opacity=".08" stroke="#20201f" stroke-width="2.5"'),
        rect(b_x, b_y + 44 * scale, b_w, 6 * scale, "thin", 'fill="#9c3b2e" fill-opacity=".10" stroke="#20201f" stroke-width="2"'),
        txt(b_x + b_w / 2, b_y + 150, ["THREE-FAMILY", "24' x 44' CONDITIONED"], "room"),
        txt(b_x + b_w / 2, b_y + 44 * scale + 25, "6' COVERED PORCH / TWO DOORS", "tiny"),
        line(lot_x, b_front, lot_x + lot_w, b_front, "dash"),
        txt(lot_x + lot_w + 10, b_front - 4, "15' FRONT SETBACK", "tiny", "start"),
        rect(b_x + 34, b_y - 80, 12 * scale, 14 * scale, "thin", 'fill="#9c3b2e" fill-opacity=".05"'),
        txt(b_x + b_w / 2, b_y - 37, ["12' x 14'", "COMMON PATIO"], "tiny"),
        rect(lot_x + 5, b_y - 75, 8 * scale, 8 * scale, "thin", 'fill="#35635f" fill-opacity=".06"'),
        txt(lot_x + 33, b_y - 44, ["6 CARTS", "+ BIKES"], "tiny"),
        line(b_x + 75, b_front + 3, b_x + 75, lot_y + lot_h + 32, "thin", 'stroke="#9c3b2e" stroke-width="7" stroke-opacity=".32"'),
        txt(b_x + 89, lot_y + lot_h + 24, "LEVEL WALK", "tiny", "start"),
        rect(lot_x - 18, lot_y + lot_h + 10, lot_w + 36, 34, "thin", 'fill="#d9d5cc" stroke="none"'),
        txt(lot_x + lot_w / 2, lot_y + lot_h + 31, "PUBLIC SIDEWALK", "note"),
        rect(lot_x - 18, lot_y + lot_h + 47, lot_w + 36, 38, "thin", 'fill="#77736c" fill-opacity=".16" stroke="none"'),
        txt(lot_x + lot_w / 2, lot_y + lot_h + 72, "STREET", "room"),
        dim_h(lot_x, lot_x + lot_w, lot_y - 22, "30'-0\" LOT"), dim_v(lot_x - 24, lot_y, lot_y + lot_h, "100'-0\" LOT"),
        dim_h(lot_x, b_x, b_y + 200, "3'-0\""), dim_h(b_x + b_w, lot_x + lot_w, b_y + 200, "3'-0\""),
        north_arrow(360, 75),
        txt(35, 540, ["NO DRIVEWAY", "NO EXTERIOR STAIR IN 3' SIDE YARD", "ENCLOSED SHARED STAIR INSIDE ENVELOPE"], "subtitle", "start", 11),
        scale_bar(235, 820, scale), title_block(width, 865, "SITE PLAN", "30' x 100' TEST LOT / 24' x 50' ENVELOPE"),
    ]
    parts.append("</svg>")
    return "".join(parts)


def stackhouse_section() -> str:
    width, height = 780, 520
    gx, ground = 52, 405
    l2, l3, eave, ridge = ground - 95, ground - 185, ground - 185, ground - 285
    depth = 44 * 8
    parts = [svg_open(width, height, "Stackhouse section")]
    parts += [
        txt(50, 30, "A-A  LONGITUDINAL SECTION", "title", "start"),
        line(gx, ground, gx + depth, ground, "iw", 'stroke-width="7"'),
        line(gx, l2, gx + depth, l2, "iw", 'stroke-width="7"'), line(gx, l3, gx + depth, l3, "iw", 'stroke-width="7"'),
        f'<polyline points="{gx:g},{eave:g} {gx + 95:g},{ridge:g} {gx + 190:g},{eave:g}" class="iw" style="stroke-width:6"/>',
        line(gx + 190, eave, gx + depth, eave, "iw"),
        line(gx - 48, ground, gx, ground, "iw"), line(gx - 48, ground, gx - 48, ground - 60, "iw"),
        line(gx - 48, ground - 60, gx + 30, ground - 60, "iw"),
        txt(gx + depth / 2, (ground + l2) / 2, "FLAT A", "room"),
        txt(gx + depth / 2, (l2 + l3) / 2, "FLAT B", "room"),
        txt(gx + 100, l3 - 28, "FLAT C WITHIN GABLE", "room"),
        txt(gx - 22, ground - 67, "COVERED PORCH", "tiny"), txt(gx + depth, ground - 7, "SLAB ON GRADE", "subtitle", "end"),
        line(gx + depth - 72, ground, gx + depth - 72, ridge + 45, "iw"),
        line(gx + depth - 68, ground - 10, gx + depth - 112, l2 + 8, "iw", 'stroke="#35635f" stroke-width="4"'),
        line(gx + depth - 112, l2 - 8, gx + depth - 68, l3 + 8, "iw", 'stroke="#35635f" stroke-width="4"'),
        txt(gx + depth - 92, (ground + l2) / 2, "SHARED STAIR", "tiny"),
        txt(gx + depth - 92, (l2 + l3) / 2, "REVERSED", "tiny"),
        dim_v(gx + depth + 20, l2, ground, "9'-6\""), dim_v(gx + depth + 45, l3, l2, "9'-0\""),
        dim_v(gx + depth + 76, ridge, ground, "28'-6\" RIDGE"),
        line(gx + depth + 4, (ridge + eave) / 2, gx + depth + 118, (ridge + eave) / 2, "dash"),
        txt(width - 18, (ridge + eave) / 2 + 4, ["23'-6\" ROOF MIDPOINT", "< 35'-0\" MAX"], "subtitle", "end", 11),
        dim_h(gx - 48, gx + depth, ground + 32, "50'-0\" TOTAL DEPTH INCLUDING PORCH"),
        line(35, 450, 745, 450, "thin"), txt(35, 474, "STACKHOUSE - BUILDING SECTION", "title", "start"),
        txt(745, 474, "SCHEMATIC - NOT FOR CONSTRUCTION", "subtitle", "end"),
        txt(35, 498, "INVARIANTS: ENCLOSED STACKED STAIR / PRIVATE FLAT DOORS / 36\" CLEAR / 6'-8\" MIN HEADROOM / NO BASEMENT", "note", "start"),
    ]
    parts.append("</svg>")
    return "".join(parts)


def courtstack_plan_base(title: str, subtitle: str, depth_ft: int, porch: bool) -> tuple[list[str], tuple[float, float, float, float]]:
    width, height = 510, 650
    x, y = 102, 55
    w, h = 28 * FT, depth_ft * FT
    front = y + h
    parts = [svg_open(width, height, title), rect(x, y, w, h, "wall"), line(x + w / 2, y, x + w / 2, front, "party")]
    if porch:
        parts += [rect(x, front, w, 6 * FT, "thin", 'fill="#9c3b2e" fill-opacity=".05"'), txt(x + w / 2, front + 30, "FULL-WIDTH COVERED PORCH - FOUR PRIVATE DOORS", "room")]
        for column_x in (x + 18, x + w / 2, x + w - 18):
            parts.append(f'<circle cx="{column_x:g}" cy="{front + 52:g}" r="5" fill="{INK}"/>')
    parts += [dim_h(x, x + w, y - 22, "28'-0\""), dim_v(x + w + 24, y, front + (60 if porch else 0), f"{depth_ft + (6 if porch else 0)}'-0\" INCLUDING PORCH" if porch else f"{depth_ft}'-0\""), scale_bar(35, 598), title_block(width, 625, title, subtitle)]
    return parts, (x, y, w, h)


def courtstack_floor_1() -> str:
    parts, (x, y, w, h) = courtstack_plan_base("LEVEL 1 - FLATS 1 + 2", "EACH 1 BR / 1 BA / APPROX. 550 SF", 44, True)
    front, half = y + h, w / 2
    stair_w, stair_h, stair_y = 38, 168, y + 272
    left_stair_x, right_stair_x = x, x + w - stair_w
    bed_line, core_line = y + 155, y + 270
    parts += [rect(x + 4, y + 4, half - 9, h - 8, "flat-a", 'stroke="none"'), rect(x + half + 5, y + 4, half - 9, h - 8, "flat-b", 'stroke="none"')]
    for side in (0, 1):
        sx = x + side * half
        mirror = -1 if side else 1
        stair_x = right_stair_x if side else left_stair_x
        corridor_x = sx + half - 26 if side == 0 else sx + 26
        bath_x = sx + 4 if side == 0 else sx + half - 54
        living_x = sx + half / 2
        parts += [
            line(sx, bed_line, sx + half, bed_line, "iw"), line(sx, core_line, sx + half, core_line, "iw"),
            line(corridor_x, y, corridor_x, core_line, "iw"),
            line(bath_x + (50 if side == 0 else 0), bed_line, bath_x + (50 if side == 0 else 0), core_line, "iw"),
            rect(bath_x, bed_line + 4, 50, core_line - bed_line - 8, "wet", 'stroke="none"'),
            stair_run(stair_x + 3, stair_y + 3, stair_w - 6, stair_h - 6, "rear"),
            txt(living_x, y + 58, ["BEDROOM", f"FLAT {side + 1}"], "room"),
            txt(living_x, y + 92, "REAR EGRESS WINDOW", "tiny"),
            txt(bath_x + 25, bed_line + 44, ["BATH", "5' x 8'"], "room"),
            txt(corridor_x + (13 if side == 0 else -13), bed_line + 52, ["REAR", "HALL"], "tiny"),
            txt(living_x, core_line + 76, ["LIVING / KITCHEN", f"FLAT {side + 1}"], "note"),
            txt(stair_x + stair_w / 2, stair_y + 92, [f"UPPER {side + 3}", "STAIR", "36\""], "tiny"),
            window_h(sx + 40, y, 52), window_h(sx + half - 92, y, 52),
            window_h(sx + 48, front, 44),
            door_h(sx + (85 if side == 0 else 24), front, 30, -1),
            door_h(stair_x + 4, front, 28, -1),
            door_h(sx + half - 42 if side == 0 else sx + 12, y, 30, 1),
            door_v(corridor_x, y + 104, 28, -1 if side == 0 else 1),
            door_v(corridor_x, bed_line + 58, 28, mirror),
            rect(sx + 10 if side == 0 else sx + half - 50, bed_line - 34, 40, 30, "thin"),
            txt(sx + 30 if side == 0 else sx + half - 30, bed_line - 16, "CLOSET", "tiny"),
        ]
    parts += [
        txt(x + 19, front + 53, "UPPER 3", "note"), txt(x + 111, front - 25, "FLAT 1", "note"),
        txt(x + w - 111, front - 25, "FLAT 2", "note"), txt(x + w - 19, front + 53, "UPPER 4", "note"),
        txt(x + 70, front - 8, "NO-STEP", "subtitle"),
        txt(35, 560, ["FOUR DOORS = TWO LOWER FLATS + TWO ENCLOSED UPPER STAIRS", "NO SHARED INTERIOR SPACE", "FLAT 1 HAS STEP-FREE ROUTE TO EVERY ROOM"], "subtitle", "start", 11),
    ]
    parts.append("</svg>")
    return "".join(parts)


def courtstack_floor_2() -> str:
    parts, (x, y, w, h) = courtstack_plan_base("LEVEL 2 - FLATS 3 + 4", "LOWER LEVEL OF TWO-STORY UPPER FLATS", 44, False)
    front, half = y + h, w / 2
    stair_w, stair_h, stair_y = 38, 168, y + 272
    bed_line, core_line = y + 160, y + 280
    parts += [rect(x + 4, y + 4, half - 9, h - 8, "flat-a", 'stroke="none"'), rect(x + half + 5, y + 4, half - 9, h - 8, "flat-b", 'stroke="none"')]
    for side in (0, 1):
        sx = x + side * half
        stair_x = sx if side == 0 else sx + half - stair_w
        bath_x = sx + half - 54 if side == 0 else sx + 4
        corridor_x = sx + half - 26 if side == 0 else sx + 26
        mirror = -1 if side == 0 else 1
        parts += [
            line(sx, bed_line, sx + half, bed_line, "iw"), line(sx, core_line, sx + half, core_line, "iw"),
            line(corridor_x, y, corridor_x, core_line, "iw"),
            rect(bath_x, bed_line + 4, 50, core_line - bed_line - 8, "wet", 'stroke="none"'),
            line(bath_x, y + 240, bath_x + 50, y + 240, "iw"),
            stair_run(stair_x + 3, stair_y + 3, stair_w - 6, stair_h - 6, "front", "UP"),
            door_v(stair_x + stair_w if side == 0 else stair_x, stair_y + 3, 28, mirror),
            txt(sx + half / 2, y + 58, ["BEDROOM 1", f"FLAT {side + 3}"], "room"),
            txt(sx + half / 2, y + 92, "REAR EGRESS WINDOW", "tiny"),
            txt(bath_x + 25, bed_line + 36, ["FULL BATH", "5' x 8'"], "note"),
            txt(bath_x + 25, y + 260, "POWDER", "tiny"),
            txt(corridor_x + (-13 if side == 0 else 13), bed_line + 50, "HALL", "tiny"),
            txt(sx + half / 2, core_line + 72, ["LIVING / KITCHEN", f"FLAT {side + 3}"], "note"),
            txt(stair_x + stair_w / 2, stair_y + 92, ["DN / UP", "PRIVATE", "36\""], "tiny"),
            window_h(sx + 42, y, 52), window_h(sx + half - 90, y, 48),
            window_h(sx + 47, front, 45),
            door_v(corridor_x, y + 104, 28, -1 if side == 0 else 1),
            door_v(corridor_x, bed_line + 58, 28, mirror),
            rect(sx + 10 if side == 0 else sx + half - 50, bed_line - 34, 40, 30, "thin"),
            txt(sx + 30 if side == 0 else sx + half - 30, bed_line - 16, "CLOSET", "tiny"),
        ]
    parts += [txt(35, 560, ["FLATS 3 + 4 EACH 2 BR / 1.5 BA / APPROX. 1,036 GROSS SF OVER TWO LEVELS", "PRIVATE STACKED STAIRS REMAIN INSIDE ENVELOPE", "ONE-HOUR SEPARATIONS ANTICIPATED"], "subtitle", "start", 11)]
    parts.append("</svg>")
    return "".join(parts)


def courtstack_attic() -> str:
    width, height = 540, 590
    x, y, w, h = 112, 55, 28 * FT, 30 * FT
    front, half = y + h, w / 2
    parts = [svg_open(width, height, "Courtstack attic plan"), rect(x, y, w, h, "thin"), line(x + half, y, x + half, front, "party")]
    for side in (0, 1):
        sx = x + side * half
        usable_l, usable_r = sx + 3 * FT, sx + half - 3 * FT
        stair_w, stair_h = 38, 118
        stair_x = sx if side == 0 else sx + half - stair_w
        stair_y = front - stair_h
        parts += [
            rect(sx, y, 3 * FT, h, "storage", 'stroke="none"'), rect(sx + half - 3 * FT, y, 3 * FT, h, "storage", 'stroke="none"'),
            line(usable_l, y, usable_l, front, "dash"), line(usable_r, y, usable_r, front, "dash"),
            rect(usable_l + 3, y + 3, usable_r - usable_l - 6, h - 6, "flat-a" if side == 0 else "flat-b", 'stroke="none"'),
            stair_run(stair_x + 3, stair_y + 3, stair_w - 6, stair_h - 6, "rear", "DN"),
            txt((usable_l + usable_r) / 2, y + 82, ["BEDROOM 2", f"FLAT {side + 3}"], "room"),
            txt((usable_l + usable_r) / 2, y + 118, "REAR-GABLE EGRESS", "tiny"),
            txt((usable_l + usable_r) / 2, y + 172, ["CLOSET", "+ KNEE-WALL STORAGE"], "tiny"),
            txt(stair_x + stair_w / 2, stair_y + 60, ["STAIR", "LANDING", "6'-8\" MIN"], "tiny"),
            rect(usable_l + 12, y + 135, usable_r - usable_l - 24, 42, "thin"),
            window_h(usable_l + 10, y, usable_r - usable_l - 20),
            window_v(x if side == 0 else x + w, y + 215, 44),
        ]
    parts += [
        dim_h(x, x + w, y - 22, "28'-0\" PAIRED-GABLE WIDTH"), dim_v(x + w + 24, y, front, "30'-0\" USABLE LENGTH"),
        txt(35, 430, ["FLATS 3 + 4 - UPPER BEDROOM LEVEL", "TWO SIDE STAIR DORMERS PROTECT COMPLETE LANDINGS", "FOUR FLATS TOTAL - APPROX. 3,172 GROSS SF"], "subtitle", "start", 11),
        scale_bar(35, 530), title_block(width, 558, "ATTIC HALF-STORY - FLATS 3 + 4", "PAIRED GABLES / PRIVATE BEDROOM SUITES"),
    ]
    parts.append("</svg>")
    return "".join(parts)


def courtstack_site() -> str:
    width, height, scale = 500, 900, 7
    lot_x, lot_y = 115, 55
    lot_w, lot_h = 40 * scale, 100 * scale
    b_w, b_h = 28 * scale, 50 * scale
    b_x = lot_x + 6 * scale
    b_front = lot_y + lot_h - 15 * scale
    b_y = b_front - b_h
    parts = [svg_open(width, height, "Courtstack site plan")]
    parts += [
        rect(lot_x, lot_y, lot_w, lot_h, "dash"),
        rect(b_x, b_y, b_w, 44 * scale, "thin", 'fill="#35635f" fill-opacity=".08" stroke="#20201f" stroke-width="2.5"'),
        rect(b_x, b_y + 44 * scale, b_w, 6 * scale, "thin", 'fill="#9c3b2e" fill-opacity=".10" stroke="#20201f" stroke-width="2"'),
        line(b_x + b_w / 2, b_y, b_x + b_w / 2, b_front, "party"),
        txt(b_x + b_w / 2, b_y + 150, ["FOUR-FAMILY", "28' x 44' CONDITIONED"], "room"),
        txt(b_x + b_w / 2, b_y + 44 * scale + 25, "6' PORCH / FOUR PRIVATE DOORS", "tiny"),
        line(lot_x, b_front, lot_x + lot_w, b_front, "dash"), txt(lot_x + lot_w + 10, b_front - 4, "15' FRONT SETBACK", "tiny", "start"),
        rect(b_x + 42, b_y - 94, 16 * scale, 16 * scale, "thin", 'fill="#9c3b2e" fill-opacity=".05"'),
        txt(b_x + b_w / 2, b_y - 45, ["16' x 16'", "SHARED COURT"], "tiny"),
        rect(lot_x + 7, b_y - 82, 10 * scale, 8 * scale, "thin", 'fill="#35635f" fill-opacity=".06"'),
        txt(lot_x + 42, b_y - 52, ["8 CARTS", "+ BIKES"], "tiny"),
        line(b_x + 52, b_front + 3, b_x + 52, lot_y + lot_h + 32, "thin", 'stroke="#9c3b2e" stroke-width="7" stroke-opacity=".32"'),
        line(b_x + b_w - 52, b_front + 3, b_x + b_w - 52, lot_y + lot_h + 32, "thin", 'stroke="#9c3b2e" stroke-width="7" stroke-opacity=".32"'),
        txt(b_x + b_w / 2, lot_y + lot_h + 25, "TWO LEVEL WALKS / FOUR PORCH DOORS", "tiny"),
        rect(lot_x - 18, lot_y + lot_h + 10, lot_w + 36, 34, "thin", 'fill="#d9d5cc" stroke="none"'),
        txt(lot_x + lot_w / 2, lot_y + lot_h + 31, "PUBLIC SIDEWALK", "note"),
        rect(lot_x - 18, lot_y + lot_h + 47, lot_w + 36, 38, "thin", 'fill="#77736c" fill-opacity=".16" stroke="none"'), txt(lot_x + lot_w / 2, lot_y + lot_h + 72, "STREET", "room"),
        dim_h(lot_x, lot_x + lot_w, lot_y - 22, "40'-0\" LOT"), dim_v(lot_x - 24, lot_y, lot_y + lot_h, "100'-0\" LOT"),
        dim_h(lot_x, b_x, b_y + 200, "6'-0\""), dim_h(b_x + b_w, lot_x + lot_w, b_y + 200, "6'-0\""),
        north_arrow(440, 75), txt(35, 540, ["NO DRIVEWAY", "TWO PRIVATE INTERNAL STAIR CORES", "NO EXTERIOR STAIRS"], "subtitle", "start", 11),
        scale_bar(300, 820, scale), title_block(width, 865, "SITE PLAN", "40' x 100' TEST LOT / 28' x 50' ENVELOPE"),
    ]
    parts.append("</svg>")
    return "".join(parts)


def courtstack_section() -> str:
    width, height = 800, 520
    gx, ground = 52, 405
    l2, attic, ridge = ground - 95, ground - 185, ground - 275
    depth = 44 * 8
    parts = [svg_open(width, height, "Courtstack sections")]
    parts += [
        txt(50, 30, "A-A  LONGITUDINAL SECTION - ONE STACK", "title", "start"),
        line(gx, ground, gx + depth, ground, "iw", 'stroke-width="7"'), line(gx, l2, gx + depth, l2, "iw", 'stroke-width="7"'), line(gx, attic, gx + depth, attic, "iw", 'stroke-width="7"'),
        f'<polyline points="{gx:g},{attic:g} {gx + 95:g},{ridge:g} {gx + 190:g},{attic:g}" class="iw" style="stroke-width:6"/>', line(gx + 190, attic, gx + depth, attic, "iw"),
        line(gx - 48, ground, gx, ground, "iw"), line(gx - 48, ground, gx - 48, ground - 60, "iw"), line(gx - 48, ground - 60, gx + 30, ground - 60, "iw"),
        txt(gx + depth / 2, (ground + l2) / 2, "GROUND FLAT", "room"), txt(gx + depth / 2, (l2 + attic) / 2, "UPPER FLAT - LIVING LEVEL", "room"), txt(gx + 100, attic - 28, "UPPER FLAT - BEDROOM LEVEL", "room"),
        txt(gx - 22, ground - 67, "COVERED PORCH", "tiny"), txt(gx + depth, ground - 7, "SLAB ON GRADE", "subtitle", "end"),
        line(gx + depth - 70, ground, gx + depth - 70, ridge + 48, "iw"),
        line(gx + depth - 66, ground - 10, gx + depth - 108, l2 + 8, "iw", 'stroke="#35635f" stroke-width="4"'),
        line(gx + depth - 108, l2 - 8, gx + depth - 66, attic + 8, "iw", 'stroke="#35635f" stroke-width="4"'),
        txt(gx + depth - 88, (ground + l2) / 2, "PRIVATE STAIR", "tiny"), txt(gx + depth - 88, (l2 + attic) / 2, "REVERSED", "tiny"),
        dim_v(gx + depth + 20, l2, ground, "9'-6\""), dim_v(gx + depth + 45, attic, l2, "9'-0\""), dim_v(gx + depth + 75, ridge, ground, "27'-6\" RIDGE"),
        line(gx + depth + 4, (ridge + attic) / 2, gx + depth + 120, (ridge + attic) / 2, "dash"), txt(535, (ridge + attic) / 2 + 4, ["23'-0\" ROOF MIDPOINT", "< 35'-0\" MAX"], "subtitle", "start", 11),
        dim_h(gx - 48, gx + depth, ground + 32, "50'-0\" TOTAL DEPTH INCLUDING PORCH"),
        txt(575, 30, "B-B  TRANSVERSE", "title", "start"),
        line(585, 205, 745, 205, "iw", 'stroke-width="7"'), line(665, 205, 665, 395, "party"),
        f'<polyline points="585,205 625,125 665,205 705,125 745,205" class="iw" style="stroke-width:6"/>',
        txt(625, 225, "FLAT 3", "tiny"), txt(705, 225, "FLAT 4", "tiny"), txt(665, 302, ["CENTER", "PARTY WALL"], "subtitle"),
        dim_h(585, 745, 420, "28'-0\" PAIRED-GABLE WIDTH"),
        line(35, 450, 765, 450, "thin"), txt(35, 474, "COURTSTACK - BUILDING SECTIONS", "title", "start"), txt(765, 474, "SCHEMATIC - NOT FOR CONSTRUCTION", "subtitle", "end"),
        txt(35, 498, "INVARIANTS: FOUR PORCH DOORS / TWO ENCLOSED PRIVATE STAIRS / CENTER PARTY WALL / 6'-8\" MIN HEADROOM / NO BASEMENT", "note", "start"),
    ]
    parts.append("</svg>")
    return "".join(parts)


def write(concept: str, name: str, content: str) -> None:
    target = HERE / concept / "drawings" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    print(f"wrote {target}")


def main() -> None:
    write("3-family", "site.svg", stackhouse_site())
    write("3-family", "floor-1.svg", stackhouse_floor_1())
    write("3-family", "floor-2.svg", stackhouse_floor_2())
    write("3-family", "floor-3.svg", stackhouse_floor_3())
    write("3-family", "section.svg", stackhouse_section())
    write("4-family", "site.svg", courtstack_site())
    write("4-family", "floor-1.svg", courtstack_floor_1())
    write("4-family", "floor-2.svg", courtstack_floor_2())
    write("4-family", "attic.svg", courtstack_attic())
    write("4-family", "section.svg", courtstack_section())


if __name__ == "__main__":
    main()
