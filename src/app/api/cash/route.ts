import { loadBook, setCash } from "@/lib/book";
import { bookJson, explain, fail, ownerKey, viewer } from "@/lib/http";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function POST(request: Request) {
  const identity = await viewer(request);
  if (identity instanceof Response) return identity;
  let body: { cash?: number; notes?: string };
  try {
    body = (await request.json()) as { cash?: number; notes?: string };
  } catch {
    return fail("Send JSON with a cash amount.");
  }
  const cash = Number(body.cash);
  if (!Number.isFinite(cash) || cash < 0) return fail("Cash must be zero or a positive dollar amount.");
  try {
    await setCash(ownerKey(identity), cash, String(body.notes ?? "").slice(0, 200));
    return bookJson(identity, await loadBook(ownerKey(identity)));
  } catch (error) {
    return explain(error);
  }
}
