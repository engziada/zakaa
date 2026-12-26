// The site's pound-to-dollar rule, in one place.
//
// A pound figure already published with a dollar figure keeps that dollar figure:
// the map below is the owner's own set, and it wins over any arithmetic. Every
// other pound figure is divided by 18.5, rounded to the nearest whole dollar,
// and nudged to a tidy ending (0, 5 or 9) only when that lands within a dollar.
// Large figures (on-premise licences and service lines) are never nudged: they
// take the nearest whole dollar.

export const FIXED = new Map([
  [1490, 79],
  [14900, 790],
  // Module prices take the catalogue's own dollar figures, never arithmetic:
  // the customer must not be quoted one number and invoiced another.
  [1290, 68], // Contracting, Manufacturing
  [240, 12],  // e-invoicing (ETA)
]);

export const RATIO = 18.5;

const tidy = (n) => {
  const whole = Math.round(n);
  let best = null;
  for (const candidate of [whole - 1, whole, whole + 1, whole + 2, whole - 2]) {
    if (candidate <= 0) continue;
    const last = candidate % 10;
    if (last !== 0 && last !== 5 && last !== 9) continue;
    if (Math.abs(candidate - n) > 1) continue;
    if (best === null || Math.abs(candidate - n) < Math.abs(best - n)) best = candidate;
  }
  return best;
};

export function dollars(pounds) {
  if (FIXED.has(pounds)) return FIXED.get(pounds);
  const exact = pounds / RATIO;
  if (pounds >= 1000) return Math.round(exact);
  return tidy(exact) ?? Math.round(exact);
}
