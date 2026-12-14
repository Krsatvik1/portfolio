<script>
  /**
   * Every piece of work, newest first, in one row that runs off the right edge.
   * Cards are one grid column wide (the whole width on a phone), so at rest they sit on the page's hairlines.
 * Covers with a recording play it, muted, while the card is on screen.
   * Drag it, swipe it, or use the arrows; it stays where the hand leaves it (no snapping).
   */
  import { onMount } from "svelte";
  import { borderAll } from "$lib/commonClasses.js";
  import ArrowRight from "$lib/components/icons/arrow-right.svelte";
  import IconBox from "$lib/components/IconBox.svelte";
  import { lazyVideo } from "$lib/lazyVideo.js";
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
    const n = window.innerWidth >= 1024 ? 2 : 1; // two columns at a time on a laptop, one card on a phone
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
    class="flex overflow-x-auto overscroll-x-contain pb-px -mr-[10dvi] lg:-mr-[5dvi] select-none [scrollbar-width:none] [&::-webkit-scrollbar]:hidden {drag ? 'cursor-grabbing' : ''}"
  >
    {#each items as it, i (it.id)}
      <!-- one grid column wide (the track bleeds past the right edge by the page's padding) -->
      <a
        data-card
        href={it.href}
        target={it.href.startsWith("/") ? undefined : "_blank"}
        rel={it.href.startsWith("/") ? undefined : "noopener"}
        draggable="false"
        class="group shrink-0 w-[calc(100%-10dvi)] lg:w-[calc((100%-5dvi)/4)] flex flex-col bg-white"
      >
        <div class="{borderAll} aspect-video {it.dark ? 'bg-stone-900' : 'bg-white'}">
          <div class="absolute inset-0 overflow-hidden">
            {#if it.clip}
              <video
                class="block w-full h-full object-cover group-hover:scale-[1.06] transition-transform duration-300"
                muted
                loop
                playsinline
                preload="none"
                poster={it.cover}
                data-src={it.cover.replace(".webp", ".mp4")}
                aria-hidden="true"
                use:lazyVideo
              ></video>
            {:else}
              <img
                src={it.cover}
                alt=""
                draggable="false"
                loading={i < 5 ? "eager" : "lazy"}
                decoding="async"
                class="block w-full h-full {it.fit == 'contain' ? 'object-contain' : 'object-cover'} group-hover:scale-[1.06] transition-transform duration-300"
              />
            {/if}
          </div>
        </div>
        <div class="{borderAll} flex-1 flex flex-col justify-between bg-white bg-opacity-70">
          <div class="px-[5dvi] py-[5dvi] lg:p-[2dvi] space-y-[2dvi] lg:space-y-[0.6dvi]">
            <p class="text-cap_sm lg:text-cap_lg font-bold uppercase">{it.year}</p>
            <h3 class="font-['ringold-sans'] uppercase text-h2_sm lg:text-h2_lg pt-[1dvi] lg:pt-[0.3dvi]">{it.name}</h3>
            {#if it.line}<p class="text-base_sm lg:text-base_lg">{it.line}</p>{/if}
            <!-- each tag stays whole, and a line never starts with the slash -->
            <p class="text-cap_sm lg:text-cap_lg font-bold uppercase">
              {#each it.tags.split(" / ") as t, j}<span class="whitespace-nowrap">{t}{j < it.tags.split(" / ").length - 1 ? " /" : ""}</span>{" "}{/each}
            </p>
          </div>
          <div class="self-end lg:self-start lg:-ml-[1px]">
            <IconBox overide="transition-colors duration-200 group-hover:bg-stone-900 group-hover:bg-opacity-100 group-hover:text-white">
              <p class="text-h2_sm lg:text-h2_lg font-['ringold-sans'] leading-[1] mt-[1.6dvi] lg:mt-[0.4dvi] text-center tabular-nums">{i + 1}</p>
            </IconBox>
          </div>
        </div>
      </a>
    {/each}
    <div class="shrink-0 w-[10dvi] lg:w-[5dvi]" aria-hidden="true"></div>
  </div>
</section>
