"use client";

import { useCallback, useEffect, useState } from "react";

type HubRow = {
  ticker: string;
  name: string;
  session: "BMO" | "AMC" | "TBC";
  signal: "UP" | "DOWN" | "FLAT";
  confidence: number;
  impliedPct: number | null;
  bandLow: number | null;
  bandHigh: number | null;
  last: number | null;
  alloc: number;
  primary: boolean;
};

type HubDay = {
  date: string;
  label: string;
  asOf: string;
  source: "nasdaq" | "overlay";
  ciLevel: number;
  rows: HubRow[];
};

const usd = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 2,
});

function signedPct(n: number) {
  const sign = n > 0 ? "+" : "";
  return `${sign}${n.toFixed(1)}%`;
}

function signalClass(signal: HubRow["signal"]) {
  if (signal === "UP") return "up";
  if (signal === "DOWN") return "down";
  return "text-[var(--muted)]";
}

function sessionLabel(session: HubRow["session"]) {
  if (session === "BMO") return "Before Open";
  if (session === "AMC") return "After Close";
  return "Time TBD";
}

export function HubPanel({
  busy,
  onTrade,
  onWatch,
}: {
  busy: boolean;
  onTrade: (ticker: string, last: number | null) => void;
  onWatch: (ticker: string) => void;
}) {
  const [day, setDay] = useState<HubDay | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [open, setOpen] = useState<string | null>(null);
  const [watched, setWatched] = useState<Record<string, true>>({});

  const load = useCallback(async (date?: string) => {
    const query = date ? `?date=${encodeURIComponent(date)}` : "";
    const res = await fetch(`/api/hub${query}`, { cache: "no-store" });
    if (!res.ok) {
      setError("Could not load Hub signals.");
      return;
    }
    setDay((await res.json()) as HubDay);
    setError(null);
  }, []);

  useEffect(() => {
    let cancelled = false;
    fetch("/api/hub", { cache: "no-store" })
      .then(async (res) => {
        if (cancelled) return;
        if (!res.ok) {
          setError("Could not load Hub signals.");
          return;
        }
        setDay((await res.json()) as HubDay);
      })
      .catch(() => {
        if (!cancelled) setError("Could not load Hub signals.");
      });
    return () => {
      cancelled = true;
    };
  }, []);

  if (!day && !error) {
    return <p className="text-sm text-[var(--muted)]">Loading Hub…</p>;
  }

  const primary = day?.rows.filter((row) => row.primary) ?? [];
  const extra = day?.rows.filter((row) => !row.primary) ?? [];
  const groups = ["BMO", "AMC", "TBC"] as const;

  return (
    <section>
      <div className="flex items-baseline justify-between gap-3">
        <div>
          <h2 className="text-sm tracking-wide text-[var(--muted)] uppercase">Earnings Hub</h2>
          <p className="mt-1 text-lg font-medium">{day?.label ?? "—"}</p>
        </div>
        {day ? (
          <button
            type="button"
            className="text-xs text-[var(--muted)]"
            onClick={() => void load(day.date)}
          >
            Refresh
          </button>
        ) : null}
      </div>
      <p className="mt-2 text-xs text-[var(--muted)]">
        Signal · confidence · 95% CI / implied range. Skip FLAT and under 55%. Research, not a ticket.
      </p>
      {error ? <p className="mt-3 text-sm text-[var(--down)]">{error}</p> : null}

      {groups.map((session) => {
        const rows = primary.filter((row) => row.session === session);
        if (rows.length === 0) return null;
        return (
          <div key={session} className="mt-5">
            <p className="text-xs uppercase tracking-wide text-[var(--gold)]">
              {sessionLabel(session)}
            </p>
            <ul className="mt-1 divide-y divide-[var(--line)]">
              {rows.map((row) => (
                <HubRowItem
                  key={row.ticker}
                  row={row}
                  open={open === row.ticker}
                  busy={busy}
                  watching={Boolean(watched[row.ticker])}
                  onToggle={() => setOpen(open === row.ticker ? null : row.ticker)}
                  onTrade={onTrade}
                  onWatch={(ticker) => {
                    setWatched((prev) => ({ ...prev, [ticker]: true }));
                    onWatch(ticker);
                  }}
                />
              ))}
            </ul>
          </div>
        );
      })}

      {extra.length > 0 ? (
        <details className="mt-6">
          <summary className="cursor-pointer text-sm text-[var(--muted)]">
            Also on the calendar ({extra.length})
          </summary>
          <ul className="mt-2 divide-y divide-[var(--line)]">
            {extra.map((row) => (
              <HubRowItem
                key={row.ticker}
                row={row}
                open={open === row.ticker}
                busy={busy}
                watching={Boolean(watched[row.ticker])}
                onToggle={() => setOpen(open === row.ticker ? null : row.ticker)}
                onTrade={onTrade}
                onWatch={(ticker) => {
                  setWatched((prev) => ({ ...prev, [ticker]: true }));
                  onWatch(ticker);
                }}
              />
            ))}
          </ul>
        </details>
      ) : null}

      <p className="mt-6 text-xs leading-5 text-[var(--muted)]">
        Confidence is a directional score from Street mix and target vs last, not a win rate.
        Range is the options implied move (ATM straddle, ~1σ). CI is the 95% band (~±1.96σ)
        around that lean. Alloc is a relative size among names with confidence ≥ 55%. Not investment advice.
        As of {day?.asOf ?? "—"}.
      </p>
    </section>
  );
}

