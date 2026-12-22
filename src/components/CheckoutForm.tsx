"use client";

import { useState } from "react";
import type { CatalogItem } from "@/lib/catalog";
import { formatUsd } from "@/lib/catalog";

type Props = {
  service: CatalogItem;
  sample: boolean;
};

export function CheckoutForm({ service, sample }: Props) {
  const [error, setError] = useState("");
  const [pending, setPending] = useState(false);
  const invoice = service.slug === "invoice";

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setPending(true);
    const form = new FormData(event.currentTarget);
    const payload = Object.fromEntries(form.entries());
    try {
      const response = await fetch("/api/checkout", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = (await response.json()) as { url?: string; error?: string };
      if (!response.ok || !data.url) {
        setError(data.error || "Could not start checkout.");
        setPending(false);
        return;
      }
      window.location.href = data.url;
    } catch {
      setError("Network error. Try again.");
      setPending(false);
    }
  }

  return (
    <form onSubmit={onSubmit} className="grid gap-4">
      <input type="hidden" name="service" value={service.slug} />
      {sample ? (
        <p className="rounded-md border border-line bg-paper-2 px-3 py-2 text-sm text-muted">
          Sample mode. Stripe is not connected yet, so this records a practice booking and does
          not charge a card.
        </p>
      ) : null}
      <div className="grid gap-4 sm:grid-cols-2">
        <div className="field">
          <label htmlFor="clientName">Your name</label>
          <input id="clientName" name="clientName" autoComplete="name" required />
        </div>
        <div className="field">
          <label htmlFor="email">Email</label>
          <input id="email" name="email" type="email" autoComplete="email" required />
        </div>
        <div className="field">
          <label htmlFor="phone">Phone{invoice ? " (optional)" : ""}</label>
          <input id="phone" name="phone" type="tel" autoComplete="tel" required={!invoice} />
        </div>
        <div className="field">
          <label htmlFor="zip">Zip{invoice ? " (optional)" : ""}</label>
          <input id="zip" name="zip" inputMode="numeric" maxLength={5} required={!invoice} />
        </div>
      </div>
      {invoice ? (
        <div className="field">
          <label htmlFor="amountDollars">Amount (USD)</label>
          <input
            id="amountDollars"
            name="amountDollars"
            inputMode="decimal"
            placeholder="325.00"
            required
          />
        </div>
      ) : (
        <div className="grid gap-4 sm:grid-cols-2">
          <div className="field">
            <label htmlFor="petName">Pet</label>
            <input id="petName" name="petName" required />
          </div>
          <div className="field">
            <label htmlFor="species">Species</label>
            <select id="species" name="species" defaultValue="dog" required>
              <option value="dog">Dog</option>
              <option value="cat">Cat</option>
            </select>
          </div>
          <div className="field sm:col-span-2">
            <label htmlFor="preferredDate">Preferred date</label>
            <input id="preferredDate" name="preferredDate" type="date" />
          </div>
        </div>
      )}
      <div className="field">
        <label htmlFor="notes">{invoice ? "Memo" : "What should Dr. Kim know?"}</label>
        <textarea id="notes" name="notes" rows={4} maxLength={800} />
      </div>
      {error ? (
        <p className="text-sm font-medium text-clay" role="alert">
          {error}
        </p>
      ) : null}
      <button className="btn btn-primary w-full sm:w-auto" type="submit" disabled={pending}>
        {pending
          ? "Starting checkout…"
          : invoice
            ? "Pay now"
            : `Pay ${formatUsd(service.priceCents ?? 0)}`}
      </button>
    </form>
  );
}
