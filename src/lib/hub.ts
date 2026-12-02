import { getQuotes } from "./quotes";

export type Session = "BMO" | "AMC" | "TBC";
export type Direction = "UP" | "DOWN" | "FLAT";

export type HubRow = {
  ticker: string;
  name: string;
  session: Session;
  signal: Direction;
  confidence: number;
  impliedPct: number | null;
  bandLow: number | null;
  bandHigh: number | null;
  last: number | null;
  alloc: number;
  primary: boolean;
};

export type HubDay = {
  date: string;
  label: string;
  asOf: string;
  source: "nasdaq" | "overlay";
  ciLevel: number;
  rows: HubRow[];
};

type Overlay = {
  impliedPct?: number;
  signal?: Direction;
  confidence?: number;
  primary?: boolean;
  session?: Session;
  name?: string;
};

const PRIMARY_ORDER = ["M", "BMO", "BNS", "CRM", "SNOW", "AI", "FIVE", "AEO", "NTSK"];
const PRIMARY = new Set(PRIMARY_ORDER);

const RADAR: Record<string, string[]> = {
  "2026-12-01": [
    "BHP",
    "MRVL",
    "OKTA",
    "NTAP",
    "CPRT",
    "MDB",
    "TCOM",
    "CRDO",
    "HQY",
    "GTLB",
    "NIO",
    "BOX",
    "NCNO",
    "ASAN",
  ],
  "2026-12-02": [
    "CRM",
    "BMO",
    "BNS",
    "SNOW",
    "FIVE",
    "NTSK",
    "DCI",
    "DSGX",
    "M",
    "VFS",
    "SIG",
    "AEO",
    "BLBD",
    "CBRL",
    "AI",
    "CXM",
    "PHR",
  ],
  "2026-12-03": [
    "RY",
    "TD",
    "CM",
    "VEEV",
    "KR",
    "DG",
    "ULTA",
    "IOT",
    "DOCU",
    "GWRE",
    "HRL",
    "COO",
    "S",
    "TTAN",
    "PATH",
    "SAIC",
    "PVH",
    "AGX",
    "CAL",
    "CHPT",
  ],
};

/** Street + target lean as of 2026-12-01 ET close. Implied from ATM straddles. */
const OVERLAY: Record<string, Overlay> = {
  "2026-12-02:M": {
    impliedPct: 8.7,
    signal: "DOWN",
    confidence: 58,
    primary: true,
    session: "BMO",
    name: "Macy's",
  },
  "2026-12-02:BMO": {
    impliedPct: 5.3,
    signal: "FLAT",
    confidence: 52,
    primary: true,
    session: "BMO",
    name: "Bank of Montreal",
  },
  "2026-12-02:BNS": {
    impliedPct: 5.0,
    signal: "FLAT",
    confidence: 51,
    primary: true,
    session: "BMO",
    name: "Bank of Nova Scotia",
  },
  "2026-12-02:SNOW": {
    impliedPct: 13.5,
    signal: "UP",
    confidence: 64,
    primary: true,
    session: "AMC",
    name: "Snowflake",
  },
  "2026-12-02:CRM": {
    impliedPct: 10.3,
    signal: "UP",
    confidence: 58,
    primary: true,
    session: "AMC",
    name: "Salesforce",
  },
  "2026-12-02:AI": {
    impliedPct: 12.4,
    signal: "DOWN",
    confidence: 70,
    primary: true,
    session: "AMC",
    name: "C3.ai",
  },
  "2026-12-02:FIVE": {
    impliedPct: 12.0,
    signal: "UP",
    confidence: 54,
    primary: true,
    session: "AMC",
    name: "Five Below",
  },
  "2026-12-02:AEO": {
    impliedPct: 12.7,
    signal: "DOWN",
    confidence: 63,
    primary: true,
    session: "AMC",
    name: "American Eagle",
  },
  "2026-12-02:NTSK": {
    impliedPct: 12.0,
    signal: "DOWN",
    confidence: 60,
    primary: true,
    session: "AMC",
    name: "Netskope",
  },
  "2026-12-02:CXM": { impliedPct: 17.1, session: "BMO" },
  "2026-12-02:SIG": { impliedPct: 14.4, session: "BMO" },
  "2026-12-02:CBRL": { impliedPct: 13.2, session: "BMO" },
  "2026-12-02:PHR": { impliedPct: 14.0, session: "AMC" },
  "2026-12-02:DSGX": { impliedPct: 9.9, session: "AMC" },
  "2026-12-03:CHPT": { impliedPct: 23.9, session: "AMC" },
  "2026-12-03:GWRE": { impliedPct: 17.2, session: "AMC" },
  "2026-12-03:CAL": { impliedPct: 16.5, session: "BMO" },
  "2026-12-03:TTAN": { impliedPct: 16.3, session: "AMC" },
  "2026-12-03:S": { impliedPct: 13.5, session: "AMC" },
  "2026-12-03:PATH": { impliedPct: 12.9, session: "AMC" },
  "2026-12-03:PVH": { impliedPct: 12.1, session: "BMO" },
  "2026-12-03:DOCU": { impliedPct: 11.3, session: "AMC" },
  "2026-12-03:IOT": { impliedPct: 11.2, session: "AMC" },
  "2026-12-03:VEEV": { impliedPct: 10.8, session: "AMC" },
  "2026-12-03:COO": { impliedPct: 9.4, session: "AMC" },
  "2026-12-03:DG": { impliedPct: 8.5, session: "BMO" },
  "2026-12-03:ULTA": { impliedPct: 8.1, session: "AMC" },
  "2026-12-03:HRL": { impliedPct: 6.8, session: "BMO" },
  "2026-12-03:KR": { impliedPct: 5.5, session: "BMO" },
  "2026-12-03:TD": { impliedPct: 5.1, session: "BMO" },
  "2026-12-03:RY": { impliedPct: 4.9, session: "BMO" },
};

