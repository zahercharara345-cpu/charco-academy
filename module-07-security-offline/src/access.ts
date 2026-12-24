/**
 * Module 7 lab, part A: who may do what.
 *
 * The real ERP enforces these rules twice: in the database (row-level security) and in the
 * app (to hide buttons). The database is the real lock; the app is only the sign on the door.
 * This file is the app side.
 */

export type Role = "owner" | "hq_admin" | "branch_manager" | "storekeeper" | "ck_operator";

export type Action =
  | "view_sales"
  | "view_costs"
  | "receive_stock"
  | "count_stock"
  | "approve_invoice"
  | "edit_prices"
  | "manage_users";

export interface User {
  id: string;
  role: Role;
  /** branches this user works in; owner and hq_admin see all branches */
  branches: string[];
}

/** Which actions each role may take. Anything not listed is refused. */
export const PERMISSIONS: Record<Role, Action[]> = {
  owner: ["view_sales", "view_costs", "receive_stock", "count_stock", "approve_invoice", "edit_prices", "manage_users"],
  hq_admin: ["view_sales", "view_costs", "receive_stock", "count_stock", "approve_invoice", "edit_prices"],
  branch_manager: ["view_sales", "view_costs", "receive_stock", "count_stock", "approve_invoice"],
  storekeeper: ["receive_stock", "count_stock"],
  ck_operator: ["receive_stock", "count_stock"],
};

const ALL_BRANCHES: Role[] = ["owner", "hq_admin"];

/**
 * May this user take this action at this branch?
 * Refuse unless the role allows the action AND (the role sees all branches OR the branch is in
 * user.branches). Deny by default: an unknown role returns false.
 */
export function can(user: User, action: Action, branch: string): boolean {
  // TODO: your code here
  throw new Error("TODO");
}

/** Show a cost like "$1.30" to people allowed to see costs at that branch, else "hidden". */
export function showCost(user: User, branch: string, usd: number): string {
  // TODO: your code here
  throw new Error("TODO");
}

/**
 * Remove every key ending in "_usd" or "_cost" from each row when the user may not view costs
 * at the row's branch (row.branch). Return new objects; never change the input rows.
 */
export function stripCosts<T extends { branch: string }>(user: User, rows: T[]): Partial<T>[] {
  // TODO: your code here
  throw new Error("TODO");
}
