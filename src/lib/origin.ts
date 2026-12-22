const ORIGIN_RE = /^https?:\/\/[a-z0-9.-]+(?::\d+)?$/i;

function parseOrigin(raw: string | null): string | null {
  if (!raw || raw === "null") return null;
  const trimmed = raw.trim().replace(/\/$/, "");
  if (!ORIGIN_RE.test(trimmed)) return null;
  try {
    const url = new URL(trimmed);
    if (url.username || url.password) return null;
    if (url.pathname !== "/" && url.pathname !== "") return null;
    if (url.search || url.hash) return null;
    return `${url.protocol}//${url.host}`;
  } catch {
    return null;
  }
}

function isLoopback(origin: string): boolean {
  try {
    const url = new URL(origin);
    return url.protocol === "http:" && (url.hostname === "127.0.0.1" || url.hostname === "localhost");
  } catch {
    return false;
  }
}

function configuredOrigins(): Set<string> {
  const set = new Set<string>(["http://127.0.0.1:3000", "http://localhost:3000"]);
  for (const value of (process.env.APP_ORIGIN ?? "").split(",")) {
    const origin = parseOrigin(value.trim());
    if (origin) set.add(origin);
  }
  return set;
}

/** Published Grok Build apps use the slug, sometimes with a short suffix. */
function isPublishedAppOrigin(origin: string): boolean {
  try {
    const url = new URL(origin);
    if (url.protocol !== "https:") return false;
    const host = url.hostname.toLowerCase();
    return host === "happy-care" || /^happy-care(-[a-z0-9]+)?\./.test(host);
  } catch {
    return false;
  }
}

export function sameOriginWrite(request: Request): boolean {
  const site = request.headers.get("sec-fetch-site");
  if (site === "same-origin") return true;
  return false;
}

/** Origin used for Stripe return URLs. Never the request Host (provider address). */
export function checkoutOrigin(request: Request): string | null {
  if (!sameOriginWrite(request)) return null;
  const origin = parseOrigin(request.headers.get("origin"));
  if (!origin) return null;
  if (configuredOrigins().has(origin)) return origin;
  if (isLoopback(origin)) return origin;
  if (isPublishedAppOrigin(origin)) return origin;
  return null;
}

export function publicOrigin(request: Request): string | null {
  return checkoutOrigin(request);
}
