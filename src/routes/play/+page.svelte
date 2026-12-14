<script>
  import Title from "$lib/components/Title.svelte";
  import Body from "$lib/components/Body.svelte";
  import posts from "$lib/posts.json";
  import PlayCard from "./PlayCard.svelte";
  import { columns } from "./play.js";
  import { onMount, tick } from "svelte";

  // the posts come from tools/bio/build.py (the same list as /bio), newest first
  const items = [...posts];
  let four = columns(items, 4);
  let two = columns(items, 2);

  // Once laid out, the cards are measured at their own height (columns not stretched for that moment) and shared
  // again by those heights; the last card of each column then stretches so the bottoms meet.
  async function balance() {
    await document.fonts?.ready; // measured in the real type, or the sharing changes again when the fonts land
    await tick();
    const wide = matchMedia("(min-width: 1024px)").matches;
    const root = document.querySelector(wide ? "[data-masonry='4']" : "[data-masonry='2']");
    if (!root) return;
    root.style.alignItems = "start";
    const h = {};
    root.querySelectorAll("[data-id]").forEach((el) => (h[el.dataset.id] = el.offsetHeight));
    const gap = parseFloat(getComputedStyle(root.firstElementChild).rowGap) || 0;
    root.style.alignItems = "";
    if (wide) four = columns(items, 4, (it) => h[it.id], gap);
    else two = columns(items, 2, (it) => h[it.id], gap);
  }
  // /play#heron lands on that card at once, centred in the room under the sticky header (or just under it, if the card
  // is taller than that room). If the cards then move once the fonts land, it lands again, unless the visitor has moved.
  function land(id) {
    const el = [...document.querySelectorAll(`[data-id="${CSS.escape(id)}"]`)].find((e) => e.offsetParent);
    if (!el) return;
    const bar = document.elementsFromPoint(innerWidth / 2, 2).find((e) => /sticky|fixed/.test(getComputedStyle(e).position));
    const top = bar ? bar.getBoundingClientRect().bottom : 0;
    const r = el.getBoundingClientRect();
    scrollTo({ top: scrollY + r.top - top - Math.max(0, (innerHeight - top - r.height) / 2) });
  }
  onMount(() => {
    const id = decodeURIComponent(location.hash.slice(1));
    let moved = false;
    const stop = () => (moved = true);
    const kinds = ["wheel", "touchstart", "keydown", "pointerdown"];
    kinds.forEach((k) => addEventListener(k, stop, { once: true, passive: true }));
    if (id) land(id);
    balance().then(async () => {
      await tick();
      if (id && !moved) land(id);
    });
    const mq = matchMedia("(min-width: 1024px)");
    mq.addEventListener("change", balance);
    return () => (mq.removeEventListener("change", balance), kinds.forEach((k) => removeEventListener(k, stop)));
  });
</script>

<svelte:head>
  <title>KUMAR SATVIK | Play</title>
  <meta name="description" content="Things Kumar Satvik makes for himself: short films for Instagram and X, a drawing toy and small Mac apps." />
  <meta property="og:title" content="KUMAR SATVIK | Play" />
  <meta property="og:description" content="Short films for Instagram and X, a drawing toy and small Mac apps." />
</svelte:head>

<!-- the tab above already says Play, so the page opens on what's in it -->
<Title label="Outside Client Work" text_size="h2" sm_col_span="2" lg_col_span="1" height="h-[30dvi] lg:h-[10dvi]" overide="mt-[15dvi] lg:mt-[5dvi]" />
<Body
  label="Things I make for myself. Short films I post on Instagram and X, a toy you can draw with, and small Mac apps I use every day. Most start as a question about how an interface could feel."
  sm_col_span="2"
  lg_col_span="2"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
  overide="lg:mt-[5dvi]"
/>

<div data-masonry="4" class="hidden lg:grid col-span-4 grid-cols-4 mt-[5dvi]">
  {#each four as col}
    <div class="flex flex-col gap-[2dvi]">
      {#each col as it, k (it.id)}<PlayCard {it} last={k == col.length - 1} />{/each}
    </div>
  {/each}
</div>
<div data-masonry="2" class="grid lg:hidden col-span-2 grid-cols-2 mt-[15dvi]">
  {#each two as col}
    <div class="flex flex-col gap-[6dvi]">
      {#each col as it, k (it.id)}<PlayCard {it} last={k == col.length - 1} />{/each}
    </div>
  {/each}
</div>
