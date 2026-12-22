import Stripe from "stripe";
import { sql } from "./db";

export async function handleStripeWebhook(rawBody: string, signature: string | null): Promise<
  { ok: true } | { ok: false; error: string; status: number }
> {
  const key = process.env.STRIPE_SECRET_KEY?.trim() ?? "";
  const secret = process.env.STRIPE_WEBHOOK_SECRET?.trim() ?? "";
  if (!key || !secret) {
    return { ok: false, error: "Webhook is not configured.", status: 503 };
  }
  if (!signature) {
    return { ok: false, error: "Missing Stripe signature.", status: 400 };
  }

  const stripe = new Stripe(key);
  let event: Stripe.Event;
  try {
    event = stripe.webhooks.constructEvent(rawBody, signature, secret);
  } catch {
    return { ok: false, error: "Invalid Stripe signature.", status: 400 };
  }

  if (event.type === "checkout.session.completed") {
    const session = event.data.object as Stripe.Checkout.Session;
    if (session.payment_status !== "paid" && session.payment_status !== "no_payment_required") {
      return { ok: true };
    }
    await sql(
      `update bookings
          set status = 'paid', paid_at = coalesce(paid_at, now())
        where stripe_session_id = $1 and status <> 'paid'`,
      [session.id],
    );
  }

  return { ok: true };
}
