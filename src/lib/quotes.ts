import { yahooSymbol } from "./tickers";

export type Quote = {
  ticker: string;
  name: string;
  last: number;
  previousClose: number;
  change: number;
  changePct: number;
  currency: string;
};

export type QuoteBundle = {
  quotes: Record<string, Quote>;
  live: boolean;
  source: "yahoo" | "sample" | "none";
};

const SAMPLE: Record<string, Omit<Quote, "ticker" | "change" | "changePct">> = {
  AAPL: { name: "Apple", last: 278.42, previousClose: 275.18, currency: "USD" },
  MSFT: { name: "Microsoft", last: 492.15, previousClose: 489.4, currency: "USD" },
  NVDA: { name: "NVIDIA", last: 176.88, previousClose: 181.22, currency: "USD" },
  AMZN: { name: "Amazon", last: 232.6, previousClose: 229.94, currency: "USD" },
  GOOGL: { name: "Alphabet", last: 318.05, previousClose: 314.7, currency: "USD" },
  META: { name: "Meta", last: 641.2, previousClose: 636.55, currency: "USD" },
  SPY: { name: "S&P 500 ETF", last: 682.14, previousClose: 679.02, currency: "USD" },
  QQQ: { name: "Nasdaq 100 ETF", last: 618.77, previousClose: 614.9, currency: "USD" },
  IWM: { name: "Russell 2000 ETF", last: 248.31, previousClose: 246.88, currency: "USD" },
  SMCI: { name: "Super Micro", last: 33.42, previousClose: 34.18, currency: "USD" },
  M: { name: "Macy's", last: 24.78, previousClose: 24.51, currency: "USD" },
  BMO: { name: "Bank of Montreal", last: 156.36, previousClose: 155.8, currency: "USD" },
  BNS: { name: "Bank of Nova Scotia", last: 84.21, previousClose: 83.9, currency: "USD" },
  CRM: { name: "Salesforce", last: 194.49, previousClose: 193.2, currency: "USD" },
  SNOW: { name: "Snowflake", last: 299.72, previousClose: 297.4, currency: "USD" },
  AI: { name: "C3.ai", last: 10.79, previousClose: 10.92, currency: "USD" },
  FIVE: { name: "Five Below", last: 213.24, previousClose: 211.5, currency: "USD" },
  AEO: { name: "American Eagle", last: 22.06, previousClose: 21.8, currency: "USD" },
  NTSK: { name: "Netskope", last: 27.69, previousClose: 27.4, currency: "USD" },
};

const cache = new Map<string, { at: number; quote: Quote }>();
const CACHE_MS = 30_000;

function withChange(
  ticker: string,
  name: string,
  last: number,
  previousClose: number,
  currency = "USD",
): Quote {
  const change = last - previousClose;
  const changePct = previousClose === 0 ? 0 : (change / previousClose) * 100;
  return { ticker, name, last, previousClose, change, changePct, currency };
}

function sampleQuote(ticker: string): Quote {
  const row = SAMPLE[ticker];
  if (row) {
    return withChange(ticker, row.name, row.last, row.previousClose, row.currency);
  }
  const hash = [...ticker].reduce((a, c) => a + c.charCodeAt(0), 0);
  const last = 20 + (hash % 180) + (hash % 10) / 10;
  return withChange(ticker, ticker, last, last * 0.992);
}

async function yahooQuote(ticker: string): Promise<Quote | null> {
  const cached = cache.get(ticker);
  if (cached && Date.now() - cached.at < CACHE_MS) return cached.quote;

  const url = `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(yahooSymbol(ticker))}?interval=1d&range=5d`;
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 6000);
  try {
    const res = await fetch(url, {
      signal: controller.signal,
      headers: {
        "user-agent": "Mozilla/5.0 (compatible; StockBook/1.0)",
        accept: "application/json",
      },
      cache: "no-store",
    });
    if (!res.ok) return null;
    const json = (await res.json()) as {
      chart?: {
        result?: Array<{
          meta?: {
            regularMarketPrice?: number;
            previousClose?: number;
            chartPreviousClose?: number;
            shortName?: string;
            longName?: string;
            currency?: string;
            symbol?: string;
          };
        }>;
      };
    };
    const meta = json.chart?.result?.[0]?.meta;
    const last = Number(meta?.regularMarketPrice);
    const prev = Number(meta?.previousClose ?? meta?.chartPreviousClose);
    if (!Number.isFinite(last) || last <= 0) return null;
    const previousClose = Number.isFinite(prev) && prev > 0 ? prev : last;
    const quote = withChange(
      ticker,
      meta?.shortName || meta?.longName || ticker,
      last,
      previousClose,
      meta?.currency || "USD",
    );
    cache.set(ticker, { at: Date.now(), quote });
    return quote;
  } catch {
    return null;
  } finally {
    clearTimeout(timer);
  }
}

export async function getQuotes(tickers: string[]): Promise<QuoteBundle> {
  const unique = [...new Set(tickers.map((t) => t.trim().toUpperCase()).filter(Boolean))];
  if (unique.length === 0) {
    return { quotes: {}, live: false, source: "none" };
  }

  const quotes: Record<string, Quote> = {};
  let liveCount = 0;

  const results = await Promise.all(unique.map((ticker) => yahooQuote(ticker)));
  unique.forEach((ticker, i) => {
    const live = results[i];
    if (live) {
      quotes[ticker] = live;
      liveCount += 1;
    } else {
      quotes[ticker] = sampleQuote(ticker);
    }
  });

  const live = liveCount === unique.length;
  return { quotes, live, source: live || liveCount > 0 ? "yahoo" : "sample" };
}
