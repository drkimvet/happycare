import assert from "node:assert/strict";
import { test } from "node:test";
import { APHIS_FEE, USDA } from "./usda";

test("official USDA and CDC URLs are listed", () => {
  assert.equal(USDA.export.startsWith("https://www.aphis.usda.gov/"), true);
  assert.equal(USDA.endorse.includes("cost-to-endorse"), true);
  assert.equal(USDA.cdcDogs.startsWith("https://www.cdc.gov/"), true);
  assert.equal(APHIS_FEE.noTestsCents, 10100);
  assert.equal(APHIS_FEE.oneTwoTestsCents, 16000);
});

test("each frequent destination has a posted certificate URL", () => {
  for (const url of [
    USDA.dominicanRepublicForm,
    USDA.brazilForm,
    USDA.chileForm,
    USDA.euWithTreatment,
    USDA.japanFormAc,
    USDA.puertoRicoPrda,
  ]) {
    assert.match(url, /^https:\/\//);
  }
});
