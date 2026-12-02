"use client";

import { useCallback, useEffect, useState } from "react";
import { HubPanel } from "./HubPanel";

type Tab = "book" | "hub" | "trade" | "watch" | "activity";

type Position = {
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

type WatchItem = {
  ticker: string;
  name: string;
  last: number | null;
  previousClose: number | null;
  change: number | null;
  changePct: number | null;
};

type Trade = {
  id: string;
  ticker: string;
  side: "buy" | "sell" | "import" | "remove" | "cash";
  quantity: number;
  price: number;
  cashDelta: number;
  notes: string;
  occurredAt: string;
};

type Book = {
  viewer: { name: string; email: string; simulated: boolean };
  sampleData: boolean;
  quotesLive: boolean;
  quotesSource: "yahoo" | "sample" | "none";
  cash: number;
  equity: number;
  nlv: number;
  dayPnl: number;
  openPnl: number;
  positions: Position[];
  watchlist: WatchItem[];
  trades: Trade[];
};

const usd = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 2,
});

const signed = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 2,
  signDisplay: "always",
});

const qtyFmt = new Intl.NumberFormat("en-US", {
  maximumFractionDigits: 4,
});

function tone(n: number) {
  if (n > 0.005) return "up";
  if (n < -0.005) return "down";
  return "text-[var(--muted)]";
}

function pct(n: number) {
  const sign = n > 0 ? "+" : "";
  return `${sign}${n.toFixed(2)}%`;
}

function when(iso: string) {
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return "";
  return d.toLocaleString("en-US", {
    timeZone: "America/New_York",
    month: "short",
    day: "numeric",
    hour: "numeric",
    minute: "2-digit",
  });
}

function sideLabel(side: Trade["side"]) {
  switch (side) {
    case "buy":
      return "Buy";
    case "sell":
      return "Sell";
    case "import":
      return "Lot";
    case "remove":
      return "Removed";
    case "cash":
      return "Cash";
  }
}

