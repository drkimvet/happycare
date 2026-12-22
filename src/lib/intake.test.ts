import assert from "node:assert/strict";
import { test } from "node:test";
import { pickIntake, validateIntake } from "./intake";

const usda = {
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
};

test("Japan intake needs a microchip and rabies dates", () => {
  const full = pickIntake(usda);
  assert.equal(validateIntake("usda-certificate", "japan", full), null);
  assert.equal(
    validateIntake("usda-certificate", "japan", pickIntake({ ...usda, microchip: "" })),
    "Enter the ISO microchip number (9–15 characters).",
  );
});

test("Puerto Rico, Chile, Brazil, and Dominican Republic intake allow a missing microchip", () => {
  for (const slug of ["puerto-rico", "chile", "brazil", "dominican-republic"]) {
    assert.equal(
      validateIntake("usda-certificate", slug, pickIntake({ ...usda, microchip: "" })),
      null,
    );
  }
});

test("house-call intake needs a NY or NJ street address", () => {
  assert.equal(
    validateIntake("house-call", "", pickIntake({ ...usda, state: "CA" })),
    "House calls and certificates are New York and New Jersey only.",
  );
  assert.equal(
    validateIntake("house-call", "", pickIntake({ street: "12 Pine Street", city: "Hoboken", state: "NJ" })),
    null,
  );
});
