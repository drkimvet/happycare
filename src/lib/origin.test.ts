import assert from "node:assert/strict";
import { test } from "node:test";
import { checkoutOrigin, sameOriginWrite } from "./origin";

test("same-origin fetch is allowed", () => {
  const request = new Request("https://example.com/api/checkout", {
    method: "POST",
    headers: { "sec-fetch-site": "same-origin", origin: "http://127.0.0.1:3000" },
  });
  assert.equal(sameOriginWrite(request), true);
});

test("cross-site fetch is refused", () => {
  const request = new Request("https://example.com/api/checkout", {
    method: "POST",
    headers: { "sec-fetch-site": "cross-site", origin: "https://evil.test" },
  });
  assert.equal(sameOriginWrite(request), false);
});

test("scripts that omit Sec-Fetch-Site are refused", () => {
  const request = new Request("http://127.0.0.1:3000/api/checkout", {
    method: "POST",
    headers: { origin: "http://127.0.0.1:3000" },
  });
  assert.equal(sameOriginWrite(request), false);
  assert.equal(checkoutOrigin(request), null);
});

test("checkout origin ignores attacker Origin even with a forged same-origin header", () => {
  const request = new Request("https://provider.internal/api/checkout", {
    method: "POST",
    headers: { "sec-fetch-site": "same-origin", origin: "https://evil.test" },
  });
  assert.equal(checkoutOrigin(request), null);
});

test("checkout origin allows loopback and the published slug", () => {
  const local = new Request("http://127.0.0.1:3000/api/checkout", {
    method: "POST",
    headers: { "sec-fetch-site": "same-origin", origin: "http://127.0.0.1:3000" },
  });
  assert.equal(checkoutOrigin(local), "http://127.0.0.1:3000");

  const published = new Request("https://provider.internal/api/checkout", {
    method: "POST",
    headers: {
      "sec-fetch-site": "same-origin",
      origin: "https://happy-care.example.app",
    },
  });
  assert.equal(checkoutOrigin(published), "https://happy-care.example.app");
});
