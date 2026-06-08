#!/usr/bin/env python3
"""Build a fully self-contained (base64-embedded) BuildReady board HTML.
Renders-dominant layout. Reusable: edit IMAGES/TEXT for other typologies."""
import base64, io, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # the 2-family folder

# asset file -> (max_width for embed, jpeg quality)
IMAGES = {
    "hero":      ("2-family-hero.png", 1600, 88),
    "street":    ("2-family-streetscape.png", 1400, 88),
    "interior":  ("2-family-interior.png", 1200, 88),
    "site":      ("2-family-site-plan.png", 900, 92),
    "f1":        ("2-family-floor-1-lower-flat.png", 1200, 92),
    "f2":        ("2-family-floor-2-upper-flat.png", 1200, 92),
    "attic":     ("2-family-attic.png", 1200, 92),
    "section":   ("2-family-section.png", 1500, 92),
}

def datauri(path, maxw, q):
    im = Image.open(path).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=q)
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f"data:image/jpeg;base64,{b64}"

U = {k: datauri(os.path.join(ROOT, fn), mw, q) for k,(fn,mw,q) in IMAGES.items()}

HTML = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>PORCHLIGHT — BuildReady Two-Family</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&family=Spectral:ital,wght@0,400;0,500;1,400&family=Spline+Sans+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
 :root{{--paper:#f3efe6;--panel:#fbf9f4;--ink:#1d1b18;--brick:#9c3b2e;--teal:#35635f;--line:#d3ccbe;--mut:#6b6358;
  --display:'Fraunces',Georgia,serif;--body:'Spectral',Georgia,serif;--mono:'Spline Sans Mono','IBM Plex Mono',ui-monospace,Menlo,monospace;}}
 *{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#cfc7b6;min-height:100%;overflow-x:hidden}}
 .board-shell{{--board-scale:1;width:1600px;height:1200px;max-width:100vw;margin:0 auto;position:relative;overflow:visible}}
 .artboard{{width:1600px;height:1200px;background:var(--paper);color:var(--ink);padding:36px 40px 28px;display:flex;flex-direction:column;position:relative;
  position:absolute;top:0;left:0;transform:scale(var(--board-scale));transform-origin:top left;
  background-image:radial-gradient(120% 90% at 80% 0%,rgba(255,255,255,.5),transparent 60%)}}
 .artboard::before{{content:"";position:absolute;inset:12px;border:1px solid var(--line);pointer-events:none}}
 header{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid var(--brick);padding-bottom:11px;margin-bottom:13px}}
 .brand h1{{font-family:var(--display);font-weight:600;font-size:56px;line-height:.9;letter-spacing:-1.5px}}
 .brand h1 .lt{{color:var(--brick)}}
 .brand .tag{{font-family:var(--body);font-style:italic;font-size:17px;color:var(--mut);margin-top:6px}}
 .meta{{text-align:right;font-family:var(--mono)}}
 .meta .k{{font-size:12px;letter-spacing:2px;text-transform:uppercase;color:var(--teal)}}
 .meta .s{{font-size:12px;letter-spacing:1px;color:var(--mut);margin-top:3px}}
 .chips{{display:flex;gap:6px;justify-content:flex-end;margin-top:9px}}
 .chip{{font-family:var(--mono);font-size:11px;letter-spacing:.5px;background:var(--ink);color:var(--paper);padding:5px 9px;border-radius:2px;white-space:nowrap}}
 .chip.alt{{background:transparent;color:var(--ink);border:1px solid var(--ink)}}
 main{{flex:1;display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:510px 300px minmax(0,1fr);gap:14px;min-height:0}}
 .hero{{grid-column:1/7;grid-row:1/2}}
 .side-media{{grid-column:7/10;grid-row:1/2;display:grid;grid-template-rows:1fr 1fr;gap:14px;min-height:0}}
 .side-media .street,.side-media .interior{{grid-column:auto;grid-row:auto}}
 .info{{grid-column:10/13;grid-row:1/2;display:grid;grid-template-rows:.93fr 1.07fr;gap:14px;min-height:0}}
 .draw{{grid-column:1/13;grid-row:2/3;display:grid;grid-template-columns:.8fr 1.05fr 1.05fr 1.05fr 1.7fr;gap:12px;min-height:0}}
 .strip{{grid-column:1/13;grid-row:3/4;display:grid;grid-template-columns:1fr;gap:14px;min-height:0}}
 .narrwrap,.progwrap,.scorewrap{{min-height:0}}
 figure{{background:var(--panel);border:1px solid var(--line);overflow:hidden;display:flex;flex-direction:column;min-height:0}}
 .artboard figure{{cursor:zoom-in}}
 .artboard figure:focus{{outline:3px solid var(--teal);outline-offset:2px}}
 figure img{{width:100%;height:100%;object-fit:cover;display:block;min-height:0}}
 .hero img,.street img,.interior img{{object-fit:contain;background:#eee8dd}}
 figure.plan{{background:#fff}} figure.plan img{{object-fit:contain;padding:9px}}
 figcaption{{font-family:var(--mono);font-size:10.5px;letter-spacing:.6px;text-transform:uppercase;color:var(--mut);padding:6px 9px;border-top:1px solid var(--line);background:var(--panel);display:flex;justify-content:space-between;gap:6px;flex:none}}
 figcaption b{{color:var(--ink);font-weight:600}}
 .hero figcaption{{font-size:12.5px}}
 .block{{background:var(--panel);border:1px solid var(--line);padding:12px 14px;height:100%;display:flex;flex-direction:column;min-height:0;overflow:hidden}}
 .info .block{{padding:11px 13px}}
 .lbl{{font-family:var(--mono);font-size:11px;letter-spacing:2px;text-transform:uppercase;color:var(--brick);display:flex;align-items:center;gap:8px;margin-bottom:7px;flex:none}}
 .lbl::after{{content:"";flex:1;height:1px;background:var(--line)}}
 .narr{{font-family:var(--body);font-size:11px;line-height:1.34;text-align:justify;color:#2a2723;column-count:2;column-gap:24px}}
 .narr p{{margin-bottom:4px}}
 .prog{{font-family:var(--mono);font-size:11px;line-height:1.4}}
 .prog .row{{display:flex;justify-content:space-between;gap:8px;padding:3.5px 0;border-bottom:1px dotted var(--line)}}
 .prog .row:last-child{{border-bottom:0}} .prog .u{{color:var(--mut)}} .prog .v{{color:var(--ink);text-align:right;font-weight:500}}
 .prog .mat{{margin-top:6px;color:var(--mut);font-size:10px;line-height:1.35}}
 .score .it{{margin-bottom:5px}} .score .it:last-child{{margin-bottom:0}}
 .score .h{{font-family:var(--mono);font-size:10.2px;letter-spacing:1px;text-transform:uppercase;color:var(--teal);font-weight:600}}
 .score .d{{font-family:var(--body);font-size:10.6px;line-height:1.27;color:#2a2723;margin-top:1px}}
 footer{{font-family:var(--mono);font-size:10px;letter-spacing:1.5px;text-transform:uppercase;color:var(--mut);display:flex;justify-content:space-between;margin-top:8px;flex:none}}
 @page{{size:letter landscape;margin:0}}
 body.lightbox-open{{overflow:hidden}}
 .lightbox{{position:fixed;inset:0;z-index:20;display:grid;place-items:center;padding:34px;background:rgba(29,27,24,.9);cursor:zoom-out}}
 .lightbox[hidden]{{display:none}}
 .lightbox__figure{{width:min(94vw,1500px);height:min(90vh,1120px);background:var(--panel);border:1px solid var(--line);display:grid;grid-template-rows:minmax(0,1fr) auto;cursor:auto;box-shadow:0 24px 80px rgba(0,0,0,.42)}}
 .lightbox__img{{width:100%;height:100%;object-fit:contain;background:#fff;display:block;min-height:0}}
 .lightbox__caption{{font-family:var(--mono);font-size:12px;letter-spacing:.8px;text-transform:uppercase;color:var(--mut);padding:10px 12px;border-top:1px solid var(--line);background:var(--panel);display:block}}
 .lightbox__close{{position:fixed;top:18px;right:20px;width:42px;height:42px;border:1px solid rgba(243,239,230,.55);border-radius:50%;background:rgba(29,27,24,.72);color:var(--paper);font-family:var(--mono);font-size:28px;line-height:1;cursor:pointer}}
 .lightbox__close:focus{{outline:3px solid var(--paper);outline-offset:3px}}
 @media print{{
  html,body{{width:11in;height:8.5in;background:#fff!important;overflow:hidden!important}}
  .board-shell{{--board-scale:.655!important;width:1048px!important;height:786px!important;max-width:none!important;margin:15px auto 0!important;overflow:hidden!important;break-after:avoid;break-inside:avoid;page-break-after:avoid;page-break-inside:avoid}}
  .artboard{{position:absolute!important;top:0!important;left:0!important;transform:scale(.655)!important;transform-origin:top left!important;break-after:avoid;break-inside:avoid;page-break-after:avoid;page-break-inside:avoid}}
  .lightbox{{display:none!important}}
 }}
</style></head><body>
<div class="board-shell">
<div class="artboard">
 <header>
  <div class="brand"><h1>PORCH<span class="lt">LIGHT</span></h1>
   <div class="tag">A stacked two-family for Cincinnati's narrow 25-foot lots.</div></div>
  <div class="meta"><div class="k">BuildReady Design Competition</div>
   <div class="s">Open Call · Two-Family · Missing Middle</div>
   <div class="chips"><span class="chip">2 UNITS · ±1,890 SF</span><span class="chip alt">25′ × 100′ LOT</span><span class="chip alt">16′ × 50′ FOOTPRINT</span><span class="chip alt">2.5 STORIES</span></div></div>
 </header>
 <main>
  <figure class="hero"><img src="{U['hero']}" alt="hero"><figcaption><b>Street View</b><span>Front gable · covered porch · two offset entries · fiber-cement + shingle</span></figcaption></figure>
  <div class="side-media">
   <figure class="street"><img src="{U['street']}" alt="streetscape"><figcaption><b>One Plan, Many Streets</b><span>Same kit · varied facades</span></figcaption></figure>
   <figure class="interior"><img src="{U['interior']}" alt="interior"><figcaption><b>Upper Flat</b><span>Daylight under the gable</span></figcaption></figure>
  </div>
  <div class="info">
   <div class="progwrap"><div class="block"><div class="lbl">Program</div>
    <div class="prog">
     <div class="row"><span class="u">Lower · Level 1</span><span class="v">1 BR / 1 BA · ±740 SF</span></div>
     <div class="row"><span class="u">Upper · L2 + attic</span><span class="v">2 BR / 1.5 BA · ±1,150 SF</span></div>
     <div class="row"><span class="u">Total</span><span class="v">2 units · ±1,890 SF</span></div>
     <div class="row"><span class="u">Envelope</span><span class="v">16×50 on 25×100 · ≤35′</span></div>
     <div class="mat">Fiber-cement lap · cedar-shingle gable accent · architectural-shingle roof · fiberglass windows · covered porch · slab-on-grade.</div>
    </div></div></div>
   <div class="scorewrap"><div class="block score"><div class="lbl">How It Scores</div>
    <div class="it"><div class="h">Contextual</div><div class="d">Gable, porch, offset entries — at home in Cincinnati's middle housing.</div></div>
    <div class="it"><div class="h">Attainable</div><div class="d">Low-cost / high-impact materials; slab-on-grade; repetitive structure.</div></div>
    <div class="it"><div class="h">Scalable</div><div class="d">One plan tuned to the 25-ft lot; panel/module-ready; varied facades.</div></div>
    <div class="it"><div class="h">Sustainable · Universal</div><div class="d">Solar-ready, car-light; step-free, age-in-place ground flat.</div></div>
   </div></div>
  </div>
  <div class="draw">
   <figure class="plan"><img src="{U['site']}" alt="site"><figcaption><b>Site Plan</b><span>25×100</span></figcaption></figure>
   <figure class="plan"><img src="{U['f1']}" alt="level 1"><figcaption><b>Level 1</b><span>Lower · 1BR/1BA</span></figcaption></figure>
   <figure class="plan"><img src="{U['f2']}" alt="level 2"><figcaption><b>Level 2</b><span>Upper · 1 of 2</span></figcaption></figure>
   <figure class="plan"><img src="{U['attic']}" alt="attic"><figcaption><b>Attic ½</b><span>Upper · 2 of 2</span></figcaption></figure>
   <figure class="plan"><img src="{U['section']}" alt="section"><figcaption><b>Section</b><span>Slab-on-grade · ≤35′</span></figcaption></figure>
  </div>
  <div class="strip">
   <div class="narrwrap"><div class="block"><div class="lbl">Concept</div>
    <div class="narr">
     <p>Porchlight fits Cincinnati's most common vacant parcel — the 25-foot lot — with a slender front-gable form that reads as a good neighbor on streets of Queen Anne and Craftsman homes. Two flats stack simply: a step-free, visitable one-bedroom below, and a two-bedroom-plus above that borrows light from the gable. A deep covered porch with two offset doors gives each household its own front door.</p>
     <p>Every dollar targets longevity, not luxury — fiber-cement lap, a cedar-shingle gable accent, an architectural-shingle roof, and fiberglass windows are the TSG's high-impact, low-cost palette. Slab-on-grade, stacked plumbing, and one repetitive structural bay make it panel- or module-ready and easy for a small builder to repeat. Tuned to the envelope, the same kit drops onto thousands of Cincinnati lots and, with modest facade variation, never reads as repetitive — contextual, attainable, and scalable.</p>
    </div></div></div>
  </div>
 </main>
 <footer><span>BuildReady · Two-Family · Missing Middle Housing</span><span>Conceptual — Not For Construction</span></footer>
</div>
</div>
<div class="lightbox" id="image-review" hidden role="dialog" aria-modal="true">
 <button class="lightbox__close" type="button" aria-label="Close expanded image">&times;</button>
 <figure class="lightbox__figure">
  <img class="lightbox__img" alt="">
  <figcaption class="lightbox__caption"></figcaption>
 </figure>
</div>
<script>
(() => {{
 const shell = document.querySelector('.board-shell');
 const boardWidth = 1600;
 const boardHeight = 1200;
 function fitBoardToViewport() {{
  const viewportWidth = document.documentElement.clientWidth || window.innerWidth || boardWidth;
  const scale = Math.min(1, viewportWidth / boardWidth);
  shell.style.setProperty('--board-scale', String(scale));
  shell.style.width = `${{boardWidth * scale}}px`;
  shell.style.height = `${{boardHeight * scale}}px`;
 }}
 fitBoardToViewport();
 window.addEventListener('resize', fitBoardToViewport, {{ passive: true }});

 const modal = document.getElementById('image-review');
 const modalImage = modal.querySelector('.lightbox__img');
 const modalCaption = modal.querySelector('.lightbox__caption');
 const closeButton = modal.querySelector('.lightbox__close');
 let lastTrigger = null;

 function captionFor(figure, image) {{
  const caption = figure.querySelector('figcaption');
  return caption ? caption.innerText.trim().replace(/\\s+/g, ' ') : (image.alt || 'Image');
 }}

 function openFigure(figure, image) {{
  const caption = captionFor(figure, image);
  lastTrigger = figure;
  modalImage.src = image.currentSrc || image.src;
  modalImage.alt = image.alt || caption;
  modalCaption.textContent = caption;
  modal.hidden = false;
  document.body.classList.add('lightbox-open');
  closeButton.focus({{ preventScroll: true }});
 }}

 function closeLightbox() {{
  modal.hidden = true;
  modalImage.removeAttribute('src');
  modalCaption.textContent = '';
  document.body.classList.remove('lightbox-open');
  if (lastTrigger) lastTrigger.focus({{ preventScroll: true }});
 }}

 document.querySelectorAll('.artboard figure').forEach((figure) => {{
  const image = figure.querySelector('img');
  if (!image) return;
  const caption = captionFor(figure, image);
  figure.tabIndex = 0;
  figure.setAttribute('role', 'button');
  figure.setAttribute('aria-label', `Expand ${{caption}}`);
  figure.addEventListener('click', () => openFigure(figure, image));
  figure.addEventListener('keydown', (event) => {{
   if (event.key === 'Enter' || event.key === ' ') {{
    event.preventDefault();
    openFigure(figure, image);
   }}
  }});
 }});

 closeButton.addEventListener('click', closeLightbox);
 modal.addEventListener('click', (event) => {{
  if (event.target === modal) closeLightbox();
 }});
 document.addEventListener('keydown', (event) => {{
  if (event.key === 'Escape' && !modal.hidden) closeLightbox();
 }});
}})();
</script>
</body></html>"""

out = os.path.join(HERE, "porchlight-board.html")
open(out, "w").write(HTML)
print("wrote", out, f"({os.path.getsize(out)/1e6:.1f} MB self-contained)")
