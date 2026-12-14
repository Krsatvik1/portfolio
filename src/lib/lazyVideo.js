// Films load and play only while on screen, and pause when they leave.
let io;
const still = typeof matchMedia !== "undefined" && matchMedia("(prefers-reduced-motion: reduce)").matches;
export function lazyVideo(v) {
  if (typeof IntersectionObserver === "undefined") return;
  io ??= new IntersectionObserver(
    (entries) => {
      for (const e of entries) {
        const el = e.target;
        if (e.isIntersecting) {
          if (!el.src) el.src = el.dataset.src;
          if (!still) el.play().catch(() => {});
        } else if (!el.paused) el.pause();
      }
    },
    { threshold: 0.35 }
  );
  io.observe(v);
  return { destroy: () => io.unobserve(v) };
}
