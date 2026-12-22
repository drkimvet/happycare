import assert from "node:assert/strict";
import { test } from "node:test";
import { handleStripeWebhook } from "./webhook";

test("webhook refuses when Stripe secrets are unset", async () => {
  const result = await handleStripeWebhook("{}", "t=1,v1=abc");
  assert.equal(result.ok, false);
  if (!result.ok) assert.equal(result.status, 503);
});
