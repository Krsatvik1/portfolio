#!/usr/bin/env python3
"""Builds static/bio/index.html (krsatvik.xyz/bio): the Instagram-bio page.

One card per post, newest first. Titles are his own captions as posted (only the trailing hashtag block is
dropped). The only new words are link labels. Media comes from tools/bio/encode.sh.
Both heron reels went out with a third-party music bed, so they are hosted silent and the post is linked for sound.
Run: python3 tools/bio/build.py
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "static/bio/index.html"
M = "/bio/media/"

IG = "https://www.instagram.com/"
X = "https://x.com/krsatvik/status/"

# id, caption, date, aspect (w/h), media, sound, links, desktop order
ITEMS = [
    dict(id="draw-along", cap="draw along", date="12 dec", ar="9/16", media=["draw"], sound=True,
         links=[("try it", "https://krsatvik.xyz/draw")]),
    dict(id="heron-breakdown", cap="How the ASCII heron is drawn in #html: shapes, light, a grid, letters, colour.",
         date="12 dec", ar="9/16", media=["heron-breakdown"],
         links=[("instagram", IG + "reel/Dg1oL6ApCEm/"), ("x", X + "2131633516572209342")]),
    dict(id="heron", cap="ASCII heron in #html\n\nInspired by @ascii.in.motion", date="10 dec", ar="9/16",
         media=["heron"], links=[("instagram", IG + "reel/DgxBfEVpigs/"), ("x", X + "2131090469702787463")]),
    dict(id="game-over", cap="#game over", date="8 dec", ar="1/1", media=["game-over"],
         links=[("instagram", IG + "reel/DgsPuXLpvQa/"), ("x", X + "2130380102991245402")]),
    dict(id="watching", cap="I told you, it is #watching", date="7 dec", ar="1/1", media=["watching"],
         links=[("instagram", IG + "reel/DgoTobeBddf/"), ("x", X + "2129757791112097831")]),
    dict(id="break-time", cap="#break time...", date="6 dec", ar="1/1", media=["break-time"],
         links=[("instagram", IG + "reel/Dgm39rev9V6/"), ("x", X + "2129556882323026326")]),
    dict(id="air-purifier", cap="Feel the air of your air purifier", date="5 dec", ar="1/1", media=["purifier"],
         links=[("instagram", IG + "reel/DgjpAulJKoU/"), ("x", X + "2129103193175158998")]),
    dict(id="ink", cap="Shouldn't we let the #ink dry?", date="4 dec", ar="1/1",
         media=["ink-01-toggle", "ink-02-checkbox", "ink-03-slider", "ink-04-radio", "ink-05-stepper",
                "ink-06-segment", "ink-07-all"],
         links=[("instagram", IG + "p/DghGIbLGAGz/"), ("x", X + "2128744631689191865")]),
    dict(id="darkmode", cap="Who knew #darkmode was just the sun going home?", date="3 dec", ar="1/1",
         media=["darkmode"], links=[("instagram", IG + "reel/DgeurKeJBc8/"), ("x", X + "2128411292612309179")]),
    # posted order on Instagram: 06 checking and 08 uploading swapped
    dict(id="loading", cap="#loading ...", date="2 dec", ar="1/1",
         media=["loading-01-thinking", "loading-02-finding", "loading-03-scanning", "loading-04-saving",
                "loading-05-connecting", "loading-08-uploading", "loading-07-sending", "loading-06-checking",
                "loading-09-waiting", "loading-10-all"],
         links=[("instagram", IG + "p/DgdJxObk0qO/"), ("x", X + "2128195117278482797")]),
    dict(id="keep-working", cap="stop hitting tab. get claude on your desktop.", date="12 nov", ar="16/9",
         media=["keep-working"], sound=True, wide=True,
         links=[("try it", "https://krsatvik.xyz/get-keep-working"), ("instagram", IG + "reel/DfnOkL2zjTr/"),
                ("x", X + "2120591667099279823")]),
]
# desktop (3 columns): draw hb heron / game-over folio folio / watching cat purifier / ink darkmode loading / kw kw end
D_ORDER = {"draw-along": 1, "heron-breakdown": 2, "heron": 3, "game-over": 4, "folio": 5, "watching": 6,
           "break-time": 7, "air-purifier": 8, "ink": 9, "darkmode": 10, "loading": 11, "keep-working": 12,
           "end": 13}

SPK = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/>'
       '<path class="w" d="M15.5 9a4.2 4.2 0 0 1 0 6M18 6.5a7.6 7.6 0 0 1 0 11"/>'
       '<path class="m" d="M16 9.5l5 5M21 9.5l-5 5"/></svg>')
STACK = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="8" width="12" height="12"/>'
         '<path d="M8 4.5h11.5V16"/></svg>')
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def ext(url):
    return not url.startswith("https://krsatvik.xyz")


def link_cells(links):
    out = []
    for i, (label, url) in enumerate(links):
        cls = "ln" + (" on" if label == "try it" else "")
        tgt = ' target="_blank" rel="noopener"' if ext(url) else ""
        out.append(f'<a class="{cls}" href="{esc(url)}"{tgt}>{esc(label)}{ARROW}</a>')
    return "".join(out)


def card(it):
    m0 = it["media"][0]
    tags = []
    if len(it["media"]) > 1:
        tags.append(f'<span class="tg" title="{len(it["media"])}">{STACK}<b>{len(it["media"])}</b></span>')
    if it.get("sound"):
        tags.append(f'<button class="tg snd" type="button" aria-label="sound" aria-pressed="false">{SPK}</button>')
    cls = "card" + (" wide" if it.get("wide") else "")
    return f'''
<article class="{cls}" id="{it["id"]}" style="--o:{D_ORDER[it["id"]]}">
  <div class="tags">{"".join(tags)}</div>
  <button class="media" type="button" style="aspect-ratio:{it["ar"]}" aria-label="{esc(it["cap"].split(chr(10))[0])}">
    <video muted loop playsinline preload="none" data-src="{M}{m0}.mp4" data-poster="{M}{m0}.webp"></video>
  </button>
  <div class="cap"><time><b>{it["date"].split()[0]}</b> {it["date"].split()[1]}</time><p>{esc(it["cap"])}</p></div>
  <nav class="links">{link_cells(it["links"])}</nav>
</article>'''


FOLIO = f'''
<a class="card folio" id="folio" href="https://krsatvik.xyz/" style="--o:{D_ORDER["folio"]}">
  <div class="tags"></div>
  <div class="media fm">
    <div class="lap"><div class="scr"><div class="win"><img src="{M}portfolio.webp" alt="krsatvik.xyz" width="800" height="2555" loading="lazy" decoding="async"></div></div><div class="base"></div></div>
  </div>
  <nav class="links"><span class="ln on">portfolio{ARROW}</span><span class="ln url">krsatvik.xyz</span></nav>
</a>'''

END = f'''
<footer class="card end" id="end" style="--o:{D_ORDER["end"]}">
  <div class="tags"></div>
  <div class="blk"><a class="nm" href="https://krsatvik.xyz/">kumar satvik</a></div>
  <nav class="links"><a class="ln" href="https://www.instagram.com/kr.satvik/" target="_blank" rel="noopener">instagram{ARROW}</a><a class="ln" href="https://x.com/krsatvik" target="_blank" rel="noopener">x{ARROW}</a><a class="ln" href="https://krsatvik.xyz/">portfolio{ARROW}</a></nav>
</footer>'''

DATA = {it["id"]: dict(cap=it["cap"], date=it["date"], ar=it["ar"], media=it["media"], sound=bool(it.get("sound")),
                       links=it["links"]) for it in ITEMS}
ORDER = [it["id"] for it in ITEMS]

DESC = "Kumar Satvik designs and builds websites and digital products."

cards = [card(ITEMS[0]), FOLIO] + [card(it) for it in ITEMS[1:]] + [END]

PAGE = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Kumar Satvik</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="https://krsatvik.xyz/bio">
<meta name="theme-color" content="#ffffff">
<meta property="og:site_name" content="Kumar Satvik">
<meta property="og:type" content="website">
<meta property="og:url" content="https://krsatvik.xyz/bio">
<meta property="og:title" content="Kumar Satvik">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://krsatvik.xyz/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Kumar Satvik">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://krsatvik.xyz/og.jpg">
<link rel="icon" href="/favicon.ico">
<link rel="preconnect" href="https://use.typekit.net" crossorigin>
<link rel="stylesheet" href="https://use.typekit.net/zmg8fnp.css">
<link rel="preload" as="image" href="{M}draw.webp" fetchpriority="high">
<style>
:root{{--ink:#1c1917;--line:#e7e5e4;--mute:#78716c;--pad:6vw;--cols:2;--gap:0px;--tag:44px}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%;background:#fff}}
body{{margin:0;color:var(--ink);background:#fff;font:400 16px/1.35 "inter-variable",system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased;-webkit-tap-highlight-color:transparent}}
::selection{{background:red;color:#fff}}
a{{color:inherit;text-decoration:none}}
button{{font:inherit;color:inherit;background:none;border:0;padding:0;margin:0;cursor:pointer}}
svg{{fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}}
/* the site's hairline ground: column rules that run the whole page */
.ground{{position:fixed;inset:0 var(--pad);display:grid;grid-template-columns:repeat(var(--cols),1fr);pointer-events:none;z-index:-1;max-width:var(--max,none);margin:0 auto}}
.ground i{{border-left:1px solid var(--line)}}.ground i:last-child{{border-right:1px solid var(--line)}}
.top{{display:flex;justify-content:space-between;align-items:stretch}}
.tab{{display:inline-flex;align-items:center;justify-content:center;background:var(--ink);color:#fff;font-family:"ringold-sans",sans-serif;font-size:9vw;line-height:1;height:15vw;padding:1.6vw 6vw 0}}
main{{padding:0 var(--pad) 12vw;display:grid;grid-template-columns:1fr;row-gap:6vw;max-width:var(--max,none);margin:0 auto}}
.card{{display:flex;flex-direction:column;min-width:0;position:relative}}
.tags{{position:absolute;top:1px;right:1px;z-index:2;display:flex;justify-content:flex-end}}
.tags:empty{{display:none}}
.tg{{min-width:var(--tag);height:var(--tag);border:1px solid var(--ink);border-top:0;border-right:0;margin-left:-1px;display:flex;align-items:center;justify-content:center;gap:6px;padding:0 10px;background:#fff;position:relative}}
.tg svg{{width:22px;height:22px}}
.tg b{{font:500 14px/1 "inter-variable",system-ui,sans-serif;font-variant-numeric:tabular-nums}}
.snd .w{{display:none}}.snd[aria-pressed=true] .w{{display:block}}.snd[aria-pressed=true] .m{{display:none}}
.snd[aria-pressed=true]{{background:var(--ink);color:#fff}}
.media{{display:block;width:100%;border:1px solid var(--ink);background:#fff;position:relative;overflow:hidden}}
.media video{{display:block;width:100%;height:100%;object-fit:cover;background:#fff}}
.cap{{flex:1;border:1px solid var(--ink);border-top:0;padding:16px 16px 18px;background:rgba(255,255,255,.85)}}
.cap time{{display:block;font-size:13px;line-height:16px;color:var(--mute);margin-bottom:10px;letter-spacing:.01em}}
.cap time b{{font:400 28px/1 "ringold-sans",sans-serif;color:var(--ink);margin-right:5px;letter-spacing:0;font-variant-numeric:tabular-nums}}
.cap p{{margin:0;font-size:19px;line-height:1.22;font-weight:500;letter-spacing:-.012em;white-space:pre-line;text-wrap:pretty}}
.links{{display:flex}}
.ln{{flex:1;display:flex;align-items:center;justify-content:space-between;gap:8px;height:48px;padding:0 12px 0 16px;border:1px solid var(--ink);border-top:0;margin-left:-1px;background:#fff;font-size:15px;letter-spacing:-.005em;white-space:nowrap;transition:background .2s,color .2s}}
.ln:first-child{{margin-left:0}}
.ln svg{{width:16px;height:16px;flex:none;transition:transform .2s}}
.ln.on{{background:var(--ink);color:#fff}}
@media (hover:hover){{.ln:hover{{background:var(--ink);color:#fff}}.ln.on:hover{{background:#fff;color:var(--ink)}}.ln:hover svg{{transform:translate(2px,-2px)}}
  .card .media video{{transition:transform .5s cubic-bezier(.2,.7,.2,1)}}.card .media:hover video{{transform:scale(1.03)}}}}
/* portfolio: the live home in a hairline laptop, the page scrolling by itself */
.fm{{aspect-ratio:5/4;display:flex;align-items:center;justify-content:center;background:#fff}}
.lap{{width:94%}}
@media (min-width:700px){{.fm{{aspect-ratio:1/1}}.lap{{width:82%}}}}
.scr{{border:1px solid var(--ink);border-bottom:0;border-radius:12px 12px 0 0;padding:3.2% 3.2% 3.6%;background:#fff}}
.win{{aspect-ratio:16/10;overflow:hidden;border:1px solid var(--ink);position:relative}}
.win img{{display:block;width:100%;height:auto;animation:pan 46s cubic-bezier(.45,0,.55,1) 1s infinite alternate}}
@keyframes pan{{0%,8%{{transform:translateY(0)}}100%{{transform:translateY(calc(-100% + var(--sh,160px)))}}}}
.base{{height:9px;border:1px solid var(--ink);border-radius:0 0 9px 9px;margin:0 -5%;background:#fff;position:relative}}
.base::after{{content:"";position:absolute;left:41%;right:41%;top:-1px;height:4px;border:1px solid var(--ink);border-top:0;border-radius:0 0 5px 5px}}
.folio .links{{border-top:1px solid var(--ink)}}.folio .media{{border-bottom:0}}
.ln.url{{color:#57534e;justify-content:flex-start;flex:1.4}}
/* the closing block: the site's black footer */
.end .blk{{flex:1;min-height:56vw;background:var(--ink);color:#fff;border:1px solid var(--ink);display:flex;align-items:flex-end;padding:20px 16px}}
.nm{{font-family:"ringold-sans",sans-serif;font-size:12vw;line-height:.9;padding-top:.1em}}
.end .links{{flex-wrap:nowrap}}
/* the open view */
#v{{position:fixed;inset:0;z-index:20;background:#fff;display:grid;grid-template-rows:auto 1fr auto;padding:0 var(--pad) max(16px,env(safe-area-inset-bottom,0px));overscroll-behavior:contain}}
:focus-visible{{outline:2px solid var(--ink);outline-offset:-2px}}
:focus:not(:focus-visible){{outline:none}}
#v[hidden]{{display:none}}
#v .ground{{position:absolute}}
.vt{{display:flex;justify-content:space-between;align-items:flex-start;height:56px}}
.vt .cnt{{font:400 22px/1 "ringold-sans",sans-serif;padding:20px 0 0 16px;font-variant-numeric:tabular-nums}}
.sq{{width:52px;height:52px;border:1px solid var(--ink);border-top:0;display:grid;place-items:center;background:#fff;margin-left:-1px}}
.sq svg{{width:22px;height:22px}}
.sq:disabled{{color:var(--line);cursor:default}}
.vbtn{{display:flex}}
.vm{{min-height:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding:12px 0;position:relative;touch-action:pan-y}}
.vf{{position:relative;max-width:100%;max-height:100%;border:1px solid var(--ink);background:#fff}}
.vf video{{display:block;width:100%;height:100%;object-fit:contain}}
.dots{{position:absolute;left:0;right:0;bottom:-1px;display:flex;justify-content:center;gap:0}}
.vb{{border-top:0;max-width:640px;width:100%;margin:0 auto}}
.vb .cap{{border-top:1px solid var(--ink)}}
.vb .row{{display:flex}}
.vb .row .tg{{border:1px solid var(--ink);border-top:0;height:48px;width:48px;min-width:0;padding:0;margin-left:0}}
.sl{{display:flex;align-items:center;justify-content:center;gap:10px;height:44px;flex:none;font:400 15px/1 "ringold-sans",sans-serif;font-variant-numeric:tabular-nums}}
.sl button{{width:40px;height:40px;display:grid;place-items:center}}.sl svg{{width:18px;height:18px}}
.sl[hidden]{{display:none}}
body.lock{{overflow:hidden}}
@media (min-width:700px){{
  :root{{--pad:5vw;--tag:48px}}
  main{{grid-template-columns:1fr 1fr;grid-auto-flow:dense;column-gap:0;row-gap:5vw;padding-top:4vw}}
  .tab{{font-size:4.2vw;height:7vw;padding:1vw 3vw 0}}
  .card.wide,.folio{{grid-column:span 2}}
  .end .blk{{min-height:0}}.nm{{font-size:6vw}}
}}
@media (min-width:1100px){{
  :root{{--cols:3;--max:1600px}}
  main{{grid-template-columns:repeat(3,1fr);row-gap:3.5vw;padding-top:2.5vw}}
  main>.card{{order:var(--o)}}
  .card{{margin-left:-1px}}
  .tab{{font-size:2.6vw;height:4.4vw;padding:.6vw 1.8vw 0}}
  .folio .fm{{aspect-ratio:auto;flex:1}}
  .folio{{grid-column:span 2}}
  .card.wide{{grid-column:span 2}}
  .nm{{font-size:3.6vw}}
  .end .blk{{align-items:flex-end}}
  #v{{grid-template-columns:2fr 1fr;grid-template-rows:56px 1fr;column-gap:0;max-width:var(--max);margin:0 auto;padding-bottom:0}}
  .vt{{grid-column:1/3}}
  .vm{{padding:16px 40px 40px 0;justify-content:center}}
  .vb{{align-self:end;margin:0 0 40px;max-width:none}}
}}
@media (min-width:1280px){{
  :root{{--cols:4}}
  main{{grid-template-columns:repeat(4,1fr);row-gap:3vw}}
  #v{{grid-template-columns:3fr 1fr}}
  .end{{grid-column:span 2}}
}}
@media (prefers-reduced-motion:reduce){{.win img{{animation:none}}}}
</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-DDSE78JR6C"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-DDSE78JR6C');
(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zs3be4toii");</script>
</head>
<body>
<div class="ground" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="top"><a class="tab" href="https://krsatvik.xyz/" aria-label="krsatvik.xyz">satvik</a></div>
<main>{"".join(cards)}
</main>

<div id="v" hidden role="dialog" aria-modal="true" aria-label="post">
  <div class="ground" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="vt"><span class="cnt" id="vc"></span><div class="vbtn">
    <button class="sq" id="vp" type="button" aria-label="previous"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button>
    <button class="sq" id="vn" type="button" aria-label="next"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button>
    <button class="sq" id="vx" type="button" aria-label="close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
  </div></div>
  <div class="vm" id="vm"><div class="vf" id="vf"><video id="vv" playsinline preload="auto"></video></div>
<div class="sl" id="vs" hidden><button type="button" id="sp" aria-label="previous slide"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><span id="si"></span><button type="button" id="sn" aria-label="next slide"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button></div></div>
  <div class="vb">
    <div class="row" id="vr"></div>
    <div class="cap"><time id="vd"></time><p id="vcap"></p></div>
    <nav class="links" id="vl"></nav>
  </div>
</div>

<script>
'use strict';
const DATA = {json.dumps(DATA, ensure_ascii=False)};
const ORDER = {json.dumps(ORDER)};
const M = "{M}", ARROW = {json.dumps(ARROW)}, SPK = {json.dumps(SPK)};
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = id => document.getElementById(id);

/* the feed: posters arrive a screen ahead, films play only while on screen */
const vids = [...document.querySelectorAll('main video')];
const near = new IntersectionObserver(es => es.forEach(e => {{
  if (!e.isIntersecting) return; const v = e.target; v.poster = v.dataset.poster; near.unobserve(v);
}}), {{rootMargin: '1600px 0px'}});
const seen = new IntersectionObserver(es => es.forEach(e => {{
  const v = e.target;
  if (e.isIntersecting) {{
    if (!v.src) {{ v.poster = v.dataset.poster; v.src = v.dataset.src; }}
    if (!reduce) v.play().catch(() => {{}});
  }} else v.pause();
}}), {{threshold: .35}});
vids.forEach(v => {{ near.observe(v); seen.observe(v); }});

/* events for analytics: which posts are seen, opened, heard and followed out */
const track = (n, p) => {{ try {{ window.gtag && gtag('event', n, p); window.clarity && clarity('event', n); }} catch (_) {{}} }};
const seenOnce = new Set(), seenT = new Map();
const watch = new IntersectionObserver(es => es.forEach(e => {{
  const id = e.target.closest('.card').id;
  if (e.isIntersecting) seenT.set(id, setTimeout(() => {{ if (!seenOnce.has(id)) {{ seenOnce.add(id); track('post_seen', {{item: id}}); }} }}, 1500));
  else clearTimeout(seenT.get(id));
}}), {{threshold: .5}});
document.querySelectorAll('main .card .media').forEach(m => watch.observe(m));
document.addEventListener('click', e => {{
  const a = e.target.closest('a'); if (!a) return;
  const card = a.closest('.card'), item = card ? card.id : (a.closest('#v') && cur >= 0 ? ORDER[cur] : 'page');
  track('link_click', {{item, link: a.id === 'folio' ? 'portfolio' : (a.textContent || a.getAttribute('aria-label') || '').trim().slice(0, 40) || 'link', link_url: a.href}});
}}, true);

/* sound on a card: only films that carry his own sound have the speaker */
document.querySelectorAll('main .snd').forEach(b => b.addEventListener('click', e => {{
  e.stopPropagation();
  const v = b.closest('.card').querySelector('video'), on = b.getAttribute('aria-pressed') !== 'true';
  document.querySelectorAll('main .snd').forEach(o => {{ if (o !== b) {{ o.setAttribute('aria-pressed', 'false'); o.closest('.card').querySelector('video').muted = true; }} }});
  if (!v.src) v.src = v.dataset.src;
  v.muted = !on; b.setAttribute('aria-pressed', on);
  if (on) track('sound_on', {{item: b.closest('.card').id, where: 'card'}});
  if (on) v.play().catch(() => {{}});
}}));

/* the portfolio pan: how far the page image travels inside the screen */
const win = document.querySelector('.win');
const sizePan = () => win && win.style.setProperty('--sh', win.clientHeight + 'px');
addEventListener('resize', sizePan); sizePan();

/* the open view */
const V = $('v'), vv = $('vv'), vf = $('vf');
let cur = -1, slide = 0, soundOn = false;
function fit() {{
  const d = DATA[ORDER[cur]]; if (!d) return;
  const [w, h] = d.ar.split('/').map(Number), box = $('vm').getBoundingClientRect();
  const pad = innerWidth >= 1100 ? 40 : 24;
  const bw = box.width - (innerWidth >= 1100 ? 40 : 0), bh = box.height - pad - (d.media.length > 1 ? 44 : 0);
  const s = Math.min(bw / w, bh / h);
  vf.style.width = Math.floor(w * s) + 'px'; vf.style.height = Math.floor(h * s) + 'px';
  const nb = document.querySelector('#v .vb'); if (nb) nb.style.maxWidth = innerWidth >= 1100 ? '' : Math.max(Math.floor(w * s), Math.min(box.width, 280)) + 'px';
}}
function setSlide(i) {{
  const d = DATA[ORDER[cur]]; slide = (i + d.media.length) % d.media.length;
  vv.poster = M + d.media[slide] + '.webp'; vv.src = M + d.media[slide] + '.mp4';
  vv.loop = d.media.length === 1; vv.muted = !(d.sound && soundOn);
  vv.play().catch(() => {{ vv.muted = true; vv.play().catch(() => {{}}); syncSnd(); }});
  $('vs').hidden = d.media.length < 2; $('si').textContent = (slide + 1) + ' / ' + d.media.length;
}}
function syncSnd() {{ const b = V.querySelector('.snd'); if (b) b.setAttribute('aria-pressed', !vv.muted); }}
function show(i, push, by) {{
  if (by) track('post_open', {{item: ORDER[i], by}});
  cur = i; const id = ORDER[i], d = DATA[id];
  $('vc').textContent = String(i + 1).padStart(2, '0') + ' / ' + String(ORDER.length).padStart(2, '0');
  $('vd').innerHTML = '<b>' + d.date.split(' ')[0] + '</b> ' + d.date.split(' ')[1]; $('vcap').textContent = d.cap;
  $('vl').innerHTML = d.links.map(([l, u]) => `<a class="ln${{l === 'try it' ? ' on' : ''}}" href="${{u}}"${{u.startsWith('https://krsatvik.xyz') ? '' : ' target="_blank" rel="noopener"'}}>${{l}}${{ARROW}}</a>`).join('');
  $('vr').innerHTML = d.sound ? `<button class="tg snd" type="button" aria-label="sound" aria-pressed="false">${{SPK}}</button>` : '';
  const sb = V.querySelector('.snd'); if (sb) sb.onclick = () => {{ soundOn = vv.muted; vv.muted = !soundOn; syncSnd(); if (soundOn) track('sound_on', {{item: ORDER[cur], where: 'open'}}); }};
  $('vp').disabled = i === 0; $('vn').disabled = i === ORDER.length - 1;
  fit(); setSlide(0); syncSnd();
  if (push !== false) history[V.hidden ? 'pushState' : 'replaceState']({{v: id}}, '', '#' + id);
  if (V.hidden) {{ V.hidden = false; document.body.classList.add('lock'); vids.forEach(v => v.pause()); $('vx').focus({{preventScroll: true}}); }}
  fit();
}}
function close(fromPop) {{
  if (V.hidden) return;
  V.hidden = true; document.body.classList.remove('lock'); vv.pause(); vv.removeAttribute('src'); vv.load();
  const el = $(ORDER[cur]); if (el) el.querySelector('.media').focus({{preventScroll: true}});
  if (!fromPop && history.state && history.state.v) history.back();
  vids.forEach(v => {{ const r = v.getBoundingClientRect(); if (v.src && r.bottom > 0 && r.top < innerHeight && !reduce) v.play().catch(() => {{}}); }});
}}
vv.addEventListener('ended', () => setSlide(slide + 1));
document.querySelectorAll('main .card .media').forEach(m => m.tagName === 'BUTTON' && m.addEventListener('click', () => {{
  const card = m.closest('.card'), i = ORDER.indexOf(card.id), d = DATA[card.id];
  const s = card.querySelector('.snd'); soundOn = !!d.sound;  /* the tap that opens is the tap that lets it speak */
  if (s && s.getAttribute('aria-pressed') === 'true') {{ s.setAttribute('aria-pressed', 'false'); card.querySelector('video').muted = true; }}
  show(i, undefined, 'card');
}}));
$('vx').onclick = () => close();
$('vp').onclick = () => cur > 0 && show(cur - 1, undefined, 'prev');
$('vn').onclick = () => cur < ORDER.length - 1 && show(cur + 1, undefined, 'next');
$('sp').onclick = () => {{ setSlide(slide - 1); track('slide', {{item: ORDER[cur], slide: slide + 1}}); }}; $('sn').onclick = () => {{ setSlide(slide + 1); track('slide', {{item: ORDER[cur], slide: slide + 1}}); }};
addEventListener('keydown', e => {{
  if (V.hidden) return;
  if (e.key === 'Escape') close();
  else if (e.key === 'ArrowRight') $('vn').click(); else if (e.key === 'ArrowLeft') $('vp').click();
}});
addEventListener('resize', () => V.hidden || fit());
addEventListener('popstate', () => {{
  const id = location.hash.slice(1);
  if (DATA[id]) show(ORDER.indexOf(id), false); else close(true);
}});
/* swipe the film sideways: carousels change slide, single films change post */
let sx = null, sy = 0;
$('vm').addEventListener('touchstart', e => {{ sx = e.touches[0].clientX; sy = e.touches[0].clientY; }}, {{passive: true}});
$('vm').addEventListener('touchend', e => {{
  if (sx === null) return; const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; sx = null;
  if (Math.abs(dx) < 50 || Math.abs(dx) < Math.abs(dy)) return;
  const d = DATA[ORDER[cur]];
  if (d.media.length > 1) setSlide(slide + (dx < 0 ? 1 : -1)); else $(dx < 0 ? 'vn' : 'vp').click();
}});
/* a shared link to one post opens it (muted: no tap yet) */
const h = location.hash.slice(1);
if (DATA[h]) {{ history.replaceState(null, '', location.pathname); soundOn = false; show(ORDER.indexOf(h), undefined, 'link'); }}
</script>
</body>
</html>
'''

OUT.write_text(PAGE)
print("wrote", OUT, len(PAGE), "bytes")
