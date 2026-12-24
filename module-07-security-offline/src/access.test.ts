import { describe, expect, it } from "vitest";
import { can, showCost, stripCosts, type User } from "./access";

const owner: User = { id: "u1", role: "owner", branches: [] };
const manager: User = { id: "u2", role: "branch_manager", branches: ["BR-HAR"] };
const store: User = { id: "u3", role: "storekeeper", branches: ["BR-HAR"] };

describe("can", () => {
  it("lets the owner do everything everywhere", () => {
    expect(can(owner, "manage_users", "BR-MAL")).toBe(true);
  });
  it("keeps managers inside their own branch", () => {
    expect(can(manager, "approve_invoice", "BR-HAR")).toBe(true);
    expect(can(manager, "approve_invoice", "BR-MAL")).toBe(false);
    expect(can(manager, "manage_users", "BR-HAR")).toBe(false);
  });
  it("hides costs from storekeepers", () => {
    expect(can(store, "count_stock", "BR-HAR")).toBe(true);
    expect(can(store, "view_costs", "BR-HAR")).toBe(false);
  });
  it("denies unknown roles", () => {
    expect(can({ id: "x", role: "intruder" as never, branches: ["BR-HAR"] }, "view_sales", "BR-HAR")).toBe(false);
  });
});

describe("cost masking", () => {
  it("shows or hides a cost", () => {
    expect(showCost(manager, "BR-HAR", 1.3)).toBe("$1.30");
    expect(showCost(store, "BR-HAR", 1.3)).toBe("hidden");
  });
  it("strips cost fields without touching the input", () => {
    const rows = [{ branch: "BR-HAR", item: "Patty", qty: 40, unit_cost: 1.3, value_usd: 52 }];
    const out = stripCosts(store, rows);
    expect(out).toEqual([{ branch: "BR-HAR", item: "Patty", qty: 40 }]);
    expect(rows[0]).toHaveProperty("unit_cost", 1.3);
    expect(stripCosts(manager, rows)[0]).toEqual(rows[0]);
    expect(stripCosts(manager, rows)[0]).not.toBe(rows[0]);
  });
});