const SESSION_RANK: Record<Session, number> = { BMO: 0, AMC: 1, TBC: 2 };

function round1(n: number) {
  return Math.round(n * 10) / 10;
}

function overlayKey(date: string, ticker: string) {
  return `${date}:${ticker}`;
}

export function etParts(date = new Date()) {
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    weekday: "short",
    hour: "2-digit",
    hourCycle: "h23",
  }).formatToParts(date);
  const get = (type: Intl.DateTimeFormatPartTypes) =>
    parts.find((part) => part.type === type)?.value ?? "";
  return {
    ymd: `${get("year")}-${get("month")}-${get("day")}`,
    weekday: get("weekday"),
    hour: Number(get("hour")),
  };
}

function addDays(ymd: string, days: number) {
  const [y, m, d] = ymd.split("-").map(Number);
  const utc = Date.UTC(y, m - 1, d + days);
  return new Date(utc).toISOString().slice(0, 10);
}

export function defaultHubDate(now = new Date()) {
  const { ymd, hour } = etParts(now);
  return hour >= 20 ? addDays(ymd, 1) : ymd;
}

export function formatHubLabel(ymd: string) {
  const [y, m, d] = ymd.split("-").map(Number);
  const utc = new Date(Date.UTC(y, m - 1, d, 12));
  return utc.toLocaleDateString("en-US", {
    timeZone: "UTC",
    weekday: "short",
    month: "short",
    day: "numeric",
  });
}

function parseCap(raw: string | undefined) {
  const n = Number(String(raw ?? "").replace(/[$,]/g, ""));
  return Number.isFinite(n) ? n : 0;
}

function sessionFromNasdaq(time: string | undefined, fallback?: Session): Session {
  if (time === "time-pre-market") return "BMO";
  if (time === "time-after-hours") return "AMC";
  return fallback ?? "TBC";
}

/** ATM implied move is treated as 1σ (~68%). 95% CI uses ±1.96σ. */
const CI_Z = 1.96;

function band(signal: Direction, confidence: number, implied: number | null) {
  if (implied == null) return { bandLow: null, bandHigh: null };
  const half = implied * CI_Z;
  if (signal === "FLAT" || confidence < 55) {
    return { bandLow: round1(-half), bandHigh: round1(half) };
  }
  const tilt = ((confidence - 50) / 50) * implied * 0.55;
  const mu = signal === "UP" ? tilt : -tilt;
  return { bandLow: round1(mu - half), bandHigh: round1(mu + half) };
}

function rawAlloc(signal: Direction, confidence: number, implied: number | null) {
  if (signal === "FLAT" || confidence < 55) return 0;
  const edge = (confidence - 50) / 50;
  const risk = Math.max(implied ?? 10, 4);
  return (edge * edge) / risk;
}

type Seed = {
  ticker: string;
  name: string;
  session: Session;
  marketCap: number;
};

async function nasdaqSeeds(date: string): Promise<Seed[] | null> {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 6000);
  try {
    const res = await fetch(
      `https://api.nasdaq.com/api/calendar/earnings?date=${encodeURIComponent(date)}`,
      {
        signal: controller.signal,
        headers: {
          "user-agent": "Mozilla/5.0 (compatible; StockBook/1.0)",
          accept: "application/json",
        },
        cache: "no-store",
      },
    );
    if (!res.ok) return null;
    const json = (await res.json()) as {
      data?: {
        rows?: Array<{
          symbol?: string;
          name?: string;
          time?: string;
          marketCap?: string;
        }>;
      };
    };
    return (json.data?.rows ?? [])
      .map((row) => {
        const ticker = String(row.symbol ?? "")
          .trim()
          .toUpperCase();
        if (!ticker) return null;
        const overlay = OVERLAY[overlayKey(date, ticker)];
        return {
          ticker,
          name: overlay?.name || row.name || ticker,
          session: sessionFromNasdaq(row.time, overlay?.session),
          marketCap: parseCap(row.marketCap),
        };
      })
      .filter((row): row is Seed => row != null);
  } catch {
    return null;
  } finally {
    clearTimeout(timer);
  }
}

