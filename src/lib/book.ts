import { money, num, sql } from "./db";
import { getQuotes, type Quote } from "./quotes";
import { normalizeTicker } from "./tickers";

export type PositionRow = {
  id: string;
  owner: string;
  ticker: string;
  quantity: string | number;
  avg_cost: string | number;
  notes: string;
  updated_at: string;
};

export type TradeRow = {
  id: string;
  owner: string;
  ticker: string;
  side: "buy" | "sell" | "import" | "remove" | "cash";
  quantity: string | number;
  price: string | number;
  cash_delta: string | number;
  notes: string;
  occurred_at: string;
};

export type WatchRow = {
  id: string;
  owner: string;
  ticker: string;
  created_at: string;
};

export type AccountRow = {
  owner: string;
  cash: string | number;
  sample_data: boolean;
};

export type PositionView = {
  ticker: string;
  quantity: number;
  avgCost: number;
  notes: string;
  last: number | null;
  previousClose: number | null;
  marketValue: number;
  costBasis: number;
  pnl: number;
  pnlPct: number;
  dayPnl: number;
  name: string;
};

const SAMPLE_POSITIONS = [
  { ticker: "AAPL", quantity: 12, avgCost: 228.5 },
  { ticker: "MSFT", quantity: 6, avgCost: 412.1 },
  { ticker: "NVDA", quantity: 8, avgCost: 141.25 },
] as const;

const SAMPLE_WATCH = ["SPY", "QQQ", "SMCI"] as const;

export async function ensureAccount(owner: string): Promise<AccountRow> {
  const existing = await sql<AccountRow>(
    "select owner, cash, sample_data from accounts where owner = $1",
    [owner],
  );
  if (existing[0]) return existing[0];

  await sql(
    "insert into accounts (owner, cash, sample_data) values ($1, $2, true) on conflict (owner) do nothing",
    [owner, 10000],
  );

  const created = await sql<AccountRow>(
    "select owner, cash, sample_data from accounts where owner = $1",
    [owner],
  );
  const account = created[0];
  if (!account) throw new Error("account_create_failed");

  const positions = await sql<{ n: string | number }>(
    "select count(*)::int as n from positions where owner = $1",
    [owner],
  );
  if (num(positions[0]?.n) === 0) {
    for (const row of SAMPLE_POSITIONS) {
      await sql(
        "insert into positions (id, owner, ticker, quantity, avg_cost, notes) values ($1, $2, $3, $4, $5, $6)",
        [crypto.randomUUID(), owner, row.ticker, row.quantity, row.avgCost, "Sample holding"],
      );
    }
    for (const ticker of SAMPLE_WATCH) {
      await sql(
        "insert into watchlist (id, owner, ticker) values ($1, $2, $3) on conflict (owner, ticker) do nothing",
        [crypto.randomUUID(), owner, ticker],
      );
    }
  }

  return account;
}

function markLive(owner: string) {
  return sql("update accounts set sample_data = false where owner = $1", [owner]);
}

