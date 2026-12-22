import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { join } from "node:path";
import { test } from "node:test";
import { DESTINATIONS, FORM_FILES, getDestination, minDestinationCents } from "./destinations";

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

test("Germany records praziquantel on the EU certificate and does not require a titer from the U.S.", () => {
  const germany = getDestination("germany")!;
  assert.equal(germany.titer, "no");
  assert.equal(germany.dewormer, "yes");
  assert.match(germany.dewormerDetail, /praziquantel/i);
  assert.ok(germany.entries.some((line) => /II\.4/.test(line) && /praziquantel/i.test(line)));
  assert.ok(germany.forms.some((form) => form.file.includes("with-treatment")));
});

test("Puerto Rico is interstate and has no APHIS export fee", () => {
  const pr = getDestination("puerto-rico")!;
  assert.equal(pr.aphisCents, null);
  assert.equal(pr.happyCareCents, minDestinationCents());
});

test("each destination cites an APHIS page, a posted form, and client steps", () => {
  const publicRoot = join(process.cwd(), "public");
  for (const item of DESTINATIONS) {
    assert.match(item.source, /^https:\/\/(www\.aphis\.usda\.gov|docs\.pr\.gov)\//);
    assert.ok(item.forms.length >= 1);
    assert.ok(item.entries.length >= 4);
    assert.ok(item.steps.length >= 4);
    assert.ok(item.bring.length >= 2);
    for (const form of item.forms) {
      assert.equal(form.file.startsWith("/forms/"), true);
      assert.equal(existsSync(join(publicRoot, form.file)), true);
    }
  }
  assert.ok(FORM_FILES.length >= DESTINATIONS.length);
});

test("Germany uses the October 2026 EU certificate, a 10-day form window, and rejects Nobivac NXT", () => {
  const germany = getDestination("germany")!;
  assert.match(germany.notes, /Nobivac NXT/);
  assert.match(germany.notes, /October 1, 2026/);
  assert.match(germany.vehcs, /ink/i);
  assert.match(germany.clock, /10-day/);
  assert.ok(germany.entries.some((line) => /10 days/.test(line)));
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

test("Germany and Japan require a microchip on the form; the others do not", () => {
  assert.equal(getDestination("germany")!.chipRequired, true);
  assert.equal(getDestination("japan")!.chipRequired, true);
  for (const slug of ["puerto-rico", "dominican-republic", "brazil", "chile"]) {
    assert.equal(getDestination(slug)!.chipRequired, false);
  }
});

test("Dominican Republic form has no parasite table; Brazil and Chile time deworming from the form", () => {
  const dr = getDestination("dominican-republic")!;
  assert.equal(dr.dewormer, "no");
  assert.match(dr.entries.join(" "), /10 days after issuance/);

  const brazil = getDestination("brazil")!;
  assert.equal(brazil.dewormer, "timed");
  assert.match(brazil.dewormerDetail, /15 days/);
  assert.match(brazil.entries.join(" "), /60 days/);

  const chile = getDestination("chile")!;
  assert.equal(chile.dewormer, "timed");
  assert.match(chile.dewormerDetail, /5 to 30 days before entering Chile/);
  assert.match(chile.entries.join(" "), /not required/);
});
