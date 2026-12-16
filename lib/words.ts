// Number words used in page copy, so counts are always written from the data.
const WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten',
  'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'];

/** 6 -> "six"; numbers above twenty stay as digits. */
export function numberWord(n: number, capital = false) {
  const w = n >= 0 && n < WORDS.length ? WORDS[n] : String(n);
  return capital ? w.charAt(0).toUpperCase() + w.slice(1) : w;
}

/** "Sixteen" or "16" -> 16; anything else -> NaN. */
export function parseCount(s: string) {
  const i = WORDS.indexOf(s.toLowerCase());
  return i >= 0 ? i : /^\d+$/.test(s) ? Number(s) : NaN;
}

export const COUNT_WORD = `(\\d+|${WORDS.join('|')})`;
