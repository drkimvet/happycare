import assert from "node:assert/strict";
import { test } from "node:test";
import { createCheckout } from "./checkout";

test("sample checkout records a booking without Stripe", async () => {
  const result = await createCheckout(
    {
      service: "telemedicine",
      clientName: "Ada Kim",
      email: `ada+${Date.now()}@example.com`,
      phone: "9175550101",
      zip: "10011",
      petName: "MoMo",
      species: "cat",
    },
    "http://127.0.0.1:3000",
  );
  assert.equal(result.ok, true);
  if (result.ok) {
    assert.equal(result.sample, true);
    assert.match(result.url, /^http:\/\/127\.0\.0\.1:3000\/thanks\?sample=1&booking=/);
  }
});
