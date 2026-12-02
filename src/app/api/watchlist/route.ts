import { addWatch, loadBook, removeWatch } from "@/lib/book";
import { bookJson, explain, fail, ownerKey, viewer } from "@/lib/http";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function POST(request: Request) {
  const identity = await viewer(request);
  if (identity instanceof Response) return identity;
  let body: { ticker?: string };
  try {
    body = (await request.json()) as { ticker?: string };
  } catch {
    return fail("Send JSON with a ticker.");
  }
  try {
    await addWatch(ownerKey(identity), String(body.ticker ?? ""));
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
    await removeWatch(ownerKey(identity), ticker);
    return bookJson(identity, await loadBook(ownerKey(identity)));
  } catch (error) {
    return explain(error);
  }
}
