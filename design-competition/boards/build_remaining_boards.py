#!/usr/bin/env python3
"""Build self-contained 40 x 30 competition boards for Stackhouse and Courtstack."""

from __future__ import annotations

import base64
import html
import io
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parent.parent


CONCEPTS = {
    "stackhouse": {
        "root": ROOT / "boards" / "3-family",
        "output": "stackhouse-board.html",
        "title_a": "STACK",
        "title_b": "HOUSE",
        "tag": "Three stacked flats, one compact stair, one Cincinnati-scaled front gable.",
        "category": "Open Call - Three-Family - Missing Middle",
        "chips": [
            "3 UNITS - APPROX. 2,410 SF",
            "30' x 100' LOT",
            "24' x 50' ENVELOPE",
            "3 STORIES",
        ],
        "assets": {
            "hero": ("renders/hero.png", "jpeg", 1700),
            "street": ("renders/streetscape.png", "jpeg", 1500),
            "site": ("ai-drawings/site.png", "png", 1200),
            "f1": ("ai-drawings/level-1.png", "png", 1200),
            "f2": ("ai-drawings/level-2.png", "png", 1200),
            "top": ("ai-drawings/level-3.png", "png", 1200),
            "section": ("ai-drawings/section.png", "png", 1800),
        },
        "hero_alt": "Stackhouse street view",
        "hero_caption": "Two porch doors - no-step ground flat - enclosed shared stair",
        "street_caption": "Same three-flat kit - varied facades",
        "program": [
            ("Flat A - Level 1", "2 BR / 1 BA - approx. 870 SF"),
            ("Flat B - Level 2", "2 BR / 1 BA - approx. 900 SF"),
            ("Flat C - Level 3", "1 BR / 1 BA - approx. 640 SF"),
            ("Total dwellings", "3 units - approx. 2,410 SF"),
            ("Envelope", "24 x 50 on 30 x 100"),
            ("Roof midpoint", "23'-6\" actual < 35'-0\" max"),
        ],
        "materials": "Fiber-cement lap - shingle gable accent - architectural-shingle roof - fiberglass windows - covered porch - slab-on-grade.",
        "scores": [
            ("Contextual", "A narrow front gable and two-door porch preserve the rhythm of Cincinnati's house-scaled streets."),
            ("Attainable", "A rectangular shell, aligned wet rooms, one enclosed stair, and repeated floor framing form a priceable kit."),
            ("Scalable", "The 24-foot envelope fits the 30-foot test lot with two clear three-foot side yards and no driveway."),
            ("Universal", "Flat A has a no-step porch entry, a single-level plan, and a direct hall route to its rear exit."),
        ],
        "drawings": [
            ("site", "Site Plan", "30 x 100"),
            ("f1", "Level 1", "Flat A - 2BR / 1BA"),
            ("f2", "Level 2", "Flat B - 2BR / 1BA"),
            ("top", "Level 3", "Flat C - 1BR / 1BA"),
            ("section", "Stair + Building Section", "Enclosed - 6'-8\" headroom"),
        ],
        "narrative": [
            "Stackhouse places three independent flats on a common 30-foot Cincinnati parcel without pushing circulation into the side yard. Exactly two porch doors clarify the address: one opens directly to a no-step two-bedroom ground flat, and the other enters an enclosed shared stair serving private doors to Flats B and C. The stair remains inside the 24-foot-wide envelope, leaving two honest three-foot side yards and eliminating exterior stairs, driveways, and parking aprons.",
            "Each of the two lower levels uses a real rear hall between the bedrooms, so residents reach the rear exit without crossing a sleeping room; every bedroom has its own emergency-escape window. The third-floor one-bedroom flat stays beneath a familiar front-gable roof, while the section verifies continuous landings and 6-foot-8-inch minimum stair headroom. Aligned kitchens and baths, repeated structure, slab-on-grade construction, fiber-cement siding, fiberglass windows, and a simple shingle roof make the concept legible to price and repeat. Color and gable texture can vary while the plan, envelope, and two-door porch remain fixed.",
        ],
        "moves": [
            ("Two-door logic", "One no-step Flat A entry plus one enclosed common stair; private flat doors occur at the upper landings."),
            ("Internal stair + headroom", "The full stair remains inside the shell with complete landings and 6'-8\" minimum clear headroom."),
            ("Rear hall + egress", "Levels 1 and 2 reach the rear exit through a hall, not a bedroom; every sleeping room has an escape window."),
        ],
        "footer": "BuildReady - Three-Family - Missing Middle Housing",
    },
    "courtstack": {
        "root": ROOT / "boards" / "4-family",
        "output": "courtstack-board.html",
        "title_a": "COURT",
        "title_b": "STACK",
        "tag": "Four homes behind a paired-gable, porch-scaled Cincinnati facade.",
        "category": "Open Call - Four-Family - Missing Middle",
        "chips": [
            "4 UNITS - APPROX. 3,172 GROSS SF",
            "40' x 100' LOT",
            "28' x 50' ENVELOPE",
            "2.5 STORIES",
        ],
        "assets": {
            "hero": ("renders/hero.png", "jpeg", 1700),
            "street": ("renders/streetscape.png", "jpeg", 1500),
            "site": ("ai-drawings/site.png", "png", 1200),
            "f1": ("ai-drawings/level-1.png", "png", 1200),
            "f2": ("ai-drawings/level-2.png", "png", 1200),
            "top": ("ai-drawings/attic.png", "png", 1200),
            "section": ("ai-drawings/section.png", "png", 1800),
        },
        "hero_alt": "Courtstack street view",
        "hero_caption": "Paired gables - four porch doors - two no-step walks",
        "street_caption": "Same four-home kit - varied facades",
        "program": [
            ("Flat 1 - Level 1", "1 BR / 1 BA - approx. 550 SF"),
            ("Flat 2 - Level 1", "1 BR / 1 BA - approx. 550 SF"),
            ("Flats 3 + 4 - L2/attic", "2 BR / 1.5 BA - approx. 1,036 SF each"),
            ("Total dwellings", "4 units - approx. 3,172 gross SF"),
            ("Envelope", "28 x 50 on 40 x 100"),
            ("Roof midpoint", "23'-0\" actual < 35'-0\" max"),
        ],
        "materials": "Fiber-cement lap - cedar-shingle gables - architectural-shingle roof - fiberglass windows - full porch - slab-on-grade.",
        "scores": [
            ("Contextual", "Two equal front gables let four homes read as a pair of familiar Cincinnati houses behind one porch."),
            ("Attainable", "Mirrored plans, a center party wall, paired wet cores, and repetitive framing reduce unique conditions."),
            ("Scalable", "The 28-foot shell fits the 40-foot test lot with six-foot side yards, no driveway, and a shared rear court."),
            ("Universal", "Flat 1 receives a continuous no-step route from sidewalk to every room and its rear exit."),
        ],
        "drawings": [
            ("site", "Site Plan", "40 x 100"),
            ("f1", "Level 1", "Flats 1 + 2 - 1BR / 1BA"),
            ("f2", "Level 2", "Flats 3 + 4 - living levels"),
            ("top", "Attic Half-Story", "Flats 3 + 4 - bedroom levels"),
            ("section", "Stair + Roof Sections", "Private - 6'-8\" headroom"),
        ],
        "narrative": [
            "Courtstack fits four homes into a 28-foot-wide shell while keeping the street elevation house-scaled. Two equal front gables and a full porch organize exactly four doors in mirrored pairs: the inner doors open to two single-level ground flats, while the outer doors lead to two completely enclosed private stairs for the upper maisonettes. No dwelling shares interior circulation, and no exterior stair, driveway, garage, or parking apron interrupts the six-foot side yards.",
            "The lower flats use real rear halls and direct rear exits; Flat 1 has a continuous no-step route from the sidewalk. Above, each two-bedroom home places its living level on Level 2 and its second bedroom in the attic. Side dormers protect complete stair landings and 6-foot-8-inch minimum headroom, while rear-gable windows provide bedroom egress. Mirrored plumbing, a center party wall, repeated framing, slab-on-grade construction, fiber-cement siding, fiberglass windows, and simple shingle roofs make the paired form economical to repeat. A shared rear court and space for eight bikes or cargo carts support daily life without requiring on-site automobile storage.",
        ],
        "moves": [
            ("Four doors, two stairs", "Inner doors serve the ground flats; outer doors begin two enclosed private upper-unit stairs. No shared interior space."),
            ("Paired-gable headroom", "Side dormers protect both complete attic landings; every flight and landing maintains 6'-8\" minimum clearance."),
            ("Mirrored services + honest area", "Paired wet cores and a center party wall repeat cleanly: two 550 SF flats plus two 1,036 gross SF homes."),
        ],
        "footer": "BuildReady - Four-Family - Missing Middle Housing",
    },
}


