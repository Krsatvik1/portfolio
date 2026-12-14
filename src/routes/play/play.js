import { writable } from "svelte/store";

// Which card's sound is on: one at a time.
export const soundOn = writable(null);

export { lazyVideo } from "$lib/lazyVideo.js";

// Cards are shared among the columns so the columns end as level as they can: with a list this short every way of
// sharing them is tried. Each column keeps its cards newest first, and the columns stand in order of their newest card.
// height(it) is the card's measured height in px once it's on the page; before that, an estimate in column widths.
// gap is the space between cards, in the same unit.
export function columns(items, n, height, gap) {
  const measured = height && items.every((it) => height(it) > 0);
  const hs = items.map((it) => (measured ? height(it) : guess(it, n)));
  const g = measured ? gap || 0 : n == 4 ? 0.09 : 0.15;
  const tot = Array(n).fill(0);
  const cnt = Array(n).fill(0);
  const pick = Array(items.length);
  let best = null;
  let spread = Infinity;
  const place = (i, used) => {
    if (i == items.length) {
      const ends = tot.map((t, c) => t + Math.max(0, cnt[c] - 1) * g);
      const s = Math.max(...ends) - Math.min(...ends);
      if (s < spread - 1e-6) (spread = s), (best = pick.slice());
      return;
    }
    // a card opens at most the next empty column, so the same sharing is never tried twice
    for (let c = 0; c < Math.min(used + 1, n); c++) {
      tot[c] += hs[i];
      cnt[c]++;
      pick[i] = c;
      place(i + 1, Math.max(used, c + 1));
      tot[c] -= hs[i];
      cnt[c]--;
    }
  };
  if (items.length <= 14) place(0, 0);
  else best = items.map((_, i) => i % n);
  const cols = Array.from({ length: n }, () => []);
  items.forEach((it, i) => cols[best[i]].push(it));
  return cols;
}

// A card's height in column widths: the film, the caption, and the rows of buttons above and below it.
function guess(it, n) {
  const [w, h] = it.ar.split("/").map(Number);
  const row = n == 4 ? 0.135 : 0.25; // one row of buttons (3dvi of a 22.5dvi column; 10dvi of 40dvi on a phone)
  const perLine = n == 4 ? 36 : 22; // caption characters per line
  const lines = it.cap.split("\n").reduce((a, l) => a + Math.max(1, Math.ceil(l.length / perLine)), 0);
  const caption = n == 4 ? 0.2 + lines * 0.068 : 0.42 + lines * 0.11;
  const tabs = it.media.length > 1 || it.sound ? row : 0;
  const links = it.links.some(([l]) => l != "try it") + it.links.some(([l]) => l == "try it");
  return h / w + tabs + caption + links * row;
}
