import Link from "next/link";
import Stripe from "stripe";
import { formatUsd, getService } from "@/lib/catalog";
import { sql } from "@/lib/db";
import { getDestination } from "@/lib/destinations";

export const dynamic = "force-dynamic";

type Booking = {
  service: string;
  status: string;
  amount_cents: number;
  client_name: string;
  pet_name: string | null;
  destination: string | null;
};

async function loadBooking(sessionId: string | undefined, sampleId: string | undefined) {
  if (sessionId) {
    const rows = await sql<Booking>(
      "select service, status, amount_cents, client_name, pet_name, destination from bookings where stripe_session_id = $1 limit 1",
      [sessionId],
    );
    if (rows[0]) return rows[0];
    const key = process.env.STRIPE_SECRET_KEY?.trim() ?? "";
    if (!key) return null;
    try {
      const session = await new Stripe(key).checkout.sessions.retrieve(sessionId);
      if (session.payment_status === "paid") {
        return {
          service: String(session.metadata?.service ?? "visit"),
          status: "paid",
          amount_cents: session.amount_total ?? 0,
          client_name: session.customer_details?.name ?? "you",
          pet_name: session.metadata?.pet_name || null,
          destination: session.metadata?.destination || null,
        };
      }
    } catch {
      return null;
    }
  }
  if (sampleId) {
    const rows = await sql<Booking>(
      "select service, status, amount_cents, client_name, pet_name, destination from bookings where id = $1 limit 1",
      [sampleId],
    );
    return rows[0] ?? null;
  }
  return null;
}

export default async function ThanksPage({
  searchParams,
}: {
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>;
}) {
  const query = await searchParams;
  const sample = query.sample === "1";
  const booking = await loadBooking(
    typeof query.session_id === "string" ? query.session_id : undefined,
    typeof query.booking === "string" ? query.booking : undefined,
  );

  return (
    <main className="mx-auto w-full max-w-xl px-5 py-16">
      <h1 className="text-4xl">{sample ? "Sample request recorded" : "Request received"}</h1>
      <p className="mt-4 leading-7 text-muted">
        {sample
          ? "No card was charged. Connect Stripe in App Secrets to take live payments."
          : "If the payment completed, Dr. Kim will confirm the appointment by email. If she cannot take the slot, the charge is refunded in full."}
      </p>
      {booking ? (
        <p className="mt-6 rounded-md border border-line bg-card px-4 py-3 text-sm">
          {booking.client_name}
          {booking.pet_name ? ` · ${booking.pet_name}` : ""} ·{" "}
          {getService(booking.service)?.name ?? booking.service.replaceAll("-", " ")}
          {booking.destination
            ? ` · ${getDestination(booking.destination)?.name ?? booking.destination}`
            : ""}{" "}
          · {formatUsd(booking.amount_cents)}
        </p>
      ) : null}
      <Link className="btn btn-ghost mt-8 inline-flex" href="/">
        Back to Happy Care
      </Link>
    </main>
  );
}