export function AppShell() {
  const [tab, setTab] = useState<Tab>("book");
  const [book, setBook] = useState<Book | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [signedOut, setSignedOut] = useState(false);
  const [selected, setSelected] = useState<string | null>(null);
  const [tradeTicker, setTradeTicker] = useState("");
  const [tradeQty, setTradeQty] = useState("");
  const [tradePrice, setTradePrice] = useState("");
  const [tradeSide, setTradeSide] = useState<"buy" | "sell">("buy");
  const [lotTicker, setLotTicker] = useState("");
  const [lotQty, setLotQty] = useState("");
  const [lotAvg, setLotAvg] = useState("");
  const [cashInput, setCashInput] = useState("");
  const [watchTicker, setWatchTicker] = useState("");

  const apply = useCallback((next: Book) => {
    setBook((prev) => ({
      ...next,
      viewer: next.viewer ?? prev?.viewer ?? { name: "", email: "", simulated: false },
    }));
    setError(null);
    setCashInput(next.cash.toFixed(2));
  }, []);

  const load = useCallback(async () => {
    const res = await fetch("/api/book", { cache: "no-store" });
    if (res.status === 401) {
      setSignedOut(true);
      return;
    }
    if (!res.ok) {
      setError("Could not load the book.");
      return;
    }
    apply((await res.json()) as Book);
  }, [apply]);

  useEffect(() => {
    let cancelled = false;
    fetch("/api/book", { cache: "no-store" })
      .then(async (res) => {
        if (cancelled) return;
        if (res.status === 401) {
          setSignedOut(true);
          return;
        }
        if (!res.ok) {
          setError("Could not load the book.");
          return;
        }
        apply((await res.json()) as Book);
      })
      .catch(() => {
        if (!cancelled) setError("Could not load the book.");
      });
    return () => {
      cancelled = true;
    };
  }, [apply]);

  async function mutate(url: string, init: RequestInit) {
    setBusy(true);
    setError(null);
    try {
      const res = await fetch(url, {
        ...init,
        headers: { "content-type": "application/json", ...(init.headers ?? {}) },
      });
      const data = (await res.json().catch(() => ({}))) as Book & { error?: string };
      if (res.status === 401) {
        setSignedOut(true);
        return;
      }
      if (!res.ok) {
        setError(data.error || "That change did not save.");
        return;
      }
      apply(data);
    } catch {
      setError("Network error.");
    } finally {
      setBusy(false);
    }
  }

  function openTrade(ticker: string, last: number | null) {
    setTradeTicker(ticker);
    setTradePrice(last != null ? last.toFixed(2) : "");
    setTab("trade");
  }

  if (signedOut) {
    return (
      <main className="mx-auto flex min-h-dvh max-w-lg flex-col justify-center px-6">
        <p className="text-sm tracking-[0.18em] text-[var(--gold)] uppercase">Stock Book</p>
        <h1 className="mt-3 text-3xl font-semibold">Sign in to open the book</h1>
        <p className="mt-3 text-[var(--muted)]">
          This is a private ledger. Publish it as private or team, then open it while signed in to
          Cursor.
        </p>
      </main>
    );
  }

  if (!book) {
    return (
      <main className="mx-auto flex min-h-dvh max-w-lg flex-col justify-center px-6">
        <p className="text-sm tracking-[0.18em] text-[var(--gold)] uppercase">Stock Book</p>
        <p className="mt-3 text-[var(--muted)]">Loading holdings…</p>
        {error ? <p className="mt-4 text-[var(--down)]">{error}</p> : null}
      </main>
    );
  }

  return (
    <div className="mx-auto flex min-h-dvh max-w-lg flex-col">
      <header className="px-5 pt-6 pb-2">
        <div className="flex items-baseline justify-between gap-3">
          <p className="text-xs tracking-[0.2em] text-[var(--gold)] uppercase">Stock Book</p>
          <button
            type="button"
            onClick={() => void load()}
            className="text-xs text-[var(--muted)]"
          >
            Refresh
          </button>
        </div>
        <h1 className="mt-4 text-sm text-[var(--muted)]">Net liquidation</h1>
        <p className="num mt-1 text-4xl font-medium tracking-tight">{usd.format(book.nlv)}</p>
        <div className="mt-3 grid grid-cols-3 gap-2 text-sm">
          <Stat label="Day" value={signed.format(book.dayPnl)} className={tone(book.dayPnl)} />
          <Stat label="Open P/L" value={signed.format(book.openPnl)} className={tone(book.openPnl)} />
          <Stat label="Cash" value={usd.format(book.cash)} />
        </div>
        <p className="mt-3 text-xs text-[var(--muted)]">
          {book.quotesSource === "none"
            ? "Add a holding or watch ticker to load last prices"
            : book.quotesLive
              ? "Live last prices · Yahoo Finance"
              : book.quotesSource === "yahoo"
                ? "Mixed live and sample last prices · Yahoo Finance"
                : "Sample last prices · Yahoo unreachable from this host"}
          {book.viewer.simulated ? " · Simulated viewer on this preview" : ""}
        </p>
      </header>

      {book.sampleData ? (
        <div className="mx-5 mt-3 rounded-lg border border-[var(--line)] bg-[var(--bg-2)] px-4 py-3 text-sm">
          <p className="font-medium">Sample starter book</p>
          <p className="mt-1 text-[var(--muted)]">
            AAPL, MSFT, NVDA and $10,000 cash so the screen is not empty. Import your lots or start
            empty — this is not your broker.
          </p>
          <div className="mt-3 flex gap-2">
            <button
              type="button"
              disabled={busy}
              onClick={() =>
                void mutate("/api/book", {
                  method: "POST",
                  body: JSON.stringify({ action: "reset", mode: "empty" }),
                })
              }
              className="rounded-md bg-[var(--bg-3)] px-3 py-2"
            >
              Start empty
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() =>
                void mutate("/api/book", {
                  method: "POST",
                  body: JSON.stringify({ action: "reset", mode: "sample" }),
                })
              }
              className="rounded-md px-3 py-2 text-[var(--muted)]"
            >
              Reload sample
            </button>
          </div>
        </div>
      ) : null}

      {error ? (
        <p className="mx-5 mt-3 rounded-md border border-[var(--danger)]/40 bg-[var(--bg-2)] px-3 py-2 text-sm text-[var(--down)]">
          {error}
        </p>
      ) : null}

      <main className="flex-1 px-5 pb-28 pt-4">
        {tab === "book" ? (
          <section>
            {book.positions.length === 0 ? (
              <Empty
                title="No holdings yet"
                body="Import a lot you already own, or record a buy. Cash is separate so you can match Webull."
                action="Trade / import"
                onAction={() => setTab("trade")}
              />
            ) : (
              <ul className="divide-y divide-[var(--line)]">
                {book.positions.map((p) => (
                  <li key={p.ticker}>
                    <button
                      type="button"
                      onClick={() => setSelected(selected === p.ticker ? null : p.ticker)}
                      className="flex w-full items-start justify-between gap-3 py-3.5 text-left"
                    >
                      <div>
                        <p className="text-base font-medium tracking-wide">{p.ticker}</p>
                        <p className="mt-0.5 text-xs text-[var(--muted)]">
                          {qtyFmt.format(p.quantity)} sh · avg {usd.format(p.avgCost)}
                        </p>
                      </div>
                      <div className="text-right">
                        <p className="num text-base">{usd.format(p.marketValue)}</p>
                        <p className={`num mt-0.5 text-xs ${tone(p.pnl)}`}>
                          {signed.format(p.pnl)} · {pct(p.pnlPct)}
                        </p>
                      </div>
                    </button>
                    {selected === p.ticker ? (
                      <div className="mb-3 rounded-lg bg-[var(--bg-2)] px-3 py-3 text-sm">
                        <p className="text-[var(--muted)]">{p.name}</p>
                        <p className="mt-2">
                          Last {p.last != null ? usd.format(p.last) : "—"} · day{" "}
                          <span className={tone(p.dayPnl)}>{signed.format(p.dayPnl)}</span>
                        </p>
                        {p.notes ? <p className="mt-2 text-[var(--muted)]">{p.notes}</p> : null}
                        <div className="mt-3 flex flex-wrap gap-2">
                          <button
                            type="button"
                            className="rounded-md bg-[var(--bg-3)] px-3 py-2"
                            onClick={() => openTrade(p.ticker, p.last)}
                          >
                            Trade
                          </button>
                          <button
                            type="button"
                            className="rounded-md px-3 py-2 text-[var(--down)]"
                            disabled={busy}
                            onClick={() =>
                              void mutate(`/api/holdings?ticker=${encodeURIComponent(p.ticker)}`, {
                                method: "DELETE",
                              })
                            }
                          >
                            Remove lot
                          </button>
                        </div>
                      </div>
                    ) : null}
                  </li>
                ))}
              </ul>
            )}
            <p className="mt-6 text-xs leading-5 text-[var(--muted)]">
              Tracking tool only. Not investment advice, not a broker, and not connected to Webull.
              Equity {usd.format(book.equity)} + cash {usd.format(book.cash)}.
            </p>
          </section>
        ) : null}

        {tab === "trade" ? (
          <section className="space-y-8">
            <form
              className="space-y-3"
              onSubmit={(e) => {
                e.preventDefault();
                void mutate("/api/trades", {
                  method: "POST",
                  body: JSON.stringify({
                    side: tradeSide,
                    ticker: tradeTicker,
                    quantity: Number(tradeQty),
                    price: Number(tradePrice),
                  }),
                });
              }}
            >
              <h2 className="text-sm tracking-wide text-[var(--muted)] uppercase">Record a fill</h2>
              <p className="text-sm text-[var(--muted)]">
                Buys spend cash. Sells add cash and keep average cost on what remains.
              </p>
              <div className="flex gap-2">
                <Toggle
                  active={tradeSide === "buy"}
                  onClick={() => setTradeSide("buy")}
                  label="Buy"
                />
                <Toggle
                  active={tradeSide === "sell"}
                  onClick={() => setTradeSide("sell")}
                  label="Sell"
                />
              </div>
              <Field label="Ticker" value={tradeTicker} onChange={setTradeTicker} placeholder="SMCI" />
              <div className="grid grid-cols-2 gap-3">
                <Field label="Shares" value={tradeQty} onChange={setTradeQty} placeholder="100" inputMode="decimal" />
                <Field label="Price" value={tradePrice} onChange={setTradePrice} placeholder="33.40" inputMode="decimal" />
              </div>
              <Submit busy={busy} label={tradeSide === "buy" ? "Buy" : "Sell"} />
            </form>

            <form
              className="space-y-3 border-t border-[var(--line)] pt-8"
              onSubmit={(e) => {
                e.preventDefault();
                void mutate("/api/holdings", {
                  method: "POST",
                  body: JSON.stringify({
                    ticker: lotTicker,
                    quantity: Number(lotQty),
                    avgCost: Number(lotAvg),
                    notes: "Imported lot",
                  }),
                });
              }}
            >
              <h2 className="text-sm tracking-wide text-[var(--muted)] uppercase">Import a lot</h2>
              <p className="text-sm text-[var(--muted)]">
                Sets shares and average cost without moving cash. Use this to copy a Webull position.
              </p>
              <Field label="Ticker" value={lotTicker} onChange={setLotTicker} placeholder="AAPL" />
              <div className="grid grid-cols-2 gap-3">
                <Field label="Shares" value={lotQty} onChange={setLotQty} placeholder="12" inputMode="decimal" />
                <Field label="Avg cost" value={lotAvg} onChange={setLotAvg} placeholder="228.50" inputMode="decimal" />
              </div>
              <Submit busy={busy} label="Save lot" />
            </form>

            <form
              className="space-y-3 border-t border-[var(--line)] pt-8"
              onSubmit={(e) => {
                e.preventDefault();
                void mutate("/api/cash", {
                  method: "POST",
                  body: JSON.stringify({ cash: Number(cashInput), notes: "Cash set to match broker" }),
                });
              }}
            >
              <h2 className="text-sm tracking-wide text-[var(--muted)] uppercase">Cash</h2>
              <p className="text-sm text-[var(--muted)]">
                Set this to the cash line on your broker. It is not a wire.
              </p>
              <Field label="Cash balance" value={cashInput} onChange={setCashInput} inputMode="decimal" />
              <Submit busy={busy} label="Set cash" />
            </form>
          </section>
        ) : null}

        {tab === "hub" ? (
          <HubPanel
            busy={busy}
            onTrade={openTrade}
            onWatch={(ticker) =>
              void mutate("/api/watchlist", {
                method: "POST",
                body: JSON.stringify({ ticker }),
              })
            }
          />
        ) : null}

        {tab === "watch" ? (
          <section>
            <form
              className="mb-4 flex gap-2"
              onSubmit={(e) => {
                e.preventDefault();
                void mutate("/api/watchlist", {
                  method: "POST",
                  body: JSON.stringify({ ticker: watchTicker }),
                }).then(() => setWatchTicker(""));
              }}
            >
              <input
                value={watchTicker}
                onChange={(e) => setWatchTicker(e.target.value)}
                placeholder="Add ticker"
                className="h-11 flex-1 rounded-md border border-[var(--line)] bg-[var(--bg-2)] px-3 outline-none"
                aria-label="Watchlist ticker"
              />
              <button
                type="submit"
                disabled={busy}
                className="h-11 rounded-md bg-[var(--gold)] px-4 text-[var(--bg)]"
              >
                Add
              </button>
            </form>
            {book.watchlist.length === 0 ? (
              <Empty
                title="Watchlist is empty"
                body="Add names you are screening. Tap a row to open a trade ticket with the last price."
              />
            ) : (
              <ul className="divide-y divide-[var(--line)]">
                {book.watchlist.map((w) => (
                  <li key={w.ticker} className="flex items-center justify-between gap-3 py-3.5">
                    <button
                      type="button"
                      className="flex-1 text-left"
                      onClick={() => openTrade(w.ticker, w.last)}
                    >
                      <p className="font-medium">{w.ticker}</p>
                      <p className="text-xs text-[var(--muted)]">{w.name}</p>
                    </button>
                    <div className="text-right">
                      <p className="num">{w.last != null ? usd.format(w.last) : "—"}</p>
                      <p className={`num text-xs ${tone(w.change ?? 0)}`}>
                        {w.changePct != null ? pct(w.changePct) : ""}
                      </p>
                    </div>
                    <button
                      type="button"
                      className="text-xs text-[var(--muted)]"
                      onClick={() =>
                        void mutate(`/api/watchlist?ticker=${encodeURIComponent(w.ticker)}`, {
                          method: "DELETE",
                        })
                      }
                    >
                      Remove
                    </button>
                  </li>
                ))}
              </ul>
            )}
          </section>
        ) : null}

        {tab === "activity" ? (
          <section>
            {book.trades.length === 0 ? (
              <Empty title="No activity" body="Fills, imported lots, and cash edits show up here." />
            ) : (
              <ul className="divide-y divide-[var(--line)]">
                {book.trades.map((t) => (
                  <li key={t.id} className="py-3.5">
                    <div className="flex items-baseline justify-between gap-3">
                      <p className="font-medium">
                        {sideLabel(t.side)} {t.ticker}
                      </p>
                      <p className={`num text-sm ${tone(t.cashDelta)}`}>
                        {t.cashDelta !== 0 ? signed.format(t.cashDelta) : ""}
                      </p>
                    </div>
                    <p className="mt-1 text-xs text-[var(--muted)]">
                      {t.quantity > 0
                        ? `${qtyFmt.format(t.quantity)} @ ${usd.format(t.price)} · `
                        : ""}
                      {when(t.occurredAt)} ET
                      {t.notes ? ` · ${t.notes}` : ""}
                    </p>
                  </li>
                ))}
              </ul>
            )}
            <div className="mt-8 border-t border-[var(--line)] pt-6">
              <p className="text-sm text-[var(--muted)]">
                Clear holdings, the watchlist, activity, and cash. This does not touch your broker.
              </p>
              <button
                type="button"
                disabled={busy}
                className="mt-3 text-sm text-[var(--down)]"
                onClick={() => {
                  if (
                    window.confirm(
                      "Clear this book? Holdings, watchlist, activity, and cash will be removed.",
                    )
                  ) {
                    void mutate("/api/book", {
                      method: "POST",
                      body: JSON.stringify({ action: "reset", mode: "empty" }),
                    });
                  }
                }}
              >
                Clear book
              </button>
            </div>
          </section>
        ) : null}
      </main>

      <nav className="fixed inset-x-0 bottom-0 border-t border-[var(--line)] bg-[var(--bg)]/95 backdrop-blur">
        <div className="mx-auto grid max-w-lg grid-cols-5">
          <NavBtn label="Book" active={tab === "book"} onClick={() => setTab("book")} />
          <NavBtn label="Hub" active={tab === "hub"} onClick={() => setTab("hub")} />
          <NavBtn label="Trade" active={tab === "trade"} onClick={() => setTab("trade")} />
          <NavBtn label="Watch" active={tab === "watch"} onClick={() => setTab("watch")} />
          <NavBtn label="Log" active={tab === "activity"} onClick={() => setTab("activity")} />
        </div>
      </nav>
    </div>
  );
}

