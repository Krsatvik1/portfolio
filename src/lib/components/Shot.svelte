<script>
  // One picture of a case: a still or a recording (clip), shown bare in its hairline cell, or set in a device.
  // device: "phone" (a hairline phone), "laptop" (the hairline laptop the home page draws) or "card" (a close-up
  // with its own hairline edge). The device sits on white with room round it, so a pale app screen never runs
  // into the page or the cell's lines.
  import { borderAll } from "$lib/commonClasses.js";
  import { lazyVideo } from "$lib/lazyVideo.js";
  import Clip from "$lib/components/Clip.svelte";
  export let im, // { f, w, h, alt, clip?, device? }
    base = "", // path without extension
    span = "";
</script>

{#if !im.device}
  {#if im.clip}
    <Clip src={base} alt={im.alt} overide={span} ratio="{im.w}/{im.h}" />
  {:else}
    <figure class="{borderAll} {span} bg-stone-100">
      <img class="block w-full h-auto" src="{base}.webp" width={im.w} height={im.h} alt={im.alt} loading="lazy" />
    </figure>
  {/if}
{:else}
  <figure class="{borderAll} {span} self-stretch bg-white flex items-center justify-center p-[6dvi] lg:p-[2.2dvi]">
    <div
      class="shot-{im.device} {im.device == 'phone' ? 'w-[82%]' : im.device == 'laptop' ? 'w-[92%]' : 'w-full'}"
    >
      <div class="frame">
        <div class="screen" style="aspect-ratio:{im.w}/{im.h}">
          {#if im.clip}
            <video
              class="block w-full h-full object-cover object-top"
              muted
              loop
              playsinline
              preload="none"
              poster="{base}.webp"
              data-src="{base}.mp4"
              aria-label={im.alt}
              use:lazyVideo
            ></video>
          {:else}
            <img class="block w-full h-full object-cover object-top" src="{base}.webp" width={im.w} height={im.h} alt={im.alt} loading="lazy" />
          {/if}
        </div>
      </div>
      {#if im.device == "laptop"}
        <div class="base"><span></span></div>
      {/if}
    </div>
  </figure>
{/if}

<style>
  /* every line is one hairline; sizes follow the device's own width (container units) */
  .shot-phone,
  .shot-laptop,
  .shot-card {
    container-type: inline-size;
  }
  .screen {
    position: relative;
    overflow: hidden;
    border: 1px solid #1c1917;
    background: #f0f5fb;
  }
  .shot-phone .frame {
    border: 1px solid #1c1917;
    border-radius: 15cqw;
    padding: 3.6cqw;
    background: #fff;
  }
  .shot-phone .screen {
    border-radius: 11.5cqw;
  }
  .shot-laptop .frame {
    border: 1px solid #1c1917;
    border-bottom: 0;
    border-radius: 2.4cqw 2.4cqw 0 0;
    padding: 2.4cqw 2.4cqw 3cqw;
    background: #fff;
  }
  .shot-laptop .base {
    position: relative;
    margin: 0 -3.2%;
    height: 2.6cqw;
    border: 1px solid #1c1917;
    border-radius: 0 0 2.4cqw 2.4cqw;
    background: #fff;
  }
  .shot-laptop .base span {
    position: absolute;
    left: 50%;
    top: -1px;
    transform: translateX(-50%);
    width: 14%;
    height: 45%;
    border: 1px solid #1c1917;
    border-top: 0;
    border-radius: 0 0 1cqw 1cqw;
  }
  .shot-card .screen {
    border-radius: 1.6cqw;
  }
</style>
