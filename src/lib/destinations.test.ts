import assert from "node:assert/strict";
import { test } from "node:test";
import { DESTINATIONS, getDestination, minDestinationCents } from "./destinations";

test("frequent destinations are listed", () => {
  const slugs = DESTINATIONS.map((item) => item.slug);
  for (const slug of [
    "puerto-rico",
    "dominican-republic",
    "chile",
    "brazil",
    "japan",
    "germany",
  ]) {
    assert.equal(slugs.includes(slug), true);
  }
});

test("Japan is the titer route and the highest Happy Care fee", () => {
  const japan = getDestination("japan")!;
  assert.equal(japan.titer, "yes");
  assert.equal(japan.happyCareCents, 29500);
  assert.equal(
    Math.max(...DESTINATIONS.map((item) => item.happyCareCents)),
    japan.happyCareCents,
  );
});

test("Germany does not require a titer or a U.S. tapeworm treatment", () => {
  const germany = getDestination("germany")!;
  assert.equal(germany.titer, "no");
  assert.equal(germany.dewormer, "no");
});

test("Puerto Rico is interstate and has no APHIS export fee", () => {
  const pr = getDestination("puerto-rico")!;
  assert.equal(pr.aphisCents, null);
  assert.equal(pr.happyCareCents, minDestinationCents());
});

test("each destination cites an APHIS page and has client steps", () => {
  for (const item of DESTINATIONS) {
    assert.match(item.source, /^https:\/\/www\.aphis\.usda\.gov\//);
    assert.ok(item.steps.length >= 4);
    assert.ok(item.bring.length >= 2);
  }
});

test("Germany uses the October 2026 EU certificate and rejects Nobivac NXT", () => {
  const germany = getDestination("germany")!;
  assert.match(germany.notes, /Nobivac NXT/);
  assert.match(germany.notes, /October 1, 2026/);
  assert.match(germany.vehcs, /ink/i);
});

test("Japan requires AQS notice, FAVN, and a 180-day wait", () => {
  const japan = getDestination("japan")!;
  assert.equal(japan.titer, "yes");
  assert.ok(japan.steps.some((step) => step.includes("40 days")));
  assert.ok(japan.steps.some((step) => step.includes("180 days")));
});

test("Brazil and the Dominican Republic warn about the CDC return form", () => {
  for (const slug of ["brazil", "dominican-republic"]) {
    const item = getDestination(slug)!;
    assert.match(item.returnNote, /Certification of U\.S\.-Issued Rabies Vaccination/);
  }
});
