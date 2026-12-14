<script>
  /**
   * Every piece of work, newest first, in one row that runs off the right edge.
   * Cards are one grid column wide, so at rest they sit on the page's hairlines.
   * Drag it, swipe it, or use the arrows; it stays where the hand leaves it (no snapping).
   */
  import { onMount } from "svelte";
  import { borderAll } from "$lib/commonClasses.js";
  import ArrowRight from "$lib/components/icons/arrow-right.svelte";
  export let items = [];

  let track;
  let first = 1, last = 1, atStart = true, atEnd = false;
  const pad = (n) => String(n).padStart(2, "0");

  function measure() {
    if (!track) return;
    const card = track.querySelector("[data-card]");
    if (!card) return;
    const w = card.getBoundingClientRect().width;
    const view = track.getBoundingClientRect().width;
    first = Math.min(items.length, Math.floor(track.scrollLeft / w + 0.02) + 1);
    last = Math.min(items.length, Math.floor((track.scrollLeft + view) / w + 0.02));
    atStart = track.scrollLeft < 2;
    atEnd = track.scrollLeft + view >= track.scrollWidth - 2;
  }
  function step(dir) {
    const card = track.querySelector("[data-card]");
    const w = card.getBoundingClientRect().width;
    const n = window.innerWidth >= 1024 ? 2 : 1;
    track.scrollBy({ left: dir * w * n, behavior: "smooth" });
  }

  // drag with a mouse; touch and trackpads scroll natively
  let drag = null, moved = false;
  function down(e) {
    if (e.pointerType !== "mouse" || e.button !== 0) return;
    drag = { x: e.clientX, left: track.scrollLeft };
    moved = false;
  }
  function move(e) {
    if (!drag) return;
    const dx = e.clientX - drag.x;
    if (Math.abs(dx) > 4) moved = true;
    track.scrollLeft = drag.left - dx;
  }
  function up() { drag = null; }
  function click(e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }

  onMount(() => {
    measure();
    addEventListener("resize", measure);
    addEventListener("pointermove", move);
    addEventListener("pointerup", up);
    return () => {
      removeEventListener("resize", measure);
      removeEventListener("pointermove", move);
      removeEventListener("pointerup", up);
    };
  });
</script>

<section class="col-span-2 lg:col-span-4 mt-[15dvi] lg:mt-[5dvi]" aria-label="All work">
  <div class="grid grid-cols-2 lg:grid-cols-4 items-end">
    <div class="{borderAll} bg-white bg-opacity-70 h-[15dvi] lg:h-[5dvi] px-[5dvi] lg:px-[2dvi] flex items-center">
      <h2 class="text-[length:7.4dvi] lg:text-h2_lg font-['ringold-sans'] leading-[1] mt-[1dvi] lg:mt-[0.6dvi] whitespace-nowrap">All work</h2>
    </div>
    <div class="hidden lg:flex {borderAll} bg-white bg-opacity-70 h-[5dvi] px-[2dvi] items-center">
      <p class="text-cap_lg font-bold uppercase tabular-nums whitespace-nowrap" aria-live="polite">{pad(first)}–{pad(last)} / {pad(items.length)}</p>
    </div>
    <div class="flex justify-end lg:col-start-4">
      <button type="button" aria-label="Previous" disabled={atStart} on:click={() => step(-1)}
        class="{borderAll} group w-[15dvi] h-[15dvi] lg:w-[5dvi] lg:h-[5dvi] flex items-center justify-center bg-white transition-colors duration-200 enabled:hover:bg-stone-900 enabled:hover:text-white disabled:text-stone-300">
        <span class="w-[8dvi] h-[8dvi] lg:w-[2.4dvi] lg:h-[2.4dvi] stroke-[0.1rem] rotate-180"><ArrowRight /></span>
      </button>
      <button type="button" aria-label="Next" disabled={atEnd} on:click={() => step(1)}
        class="{borderAll} group w-[15dvi] h-[15dvi] lg:w-[5dvi] lg:h-[5dvi] flex items-center justify-center bg-white transition-colors duration-200 enabled:hover:bg-stone-900 enabled:hover:text-white disabled:text-stone-300">
        <span class="w-[8dvi] h-[8dvi] lg:w-[2.4dvi] lg:h-[2.4dvi] stroke-[0.1rem]"><ArrowRight /></span>
      </button>
    </div>
  </div>

  <!-- the capture click only cancels the link click that ends a mouse drag; keys go to the links themselves -->
  <!-- svelte-ignore a11y-no-static-element-interactions a11y-click-events-have-key-events -->
  <div
    bind:this={track}
    on:scroll={measure}
    on:pointerdown={down}
    on:click|capture={click}
    class="flex overflow-x-auto overscroll-x-contain -mr-[10dvi] lg:-mr-[5dvi] select-none [scrollbar-width:none] [&::-webkit-scrollbar]:hidden {drag ? 'cursor-grabbing' : ''}"
  >
    {#each items as it, i (it.id)}
      <a
        data-card
        href={it.href}
        target={it.href.startsWith("/") ? undefined : "_blank"}
        rel={it.href.startsWith("/") ? undefined : "noopener"}
        draggable="false"
        class="group shrink-0 w-[40dvi] lg:w-[22.5dvi] flex flex-col bg-white"
      >
        <div class="{borderAll} overflow-hidden aspect-[4/3] {it.dark ? 'bg-stone-900' : 'bg-white'}">
          <img
            src={it.cover}
            alt=""
            draggable="false"
            loading={i < 5 ? "eager" : "lazy"}
            decoding="async"
            class="block w-full h-full {it.fit == 'contain' ? 'object-contain' : 'object-cover'} group-hover:scale-[1.06] transition-transform duration-300"
            style="object-position:{it.pos || 'center'}"
          />
        </div>
        <div class="{borderAll} flex-1 flex flex-col justify-between">
          <div class="p-[3dvi] lg:p-[1.2dvi] space-y-[2dvi] lg:space-y-[0.6dvi]">
            <p class="text-cap_sm lg:text-cap_lg font-bold uppercase">{it.year}</p>
            <p class="font-['ringold-sans'] text-[length:5.2dvi] leading-[5dvi] lg:text-[length:2.1dvi] lg:leading-[2dvi] pt-[0.6dvi] lg:pt-[0.2dvi]">{it.title}</p>
            <p class="text-[length:2.8dvi] leading-[3.2dvi] lg:text-cap_lg font-bold uppercase">{it.tags}</p>
          </div>
          <div class="self-end {borderAll} w-[12dvi] h-[12dvi] lg:w-[3.4dvi] lg:h-[3.4dvi] flex items-center justify-center transition-colors duration-200 group-hover:bg-stone-900 group-hover:text-white">
            <span class="font-['ringold-sans'] text-[length:6dvi] lg:text-[length:1.7dvi] leading-[1] mt-[1dvi] lg:mt-[0.3dvi] tabular-nums">{pad(i + 1)}</span>
          </div>
        </div>
      </a>
    {/each}
    <div class="shrink-0 w-[10dvi] lg:w-[5dvi]" aria-hidden="true"></div>
  </div>
</section>
