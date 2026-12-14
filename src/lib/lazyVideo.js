// Films load and play only while on screen, and pause when they leave.
let io;
let near;
const still = typeof matchMedia !== "undefined" && matchMedia("(prefers-reduced-motion: reduce)").matches;
export function lazyVideo(v) {
  // a poster given as data-poster waits until the film is about two screens away; with reduced motion it is all that shows
  if (v.dataset.poster) {
    if (typeof IntersectionObserver === "undefined") v.poster = v.dataset.poster;
    else {
      near ??= new IntersectionObserver(
        (entries) => {
          for (const e of entries)
            if (e.isIntersecting) (e.target.poster = e.target.dataset.poster), near.unobserve(e.target);
        },
        { rootMargin: "200% 0px" }
      );
      near.observe(v);
    }
  }
  // with reduced motion the poster stays, and the film is never fetched
  if (still || typeof IntersectionObserver === "undefined") return { destroy: () => near?.unobserve(v) };
  io ??= new IntersectionObserver(
    (entries) => {
      for (const e of entries) {
        const el = e.target;
        if (e.isIntersecting) {
          if (!el.src) el.src = el.dataset.src;
          el.play().catch(() => {});
        } else if (!el.paused) el.pause();
      }
    },
    { threshold: 0.35, rootMargin: "0px 0px -12% 0px" } // starts once properly in view, not at the very edge
  );
  io.observe(v);
  return { destroy: () => (io.unobserve(v), near?.unobserve(v)) };
}