function overlaySeeds(date: string): Seed[] {
  const radar = new Set(RADAR[date] ?? []);
  const tickers = new Set<string>([...radar, ...PRIMARY]);
  for (const key of Object.keys(OVERLAY)) {
    if (key.startsWith(`${date}:`)) tickers.add(key.slice(date.length + 1));
  }
  return [...tickers].map((ticker) => {
    const overlay = OVERLAY[overlayKey(date, ticker)];
    return {
      ticker,
      name: overlay?.name || ticker,
      session: overlay?.session ?? "TBC",
      marketCap: PRIMARY.has(ticker) ? 5_000_000_000 : 0,
    };
  });
}

function keepSeed(date: string, seed: Seed) {
  if (OVERLAY[overlayKey(date, seed.ticker)]) return true;
  if (PRIMARY.has(seed.ticker) && (RADAR[date] == null || RADAR[date].includes(seed.ticker))) {
    return true;
  }
  if ((RADAR[date] ?? []).includes(seed.ticker)) {
    return seed.marketCap >= 1_500_000_000 || seed.marketCap === 0;
  }
  return seed.marketCap >= 5_000_000_000;
}

export async function loadHub(date = defaultHubDate()): Promise<HubDay> {
  const nasdaq = await nasdaqSeeds(date);
  const seeds = (nasdaq ?? overlaySeeds(date)).filter((seed) => keepSeed(date, seed));
  const byTicker = new Map<string, Seed>();
  for (const seed of seeds) byTicker.set(seed.ticker, seed);
  if (!nasdaq) {
    for (const seed of overlaySeeds(date)) {
      if (keepSeed(date, seed) && !byTicker.has(seed.ticker)) byTicker.set(seed.ticker, seed);
    }
  } else {
    for (const ticker of PRIMARY) {
      if ((RADAR[date] ?? [ticker]).includes(ticker) && !byTicker.has(ticker)) {
        const overlay = OVERLAY[overlayKey(date, ticker)];
        byTicker.set(ticker, {
          ticker,
          name: overlay?.name || ticker,
          session: overlay?.session ?? "TBC",
          marketCap: 0,
        });
      }
    }
  }

  const list = [...byTicker.values()];
  const quotes = await getQuotes(list.map((row) => row.ticker));

  const scored = list.map((seed) => {
    const overlay = OVERLAY[overlayKey(date, seed.ticker)] ?? {};
    const signal = overlay.signal ?? "FLAT";
    const confidence = overlay.confidence ?? 50;
    const impliedPct = overlay.impliedPct ?? null;
    const { bandLow, bandHigh } = band(signal, confidence, impliedPct);
    return {
      ticker: seed.ticker,
      name: overlay.name || seed.name,
      session: overlay.session ?? seed.session,
      signal,
      confidence,
      impliedPct,
      bandLow,
      bandHigh,
      last: quotes.quotes[seed.ticker]?.last ?? null,
      alloc: rawAlloc(signal, confidence, impliedPct),
      primary: overlay.primary === true || PRIMARY.has(seed.ticker),
    };
  });

  const allocSum = scored.reduce((sum, row) => sum + row.alloc, 0);
  const rows = scored
    .map((row) => ({
      ...row,
      alloc: allocSum > 0 ? Math.round((row.alloc / allocSum) * 100) : 0,
    }))
    .sort((a, b) => {
      if (a.primary !== b.primary) return a.primary ? -1 : 1;
      if (SESSION_RANK[a.session] !== SESSION_RANK[b.session]) {
        return SESSION_RANK[a.session] - SESSION_RANK[b.session];
      }
      const ai = PRIMARY_ORDER.indexOf(a.ticker);
      const bi = PRIMARY_ORDER.indexOf(b.ticker);
      if (a.primary && b.primary && ai !== bi) return ai - bi;
      return (b.impliedPct ?? 0) - (a.impliedPct ?? 0);
    });

  return {
    date,
    label: formatHubLabel(date),
    asOf: `${etParts().ymd} ET`,
    source: nasdaq ? "nasdaq" : "overlay",
    ciLevel: 95,
    rows,
  };
}
