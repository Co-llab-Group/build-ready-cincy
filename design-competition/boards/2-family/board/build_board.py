#!/usr/bin/env python3
"""Build the self-contained Porchlight competition board HTML."""

from __future__ import annotations

import base64
import io
from pathlib import Path

from PIL import Image


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

ASSETS = {
    "hero": (ROOT / "renders" / "hero-no-step-v2.png", "jpeg", 1700),
    "street": (ROOT / "renders" / "streetscape-paired-doors-v3.png", "jpeg", 1500),
    "site": (ROOT / "ai-drawings" / "site.png", "png", 1200),
    "f1": (ROOT / "ai-drawings" / "level-1.png", "png", 1200),
    "f2": (ROOT / "ai-drawings" / "level-2.png", "png", 1200),
    "attic": (ROOT / "ai-drawings" / "attic.png", "png", 1200),
    "section": (ROOT / "ai-drawings" / "section.png", "png", 1800),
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


U = {key: data_uri(*value) for key, value in ASSETS.items()}

HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>PORCHLIGHT - BuildReady Two-Family</title>
<style>
:root{{--paper:#f3efe6;--panel:#fbf9f4;--ink:#1d1b18;--brick:#9c3b2e;--teal:#35635f;--line:#d3ccbe;--mut:#6b6358;--display:Georgia,'Times New Roman',serif;--body:Georgia,'Times New Roman',serif;--mono:'SFMono-Regular',Menlo,Consolas,monospace}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#cfc7b6;min-height:100%;overflow-x:hidden}}
.board-shell{{--board-scale:1;width:1600px;height:1200px;margin:0 auto;position:relative}}
.artboard{{width:1600px;height:1200px;background:var(--paper);color:var(--ink);padding:34px 38px 27px;display:flex;flex-direction:column;position:absolute;inset:0;transform:scale(var(--board-scale));transform-origin:top left;background-image:radial-gradient(120% 90% at 80% 0%,rgba(255,255,255,.52),transparent 60%)}}
.artboard:before{{content:"";position:absolute;inset:12px;border:1px solid var(--line);pointer-events:none}}
header{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid var(--brick);padding-bottom:10px;margin-bottom:12px;flex:none}}
.brand h1{{font-family:var(--display);font-weight:700;font-size:55px;line-height:.9;letter-spacing:-1.5px}}
.brand h1 span{{color:var(--brick)}}
.tag{{font-family:var(--body);font-style:italic;font-size:16px;color:var(--mut);margin-top:6px}}
.meta{{text-align:right;font-family:var(--mono)}}
.meta .k{{font-size:11px;letter-spacing:2px;text-transform:uppercase;color:var(--teal)}}
.meta .s{{font-size:11px;letter-spacing:1px;color:var(--mut);margin-top:3px}}
.chips{{display:flex;gap:6px;justify-content:flex-end;margin-top:8px}}
.chip{{font-family:var(--mono);font-size:10px;letter-spacing:.45px;background:var(--ink);color:var(--paper);padding:5px 8px;border-radius:2px;white-space:nowrap}}
.chip.alt{{background:transparent;color:var(--ink);border:1px solid var(--ink)}}
main{{flex:1;display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:438px 392px minmax(0,1fr);gap:13px;min-height:0}}
.hero{{grid-column:1/7;grid-row:1}}
.street{{grid-column:7/10;grid-row:1}}
.info{{grid-column:10/13;grid-row:1;display:grid;grid-template-rows:.95fr 1.05fr;gap:13px;min-height:0}}
.draw{{grid-column:1/13;grid-row:2;display:grid;grid-template-columns:.82fr 1fr 1fr 1fr 1.75fr;gap:11px;min-height:0}}
.bottom{{grid-column:1/13;grid-row:3;display:grid;grid-template-columns:2.2fr 1fr;gap:13px;min-height:0}}
figure{{background:var(--panel);border:1px solid var(--line);overflow:hidden;display:flex;flex-direction:column;min-height:0}}
figure img{{width:100%;height:100%;object-fit:cover;display:block;min-height:0}}
.hero img,.street img{{object-fit:cover}}
.plan{{background:#fff}}
.plan img{{object-fit:contain;padding:4px}}
figcaption{{font-family:var(--mono);font-size:9.5px;letter-spacing:.55px;text-transform:uppercase;color:var(--mut);padding:6px 8px;border-top:1px solid var(--line);background:var(--panel);display:flex;justify-content:space-between;gap:5px;flex:none}}
figcaption b{{color:var(--ink);font-weight:600}}
.hero figcaption{{font-size:11px}}
.block{{background:var(--panel);border:1px solid var(--line);padding:11px 13px;height:100%;display:flex;flex-direction:column;min-height:0;overflow:hidden}}
.lbl{{font-family:var(--mono);font-size:10.5px;letter-spacing:2px;text-transform:uppercase;color:var(--brick);display:flex;align-items:center;gap:8px;margin-bottom:7px;flex:none}}
.lbl:after{{content:"";flex:1;height:1px;background:var(--line)}}
.prog{{font-family:var(--mono);font-size:10.3px;line-height:1.38}}
.prog .row{{display:flex;justify-content:space-between;gap:8px;padding:3.5px 0;border-bottom:1px dotted var(--line)}}
.prog .row:last-of-type{{border-bottom:0}}
.prog .u{{color:var(--mut)}} .prog .v{{font-weight:600;text-align:right}}
.prog .mat{{margin-top:6px;color:var(--mut);font-size:9.2px;line-height:1.3}}
.score .it{{margin-bottom:4px}}
.score .it:last-child{{margin-bottom:0}}
.score .h{{font-family:var(--mono);font-size:9.4px;letter-spacing:.85px;text-transform:uppercase;color:var(--teal);font-weight:600}}
.score .d{{font-family:var(--body);font-size:10px;line-height:1.22;color:#2a2723;margin-top:1px}}
.narr{{font-family:var(--body);font-size:10.8px;line-height:1.34;text-align:justify;column-count:2;column-gap:25px;color:#2a2723}}
.narr p{{margin-bottom:5px}}
.moves{{font-family:var(--mono);font-size:9.7px;line-height:1.32}}
.moves .m{{padding:4px 0;border-bottom:1px dotted var(--line)}}
.moves .m:last-child{{border-bottom:0}}
.moves b{{display:block;color:var(--teal);font-size:9px;letter-spacing:.75px;text-transform:uppercase;margin-bottom:1px}}
footer{{font-family:var(--mono);font-size:9.5px;letter-spacing:1.4px;text-transform:uppercase;color:var(--mut);display:flex;justify-content:space-between;margin-top:7px;flex:none}}
@page{{size:40in 30in;margin:0}}
@media print{{
  html,body{{width:40in;height:30in;background:#fff!important;overflow:hidden!important}}
  .board-shell{{width:40in!important;height:30in!important;margin:0!important;overflow:hidden!important}}
  .artboard{{transform:scale(2.4)!important;transform-origin:top left!important}}
}}
</style>
</head>
<body>
<div class="board-shell"><div class="artboard">
<header>
  <div class="brand"><h1>PORCH<span>LIGHT</span></h1><div class="tag">A stacked two-family for Cincinnati's narrow 25-foot lots.</div></div>
  <div class="meta"><div class="k">BuildReady Design Competition</div><div class="s">Open Call - Two-Family - Missing Middle</div>
    <div class="chips"><span class="chip">2 UNITS - APPROX. 1,686 SF</span><span class="chip alt">25' x 100' LOT</span><span class="chip alt">16' x 50' ENVELOPE</span><span class="chip alt">2.5 STORIES</span></div>
  </div>
</header>
<main>
  <figure class="hero"><img src="{U['hero']}" alt="Street view of Porchlight"><figcaption><b>Street View</b><span>Front gable - covered porch - two private entries</span></figcaption></figure>
  <figure class="street"><img src="{U['street']}" alt="Porchlight facade variations"><figcaption><b>One Plan, Many Streets</b><span>Same kit - varied facades</span></figcaption></figure>
  <div class="info">
    <div class="block"><div class="lbl">Program</div><div class="prog">
      <div class="row"><span class="u">Lower - Level 1</span><span class="v">1 BR / 1 BA - approx. 650 SF</span></div>
      <div class="row"><span class="u">Upper - L2 + attic</span><span class="v">2 BR / 1.5 BA - approx. 1,036 SF</span></div>
      <div class="row"><span class="u">Total dwellings</span><span class="v">2 units - approx. 1,686 SF</span></div>
      <div class="row"><span class="u">Envelope</span><span class="v">16 x 50 on 25 x 100</span></div>
      <div class="row"><span class="u">Roof midpoint</span><span class="v">22'-6\" actual &lt; 35'-0\" max</span></div>
      <div class="mat">Fiber-cement lap - shingle gable accent - architectural-shingle roof - fiberglass windows - covered porch - slab-on-grade.</div>
    </div></div>
    <div class="block score"><div class="lbl">How It Scores</div>
      <div class="it"><div class="h">Contextual</div><div class="d">A narrow front gable, deep porch, and paired entries extend Cincinnati's house-scaled street rhythm.</div></div>
      <div class="it"><div class="h">Attainable</div><div class="d">A rectangular shell, stacked wet core, slab, and repetitive structure concentrate cost on durability.</div></div>
      <div class="it"><div class="h">Scalable</div><div class="d">One fixed plan fits the 25-foot test lot; color and gable texture vary without changing the kit.</div></div>
      <div class="it"><div class="h">Universal</div><div class="d">The lower flat is no-step and single-level, with a direct interior route to every room and rear patio.</div></div>
    </div>
  </div>
  <div class="draw">
    <figure class="plan"><img src="{U['site']}" alt="Site plan"><figcaption><b>Site Plan</b><span>25 x 100</span></figcaption></figure>
    <figure class="plan"><img src="{U['f1']}" alt="Level 1 lower flat"><figcaption><b>Level 1</b><span>Lower - 1BR / 1BA</span></figcaption></figure>
    <figure class="plan"><img src="{U['f2']}" alt="Level 2 upper flat"><figcaption><b>Level 2</b><span>Upper - level 1 of 2</span></figcaption></figure>
    <figure class="plan"><img src="{U['attic']}" alt="Attic half-story"><figcaption><b>Attic Half-Story</b><span>Upper - level 2 of 2</span></figcaption></figure>
    <figure class="plan"><img src="{U['section']}" alt="Private stair and roof sections"><figcaption><b>Stair + Roof Sections</b><span>36\" clear - 6'-8\" headroom</span></figcaption></figure>
  </div>
  <div class="bottom">
    <div class="block"><div class="lbl">Concept</div><div class="narr">
      <p>Porchlight fits Cincinnati's common 25-foot parcel with a slender front-gable form that reads as a house, not an apartment building. Two private porch doors lead to a no-step one-bedroom flat below and a two-bedroom upper home spanning Level 2 and the attic. The upper stair stays entirely inside the envelope; its reversed flights stack in one compact bay, while a side dormer protects the attic landing and required headroom.</p>
      <p>The plan now resolves circulation directly: every lower room connects through an interior hall, the rear patio is reached without passing through a bedroom, and each sleeping room has its own emergency-escape window. A one-hour horizontal separation is anticipated between the dwellings. Fiber-cement lap siding, a shingle gable accent, an architectural-shingle roof, fiberglass windows, slab-on-grade construction, and one stacked wet core form a durable, priceable kit. The same plan repeats across qualifying lots while modest facade variation keeps each porch at home on its street.</p>
    </div></div>
    <div class="block"><div class="lbl">Resolved Moves</div><div class="moves">
      <div class="m"><b>Private circulation</b>Two porch doors; no shared interior space. The upper stair remains entirely inside the envelope.</div>
      <div class="m"><b>Stacked stair + headroom</b>36-inch-clear reversed flights and landings; the side dormer protects the complete attic arrival at 6'-8\" minimum.</div>
      <div class="m"><b>Egress + honest area</b>Direct escape windows in all three bedrooms. 650 SF lower + 1,036 SF upper = approximately 1,686 SF total.</div>
    </div></div>
  </div>
</main>
<footer><span>BuildReady - Two-Family - Missing Middle Housing</span><span>Conceptual - Not For Construction</span></footer>
</div></div>
<script>
const shell=document.querySelector('.board-shell');
function fit(){{const s=Math.min(1,document.documentElement.clientWidth/1600);shell.style.setProperty('--board-scale',s);shell.style.width=`${{1600*s}}px`;shell.style.height=`${{1200*s}}px`;}}
fit();window.addEventListener('resize',fit,{{passive:true}});
</script>
</body></html>"""


output = HERE / "porchlight-board.html"
output.write_text(HTML, encoding="utf-8")
print(f"wrote {output} ({output.stat().st_size / 1_000_000:.1f} MB self-contained)")
