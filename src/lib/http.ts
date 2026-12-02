import { requireIdentity } from "../../cursor/identity";

export const noStore = { "cache-control": "private, no-store" };

export async function viewer(request: Request) {
  const identity = await requireIdentity(request);
  if (identity instanceof Response) return identity;
  return identity;
}

export function ownerKey(identity: { sub: string; stage: string }) {
  return `${identity.sub}:${identity.stage}`;
}

export function json(data: unknown, status = 200) {
  return Response.json(data, { status, headers: noStore });
}

export function bookJson(
  identity: { kind: string; name: string; email: string; simulated: boolean },
  book: object,
) {
  return json({
    viewer: {
      name: identity.name || (identity.kind === "key" ? "API key" : ""),
      email: identity.kind === "person" ? identity.email : "",
      simulated: identity.simulated === true,
    },
    ...book,
  });
}

export function fail(message: string, status = 400) {
  return json({ error: message }, status);
}

export function explain(error: unknown): Response {
  const code = error instanceof Error ? error.message : "unknown";
  const map: Record<string, [string, number]> = {
    invalid_ticker: ["Use a ticker like AAPL or BRK.B.", 400],
    invalid_lot: ["Quantity must be positive and average cost cannot be negative.", 400],
    invalid_trade: ["Quantity and price must be greater than zero.", 400],
    insufficient_cash: ["Not enough cash for this buy. Set cash or sell first.", 409],
    insufficient_shares: ["You do not hold that many shares.", 409],
    missing_position: ["That ticker is not in the book.", 404],
  };
  const mapped = map[code];
  if (mapped) return fail(mapped[0], mapped[1]);
  return fail("Could not complete that change.", 500);
}
