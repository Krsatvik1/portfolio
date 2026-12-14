import { writable } from "svelte/store";

// Which card's sound is on: one at a time.
export const soundOn = writable(null);

export { lazyVideo } from "$lib/lazyVideo.js";

// Greedy masonry: each card goes to the shortest column, so the newest stay at the top, left to right.
export function columns(items, n) {
  const cols = Array.from({ length: n }, () => ({ h: 0, items: [] }));
  for (const it of items) {
    const [w, h] = it.ar.split("/").map(Number);
    const lines = Math.ceil(it.cap.length / 34);
    const tabs = it.media.length > 1 || it.sound ? 0.13 : 0;
    const t = cols.reduce((a, b) => (b.h < a.h - 0.04 ? b : a));
    t.items.push(it);
    t.h += h / w + 0.3 + lines * 0.06 + tabs;
  }
  return cols.map((c) => c.items);
}
