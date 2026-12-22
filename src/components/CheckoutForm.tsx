"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import type { CatalogItem } from "@/lib/catalog";
import { formatUsd } from "@/lib/catalog";
import { DESTINATIONS, getDestination } from "@/lib/destinations";
import { SEX_OPTIONS, sexLabel } from "@/lib/intake";

type Props = {
  service: CatalogItem;
  sample: boolean;
  initialDestination?: string;
};

export function CheckoutForm({ service, sample, initialDestination = "" }: Props) {
  const [error, setError] = useState("");
  const [pending, setPending] = useState(false);
  const [destination, setDestination] = useState(initialDestination);
  const invoice = service.slug === "invoice";
  const usda = service.slug === "usda-certificate";
  const visit = service.slug === "house-call" || usda;
  const dest = useMemo(() => getDestination(destination), [destination]);
  const chipRequired = Boolean(dest?.chipRequired);
  const titerAsked = dest?.titer === "yes";

  const payLabel = invoice
    ? "Pay now"
    : usda
      ? dest
        ? `Book ${dest.name} · ${formatUsd(dest.happyCareCents)}`
        : "Choose a destination"
      : `Book · ${formatUsd(service.priceCents ?? 0)}`;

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
          Sample mode. The booking is recorded. A card is not charged until Stripe is connected.
        </p>
      ) : null}
      {usda ? (
        <div className="field">
          <label htmlFor="destination">Destination</label>
          <select
            id="destination"
            name="destination"
            required
            value={destination}
            onChange={(event) => setDestination(event.target.value)}
          >
            <option value="">Choose the country</option>
            {DESTINATIONS.map((item) => (
              <option key={item.slug} value={item.slug}>
                {item.name} · {formatUsd(item.happyCareCents)}
              </option>
            ))}
          </select>
          {dest ? (
            <p className="text-sm leading-6 text-muted">
              {dest.name} · {formatUsd(dest.happyCareCents)}. {dest.clock}. {dest.vehcs}{" "}
              <Link className="text-ink underline" href={`/travel/${dest.slug}`}>
                Full USDA rules
              </Link>
            </p>
          ) : null}
        </div>
      ) : null}

      <fieldset className="grid gap-4">
        <legend className="text-sm font-semibold uppercase tracking-[0.12em] text-muted">
          Owner
        </legend>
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
        {visit ? (
          <div className="grid gap-4 sm:grid-cols-2">
            <div className="field sm:col-span-2">
              <label htmlFor="street">Street address</label>
              <input id="street" name="street" autoComplete="street-address" required />
            </div>
            <div className="field">
              <label htmlFor="city">City</label>
              <input id="city" name="city" autoComplete="address-level2" required />
            </div>
            <div className="field">
              <label htmlFor="state">State</label>
              <select id="state" name="state" defaultValue="NY" required>
                <option value="NY">New York</option>
                <option value="NJ">New Jersey</option>
              </select>
            </div>
          </div>
        ) : null}
      </fieldset>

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
        <fieldset className="grid gap-4">
          <legend className="text-sm font-semibold uppercase tracking-[0.12em] text-muted">
            Pet
          </legend>
          <div className="grid gap-4 sm:grid-cols-2">
            <div className="field">
              <label htmlFor="petName">Pet name</label>
              <input id="petName" name="petName" required />
            </div>
            <div className="field">
              <label htmlFor="species">Species</label>
              <select id="species" name="species" defaultValue="dog" required>
                <option value="dog">Dog</option>
                <option value="cat">Cat</option>
              </select>
            </div>
            {usda ? (
              <>
                <div className="field">
                  <label htmlFor="breed">Breed</label>
                  <input id="breed" name="breed" required />
                </div>
                <div className="field">
                  <label htmlFor="sex">Sex</label>
                  <select id="sex" name="sex" defaultValue="" required>
                    <option value="" disabled>
                      Choose
                    </option>
                    {SEX_OPTIONS.map((value) => (
                      <option key={value} value={value}>
                        {sexLabel(value)}
                      </option>
                    ))}
                  </select>
                </div>
                <div className="field">
                  <label htmlFor="dateOfBirth">Date of birth</label>
                  <input id="dateOfBirth" name="dateOfBirth" type="date" required />
                </div>
                <div className="field">
                  <label htmlFor="color">Color and markings</label>
                  <input id="color" name="color" required />
                </div>
                <div className="field sm:col-span-2">
                  <label htmlFor="microchip">
                    Microchip{chipRequired ? "" : " (optional)"}
                  </label>
                  <input
                    id="microchip"
                    name="microchip"
                    required={chipRequired}
                    autoCapitalize="characters"
                    placeholder="ISO 15-digit"
                  />
                </div>
              </>
            ) : null}
          </div>
        </fieldset>
      )}

      {usda ? (
        <fieldset className="grid gap-4">
          <legend className="text-sm font-semibold uppercase tracking-[0.12em] text-muted">
            Vaccines and travel
          </legend>
          <div className="grid gap-4 sm:grid-cols-2">
            <div className="field">
              <label htmlFor="rabiesDate">Rabies vaccine date</label>
              <input id="rabiesDate" name="rabiesDate" type="date" required />
            </div>
            <div className="field">
              <label htmlFor="rabiesExpires">Rabies expiration</label>
              <input id="rabiesExpires" name="rabiesExpires" type="date" required />
            </div>
            <div className="field sm:col-span-2">
              <label htmlFor="rabiesProduct">Rabies product</label>
              <input
                id="rabiesProduct"
                name="rabiesProduct"
                placeholder="Nobivac 1 or 3 — not Nobivac NXT for EU"
                required
              />
            </div>
            <div className="field">
              <label htmlFor="travelDate">Travel date</label>
              <input id="travelDate" name="travelDate" type="date" required />
            </div>
            <div className="field">
              <label htmlFor="preferredDate">Preferred exam date</label>
              <input id="preferredDate" name="preferredDate" type="date" />
            </div>
            {titerAsked ? (
              <>
                <div className="field">
                  <label htmlFor="titerDate">FAVN draw date (if done)</label>
                  <input id="titerDate" name="titerDate" type="date" />
                </div>
                <div className="field">
                  <label htmlFor="titerLab">FAVN lab</label>
                  <input id="titerLab" name="titerLab" placeholder="Kansas State or DOD" />
                </div>
                <div className="field sm:col-span-2">
                  <label htmlFor="titerResult">FAVN result (IU/ml)</label>
                  <input id="titerResult" name="titerResult" placeholder="≥ 0.5" />
                </div>
              </>
            ) : null}
            <div className="field sm:col-span-2">
              <label htmlFor="consignee">Address at destination (optional)</label>
              <input id="consignee" name="consignee" placeholder="Name, city, country" />
            </div>
          </div>
        </fieldset>
      ) : invoice ? null : (
        <div className="field">
          <label htmlFor="preferredDate">Preferred date</label>
          <input id="preferredDate" name="preferredDate" type="date" />
        </div>
      )}

      <div className="field">
        <label htmlFor="notes">{invoice ? "Memo" : "Anything else"}</label>
        <textarea id="notes" name="notes" rows={3} maxLength={800} />
      </div>
      {error ? (
        <p className="text-sm font-medium text-clay" role="alert">
          {error}
        </p>
      ) : null}
      <button
        className="btn btn-primary w-full sm:w-auto"
        type="submit"
        disabled={pending || (usda && !dest)}
      >
        {pending ? "Saving booking…" : payLabel}
      </button>
    </form>
  );
}
