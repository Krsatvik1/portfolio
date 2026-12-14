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

  // Once laid out, the cards are measured and placed again by their real heights, so the columns end level.
  async function balance() {
    await tick();
    const wide = matchMedia("(min-width: 1024px)").matches;
    const root = document.querySelector(wide ? "[data-masonry='4']" : "[data-masonry='2']");
    if (!root) return;
    const h = {};
    root.querySelectorAll("[data-id]").forEach((el) => (h[el.dataset.id] = el.offsetHeight));
    if (wide) four = columns(items, 4, (it) => h[it.id]);
    else two = columns(items, 2, (it) => h[it.id]);
  }
  onMount(() => {
    balance();
    const mq = matchMedia("(min-width: 1024px)");
    mq.addEventListener("change", balance);
    return () => mq.removeEventListener("change", balance);
  });

  // /play#heron lands on that card in whichever layout is showing
  onMount(() => {
    const id = location.hash.slice(1);
    if (!id) return;
    const el = [...document.querySelectorAll(`[data-id="${CSS.escape(id)}"]`)].find((e) => e.offsetParent);
    el?.scrollIntoView({ block: "center" });
  });
</script>

<svelte:head>
  <title>KUMAR SATVIK | Play</title>
  <meta name="description" content="Things Kumar Satvik makes for himself: short films for Instagram and X, a drawing toy and small Mac apps." />
  <meta property="og:title" content="KUMAR SATVIK | Play" />
  <meta property="og:description" content="Short films for Instagram and X, a drawing toy and small Mac apps." />
</svelte:head>

<!-- the tab above already says Play, so the page opens on what's in it -->
<Title label="Outside Client Work" text_size="h2" sm_col_span="2" lg_col_span="1" height="h-[20dvi] lg:h-[10dvi]" overide="mt-[15dvi] lg:mt-[5dvi]" />
<Body
  label="Things I make for myself. Short films I post on Instagram and X, a toy you can draw with, and small Mac apps I use every day. Most start as a question about how an interface could feel."
  sm_col_span="2"
  lg_col_span="2"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
  overide="lg:mt-[5dvi]"
/>

<div data-masonry="4" class="hidden lg:grid col-span-4 grid-cols-4 items-start mt-[5dvi]">
  {#each four as col}
    <div class="flex flex-col gap-[2dvi]">
      {#each col as it (it.id)}<PlayCard {it} />{/each}
    </div>
  {/each}
</div>
<div data-masonry="2" class="grid lg:hidden col-span-2 grid-cols-2 items-start mt-[15dvi]">
  {#each two as col}
    <div class="flex flex-col gap-[6dvi]">
      {#each col as it (it.id)}<PlayCard {it} />{/each}
    </div>
  {/each}
</div>
