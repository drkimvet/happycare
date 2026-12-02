const TICKER_RE = /^[A-Z][A-Z0-9.]{0,9}$/;

export function normalizeTicker(raw: string): string | null {
  const ticker = raw.trim().toUpperCase().replace(/\s+/g, "");
  if (!TICKER_RE.test(ticker)) return null;
  return ticker;
}

export function yahooSymbol(ticker: string): string {
  return ticker.replace(/\./g, "-");
}
