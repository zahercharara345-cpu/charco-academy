"""Module 5 lab: a stock ledger with weighted average cost (WAC).

Rules the real ERP follows, and so does this lab:
1. Stock is never edited. Every change is a new movement in the ledger.
2. A posted movement is never deleted. A mistake is fixed with a REVERSAL movement.
3. Quantities are in base units (g, ml, pcs). Costs are USD per base unit.
4. Receipts change the average cost; issues (usage, waste, transfers out) use it.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)  # frozen = cannot be changed after it is created
class Movement:
    id: int
    item: str
    kind: str          # "receipt", "issue" or "reversal"
    qty: float         # + into stock, - out of stock
    unit_cost: float   # USD per base unit used for this movement
    reason: str = ""
    reverses: int | None = None
    at: datetime = field(default_factory=datetime.now)

    @property
    def value(self):
        return round(self.qty * self.unit_cost, 4)


class StockLedger:
    def __init__(self):
        self._movements = []

    @property
    def movements(self):
        """Read-only copy, so nobody can change history from outside."""
        return tuple(self._movements)

    def _add(self, **kw):
        m = Movement(id=len(self._movements) + 1, **kw)
        self._movements.append(m)
        return m

    # Step 1: balances -------------------------------------------------------------

    def on_hand(self, item):
        """Quantity in stock: the sum of all movement quantities for the item, 4 places."""
        # TODO: your code here
        raise NotImplementedError

    def stock_value(self, item):
        """Value in stock: the sum of all movement values for the item, 4 places."""
        # TODO: your code here
        raise NotImplementedError

    def wac(self, item):
        """Weighted average cost = stock_value / on_hand, 6 places. 0.0 when nothing on hand."""
        # TODO: your code here
        raise NotImplementedError

    # Step 2: posting ---------------------------------------------------------------

    def receive(self, item, qty, unit_cost, reason="purchase"):
        """Post a receipt. qty and unit_cost must be > 0 (ValueError otherwise)."""
        # TODO: your code here
        raise NotImplementedError

    def issue(self, item, qty, reason):
        """Post an issue of qty (> 0) at the current WAC, stored as a negative qty.

        Refuse (ValueError) when qty is not positive, reason is empty, or stock would go negative.
        """
        # TODO: your code here
        raise NotImplementedError

    def reverse(self, movement_id, reason):
        """Cancel a movement by posting its exact opposite (same unit_cost, opposite qty).

        The reversal stores reverses=movement_id. Refuse (ValueError) when reason is empty,
        the id does not exist, the movement is itself a reversal, or it was already reversed.
        """
        # TODO: your code here
        raise NotImplementedError

    # Step 3: counting ----------------------------------------------------------------

    def count_variance(self, item, counted_qty):
        """Compare a physical count with the ledger.

        Return {"expected": on_hand, "counted": counted_qty, "variance_qty": counted - expected,
        "variance_usd": variance_qty * wac (2 places)}. A negative variance is a loss.
        """
        # TODO: your code here
        raise NotImplementedError

    def post_count(self, item, counted_qty):
        """Post the variance as a movement so the ledger matches the shelf.

        A loss becomes an issue with reason "count loss"; a gain becomes a receipt at the
        current WAC with reason "count gain"; no variance posts nothing and returns None.
        """
        # TODO: your code here
        raise NotImplementedError
