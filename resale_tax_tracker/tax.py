"""Tax calculation helpers.

Education only. Not tax advice. Rates are supplied by the user; this tool
never looks up or asserts jurisdictional tax rates.
"""

from decimal import Decimal, ROUND_HALF_UP


def compute_tax(amount: float, rate: float) -> float:
    """Return sales tax for ``amount`` at ``rate`` (percent), rounded to cents."""
    tax = Decimal(str(amount)) * Decimal(str(rate)) / Decimal("100")
    return float(tax.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def compute_owed(collected: float, remitted: float) -> float:
    """Return tax still owed: collected minus remitted, rounded to cents."""
    owed = Decimal(str(collected)) - Decimal(str(remitted))
    return float(owed.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def compute_balance(collected: float, remitted: float) -> float:
    """Alias for compute_owed (cash still to remit)."""
    return compute_owed(collected, remitted)
