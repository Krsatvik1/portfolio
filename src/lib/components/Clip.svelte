<script>
  // A recording in a hairline cell: loads and plays only while on screen, poster until then.
  // The hairlines are drawn just outside the box, so the clipping happens on an inner layer.
  import { borderAll } from "$lib/commonClasses.js";
  import { lazyVideo } from "$lib/lazyVideo.js";
  export let src = "", // path without extension; .mp4 and .webp sit side by side
    alt = "",
    bg = "bg-stone-100",
    fit = "object-cover object-top",
    overide = "",
    ratio = ""; // e.g. "1600/1000": the cell's shape before the video loads
</script>

<div class="{borderAll} {bg} {overide}" style={ratio ? `aspect-ratio:${ratio}` : undefined}>
  <div class="absolute inset-0 overflow-hidden">
    <video
      class="block w-full h-full {fit}"
      muted
      loop
      playsinline
      preload="none"
      poster="{src}.webp"
      data-src="{src}.mp4"
      aria-label={alt}
      use:lazyVideo
    ></video>
  </div>
</div>
