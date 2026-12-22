import assert from "node:assert/strict";
import { test } from "node:test";
import { isNyNjZip, parseAmountDollars, validateBooking } from "./booking";
import { getService } from "./catalog";

test("NY and NJ zips", () => {
  assert.equal(isNyNjZip("10001"), true);
  assert.equal(isNyNjZip("11215"), true);
  assert.equal(isNyNjZip("07030"), true);
  assert.equal(isNyNjZip("08901"), true);
  assert.equal(isNyNjZip("94111"), false);
  assert.equal(isNyNjZip("00000"), false);
});

test("invoice amount bounds", () => {
  const invoice = getService("invoice")!;
  assert.equal(parseAmountDollars("25", invoice), 2500);
  assert.equal(parseAmountDollars("89.50", invoice), 8950);
  assert.equal(parseAmountDollars("24.99", invoice), null);
  assert.equal(parseAmountDollars("10000.01", invoice), null);
  assert.equal(parseAmountDollars("abc", invoice), null);
});

test("house-call booking needs pet, phone, and NY/NJ zip", () => {
  const bad = validateBooking({
    service: "house-call",
    clientName: "A",
    email: "not-an-email",
  });
  assert.equal(bad.ok, false);

  const ok = validateBooking({
    service: "house-call",
    clientName: "Ada Kim",
    email: "ada@example.com",
    phone: "(917) 555-0101",
    zip: "10011",
    petName: "MoMo",
    species: "dog",
    preferredDate: "2027-01-15",
    notes: "Coughing at night",
  });
  assert.equal(ok.ok, true);
  if (ok.ok) {
    assert.equal(ok.value.amountCents, 32500);
    assert.equal(ok.value.phone, "9175550101");
    assert.equal(ok.value.email, "ada@example.com");
  }
});

test("rejects horses and out-of-region zips", () => {
  const horse = validateBooking({
    service: "telemedicine",
    clientName: "Ada Kim",
    email: "ada@example.com",
    phone: "9175550101",
    zip: "10011",
    petName: "Spirit",
    species: "horse",
  });
  assert.equal(horse.ok, false);

  const california = validateBooking({
    service: "house-call",
    clientName: "Ada Kim",
    email: "ada@example.com",
    phone: "9175550101",
    zip: "94111",
    petName: "MoMo",
    species: "dog",
  });
  assert.equal(california.ok, false);
});

test("USDA booking prices from the destination, not a client amount", () => {
  const missing = validateBooking({
    service: "usda-certificate",
    clientName: "Ada Kim",
    email: "ada@example.com",
    phone: "9175550101",
    zip: "10011",
    petName: "MoMo",
    species: "dog",
  });
  assert.equal(missing.ok, false);

  const japan = validateBooking({
    service: "usda-certificate",
    clientName: "Ada Kim",
    email: "ada@example.com",
    phone: "9175550101",
    zip: "10011",
    petName: "MoMo",
    species: "dog",
    destination: "japan",
    amountDollars: "1.00",
  });
  assert.equal(japan.ok, true);
  if (japan.ok) {
    assert.equal(japan.value.amountCents, 29500);
    assert.equal(japan.value.destination, "japan");
  }

  const germany = validateBooking({
    service: "usda-certificate",
    clientName: "Ada Kim",
    email: "ada@example.com",
    phone: "9175550101",
    zip: "07030",
    petName: "MoMo",
    species: "cat",
    destination: "germany",
  });
  assert.equal(germany.ok, true);
  if (germany.ok) assert.equal(germany.value.amountCents, 22500);
});

test("invoice booking uses the typed amount", () => {
  const ok = validateBooking({
    service: "invoice",
    clientName: "UR Vet Care",
    email: "billing@example.com",
    amountDollars: "5950",
    notes: "October invoice",
  });
  assert.equal(ok.ok, true);
  if (ok.ok) assert.equal(ok.value.amountCents, 595000);
});
