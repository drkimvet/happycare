import { loadHub, defaultHubDate } from "@/lib/hub";
import { fail, json, viewer } from "@/lib/http";

export const dynamic = "force-dynamic";
export const runtime = "nodejs";

export async function GET(request: Request) {
  const identity = await viewer(request);
  if (identity instanceof Response) return identity;
  const requested = new URL(request.url).searchParams.get("date");
  const date = requested && /^\d{4}-\d{2}-\d{2}$/.test(requested) ? requested : defaultHubDate();
  try {
    return json(await loadHub(date));
  } catch {
    return fail("Could not load the earnings hub.", 500);
  }
}
