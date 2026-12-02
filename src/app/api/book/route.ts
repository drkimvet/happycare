import { loadBook, resetBook } from "@/lib/book";
import { bookJson, explain, fail, ownerKey, viewer } from "@/lib/http";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function GET(request: Request) {
  const identity = await viewer(request);
  if (identity instanceof Response) return identity;
  return bookJson(identity, await loadBook(ownerKey(identity)));
}

export async function POST(request: Request) {
  const identity = await viewer(request);
  if (identity instanceof Response) return identity;
  let body: { action?: string; mode?: string };
  try {
    body = (await request.json()) as { action?: string; mode?: string };
  } catch {
    return fail("Send JSON with action.");
  }
  if (body.action !== "reset") return fail("Unknown action.");
  const mode = body.mode === "sample" ? "sample" : "empty";
  try {
    await resetBook(ownerKey(identity), mode);
    return bookJson(identity, await loadBook(ownerKey(identity)));
  } catch (error) {
    return explain(error);
  }
}