def data_uri(path: Path, kind: str, max_width: int) -> str:
    image = Image.open(path).convert("RGB")
    if image.width > max_width:
        image = image.resize(
            (max_width, round(image.height * max_width / image.width)),
            Image.Resampling.LANCZOS,
        )
    buffer = io.BytesIO()
    if kind == "png":
        image.save(buffer, "PNG", optimize=True)
        mime = "image/png"
    else:
        image.save(buffer, "JPEG", quality=90, optimize=True)
        mime = "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(buffer.getvalue()).decode('ascii')}"


CSS = """
:root{--paper:#f3efe6;--panel:#fbf9f4;--ink:#1d1b18;--brick:#9c3b2e;--teal:#35635f;--line:#d3ccbe;--mut:#6b6358;--display:Georgia,'Times New Roman',serif;--body:Georgia,'Times New Roman',serif;--mono:'SFMono-Regular',Menlo,Consolas,monospace}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#cfc7b6;min-height:100%;overflow-x:hidden}
.board-shell{--board-scale:1;width:1600px;height:1200px;margin:0 auto;position:relative}
.artboard{width:1600px;height:1200px;background:var(--paper);color:var(--ink);padding:34px 38px 27px;display:flex;flex-direction:column;position:absolute;inset:0;transform:scale(var(--board-scale));transform-origin:top left;background-image:radial-gradient(120% 90% at 80% 0%,rgba(255,255,255,.52),transparent 60%)}
.artboard:before{content:"";position:absolute;inset:12px;border:1px solid var(--line);pointer-events:none}
header{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid var(--brick);padding-bottom:10px;margin-bottom:12px;flex:none}
.brand h1{font-family:var(--display);font-weight:700;font-size:55px;line-height:.9;letter-spacing:-1.5px}.brand h1 span{color:var(--brick)}
.tag{font-family:var(--body);font-style:italic;font-size:16px;color:var(--mut);margin-top:6px}
.meta{text-align:right;font-family:var(--mono)}.meta .k{font-size:11px;letter-spacing:2px;text-transform:uppercase;color:var(--teal)}.meta .s{font-size:11px;letter-spacing:1px;color:var(--mut);margin-top:3px}
.chips{display:flex;gap:6px;justify-content:flex-end;margin-top:8px}.chip{font-family:var(--mono);font-size:10px;letter-spacing:.45px;background:var(--ink);color:var(--paper);padding:5px 8px;border-radius:2px;white-space:nowrap}.chip.alt{background:transparent;color:var(--ink);border:1px solid var(--ink)}
main{flex:1;display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:438px 392px minmax(0,1fr);gap:13px;min-height:0}
.hero{grid-column:1/7;grid-row:1}.street{grid-column:7/10;grid-row:1}.info{grid-column:10/13;grid-row:1;display:grid;grid-template-rows:.99fr 1.01fr;gap:13px;min-height:0}
.draw{grid-column:1/13;grid-row:2;display:grid;grid-template-columns:.82fr 1fr 1fr 1fr 1.75fr;gap:11px;min-height:0}.bottom{grid-column:1/13;grid-row:3;display:grid;grid-template-columns:2.2fr 1fr;gap:13px;min-height:0}
figure{background:var(--panel);border:1px solid var(--line);overflow:hidden;display:flex;flex-direction:column;min-height:0}figure img{width:100%;height:100%;object-fit:cover;display:block;min-height:0}.hero img,.street img{object-fit:cover}.plan{background:#fff}.plan img{object-fit:contain;padding:4px}
figcaption{font-family:var(--mono);font-size:9.5px;letter-spacing:.55px;text-transform:uppercase;color:var(--mut);padding:6px 8px;border-top:1px solid var(--line);background:var(--panel);display:flex;justify-content:space-between;gap:5px;flex:none}figcaption b{color:var(--ink);font-weight:600}.hero figcaption{font-size:11px}
.block{background:var(--panel);border:1px solid var(--line);padding:11px 13px;height:100%;display:flex;flex-direction:column;min-height:0;overflow:hidden}.lbl{font-family:var(--mono);font-size:10.5px;letter-spacing:2px;text-transform:uppercase;color:var(--brick);display:flex;align-items:center;gap:8px;margin-bottom:7px;flex:none}.lbl:after{content:"";flex:1;height:1px;background:var(--line)}
.prog{font-family:var(--mono);font-size:10.1px;line-height:1.34}.prog .row{display:flex;justify-content:space-between;gap:8px;padding:3.1px 0;border-bottom:1px dotted var(--line)}.prog .row:last-of-type{border-bottom:0}.prog .u{color:var(--mut)}.prog .v{font-weight:600;text-align:right}.prog .mat{margin-top:5px;color:var(--mut);font-size:8.8px;line-height:1.25}
.score .it{margin-bottom:4px}.score .it:last-child{margin-bottom:0}.score .h{font-family:var(--mono);font-size:9.4px;letter-spacing:.85px;text-transform:uppercase;color:var(--teal);font-weight:600}.score .d{font-family:var(--body);font-size:10px;line-height:1.22;color:#2a2723;margin-top:1px}
.narr{font-family:var(--body);font-size:10.8px;line-height:1.34;text-align:justify;column-count:2;column-gap:25px;color:#2a2723}.narr p{margin-bottom:5px}.moves{font-family:var(--mono);font-size:9.7px;line-height:1.32}.moves .m{padding:4px 0;border-bottom:1px dotted var(--line)}.moves .m:last-child{border-bottom:0}.moves b{display:block;color:var(--teal);font-size:9px;letter-spacing:.75px;text-transform:uppercase;margin-bottom:1px}
footer{font-family:var(--mono);font-size:9.5px;letter-spacing:1.4px;text-transform:uppercase;color:var(--mut);display:flex;justify-content:space-between;margin-top:7px;flex:none}
@page{size:40in 30in;margin:0}
@media print{html,body{width:40in;height:30in;background:#fff!important;overflow:hidden!important}.board-shell{width:40in!important;height:30in!important;margin:0!important;overflow:hidden!important}.artboard{transform:scale(2.4)!important;transform-origin:top left!important}}
"""


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def build_board(config: dict) -> Path:
    concept_root = config["root"]
    board_dir = concept_root / "board"
    board_dir.mkdir(parents=True, exist_ok=True)

    images = {
        key: data_uri(concept_root / rel, kind, width)
        for key, (rel, kind, width) in config["assets"].items()
    }
    chip_html = "".join(
        f'<span class="chip{("" if i == 0 else " alt")}">{esc(chip)}</span>'
        for i, chip in enumerate(config["chips"])
    )
    program_html = "".join(
        f'<div class="row"><span class="u">{esc(label)}</span><span class="v">{esc(value)}</span></div>'
        for label, value in config["program"]
    )
    score_html = "".join(
        f'<div class="it"><div class="h">{esc(label)}</div><div class="d">{esc(text)}</div></div>'
        for label, text in config["scores"]
    )
    drawing_html = "".join(
        f'<figure class="plan"><img src="{images[key]}" alt="{esc(title)}"><figcaption><b>{esc(title)}</b><span>{esc(note)}</span></figcaption></figure>'
        for key, title, note in config["drawings"]
    )
    narrative_html = "".join(f"<p>{esc(paragraph)}</p>" for paragraph in config["narrative"])
    moves_html = "".join(
        f'<div class="m"><b>{esc(label)}</b>{esc(text)}</div>'
        for label, text in config["moves"]
    )

    document = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{esc(config['title_a'] + config['title_b'])} - BuildReady</title><style>{CSS}</style></head>
