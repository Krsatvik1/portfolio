// Films load and play only while on screen, and pause when they leave.
let io;
const still = typeof matchMedia !== "undefined" && matchMedia("(prefers-reduced-motion: reduce)").matches;
export function lazyVideo(v) {
  // with reduced motion the poster stays, and the film is never fetched
  if (still || typeof IntersectionObserver === "undefined") return;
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
  return { destroy: () => io.unobserve(v) };
}
