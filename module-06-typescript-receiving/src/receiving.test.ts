import { describe, expect, it } from "vitest";
import {
  costPerBaseUnit,
  type Item,
  priceAlert,
  receiptTotal,
  receivingReducer,
  type ReceiptState,
  toBaseUnits,
  validateLine,
} from "./receiving";

const patty: Item = {
  code: "ING-003",
  name: "Beef patty 150g",
  baseUnit: "pcs",
  conversions: [{ unit: "box of 40", factor: 40 }, { unit: "pcs", factor: 1 }],
  lastPriceUsd: 52,
};
const chicken: Item = {
  code: "ING-004",
  name: "Chicken breast",
  baseUnit: "g",
  conversions: [{ unit: "5 kg box", factor: 5000 }, { unit: "kg", factor: 1000 }],
};
const items = new Map([patty, chicken].map((i) => [i.code, i]));

describe("step 1: conversions", () => {
  it("converts purchase units to base units", () => {
    expect(toBaseUnits(patty, "box of 40", 3)).toBe(120);
    expect(toBaseUnits(chicken, "kg", 2.5)).toBe(2500);
  });
  it("refuses unknown units", () => {
    expect(() => toBaseUnits(chicken, "bag", 1)).toThrow(/unknown unit/);
  });
  it("works out cost per base unit", () => {
    expect(costPerBaseUnit(patty, { itemCode: "ING-003", unit: "box of 40", qty: 1, priceUsd: 52 })).toBe(1.3);
    expect(costPerBaseUnit(chicken, { itemCode: "ING-004", unit: "5 kg box", qty: 1, priceUsd: 27.5 })).toBe(0.0055);
  });
});

describe("step 2: validation", () => {
  it("accepts a good line", () => {
    expect(validateLine({ itemCode: "ING-003", unit: "box of 40", qty: 2, priceUsd: 52 }, items)).toEqual([]);
  });
  it("stops at an unknown item", () => {
    expect(validateLine({ itemCode: "ING-999", unit: "kg", qty: -1, priceUsd: -1 }, items)).toEqual(["unknown item"]);
  });
  it("lists every problem in order", () => {
    expect(validateLine({ itemCode: "ING-004", unit: "bag", qty: 0, priceUsd: -3 }, items)).toEqual([
      "unknown unit",
      "qty must be more than 0",
      "price cannot be negative",
    ]);
  });
  it("rejects NaN quantities from an empty input box", () => {
    expect(validateLine({ itemCode: "ING-004", unit: "kg", qty: Number.NaN, priceUsd: 5 }, items)).toEqual([
      "qty must be more than 0",
    ]);
  });
  it("flags price jumps", () => {
    expect(priceAlert(patty, 52)).toBeNull();
    expect(priceAlert(patty, 57.2)).toBeNull(); // exactly +10% is fine
    expect(priceAlert(patty, 60)).toBe("up");
    expect(priceAlert(patty, 40)).toBe("down");
    expect(priceAlert(patty, 55, 5)).toBe("up");
    expect(priceAlert(chicken, 100)).toBeNull();
  });
  it("totals a receipt", () => {
    expect(
      receiptTotal([
        { itemCode: "ING-003", unit: "box of 40", qty: 2, priceUsd: 52 },
        { itemCode: "ING-004", unit: "kg", qty: 3, priceUsd: 5.5 },
        { itemCode: "ING-004", unit: "kg", qty: 0.1, priceUsd: 0.2 },
      ]),
    ).toBe(120.52);
  });
});

describe("step 3: reducer", () => {
  const empty: ReceiptState = { supplier: "SUP-MAIN", lines: [], status: "draft" };
  const line = { itemCode: "ING-003", unit: "box of 40", qty: 1, priceUsd: 52 };

  it("adds, updates and removes lines without changing the old state", () => {
    const s1 = receivingReducer(empty, { type: "addLine", line });
    expect(s1).not.toBe(empty);
    expect(empty.lines).toHaveLength(0);
    const s2 = receivingReducer(s1, { type: "updateQty", index: 0, qty: 4 });
    expect(s2.lines[0]?.qty).toBe(4);
    expect(s1.lines[0]?.qty).toBe(1);
    expect(s2.lines).not.toBe(s1.lines);
    const s3 = receivingReducer(s2, { type: "removeLine", index: 0 });
    expect(s3.lines).toHaveLength(0);
  });
  it("posts only when there are lines, then locks", () => {
    expect(receivingReducer(empty, { type: "post" })).toBe(empty);
    const posted = receivingReducer(receivingReducer(empty, { type: "addLine", line }), { type: "post" });
    expect(posted.status).toBe("posted");
    expect(receivingReducer(posted, { type: "addLine", line })).toBe(posted);
  });
});
