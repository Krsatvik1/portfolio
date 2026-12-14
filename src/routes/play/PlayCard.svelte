<script>
  import { borderAll } from "$lib/commonClasses.js";
  import Stack from "$lib/components/icons/stack.svelte";
  import Sound from "$lib/components/icons/sound.svelte";
  import Instagram from "$lib/components/icons/instagram.svelte";
  import X from "$lib/components/icons/x.svelte";
  import ExternalLink from "$lib/components/icons/external-link.svelte";
  import { lazyVideo, soundOn } from "./play.js";

  export let it;
  export let last = false; // the last card in its column grows its caption so the column ends level with the others
  const M = "/bio/media/";
  // a carousel post shows its last film, the one with every piece in it
  $: cover = it.cover || it.media[it.media.length - 1];
  $: primary = it.links[0][1];
  $: own = (u) => u.startsWith("https://krsatvik.xyz") || u.startsWith("/");
  $: when = it.date.split(" ");
  let video;
  $: playing = $soundOn === it.id;
  $: if (video) video.muted = !playing;
  function toggle() {
    soundOn.set(playing ? null : it.id);
    if (!playing && video) {
      if (!video.src) video.src = video.dataset.src; // asked for by hand, so it plays even with reduced motion
      video.play().catch(() => {});
    }
  }
</script>

<article class="flex flex-col min-w-0 {last ? 'flex-1' : ''}" data-id={it.id}>
  {#if it.media.length > 1 || it.sound}
    <div class="flex justify-end">
      {#if it.media.length > 1}
        <div class="{borderAll} bg-white h-[10dvi] lg:h-[3dvi] px-[2.4dvi] lg:px-[0.8dvi] flex items-center gap-[1.4dvi] lg:gap-[0.4dvi]" title="{it.media.length} films">
          <span class="w-[5.5dvi] h-[5.5dvi] lg:w-[1.5dvi] lg:h-[1.5dvi] stroke-[0.1rem]"><Stack /></span>
          <b class="text-cap_sm lg:text-cap_lg tabular-nums">{it.media.length}</b>
        </div>
      {/if}
      {#if it.sound}
        <button
          type="button"
          on:click={toggle}
          aria-label={playing ? "Sound off" : "Sound on"}
          aria-pressed={playing}
          class="{borderAll} h-[10dvi] lg:h-[3dvi] w-[10dvi] lg:w-[3dvi] flex items-center justify-center transition-colors duration-200 {playing ? 'bg-stone-900 text-white' : 'bg-white hover:bg-stone-900 hover:text-white'}"
        >
          <span class="w-[5.5dvi] h-[5.5dvi] lg:w-[1.5dvi] lg:h-[1.5dvi] stroke-[0.1rem]"><Sound on={playing} /></span>
        </button>
      {/if}
    </div>
  {/if}
  <a
    href={primary}
    target={own(primary) ? undefined : "_blank"}
    rel={own(primary) ? undefined : "noopener"}
    class="{borderAll} group block bg-white"
    style="aspect-ratio:{it.ar}"
    aria-label={it.cap.split("\n")[0]}
  >
    <!-- 1px past the bottom, under the line: a fractional height can otherwise leave a white row above it -->
    <div class="absolute inset-x-0 top-0 -bottom-px overflow-hidden">
    {#if it.img}
      <img class="block w-full h-full object-cover group-hover:scale-[1.04] transition-transform duration-500" src={it.img} alt="" loading="lazy" decoding="async" />
    {:else}
      <video
        bind:this={video}
        use:lazyVideo
        class="block w-full h-full object-cover group-hover:scale-[1.04] transition-transform duration-500"
        muted
        loop
        playsinline
        preload="none"
        poster="{M}{cover}.webp"
        data-src="{M}{cover}.mp4"
      ></video>
    {/if}
    </div>
  </a>
  <div class="{borderAll} bg-white px-[5dvi] py-[4dvi] lg:px-[2dvi] lg:py-[1.2dvi] space-y-[2dvi] lg:space-y-[0.5dvi] {last ? 'flex-1' : ''}">
    <p class="text-cap_sm lg:text-cap_lg font-bold uppercase tabular-nums">{when[0]} {when[1]} {it.year || 2026}</p>
    <p class="text-base_sm lg:text-base_lg whitespace-pre-line">{it.cap}</p>
  </div>
  <!-- the other links share one row; "try it" always gets a full-width bar of its own, so its label is never cut -->
  {#each [it.links.filter(([l]) => l != "try it"), it.links.filter(([l]) => l == "try it")].filter((r) => r.length) as row}
  <div class="flex">
    {#each row as [label, url]}
      <a
        href={url}
        target={own(url) ? undefined : "_blank"}
        rel={own(url) ? undefined : "noopener"}
        aria-label={label}
        class="{borderAll} flex-1 min-w-0 h-[10dvi] lg:h-[3dvi] px-[2.4dvi] lg:px-[0.8dvi] flex items-center justify-center gap-[1.4dvi] lg:gap-[0.4dvi] transition-colors duration-200 {label == 'try it' ? 'bg-stone-900 text-white hover:bg-white hover:text-stone-900' : 'bg-white hover:bg-stone-900 hover:text-white'}"
      >
        {#if label == "instagram"}
          <span class="w-[5.5dvi] h-[5.5dvi] lg:w-[1.5dvi] lg:h-[1.5dvi] stroke-[0.1rem]"><Instagram /></span>
        {:else if label == "x"}
          <span class="w-[5.5dvi] h-[5.5dvi] lg:w-[1.5dvi] lg:h-[1.5dvi] stroke-[0.1rem]"><X /></span>
        {:else}
          <span class="text-cap_sm lg:text-cap_lg font-bold uppercase truncate">{label}</span>
          <span class="w-[4.5dvi] h-[4.5dvi] lg:w-[1.2dvi] lg:h-[1.2dvi] stroke-[0.1rem] shrink-0"><ExternalLink /></span>
        {/if}
      </a>
    {/each}
  </div>
  {/each}
</article>
