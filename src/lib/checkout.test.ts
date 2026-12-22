import assert from "node:assert/strict";
import { test } from "node:test";
import { createCheckout } from "./checkout";
import { sql } from "./db";

test("USDA sample checkout stores the destination fee", async () => {
  const result = await createCheckout(
    {
      service: "usda-certificate",
      clientName: "Ada Kim",
      email: `japan+${Date.now()}@example.com`,
      phone: "9175550101",
      zip: "10011",
      petName: "MoMo",
      species: "dog",
      street: "12 Pine Street",
      city: "New York",
      state: "NY",
      breed: "Poodle",
      sex: "neutered",
      dateOfBirth: "2020-04-01",
      color: "Apricot",
      microchip: "981020000000000",
      travelDate: "2027-03-15",
      rabiesDate: "2026-06-01",
      rabiesProduct: "Nobivac 3",
      rabiesExpires: "2029-06-01",
      destination: "japan",
      amountDollars: "1.00",
    },
    "http://127.0.0.1:3000",
  );
  assert.equal(result.ok, true);
  if (result.ok) {
    assert.equal(result.sample, true);
    const id = new URL(result.url).searchParams.get("booking");
    assert.ok(id);
    const rows = await sql<{ amount_cents: number; destination: string; intake: string }>(
      "select amount_cents, destination, intake from bookings where id = $1",
      [id],
    );
    assert.equal(rows[0]?.amount_cents, 29500);
    assert.equal(rows[0]?.destination, "japan");
    assert.match(rows[0]?.intake ?? "", /981020000000000/);
  }
});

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
    assert.match(
      result.url,
      /^http:\/\/127\.0\.0\.1:3000\/thanks\?sample=1&booking=[0-9a-f-]+&t=[0-9a-f-]+$/i,
    );
  }
});
