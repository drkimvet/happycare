import { loadBook, removeHolding, upsertHolding } from "@/lib/book";
import { bookJson, explain, fail, ownerKey, viewer } from "@/lib/http";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function POST(request: Request) {
  const identity = await viewer(request);
  if (identity instanceof Response) return identity;
  let body: { ticker?: string; quantity?: number; avgCost?: number; notes?: string };
  try {
    body = (await request.json()) as {
      ticker?: string;
      quantity?: number;
      avgCost?: number;
      notes?: string;
    };
  } catch {
    return fail("Send JSON with ticker, quantity, and avgCost.");
  }
  try {
    await upsertHolding(
      ownerKey(identity),
      String(body.ticker ?? ""),
      Number(body.quantity),
      Number(body.avgCost),
      String(body.notes ?? "").slice(0, 200),
    );
    return bookJson(identity, await loadBook(ownerKey(identity)));
  } catch (error) {
    return explain(error);
  }
}

export async function DELETE(request: Request) {
  const identity = await viewer(request);
  if (identity instanceof Response) return identity;
  const ticker = new URL(request.url).searchParams.get("ticker") ?? "";
  try {
    await removeHolding(ownerKey(identity), ticker);
    return bookJson(identity, await loadBook(ownerKey(identity)));
  } catch (error) {
    return explain(error);
  }
}
