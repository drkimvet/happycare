import Link from "next/link";
import { formatUsd, getService } from "@/lib/catalog";
import { sql } from "@/lib/db";
import { getDestination } from "@/lib/destinations";

export const dynamic = "force-dynamic";

type Booking = {
  id: string;
  service: string;
  status: string;
  amount_cents: number;
  client_name: string;
  pet_name: string | null;
  destination: string | null;
  packet_token: string | null;
};

async function loadBooking(
  sessionId: string | undefined,
  sampleId: string | undefined,
  token: string | undefined,
) {
  if (sessionId) {
    const rows = await sql<Booking>(
      `select id, service, status, amount_cents, client_name, pet_name, destination, packet_token
         from bookings where stripe_session_id = $1 limit 1`,
      [sessionId],
    );
    return rows[0] ?? null;
  }
  if (sampleId && token) {
    const rows = await sql<Booking>(
      `select id, service, status, amount_cents, client_name, pet_name, destination, packet_token
         from bookings where id = $1 and packet_token = $2 limit 1`,
      [sampleId, token],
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
    typeof query.t === "string" ? query.t : undefined,
  );
  const usda = booking?.service === "usda-certificate";

  return (
    <main className="mx-auto w-full max-w-xl px-5 py-16">
      <h1 className="text-4xl">{sample ? "Booking saved" : "Request received"}</h1>
      <p className="mt-4 leading-7 text-muted">
        {sample
          ? "No card was charged. Dr. Kim has the intake and files the certificate in VEHCS from the worksheet."
          : "If the payment completed, Dr. Kim confirms by email and files in VEHCS from what you entered. If she cannot take the slot, the charge is refunded in full."}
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
      <div className="mt-8 flex flex-wrap gap-3">
        {usda && booking?.id && booking.packet_token ? (
          <Link
            className="btn btn-primary"
            href={`/packet/${booking.id}?t=${booking.packet_token}`}
          >
            Open VEHCS worksheet
          </Link>
        ) : null}
        <Link className="btn btn-ghost" href="/">
          Back to Happy Care
        </Link>
      </div>
    </main>
  );
}
