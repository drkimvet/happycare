import assert from "node:assert/strict";
import { test } from "node:test";
import { publicOrigin, sameOriginWrite } from "./origin";

test("same-origin fetch is allowed", () => {
  const request = new Request("https://example.com/api/checkout", {
    method: "POST",
    headers: { "sec-fetch-site": "same-origin", origin: "https://example.com" },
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

test("publicOrigin prefers the browser Origin", () => {
  const request = new Request("https://provider.internal/api/checkout", {
    headers: { origin: "https://happycare.example" },
  });
  assert.equal(publicOrigin(request), "https://happycare.example");
});