function HubRowItem({
  row,
  open,
  busy,
  watching,
  onToggle,
  onTrade,
  onWatch,
}: {
  row: HubRow;
  open: boolean;
  busy: boolean;
  watching: boolean;
  onToggle: () => void;
  onTrade: (ticker: string, last: number | null) => void;
  onWatch: (ticker: string) => void;
}) {
  const range = row.impliedPct != null ? `rng ±${row.impliedPct.toFixed(1)}%` : "rng —";
  const ci =
    row.bandLow != null && row.bandHigh != null
      ? `CI ${signedPct(row.bandLow)} / ${signedPct(row.bandHigh)}`
      : "CI —";

  return (
    <li>
      <button
        type="button"
        onClick={onToggle}
        className="flex w-full items-baseline justify-between gap-3 py-3 text-left"
      >
        <div className="min-w-0">
          <p className="font-medium tracking-wide">{row.ticker}</p>
          <p className="mt-0.5 truncate text-xs text-[var(--muted)]">{row.name}</p>
        </div>
        <div className="text-right">
          <p className={`text-sm font-medium ${signalClass(row.signal)}`}>
            {row.signal} {row.confidence}%
          </p>
          <p className="num mt-0.5 text-xs text-[var(--muted)]">
            {ci} · {range}
          </p>
        </div>
      </button>
      {open ? (
        <div className="mb-3 rounded-lg bg-[var(--bg-2)] px-3 py-3 text-sm">
          <p className="text-[var(--muted)]">
            Last {row.last != null ? usd.format(row.last) : "—"}
            {row.alloc > 0 ? ` · Alloc ${row.alloc}` : " · Skip size"}
            {` · ${sessionLabel(row.session)}`}
          </p>
          <div className="mt-3 flex flex-wrap gap-2">
            <button
              type="button"
              className="rounded-md bg-[var(--bg-3)] px-3 py-2"
              onClick={() => onTrade(row.ticker, row.last)}
            >
              Trade
            </button>
            <button
              type="button"
              className="rounded-md px-3 py-2 text-[var(--muted)]"
              disabled={busy || watching}
              onClick={() => onWatch(row.ticker)}
            >
              {watching ? "Watching" : "Watch"}
            </button>
          </div>
        </div>
      ) : null}
    </li>
  );
}
