import { handleStripeWebhook } from "@/lib/webhook";

export const dynamic = "force-dynamic";

export async function POST(request: Request) {
  const raw = await request.text();
  const signature = request.headers.get("stripe-signature");
  const result = await handleStripeWebhook(raw, signature);
  if (!result.ok) {
    return Response.json({ error: result.error }, { status: result.status });
  }
  return Response.json({ received: true });
}
