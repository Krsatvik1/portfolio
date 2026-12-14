import { writable } from "svelte/store";

// Which card's sound is on: one at a time.
export const soundOn = writable(null);

export { lazyVideo } from "$lib/lazyVideo.js";

// Greedy masonry: each card goes to the shortest column, so the newest stay at the top, left to right.
// height(it) is the card's measured height once it's on the page; before that, an estimate in column widths.
export function columns(items, n, height) {
  const cols = Array.from({ length: n }, () => ({ h: 0, items: [] }));
  const guess = (it) => {
    const [w, h] = it.ar.split("/").map(Number);
    const lines = Math.ceil(it.cap.length / 34);
    const tabs = it.media.length > 1 || it.sound ? 0.13 : 0;
    return h / w + 0.3 + lines * 0.06 + tabs;
  };
  const measured = height && items.every((it) => height(it) > 0);
  for (const it of items) {
    const t = cols.reduce((a, b) => (b.h < a.h - (measured ? 4 : 0.04) ? b : a));
    t.items.push(it);
    t.h += measured ? height(it) : guess(it);
  }
  return cols.map((c) => c.items);
}