export async function loadBook(owner: string) {
  const account = await ensureAccount(owner);
  const [positions, trades, watch] = await Promise.all([
    sql<PositionRow>(
      "select id, owner, ticker, quantity, avg_cost, notes, updated_at from positions where owner = $1 order by ticker",
      [owner],
    ),
    sql<TradeRow>(
      "select id, owner, ticker, side, quantity, price, cash_delta, notes, occurred_at from trades where owner = $1 order by occurred_at desc, id desc limit 80",
      [owner],
    ),
    sql<WatchRow>(
      "select id, owner, ticker, created_at from watchlist where owner = $1 order by created_at desc",
      [owner],
    ),
  ]);

  const tickers = [
    ...new Set([...positions.map((p) => p.ticker), ...watch.map((w) => w.ticker)]),
  ];
  const quoteBundle = await getQuotes(tickers);

  const positionViews: PositionView[] = positions.map((row) => {
    const quantity = num(row.quantity);
    const avgCost = num(row.avg_cost);
    const quote: Quote | undefined = quoteBundle.quotes[row.ticker];
    const last = quote?.last ?? null;
    const previousClose = quote?.previousClose ?? null;
    const costBasis = money(quantity * avgCost);
    const marketValue = last == null ? costBasis : money(quantity * last);
    const pnl = money(marketValue - costBasis);
    const pnlPct = costBasis === 0 ? 0 : (pnl / costBasis) * 100;
    const dayPnl =
      last != null && previousClose != null ? money(quantity * (last - previousClose)) : 0;
    return {
      ticker: row.ticker,
      quantity,
      avgCost,
      notes: row.notes,
      last,
      previousClose,
      marketValue,
      costBasis,
      pnl,
      pnlPct,
      dayPnl,
      name: quote?.name ?? row.ticker,
    };
  });

  const equity = money(positionViews.reduce((sum, p) => sum + p.marketValue, 0));
  const cash = money(num(account.cash));
  const nlv = money(equity + cash);
  const dayPnl = money(positionViews.reduce((sum, p) => sum + p.dayPnl, 0));
  const openPnl = money(positionViews.reduce((sum, p) => sum + p.pnl, 0));

  return {
    sampleData: account.sample_data,
    quotesLive: quoteBundle.live,
    quotesSource: quoteBundle.source,
    cash,
    equity,
    nlv,
    dayPnl,
    openPnl,
    positions: positionViews,
    watchlist: watch.map((w) => {
      const quote = quoteBundle.quotes[w.ticker];
      return {
        ticker: w.ticker,
        name: quote?.name ?? w.ticker,
        last: quote?.last ?? null,
        previousClose: quote?.previousClose ?? null,
        change: quote?.change ?? null,
        changePct: quote?.changePct ?? null,
      };
    }),
    trades: trades.map((t) => ({
      id: t.id,
      ticker: t.ticker,
      side: t.side,
      quantity: num(t.quantity),
      price: num(t.price),
      cashDelta: num(t.cash_delta),
      notes: t.notes,
      occurredAt: t.occurred_at,
    })),
  };
}

export async function setCash(owner: string, cash: number, notes: string) {
  await ensureAccount(owner);
  const current = await sql<AccountRow>(
    "select owner, cash, sample_data from accounts where owner = $1",
    [owner],
  );
  const before = money(num(current[0]?.cash));
  const next = money(cash);
  const delta = money(next - before);
  await sql("update accounts set cash = $2, sample_data = false where owner = $1", [owner, next]);
  await sql(
    "insert into trades (id, owner, ticker, side, quantity, price, cash_delta, notes) values ($1, $2, 'CASH', 'cash', 0, 0, $3, $4)",
    [crypto.randomUUID(), owner, delta, notes || "Cash set"],
  );
}

export async function upsertHolding(
  owner: string,
  tickerRaw: string,
  quantity: number,
  avgCost: number,
  notes: string,
) {
  const ticker = normalizeTicker(tickerRaw);
  if (!ticker) throw new Error("invalid_ticker");
  if (!(quantity > 0) || !(avgCost >= 0)) throw new Error("invalid_lot");
  await ensureAccount(owner);
  await markLive(owner);

  const existing = await sql<PositionRow>(
    "select id, owner, ticker, quantity, avg_cost, notes, updated_at from positions where owner = $1 and ticker = $2",
    [owner, ticker],
  );
  if (existing[0]) {
    await sql(
      "update positions set quantity = $3, avg_cost = $4, notes = $5, updated_at = now() where owner = $1 and ticker = $2",
      [owner, ticker, quantity, avgCost, notes],
    );
  } else {
    await sql(
      "insert into positions (id, owner, ticker, quantity, avg_cost, notes) values ($1, $2, $3, $4, $5, $6)",
      [crypto.randomUUID(), owner, ticker, quantity, avgCost, notes],
    );
  }
  await sql(
    "insert into trades (id, owner, ticker, side, quantity, price, cash_delta, notes) values ($1, $2, $3, 'import', $4, $5, 0, $6)",
    [crypto.randomUUID(), owner, ticker, quantity, avgCost, notes || "Imported lot"],
  );
}

export async function removeHolding(owner: string, tickerRaw: string) {
  const ticker = normalizeTicker(tickerRaw);
  if (!ticker) throw new Error("invalid_ticker");
  await ensureAccount(owner);
  const existing = await sql<PositionRow>(
    "select id, owner, ticker, quantity, avg_cost, notes, updated_at from positions where owner = $1 and ticker = $2",
    [owner, ticker],
  );
  if (!existing[0]) throw new Error("missing_position");
  await sql("delete from positions where owner = $1 and ticker = $2", [owner, ticker]);
  await markLive(owner);
  await sql(
    "insert into trades (id, owner, ticker, side, quantity, price, cash_delta, notes) values ($1, $2, $3, 'remove', $4, $5, 0, 'Removed holding')",
    [
      crypto.randomUUID(),
      owner,
      ticker,
      num(existing[0].quantity),
      num(existing[0].avg_cost),
    ],
  );
}

