#!/usr/bin/env python3
"""Builds static/bio/index.html (krsatvik.xyz/bio): the Instagram-bio page.

13 Dec 2026, his notes on the first version: the visuals are the page. A grid of films only (no dates, no caption
boxes, no link rows). The portfolio is a button top right, built like the site's CV button. The first tile (draw
along) goes straight to /draw. Every other tile opens a full-screen reel viewer, Instagram's way: swipe up and down
between posts, sideways inside a carousel, tap to pause, a back button top left, the caption small at the bottom
left and the links in a rail on the right.

Captions are his own as posted (only the trailing hashtag block dropped). Media comes from tools/bio/encode.sh.
Both heron reels went out with a third-party music bed, so they are hosted silent.
Run: python3 tools/bio/build.py
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "static/bio/index.html"
MEDIA = ROOT / "static/bio/media"
M = "/bio/media/"

IG = "https://www.instagram.com/"
X = "https://x.com/krsatvik/status/"

# id, caption, aspect (w/h), media, sound, links
ITEMS = [
    dict(id="draw-along", cap="draw along", ar="9/16", media=["draw"], href="/draw"),
    dict(id="heron-breakdown", cap="How the ASCII heron is drawn in #html: shapes, light, a grid, letters, colour.",
         ar="9/16", media=["heron-breakdown"], pos="50% 0",
         links=[("instagram", IG + "reel/Dg1oL6ApCEm/"), ("x", X + "2131633516572209342")]),
    dict(id="heron", cap="ASCII heron in #html\n\nInspired by @ascii.in.motion", ar="9/16",
         media=["heron"], pos="50% 0", links=[("instagram", IG + "reel/DgxBfEVpigs/"), ("x", X + "2131090469702787463")]),
    dict(id="game-over", cap="#game over", ar="1/1", media=["game-over"],
         links=[("instagram", IG + "reel/DgsPuXLpvQa/"), ("x", X + "2130380102991245402")]),
    dict(id="watching", cap="I told you, it is #watching", ar="1/1", media=["watching"],
         links=[("instagram", IG + "reel/DgoTobeBddf/"), ("x", X + "2129757791112097831")]),
    dict(id="break-time", cap="#break time...", ar="1/1", media=["break-time"],
         links=[("instagram", IG + "reel/Dgm39rev9V6/"), ("x", X + "2129556882323026326")]),
    dict(id="air-purifier", cap="Feel the air of your air purifier", ar="1/1", media=["purifier"],
         links=[("instagram", IG + "reel/DgjpAulJKoU/"), ("x", X + "2129103193175158998")]),
    dict(id="ink", cap="Shouldn't we let the #ink dry?", ar="1/1",
         media=["ink-01-toggle", "ink-02-checkbox", "ink-03-slider", "ink-04-radio", "ink-05-stepper",
                "ink-06-segment", "ink-07-all"],
         links=[("instagram", IG + "p/DghGIbLGAGz/"), ("x", X + "2128744631689191865")]),
    dict(id="darkmode", cap="Who knew #darkmode was just the sun going home?", ar="1/1",
         media=["darkmode"], links=[("instagram", IG + "reel/DgeurKeJBc8/"), ("x", X + "2128411292612309179")]),
    # posted order on Instagram: 06 checking and 08 uploading swapped
    dict(id="loading", cap="#loading ...", ar="1/1",
         media=["loading-01-thinking", "loading-02-finding", "loading-03-scanning", "loading-04-saving",
                "loading-05-connecting", "loading-08-uploading", "loading-07-sending", "loading-06-checking",
                "loading-09-waiting", "loading-10-all"],
         links=[("instagram", IG + "p/DgdJxObk0qO/"), ("x", X + "2128195117278482797")]),
    dict(id="keep-working", cap="stop hitting tab. get claude on your desktop.", ar="16/9",
         media=["keep-working"], sound=True, wide=True,
         links=[("try it", "https://krsatvik.xyz/get-keep-working"), ("instagram", IG + "reel/DfnOkL2zjTr/"),
                ("x", X + "2120591667099279823")]),
]


SVG = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I_STACK = SVG('<rect x="4" y="8" width="12" height="12"/><path d="M8 4.5h11.5V16"/>')
I_OUT = SVG('<path d="M7 17L17 7M9 7h8v8"/>')
I_BACK = SVG('<path d="M15 5l-7 7 7 7"/>')
I_FWD = SVG('<path d="M9 5l7 7-7 7"/>')
I_UP = SVG('<path d="M5 15l7-7 7 7"/>')
I_DOWN = SVG('<path d="M5 9l7 7 7-7"/>')
I_PLAY = SVG('<path d="M8 5.5v13l10.5-6.5z" class="f"/>')
I_SPK = SVG('<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path class="w" d="M15.5 9a4.2 4.2 0 0 1 0 6M18 6.5a7.6 7.6 0 0 1 0 11"/>'
            '<path class="m" d="M16 9.5l5 5M21 9.5l-5 5"/>')
I_IG = SVG('<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r=".9" class="f"/>')
I_X = SVG('<path d="M4.5 4.5h4L19.5 19.5h-4zM19 4.5l-6.2 6.8M5 19.5l6.2-6.8"/>')
I_SHARE = SVG('<path d="M20.5 3.5L9.8 14.2M20.5 3.5l-6.6 17-4.1-6.3-6.3-4.1z"/>')
ICON = {"try it": I_OUT, "instagram": I_IG, "x": I_X}
NAME = {"try it": "try it", "instagram": "open on instagram", "x": "open on x"}


def esc(s):
    return html.escape(s, quote=True)


def tile(it):
    m0 = it["media"][0]
    mark = ""
    if len(it["media"]) > 1:
        mark = f'<span class="mk">{I_STACK}</span>'
    if it.get("href"):
        mark = f'<span class="mk">{I_OUT}</span>'
    attrs = (f' style="--pos:{it["pos"]}"' if it.get("pos") else "") + (' data-wide' if it.get("wide") else "")
    vid = f'<video muted loop playsinline preload="none" data-src="{M}{m0}.mp4" data-poster="{M}{m0}.webp"></video>'
    label = esc(it["cap"].split("\n")[0])
    if it.get("href"):
        return f'<a class="t" id="{it["id"]}" href="{it["href"]}" data-l="try it" aria-label="{label}"{attrs}>{vid}{mark}</a>'
    return f'<button class="t" id="{it["id"]}" type="button" aria-label="{label}"{attrs}>{vid}{mark}</button>'


def slide(it):
    n = len(it["media"])
    vids = "".join(
        f'<div class="cs"><video playsinline muted preload="none" {"loop " if n == 1 else ""}'
        f'data-src="{M}{m}.mp4" data-poster="{M}{m}.webp"></video></div>' for m in it["media"])
    extra = ""
    if n > 1:
        extra = ('<div class="dots">' + "".join("<i></i>" for _ in it["media"]) + "</div>"
                 f'<button class="ca cp" type="button" aria-label="previous slide">{I_BACK}</button>'
                 f'<button class="ca cn" type="button" aria-label="next slide">{I_FWD}</button>')
    rail = []
    for label, url in it["links"]:
        tgt = '' if url.startswith("https://krsatvik.xyz") else ' target="_blank" rel="noopener"'
        txt = '<span>try it</span>' if label == "try it" else ''
        rail.append(f'<a class="ri" href="{esc(url)}"{tgt} data-l="{label}" aria-label="{NAME[label]}" title="{NAME[label]}">{ICON[label]}{txt}</a>')
    rail.append(f'<button class="ri sh" type="button" data-l="share" aria-label="share" title="share">{I_SHARE}<span class="ok">copied</span></button>')
    spk = f'<button class="spk" type="button" aria-label="sound" aria-pressed="false">{I_SPK}</button>' if it.get("sound") else ""
    return f'''
<section class="sl" data-id="{it["id"]}" data-ar="{it["ar"]}">
  <div class="fr"><div class="car">{vids}</div>{extra}<span class="pl">{I_PLAY}</span>{spk}
    <p class="cap">{esc(it["cap"])}</p>
    <div class="rail">{"".join(rail)}</div>
  </div>
</section>'''


VIEW = [it for it in ITEMS if not it.get("href")]
DATA = {it["id"]: dict(n=len(it["media"]), sound=bool(it.get("sound"))) for it in VIEW}
ORDER = [it["id"] for it in VIEW]
DESC = "Kumar Satvik designs and builds websites and digital products."

CSS = r'''
:root{--ink:#1c1917;--bar:15vw;--btn:7.2vw}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;background:#fff}
body{margin:0;color:var(--ink);background:#fff;font:400 16px/1.35 "inter-variable",system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased;-webkit-tap-highlight-color:transparent}
::selection{background:red;color:#fff}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;background:none;border:0;padding:0;margin:0;cursor:pointer}
svg{fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
svg .f{fill:currentColor;stroke:none}
:focus-visible{outline:2px solid var(--ink);outline-offset:-2px}
:focus:not(:focus-visible){outline:none}
/* the bar: a white band with the site's black name tab on the left and, on the right, the portfolio button
   built like the site's CV button (white box, hairline, the black block behind it shows when it lifts) */
.top{position:sticky;top:0;z-index:5;display:flex;justify-content:space-between;align-items:flex-start;background:#fff;border-bottom:1px solid var(--ink)}
.tab,.pf span{height:var(--bar);display:inline-flex;align-items:center;justify-content:center;font-family:"ringold-sans",sans-serif;font-size:var(--btn);line-height:1;padding:.12em 5.4vw 0}
.tab{background:var(--ink);color:#fff}
.pf{display:block;background:var(--ink)}
.pf span{background:#fff;color:var(--ink);border-left:1px solid var(--ink);transition:transform .2s}
.pf:active span{transform:translate(5px,-5px)}
@media (hover:hover){.pf:hover span{transform:translate(8px,-8px)}}
/* the grid: films only, edge to edge, hairlines between */
main{display:grid;grid-template-columns:repeat(2,1fr);gap:1px;background:var(--ink);border-bottom:1px solid var(--ink);grid-auto-flow:dense}
.t{display:block;position:relative;aspect-ratio:3/4;overflow:hidden;background:#f5f5f4}
.t[data-wide]{grid-column:span 2;aspect-ratio:16/9}
.t video{display:block;width:100%;height:100%;object-fit:cover;object-position:var(--pos,50% 50%);background:#f5f5f4}
.mk{position:absolute;top:10px;right:10px;width:22px;height:22px;color:#fff;filter:drop-shadow(0 0 2px rgba(0,0,0,.55))}
.mk svg{width:22px;height:22px;stroke-width:1.8}
@media (hover:hover){.t video{transition:transform .5s cubic-bezier(.2,.7,.2,1)}.t:hover video{transform:scale(1.03)}}
/* the viewer: the whole screen on his white ground, one post per screen */
#v{position:fixed;inset:0;z-index:20;height:100vh;height:100dvh;background:#fff;--fg:#1c1917;color:var(--fg)}
#v[hidden]{display:none}
#v:focus{outline:none}
.feed{position:absolute;inset:0;overflow-y:auto;overflow-x:hidden;scroll-snap-type:y mandatory;overscroll-behavior:contain;scrollbar-width:none}
.feed::-webkit-scrollbar{display:none}
.sl{position:relative;height:100%;scroll-snap-align:start;scroll-snap-stop:always;display:grid;place-items:center;overflow:hidden;--fg:#1c1917;color:var(--fg)}
.fr{position:static;width:var(--fw);height:var(--fh)}
.car{position:relative;width:var(--fw);height:var(--fh);display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior-x:contain}
.car::-webkit-scrollbar{display:none}
.cs{flex:none;width:100%;height:100%;scroll-snap-align:start;scroll-snap-stop:always}
.cs video{display:block;width:100%;height:100%;object-fit:contain;background:#fff}
.dots{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:6px;top:calc(50% + var(--fh)/2 + 14px)}
.dots i{width:6px;height:6px;border-radius:50%;background:currentColor;opacity:.25;transition:opacity .2s}
.dots i.on{opacity:1}
.ca{display:none}
.pl{position:absolute;left:50%;top:50%;width:72px;height:72px;margin:-36px 0 0 -36px;color:#fff;filter:drop-shadow(0 1px 6px rgba(0,0,0,.45));opacity:0;transform:scale(.9);transition:opacity .2s,transform .2s;pointer-events:none;z-index:2}
.pl svg{width:72px;height:72px}
.sl.paused .pl{opacity:.95;transform:none}
.spk{position:absolute;z-index:2;top:calc(10px + env(safe-area-inset-top,0px));right:8px;width:48px;height:48px;display:grid;place-items:center;color:var(--fg)}
.spk svg{width:25px;height:25px}
.spk .w{display:none}.spk[aria-pressed=true] .w{display:block}.spk[aria-pressed=true] .m{display:none}
.rail{position:absolute;z-index:2;right:4px;bottom:calc(64px + env(safe-area-inset-bottom,0px));display:flex;flex-direction:column;align-items:center;gap:10px}
.ri{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-width:48px;min-height:48px;color:var(--fg)}
.ri svg{width:27px;height:27px}
.ri span{font-size:11px;line-height:1}
.ri .ok{position:absolute;right:100%;top:50%;transform:translateY(-50%);margin-right:6px;white-space:nowrap;opacity:0;transition:opacity .2s;pointer-events:none}
.ri.done .ok{opacity:1}
.cap{position:absolute;z-index:2;left:16px;right:76px;bottom:calc(22px + env(safe-area-inset-bottom,0px));margin:0;font-size:14px;line-height:1.35;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;cursor:pointer}
.cap.open{white-space:pre-line}
/* a tall film fills a phone screen, as Reels do; the controls go white over it, with soft shade top and bottom */
.sl.fill{--fg:#fff}
.sl.fill .cs video{object-fit:cover;object-position:50% 0}
.sl.fill::before,.sl.fill::after{content:"";position:absolute;left:0;right:0;z-index:1;pointer-events:none}
.sl.fill::before{top:0;height:110px;background:linear-gradient(rgba(0,0,0,.35),transparent)}
.sl.fill::after{bottom:0;height:42%;background:linear-gradient(transparent,rgba(0,0,0,.55))}
.sl.fill .ri,.sl.fill .spk,.sl.fill .cap{filter:drop-shadow(0 1px 2px rgba(0,0,0,.45))}
.vc{position:absolute;z-index:3;color:var(--fg);width:48px;height:48px;display:grid;place-items:center}
.vc svg{width:26px;height:26px}
#vb{top:calc(8px + env(safe-area-inset-top,0px));left:4px}
#v.fill #vb{filter:drop-shadow(0 1px 2px rgba(0,0,0,.45))}
#vu,#vd{display:none}
@media (min-width:700px){
  :root{--bar:7vw;--btn:3.6vw}
  .tab,.pf span{padding:.12em 2.6vw 0}
  main{grid-template-columns:repeat(3,1fr)}
  .t[data-wide]{aspect-ratio:auto}
}
@media (min-width:1100px){
  :root{--bar:5vw;--btn:2.6vw}
  .tab,.pf span{padding:.12em 1.6vw 0}
  main{grid-template-columns:repeat(4,1fr)}
  /* Instagram's desktop viewer: the film centred, the caption on it at the bottom left, the rail beside it,
     up and down at the right */
  .fr{position:relative}
  .rail{right:auto;left:calc(100% + 12px);bottom:-6px}
  .ri svg{width:25px;height:25px}
  .ri .ok{right:auto;left:100%;margin:0 0 0 6px}
  .cap{left:0;right:0;bottom:0;padding:48px 18px 16px;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.5));font-size:15px}
  .cap.open{max-height:60%;overflow:auto}
  .spk{top:8px;right:8px;color:#fff;filter:drop-shadow(0 1px 2px rgba(0,0,0,.45))}
  .dots{top:auto;bottom:-24px}
  .ca{display:grid;place-items:center;position:absolute;z-index:2;top:50%;width:36px;height:36px;margin-top:-18px;border-radius:50%;background:rgba(255,255,255,.88);color:var(--ink);box-shadow:0 1px 4px rgba(0,0,0,.2)}
  .ca svg{width:18px;height:18px}
  .cp{left:12px}.cn{right:12px}
  .ca[hidden]{display:none}
  #vu,#vd{display:grid;right:24px}
  #vu{top:calc(50% - 56px)}#vd{top:calc(50% + 8px)}
  #vb{top:16px;left:16px}
  .vc:disabled{opacity:.2;cursor:default}
}
@media (prefers-reduced-motion:reduce){.feed,.car{scroll-behavior:auto}}
'''

JS = r'''
'use strict';
const DATA = __DATA__, ORDER = __ORDER__;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = id => document.getElementById(id);
const track = (n, p) => { try { window.gtag && gtag('event', n, p); if (window.clarity) { clarity('event', n); for (const [k, v] of Object.entries(p || {})) clarity('set', n + '_' + k, String(v)); } } catch (_) {} };
const load = v => { if (!v.poster) v.poster = v.dataset.poster; if (!v.getAttribute('src')) v.src = v.dataset.src; };
const unload = v => { if (v.getAttribute('src')) { v.pause(); v.removeAttribute('src'); v.load(); } };
const V = $('v'), feed = $('feed'), slides = [...feed.querySelectorAll('.sl')], MAIN = document.querySelector('main'), TOP = document.querySelector('.top');

/* the grid: posters a screen ahead, films play only while on screen and while the viewer is shut */
const tiles = [...MAIN.querySelectorAll('.t')], tv = tiles.map(t => t.querySelector('video'));
const onScreen = el => { const r = el.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; };
const playGrid = () => { if (reduce || !V.hidden) return; tv.forEach(v => { if (onScreen(v)) { load(v); v.play().catch(() => {}); } }); };
const near = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.poster = e.target.dataset.poster; near.unobserve(e.target); } }), {rootMargin: '1600px 0px'});
const onScr = new IntersectionObserver(es => es.forEach(e => { const v = e.target;
  if (e.isIntersecting && V.hidden) { load(v); if (!reduce) v.play().catch(() => {}); } else v.pause(); }), {threshold: .35});
tv.forEach(v => { near.observe(v); onScr.observe(v); });

/* events: which posts are seen, opened, heard and followed out */
const seenOnce = new Set(), seenT = new Map();
const watch = new IntersectionObserver(es => es.forEach(e => { const id = e.target.id;
  if (e.isIntersecting) seenT.set(id, setTimeout(() => { if (V.hidden && !seenOnce.has(id)) { seenOnce.add(id); track('post_seen', {item: id}); } }, 1500));
  else clearTimeout(seenT.get(id)); }), {threshold: .5});
tiles.forEach(t => watch.observe(t));
document.addEventListener('click', e => {
  const a = e.target.closest('a'); if (!a) return;
  const t = a.closest('.t'), s = a.closest('.sl');
  const item = t ? t.id : s ? s.dataset.id : 'page';
  const link = a.id === 'folio' ? 'portfolio' : (a.dataset.l || a.textContent || a.getAttribute('aria-label') || '').trim().slice(0, 40) || 'link';
  track('link_click', {item, link, link_url: a.href});
}, true);

/* in-app browsers (Instagram, X, Facebook, any Android app's WebView) can't save the films /draw makes, so from inside one the draw tile leaves for
   the phone's own browser. Android: an intent link (Instagram asks "you are about to leave the app"). iPhone: Instagram's own "open outside" link.
   X on iPhone blocks every way out a page can try, so there the tile just opens /draw, which says where X's own button is.
   If nothing has happened 2.5 s after the tap (except Android Instagram, whose prompt may still be up), /draw opens here instead, where start offers the way out again */
(() => {
  const ua = navigator.userAgent, a = document.getElementById('draw-along'), q = new URLSearchParams(location.search), android = /Android/i.test(ua);
  const app = /\bInstagram/i.test(ua) ? 'instagram' : /\bTwitter/i.test(ua) ? 'x' : /FBAN|FBAV|FB_IAB/i.test(ua) ? 'facebook' : android && /; wv\)/.test(ua) ? 'app' : q.has('iab') ? (q.get('iab') || 'instagram') : '';
  if (!a || app !== 'instagram') return; /* x and other app browsers error on intent links: plain link there */
  const url = 'https://' + (location.host || 'krsatvik.xyz') + '/draw?utm_source=' + app + '&utm_medium=hop&utm_campaign=bio_tile';
  a.href = android ? 'intent://' + url.slice(8) + '#Intent;scheme=https;end' : 'instagram://extbrowser/?url=' + encodeURIComponent(url);
  a.addEventListener('click', () => {
    track('iab_open', {item: 'draw-along', os: android ? 'android' : 'ios', app});
    if (android && app === 'instagram') return;
    let left = false; const go = () => { left = true; }; addEventListener('pagehide', go, {once: true}); addEventListener('blur', go, {once: true});
    setTimeout(() => { if (!left && document.visibilityState === 'visible') location.href = '/draw'; }, 2500);
  });
})();

/* the viewer */
let cur = -1, soundOn = false, opening = false;
const desk = () => innerWidth >= 1100;
function fit() {
  const W = V.clientWidth, H = V.clientHeight;
  slides.forEach(sl => {
    const [w, h] = sl.dataset.ar.split('/').map(Number);
    const fill = !desk() && w / h < .7;  /* a 9:16 film on a phone takes the whole screen */
    let fw, fh;
    if (fill) { fw = W; fh = H; } else {
      const aw = desk() ? W - 320 : W, ah = desk() ? H - 64 : H, s = Math.min(aw / w, ah / h);
      fw = Math.floor(w * s); fh = Math.floor(h * s);
    }
    sl.style.setProperty('--fw', fw + 'px'); sl.style.setProperty('--fh', fh + 'px');
    sl.classList.toggle('fill', fill);
  });
}
const carOf = sl => sl.querySelector('.car');
const slideIdx = sl => { const c = carOf(sl); return Math.round(c.scrollLeft / Math.max(1, c.clientWidth)); };
const vidsOf = sl => [...sl.querySelectorAll('video')];
const isCur = sl => !V.hidden && slides[cur] === sl;
function tryPlay(v, sl) {
  v.play().catch(err => {
    if (err.name !== 'NotAllowedError' || !isCur(sl)) return;
    v.muted = true; sync(sl); v.play().catch(() => sl.classList.add('paused'));
  });
}
function playIn(sl) {
  const vs = vidsOf(sl), k = Math.min(slideIdx(sl), vs.length - 1);
  vs.forEach((v, j) => {
    if (j === k) { load(v); v.muted = !(DATA[sl.dataset.id].sound && soundOn); if (!sl.classList.contains('paused')) tryPlay(v, sl); }
    else if (Math.abs(j - k) > 1) unload(v); else { v.pause(); v.poster = v.dataset.poster; }
  });
  sl.querySelectorAll('.dots i').forEach((d, j) => d.classList.toggle('on', j === k));
  const cp = sl.querySelector('.cp'), cn = sl.querySelector('.cn');
  if (cp) { cp.hidden = k === 0; cn.hidden = k === vs.length - 1; }
  sync(sl);
}
function sync(sl) { const b = sl.querySelector('.spk'); if (b) b.setAttribute('aria-pressed', !vidsOf(sl)[0].muted); }
function activate(i, by) {
  if (i === cur || i < 0) return;
  const prev = cur; cur = i;
  slides.forEach((sl, j) => {
    if (j === i) return;
    sl.classList.remove('paused');
    if (Math.abs(j - i) > 1) vidsOf(sl).forEach(unload);
    else vidsOf(sl).forEach(v => { v.pause(); v.poster = v.dataset.poster; });
  });
  playIn(slides[i]);
  V.classList.toggle('fill', slides[i].classList.contains('fill'));
  V.style.setProperty('--fg', slides[i].classList.contains('fill') ? '#fff' : '#1c1917');
  $('vu').disabled = i === 0; $('vd').disabled = i === slides.length - 1;
  if (!opening) { history.replaceState({v: ORDER[i]}, '', '#' + ORDER[i]); track('post_open', {item: ORDER[i], by: by || (i > prev ? 'next' : 'prev')}); }
}
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting && !V.hidden) activate(slides.indexOf(e.target)); }), {root: feed, threshold: .6});
slides.forEach(sl => io.observe(sl));
function open(i, by, push) {
  opening = true;
  V.hidden = false; document.body.style.overflow = 'hidden'; MAIN.inert = TOP.inert = true;
  tv.forEach(v => v.pause()); fit();
  feed.style.scrollSnapType = 'none'; feed.scrollTop = i * feed.clientHeight;
  requestAnimationFrame(() => { feed.style.scrollSnapType = ''; });
  cur = -1; activate(i); opening = false;
  if (push !== false) history.pushState({v: ORDER[i]}, '', '#' + ORDER[i]);
  track('post_open', {item: ORDER[i], by});
  V.focus({preventScroll: true});
}
function close(fromPop) {
  if (V.hidden) return;
  const id = ORDER[cur];
  V.hidden = true; document.body.style.overflow = ''; MAIN.inert = TOP.inert = false;
  slides.forEach(sl => { sl.classList.remove('paused'); vidsOf(sl).forEach(unload); });
  cur = -1;
  const t = $(id); if (t) { t.scrollIntoView({block: 'nearest'}); t.focus({preventScroll: true}); }
  if (!fromPop && history.state && history.state.v) history.back();
  playGrid();
  tiles.forEach(t => { watch.unobserve(t); watch.observe(t); });
}
tiles.forEach(t => t.tagName === 'BUTTON' && t.addEventListener('click', () => {
  soundOn = !!DATA[t.id].sound;  /* the tap that opens is the tap that lets it speak */
  open(ORDER.indexOf(t.id), 'card');
}));
$('vb').onclick = () => close();
const go = d => feed.scrollBy({top: d * feed.clientHeight, behavior: reduce ? 'auto' : 'smooth'});
$('vu').onclick = () => go(-1); $('vd').onclick = () => go(1);
function toggle(sl) {
  const vs = vidsOf(sl), v = vs[Math.min(slideIdx(sl), vs.length - 1)];
  if (v.paused) { sl.classList.remove('paused'); load(v); tryPlay(v, sl); } else { v.pause(); sl.classList.add('paused'); }
}

slides.forEach(sl => {
  const c = carOf(sl), vs = vidsOf(sl), multi = vs.length > 1;
  let last = 0, auto = false, st;
  const step = d => { auto = false; c.scrollTo({left: Math.max(0, Math.min(vs.length - 1, slideIdx(sl) + d)) * c.clientWidth, behavior: reduce ? 'auto' : 'smooth'}); };
  /* act only where the carousel settles, not on every slide it passes */
  c.addEventListener('scroll', () => { clearTimeout(st); st = setTimeout(() => {
    const k = slideIdx(sl);
    if (k !== last) { last = k; if (isCur(sl)) { sl.classList.remove('paused'); playIn(sl); track('slide', {item: sl.dataset.id, slide: k + 1}); } }
    auto = false;
  }, 120); }, {passive: true});
  if (multi) {
    vs.forEach((v, j) => v.addEventListener('ended', () => {
      if (!isCur(sl)) return; auto = true;
      if (j === vs.length - 1) { c.scrollTo({left: 0}); } else c.scrollTo({left: (j + 1) * c.clientWidth, behavior: reduce ? 'auto' : 'smooth'});
    }));
    sl.querySelector('.cp').onclick = e => { e.stopPropagation(); step(-1); };
    sl.querySelector('.cn').onclick = e => { e.stopPropagation(); step(1); };
  }
  /* a tap anywhere on the post pauses or plays it, as Instagram does now */
  sl.addEventListener('click', e => { if (e.target.closest('a,button,.cap')) return; toggle(sl); });
  const b = sl.querySelector('.spk');
  if (b) b.onclick = e => { e.stopPropagation(); soundOn = vs[0].muted; vs.forEach(v => v.muted = !soundOn); sync(sl);
    if (soundOn) { track('sound_on', {item: sl.dataset.id, where: 'open'}); sl.classList.remove('paused'); load(vs[0]); vs[0].play().catch(() => sl.classList.add('paused')); } };
  sl.querySelector('.cap').onclick = e => e.currentTarget.classList.toggle('open');
  const sh = sl.querySelector('.sh');
  sh.onclick = async () => {
    const url = location.origin + '/bio#' + sl.dataset.id;
    track('share', {item: sl.dataset.id});
    try { if (navigator.share) await navigator.share({url}); else { await navigator.clipboard.writeText(url); sh.classList.add('done'); setTimeout(() => sh.classList.remove('done'), 1400); } } catch (_) {}
  };
});
addEventListener('keydown', e => {
  if (V.hidden) return;
  const sl = slides[cur]; if (!sl) return;
  const c = carOf(sl), multi = vidsOf(sl).length > 1;
  if (e.key === 'Escape') close();
  else if (e.key === 'ArrowDown' || e.key === 'j') { e.preventDefault(); go(1); }
  else if (e.key === 'ArrowUp' || e.key === 'k') { e.preventDefault(); go(-1); }
  else if ((e.key === 'ArrowRight' || e.key === 'ArrowLeft') && multi) { e.preventDefault(); c.scrollBy({left: (e.key === 'ArrowRight' ? 1 : -1) * c.clientWidth, behavior: reduce ? 'auto' : 'smooth'}); }
  else if (e.key === ' ' && !(document.activeElement && document.activeElement.closest('a,button'))) { e.preventDefault(); toggle(sl); }
});
addEventListener('resize', () => { if (V.hidden) return; fit(); feed.style.scrollSnapType = 'none'; feed.scrollTop = cur * feed.clientHeight; requestAnimationFrame(() => feed.style.scrollSnapType = ''); });
addEventListener('popstate', () => { const id = location.hash.slice(1);
  if (DATA[id]) { if (V.hidden) open(ORDER.indexOf(id), 'link', false); } else close(true); });
/* coming back from /draw, the portfolio or try it: the back-forward cache restores everything paused */
addEventListener('pageshow', e => { if (!e.persisted) return;
  if (!V.hidden && cur >= 0) { slides[cur].classList.remove('paused'); playIn(slides[cur]); } else playGrid(); });
/* a shared link to one post opens it (muted: no tap yet) */
const h = location.hash.slice(1);
if (DATA[h]) { history.replaceState(null, '', location.pathname + location.search); open(ORDER.indexOf(h), 'link'); }
'''

page = f'''<!doctype html>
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
<style>{CSS}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-DDSE78JR6C"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-DDSE78JR6C');
(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zs3be4toii");</script>
</head>
<body>
<div class="top"><a class="tab" href="https://krsatvik.xyz/" aria-label="krsatvik.xyz">satvik</a><a class="pf" id="folio" href="https://krsatvik.xyz/"><span>portfolio</span></a></div>
<main>{"".join(tile(it) for it in ITEMS)}
</main>
<div id="v" hidden tabindex="-1" role="dialog" aria-modal="true" aria-label="posts">
  <div class="feed" id="feed">{"".join(slide(it) for it in VIEW)}
  </div>
  <button class="vc" id="vb" type="button" aria-label="back">{I_BACK}</button>
  <button class="vc" id="vu" type="button" aria-label="previous">{I_UP}</button>
  <button class="vc" id="vd" type="button" aria-label="next">{I_DOWN}</button>
</div>
<script>{JS.replace("__DATA__", json.dumps(DATA)).replace("__ORDER__", json.dumps(ORDER))}</script>
</body>
</html>
'''

OUT.write_text(page)
print("wrote", OUT, len(page), "bytes")

# The same posts feed krsatvik.xyz/play (src/routes/play): one list, so a new post goes on both pages.
# The bio shows no dates; the play page captions do, so they live here.
POSTED = {"draw-along": "12 dec", "heron-breakdown": "12 dec", "heron": "10 dec", "game-over": "8 dec",
          "watching": "7 dec", "break-time": "6 dec", "air-purifier": "5 dec", "ink": "4 dec", "darkmode": "3 dec",
          "loading": "2 dec", "keep-working": "12 nov"}
POSTS = ROOT / "src/lib/posts.json"
POSTS.write_text(json.dumps([dict(id=it["id"], cap=it["cap"], date=POSTED.get(it["id"], ""), ar=it["ar"],
                                  media=it["media"], sound=bool(it.get("sound")), wide=bool(it.get("wide")),
                                  links=it.get("links") or [("try it", "https://krsatvik.xyz" + it["href"])])
                             for it in ITEMS], ensure_ascii=False, indent=1) + "\n")
print("wrote", POSTS)