function Stat({
  label,
  value,
  className = "",
}: {
  label: string;
  value: string;
  className?: string;
}) {
  return (
    <div className="rounded-lg bg-[var(--bg-2)] px-3 py-2">
      <p className="text-[11px] uppercase tracking-wide text-[var(--muted)]">{label}</p>
      <p className={`num mt-1 text-sm ${className}`}>{value}</p>
    </div>
  );
}

function Empty({
  title,
  body,
  action,
  onAction,
}: {
  title: string;
  body: string;
  action?: string;
  onAction?: () => void;
}) {
  return (
    <div className="rounded-lg border border-dashed border-[var(--line)] px-4 py-8">
      <p className="font-medium">{title}</p>
      <p className="mt-2 text-sm text-[var(--muted)]">{body}</p>
      {action && onAction ? (
        <button type="button" onClick={onAction} className="mt-4 text-sm text-[var(--gold)]">
          {action}
        </button>
      ) : null}
    </div>
  );
}

function Field({
  label,
  value,
  onChange,
  placeholder,
  inputMode,
}: {
  label: string;
  value: string;
  onChange: (v: string) => void;
  placeholder?: string;
  inputMode?: "decimal" | "text";
}) {
  return (
    <label className="block">
      <span className="text-xs uppercase tracking-wide text-[var(--muted)]">{label}</span>
      <input
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder={placeholder}
        inputMode={inputMode}
        className="mt-1 h-11 w-full rounded-md border border-[var(--line)] bg-[var(--bg-2)] px-3 outline-none"
      />
    </label>
  );
}

function Toggle({
  active,
  onClick,
  label,
}: {
  active: boolean;
  onClick: () => void;
  label: string;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={`h-11 flex-1 rounded-md ${
        active ? "bg-[var(--gold)] text-[var(--bg)]" : "bg-[var(--bg-2)] text-[var(--muted)]"
      }`}
    >
      {label}
    </button>
  );
}

function Submit({ busy, label }: { busy: boolean; label: string }) {
  return (
    <button
      type="submit"
      disabled={busy}
      className="h-11 w-full rounded-md bg-[var(--gold)] text-[var(--bg)] disabled:opacity-50"
    >
      {busy ? "Saving…" : label}
    </button>
  );
}

function NavBtn({
  label,
  active,
  onClick,
}: {
  label: string;
  active: boolean;
  onClick: () => void;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={`h-14 text-sm ${active ? "text-[var(--text)]" : "text-[var(--muted)]"}`}
    >
      {label}
    </button>
  );
}
