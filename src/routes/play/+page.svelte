<script>
  import Title from "$lib/components/Title.svelte";
  import Body from "$lib/components/Body.svelte";
  import IconBox from "$lib/components/IconBox.svelte";
  import PlayIcon from "$lib/components/icons/play.svelte";
  import posts from "$lib/posts.json";
  import PlayCard from "./PlayCard.svelte";
  import { columns } from "./play.js";
  import { onMount } from "svelte";

  // the posts come from tools/bio/build.py (the same list as /bio), newest first
  const items = [...posts];
  const four = columns(items, 4);
  const two = columns(items, 2);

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

<div class="lg:mt-[5dvi] mt-[15dvi] flex lg:hidden col-span-2">
  <IconBox><svelte:component this={PlayIcon} /></IconBox>
</div>
<Title label="Play" text_size="h1" sm_col_span="2" lg_col_span="2" height="h-[30dvi] lg:h-[10dvi]" overide="lg:mt-[5dvi]" />
<div class="lg:mt-[5dvi] hidden lg:flex items-end col-span-2">
  <IconBox><svelte:component this={PlayIcon} /></IconBox>
</div>
<Body
  label="Things I make for myself, outside client work. Short films I post on Instagram and X, a toy you can draw with, and small Mac apps I use every day. Most start as a question about how an interface could feel."
  sm_col_span="2"
  lg_col_span="2"
  text_col="col-span-1"
  height="h-auto lg:h-[10dvi]"
  align="content-center"
  overide="lg:col-start-1"
/>

<div class="hidden lg:grid col-span-4 grid-cols-4 items-start mt-[5dvi]">
  {#each four as col}
    <div class="flex flex-col gap-[2dvi]">
      {#each col as it (it.id)}<PlayCard {it} />{/each}
    </div>
  {/each}
</div>
<div class="grid lg:hidden col-span-2 grid-cols-2 items-start mt-[15dvi]">
  {#each two as col}
    <div class="flex flex-col gap-[6dvi]">
      {#each col as it (it.id)}<PlayCard {it} />{/each}
    </div>
  {/each}
</div>
