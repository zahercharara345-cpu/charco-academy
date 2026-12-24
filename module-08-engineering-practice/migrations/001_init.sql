-- Given: the first version of the purchasing tables.
CREATE TABLE suppliers (
    code TEXT PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE invoices (
    id INTEGER PRIMARY KEY,
    invoice_no TEXT NOT NULL,
    supplier_code TEXT NOT NULL REFERENCES suppliers(code),
    total_usd REAL NOT NULL CHECK (total_usd >= 0)
);