<body><div class="board-shell"><div class="artboard">
<header><div class="brand"><h1>{esc(config['title_a'])}<span>{esc(config['title_b'])}</span></h1><div class="tag">{esc(config['tag'])}</div></div>
<div class="meta"><div class="k">BuildReady Design Competition</div><div class="s">{esc(config['category'])}</div><div class="chips">{chip_html}</div></div></header>
<main>
<figure class="hero"><img src="{images['hero']}" alt="{esc(config['hero_alt'])}"><figcaption><b>Street View</b><span>{esc(config['hero_caption'])}</span></figcaption></figure>
<figure class="street"><img src="{images['street']}" alt="Facade variations"><figcaption><b>One Plan, Many Streets</b><span>{esc(config['street_caption'])}</span></figcaption></figure>
<div class="info"><div class="block"><div class="lbl">Program</div><div class="prog">{program_html}<div class="mat">{esc(config['materials'])}</div></div></div>
<div class="block score"><div class="lbl">How It Scores</div>{score_html}</div></div>
<div class="draw">{drawing_html}</div>
<div class="bottom"><div class="block"><div class="lbl">Concept</div><div class="narr">{narrative_html}</div></div>
<div class="block"><div class="lbl">Resolved Moves</div><div class="moves">{moves_html}</div></div></div>
</main><footer><span>{esc(config['footer'])}</span><span>Conceptual - Not For Construction</span></footer>
</div></div><script>const shell=document.querySelector('.board-shell');function fit(){{const s=Math.min(1,document.documentElement.clientWidth/1600);shell.style.setProperty('--board-scale',s);shell.style.width=`${{1600*s}}px`;shell.style.height=`${{1200*s}}px`;}}fit();window.addEventListener('resize',fit,{{passive:true}});</script></body></html>"""

    output = board_dir / config["output"]
    output.write_text(document, encoding="utf-8")
    return output


def main() -> None:
    for config in CONCEPTS.values():
        output = build_board(config)
        print(f"wrote {output} ({output.stat().st_size / 1_000_000:.1f} MB self-contained)")


if __name__ == "__main__":
    main()