export async function recordTrade(
  owner: string,
  side: "buy" | "sell",
  tickerRaw: string,
  quantity: number,
  price: number,
  notes: string,
) {
  const ticker = normalizeTicker(tickerRaw);
  if (!ticker) throw new Error("invalid_ticker");
  if (!(quantity > 0) || !(price > 0)) throw new Error("invalid_trade");
  await ensureAccount(owner);
  await markLive(owner);

  const account = await sql<AccountRow>(
    "select owner, cash, sample_data from accounts where owner = $1",
    [owner],
  );
  const cash = money(num(account[0]?.cash));
  const existing = await sql<PositionRow>(
    "select id, owner, ticker, quantity, avg_cost, notes, updated_at from positions where owner = $1 and ticker = $2",
    [owner, ticker],
  );
  const held = existing[0] ? num(existing[0].quantity) : 0;
  const avg = existing[0] ? num(existing[0].avg_cost) : 0;
  const notional = money(quantity * price);

  if (side === "buy") {
    if (cash + 1e-9 < notional) throw new Error("insufficient_cash");
    const nextQty = held + quantity;
    const nextAvg = held <= 0 ? price : (held * avg + quantity * price) / nextQty;
    if (existing[0]) {
      await sql(
        "update positions set quantity = $3, avg_cost = $4, updated_at = now() where owner = $1 and ticker = $2",
        [owner, ticker, nextQty, nextAvg],
      );
    } else {
      await sql(
        "insert into positions (id, owner, ticker, quantity, avg_cost, notes) values ($1, $2, $3, $4, $5, '')",
        [crypto.randomUUID(), owner, ticker, nextQty, nextAvg],
      );
    }
    await sql("update accounts set cash = $2 where owner = $1", [owner, money(cash - notional)]);
    await sql(
      "insert into trades (id, owner, ticker, side, quantity, price, cash_delta, notes) values ($1, $2, $3, 'buy', $4, $5, $6, $7)",
      [crypto.randomUUID(), owner, ticker, quantity, price, money(-notional), notes],
    );
    return;
  }

  if (held + 1e-9 < quantity) throw new Error("insufficient_shares");
  const nextQty = held - quantity;
  if (nextQty <= 1e-8) {
    await sql("delete from positions where owner = $1 and ticker = $2", [owner, ticker]);
  } else {
    await sql(
      "update positions set quantity = $3, updated_at = now() where owner = $1 and ticker = $2",
      [owner, ticker, nextQty],
    );
  }
  await sql("update accounts set cash = $2 where owner = $1", [owner, money(cash + notional)]);
  await sql(
    "insert into trades (id, owner, ticker, side, quantity, price, cash_delta, notes) values ($1, $2, $3, 'sell', $4, $5, $6, $7)",
    [crypto.randomUUID(), owner, ticker, quantity, price, notional, notes],
  );
}

export async function addWatch(owner: string, tickerRaw: string) {
  const ticker = normalizeTicker(tickerRaw);
  if (!ticker) throw new Error("invalid_ticker");
  await ensureAccount(owner);
  await sql(
    "insert into watchlist (id, owner, ticker) values ($1, $2, $3) on conflict (owner, ticker) do nothing",
    [crypto.randomUUID(), owner, ticker],
  );
}

export async function removeWatch(owner: string, tickerRaw: string) {
  const ticker = normalizeTicker(tickerRaw);
  if (!ticker) throw new Error("invalid_ticker");
  await sql("delete from watchlist where owner = $1 and ticker = $2", [owner, ticker]);
}

export async function resetBook(owner: string, mode: "empty" | "sample") {
  await ensureAccount(owner);
  await sql("delete from trades where owner = $1", [owner]);
  await sql("delete from positions where owner = $1", [owner]);
  await sql("delete from watchlist where owner = $1", [owner]);
  if (mode === "empty") {
    await sql("update accounts set cash = 0, sample_data = false where owner = $1", [owner]);
    return;
  }
  await sql("delete from accounts where owner = $1", [owner]);
  await ensureAccount(owner);
}
