import { createHash, randomUUID } from "node:crypto";
import Stripe from "stripe";
import { validateBooking, type BookingInput } from "./booking";
import { stripeConfigured } from "./catalog";
import { sql } from "./db";
import { getDestination } from "./destinations";
import { serializeIntake } from "./intake";

const HOURLY_EMAIL = 8;
const HOURLY_IP = 8;
const HOURLY_GLOBAL = 40;

type BookingRow = { count: string | number };

function stripeClient(): Stripe | null {
  const key = process.env.STRIPE_SECRET_KEY?.trim() ?? "";
  if (!key) return null;
  return new Stripe(key);
}

export function hashClientAddress(request: Request): string {
  const forwarded = request.headers.get("x-forwarded-for") ?? "";
  const ip = forwarded.split(",")[0]?.trim() || "local";
  return createHash("sha256").update(`happycare:${ip}`).digest("hex").slice(0, 32);
}

export async function createCheckout(
  input: BookingInput,
  origin: string,
  ipHash = "local",
): Promise<{ ok: true; url: string; sample: boolean } | { ok: false; error: string; status: number }> {
  const parsed = validateBooking(input);
  if (!parsed.ok) return { ok: false, error: parsed.error, status: 400 };
  const booking = parsed.value;

  const [byEmail, byIp, global] = await Promise.all([
    sql<BookingRow>(
      "select count(*)::int as count from bookings where email = $1 and created_at > now() - interval '1 hour'",
      [booking.email],
    ),
    sql<BookingRow>(
      "select count(*)::int as count from bookings where ip_hash = $1 and created_at > now() - interval '1 hour'",
      [ipHash],
    ),
    sql<BookingRow>(
      "select count(*)::int as count from bookings where created_at > now() - interval '1 hour'",
    ),
  ]);
  if (Number(byEmail[0]?.count ?? 0) >= HOURLY_EMAIL) {
    return { ok: false, error: "Too many checkout attempts for this email. Try again in an hour.", status: 429 };
  }
  if (Number(byIp[0]?.count ?? 0) >= HOURLY_IP || Number(global[0]?.count ?? 0) >= HOURLY_GLOBAL) {
    return { ok: false, error: "Too many checkout attempts right now. Try again in an hour.", status: 429 };
  }

  const id = randomUUID();
  const packetToken = randomUUID();
  const destinationLabel = getDestination(booking.destination)?.name ?? "";
  const stripe = stripeClient();

  if (!stripe) {
    await sql(
      `insert into bookings (
        id, stripe_session_id, service, amount_cents, currency, status,
        client_name, email, phone, zip, pet_name, species, preferred_date, notes,
        destination, intake, packet_token, ip_hash
      ) values ($1,$2,$3,$4,'usd','sample',$5,$6,$7,$8,$9,$10,$11,$12,$13,$14,$15,$16)`,
      [
        id,
        `sample_${id}`,
        booking.service.slug,
        booking.amountCents,
        booking.clientName,
        booking.email,
        booking.phone || null,
        booking.zip || null,
        booking.petName || null,
        booking.species || null,
        booking.preferredDate || null,
        booking.notes || null,
        booking.destination || null,
        serializeIntake(booking.intake),
        packetToken,
        ipHash,
      ],
    );
    return {
      ok: true,
      url: `${origin}/thanks?sample=1&booking=${id}&t=${packetToken}`,
      sample: true,
    };
  }

  const session = await stripe.checkout.sessions.create({
    mode: "payment",
    customer_email: booking.email,
    success_url: `${origin}/thanks?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url:
      booking.service.slug === "invoice"
        ? `${origin}/pay`
        : booking.service.slug === "usda-certificate" && booking.destination
          ? `${origin}/book/${booking.service.slug}?to=${booking.destination}`
          : `${origin}/book/${booking.service.slug}`,
    metadata: {
      booking_id: id,
      service: booking.service.slug,
      destination: booking.destination.slice(0, 80),
    },
    line_items: [
      {
        quantity: 1,
        price_data: {
          currency: "usd",
          unit_amount: booking.amountCents,
          product_data: {
            name: destinationLabel
              ? `${booking.service.name} · ${destinationLabel}`
              : booking.service.name,
            description: booking.petName
              ? `${booking.petName} · ${booking.clientName}`
              : booking.clientName,
          },
        },
      },
    ],
  });

  if (!session.url || !session.id) {
    return { ok: false, error: "Stripe did not return a checkout URL.", status: 502 };
  }

  await sql(
    `insert into bookings (
      id, stripe_session_id, service, amount_cents, currency, status,
      client_name, email, phone, zip, pet_name, species, preferred_date, notes,
      destination, intake, packet_token, ip_hash
    ) values ($1,$2,$3,$4,'usd','pending',$5,$6,$7,$8,$9,$10,$11,$12,$13,$14,$15,$16)`,
    [
      id,
      session.id,
      booking.service.slug,
      booking.amountCents,
      booking.clientName,
      booking.email,
      booking.phone || null,
      booking.zip || null,
      booking.petName || null,
      booking.species || null,
      booking.preferredDate || null,
      booking.notes || null,
      booking.destination || null,
      serializeIntake(booking.intake),
      packetToken,
      ipHash,
    ],
  );

  return { ok: true, url: session.url, sample: false };
}

export { stripeConfigured };
