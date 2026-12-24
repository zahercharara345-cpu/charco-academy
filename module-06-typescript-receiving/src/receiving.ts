/**
 * Module 6 lab: the receiving screen's logic, in TypeScript.
 *
 * A branch storekeeper receives a supplier delivery. Each line is typed in purchase units
 * (box, bag, kg) and must be converted to base units (g, ml, pcs) before it reaches the stock
 * ledger. The React screen only shows and collects data; the rules live here so they can be
 * tested without a browser.
 */

export type BaseUnit = "g" | "ml" | "pcs";

export interface Conversion {
  /** purchase unit name, e.g. "box of 40" or "kg" */
  unit: string;
  /** how many base units one purchase unit holds */
  factor: number;
}

export interface Item {
  code: string;
  name: string;
  baseUnit: BaseUnit;
  conversions: Conversion[];
  lastPriceUsd?: number; // last price per purchase unit, if known
}

export interface ReceiptLine {
  itemCode: string;
  unit: string;
  qty: number;
  priceUsd: number; // price per purchase unit
}

export interface ReceiptState {
  supplier: string;
  lines: ReceiptLine[];
  status: "draft" | "posted";
}

// Step 1: types and functions ---------------------------------------------------

/** Convert qty purchase units to base units. Throw Error("unknown unit ...") if the item has no such unit. */
export function toBaseUnits(item: Item, unit: string, qty: number): number {
  // TODO: your code here
  throw new Error("TODO");
}

/** Cost per base unit for a line, rounded to 6 decimals. */
export function costPerBaseUnit(item: Item, line: ReceiptLine): number {
  // TODO: your code here
  throw new Error("TODO");
}

// Step 2: validation (never trust a form) ------------------------------------------

/**
 * Return a list of error messages for one line; an empty list means the line is fine.
 * Rules, each giving exactly one message in this order:
 *  - "unknown item" if itemCode is not in items (stop checking if so)
 *  - "unknown unit" if the unit is not one of the item's conversions
 *  - "qty must be more than 0" if qty <= 0 or not a finite number
 *  - "price cannot be negative" if priceUsd < 0
 */
export function validateLine(line: ReceiptLine, items: Map<string, Item>): string[] {
  // TODO: your code here
  throw new Error("TODO");
}

/**
 * Warn when a price moved more than thresholdPct (default 10) from the item's last price.
 * Return "up", "down" or null. No last price means null.
 * Round the % change to 2 decimals before comparing: floats make +10% come out as 10.000000000000005.
 */
export function priceAlert(item: Item, priceUsd: number, thresholdPct = 10): "up" | "down" | null {
  // TODO: your code here
  throw new Error("TODO");
}

/** Receipt total in USD (qty * price for every line), rounded to 2 decimals. */
export function receiptTotal(lines: ReceiptLine[]): number {
  // TODO: your code here
  throw new Error("TODO");
}

// Step 3: state, the React way --------------------------------------------------------

export type Action =
  | { type: "addLine"; line: ReceiptLine }
  | { type: "updateQty"; index: number; qty: number }
  | { type: "removeLine"; index: number }
  | { type: "post" };

/**
 * A reducer: (old state, action) => NEW state. Never change the old state object or its
 * lines array; React only re-draws when it gets a new object.
 * A posted receipt cannot change: any action on it returns the same state object.
 * "post" with no lines also returns the same state object.
 */
export function receivingReducer(state: ReceiptState, action: Action): ReceiptState {
  // TODO: your code here
  throw new Error("TODO");
}
