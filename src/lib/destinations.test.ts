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
