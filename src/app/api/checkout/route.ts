import { createCheckout, hashClientAddress } from "@/lib/checkout";
import { EMPTY_INTAKE } from "@/lib/intake";
import { checkoutOrigin } from "@/lib/origin";

export const dynamic = "force-dynamic";

export async function POST(request: Request) {
  const origin = checkoutOrigin(request);
  if (!origin) {
    return Response.json({ error: "Forbidden." }, { status: 403 });
  }
  const contentType = request.headers.get("content-type") ?? "";
  if (!contentType.includes("application/json")) {
    return Response.json({ error: "Send JSON." }, { status: 415 });
  }
  let body: unknown;
  try {
    body = await request.json();
  } catch {
    return Response.json({ error: "Invalid JSON." }, { status: 400 });
  }
  if (body == null || typeof body !== "object") {
    return Response.json({ error: "Invalid request." }, { status: 400 });
  }
  const input = body as Record<string, unknown>;
  const intake: Record<string, string> = {};
  for (const key of Object.keys(EMPTY_INTAKE)) {
    intake[key] = String(input[key] ?? "");
  }
  const result = await createCheckout(
    {
      service: String(input.service ?? ""),
      clientName: String(input.clientName ?? ""),
      email: String(input.email ?? ""),
      phone: String(input.phone ?? ""),
      zip: String(input.zip ?? ""),
      petName: String(input.petName ?? ""),
      species: String(input.species ?? ""),
      preferredDate: String(input.preferredDate ?? ""),
      notes: String(input.notes ?? ""),
      amountDollars: String(input.amountDollars ?? ""),
      destination: String(input.destination ?? ""),
      ...intake,
    },
    origin,
    hashClientAddress(request),
  );
  if (!result.ok) {
    return Response.json({ error: result.error }, { status: result.status });
  }
  return Response.json(
    { url: result.url, sample: result.sample },
    { headers: { "cache-control": "private, no-store" } },
  );
}
