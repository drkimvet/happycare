import { loadBook, recordTrade } from "@/lib/book";
import { bookJson, explain, fail, ownerKey, viewer } from "@/lib/http";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function POST(request: Request) {
  const identity = await viewer(request);
  if (identity instanceof Response) return identity;
  let body: { side?: string; ticker?: string; quantity?: number; price?: number; notes?: string };
  try {
    body = (await request.json()) as {
      side?: string;
      ticker?: string;
      quantity?: number;
      price?: number;
      notes?: string;
    };
  } catch {
    return fail("Send JSON with side, ticker, quantity, and price.");
  }
  const side = body.side === "sell" ? "sell" : body.side === "buy" ? "buy" : null;
  if (!side) return fail("Side must be buy or sell.");
  try {
    await recordTrade(
      ownerKey(identity),
      side,
      String(body.ticker ?? ""),
      Number(body.quantity),
      Number(body.price),
      String(body.notes ?? "").slice(0, 200),
    );
    return bookJson(identity, await loadBook(ownerKey(identity)));
  } catch (error) {
    return explain(error);
  }
}
