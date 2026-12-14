"""Command-line interface for the resale sales-tax tracker."""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import date
from typing import Any, Sequence

from .storage import DEFAULT_PATH, Filing, Remittance, Sale, Storage
from .tax import compute_owed, compute_tax

DISCLAIMER = (
    "Education only. Not tax advice. Verify rates, filing rules, and deadlines "
    "with your state's tax authority or a tax professional."
)


def _today() -> str:
    return date.today().isoformat()


def _print_sale(s: Sale) -> None:
    print(
        f"#{s.id} {s.date} {s.state} amount=${s.amount:.2f} "
        f"tax=${s.tax_collected:.2f} marketplace={s.marketplace}"
        + (f" notes={s.notes}" if s.notes else "")
    )


def _print_filing(f: Filing) -> None:
    print(
        f"#{f.id} {f.state} due={f.due_date} period={f.period}"
        + (f" notes={f.notes}" if f.notes else "")
    )


def _print_remittance(r: Remittance) -> None:
    print(
        f"#{r.id} {r.date} {r.state} amount=${r.amount:.2f}"
        + (f" confirmation={r.confirmation}" if r.confirmation else "")
    )


def cmd_add_sale(args: argparse.Namespace, storage: Storage) -> int:
    store = storage.load()
    sale = Sale(
        id=0,
        state=args.state.upper(),
        amount=float(args.amount),
        tax_collected=float(args.tax),
        date=args.date or _today(),
        marketplace=args.marketplace,
        notes=args.notes,
    )
    storage.add_sale(store, sale)
    print(f"Added sale #{sale.id}.")
    return 0


def cmd_list_sales(args: argparse.Namespace, storage: Storage) -> int:
    store = storage.load()
    sales = store.sales
    if args.state:
        sales = [s for s in sales if s.state == args.state.upper()]
    for s in sales:
        _print_sale(s)
    total_tax = sum(s.tax_collected for s in sales)
    print(f"Total tax collected: ${total_tax:.2f} across {len(sales)} sale(s).")
    return 0


def cmd_add_filing(args: argparse.Namespace, storage: Storage) -> int:
    store = storage.load()
    filing = Filing(
        id=0,
        state=args.state.upper(),
        due_date=args.due_date,
        period=args.period,
        notes=args.notes,
    )
    storage.add_filing(store, filing)
    print(f"Added filing reminder #{filing.id}.")
    return 0


def cmd_list_filings(args: argparse.Namespace, storage: Storage) -> int:
    store = storage.load()
    filings = store.filings
    if args.state:
        filings = [f for f in filings if f.state == args.state.upper()]
    for f in filings:
        _print_filing(f)
    return 0


def cmd_add_remittance(args: argparse.Namespace, storage: Storage) -> int:
    store = storage.load()
    remittance = Remittance(
        id=0,
        state=args.state.upper(),
        amount=float(args.amount),
        date=args.date or _today(),
        confirmation=args.confirmation,
    )
    storage.add_remittance(store, remittance)
    print(f"Added remittance #{remittance.id}.")
    return 0


def cmd_summary(args: argparse.Namespace, storage: Storage) -> int:
    store = storage.load()
    state = args.state.upper()
    sales = [s for s in store.sales if s.state == state]
    remittances = [r for r in store.remittances if r.state == state]
    filings = [f for f in store.filings if f.state == state]
    collected = sum(s.tax_collected for s in sales)
    remitted = sum(r.amount for r in remittances)
    owed = compute_owed(collected, remitted)
    owed_label = "Still owed (to remit):" if owed >= 0 else "Overpaid (credit):"
    owed_abs = abs(owed)
    print(f"Summary for {state}")
    print(f"  Sales recorded:        {len(sales)}")
    print(f"  Tax collected:         ${collected:.2f}")
    print(f"  Remitted:              ${remitted:.2f}")
    print(f"  {owed_label} ${owed_abs:.2f}")
    print(f"  Upcoming filings:      {len(filings)}")
    for f in sorted(filings, key=lambda x: x.due_date):
        print(f"    #{f.id} due {f.due_date} period={f.period}")
    print(DISCLAIMER)
    return 0


def cmd_export_csv(args: argparse.Namespace, storage: Storage) -> int:
    store = storage.load()
    with open(args.path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["section", "id", "state", "date", "amount", "tax_collected", "marketplace", "notes", "confirmation"])
        for s in store.sales:
            writer.writerow(
                ["sale", s.id, s.state, s.date, s.amount, s.tax_collected, s.marketplace, s.notes, ""]
            )
        for f in store.filings:
            writer.writerow(["filing", f.id, f.state, f.due_date, "", "", "", f.period, f.notes])
        for r in store.remittances:
            writer.writerow(["remittance", r.id, r.state, r.date, r.amount, "", "", "", r.confirmation])
    print(f"Exported to {args.path}")
    return 0


def cmd_tax(args: argparse.Namespace, storage: Storage) -> int:
    tax = compute_tax(float(args.amount), float(args.rate))
    print(f"Tax on ${float(args.amount):.2f} at {float(args.rate):}% = ${tax:.2f}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="resale-tax-tracker",
        description="Track sales tax collected, filing dates, and remittances for eBay/Amazon resellers. Local JSON storage, no API keys.",
    )
    parser.add_argument("--storage", default=os_env_storage(), help="Path to JSON data file (default: ./resale_tax_data.json)")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add-sale", help="Record a sale and tax collected")
    p.add_argument("state", help="State (e.g. IN)")
    p.add_argument("amount", type=float, help="Sale amount")
    p.add_argument("tax", type=float, help="Sales tax collected")
    p.add_argument("--date", default=None, help="Sale date YYYY-MM-DD (default: today)")
    p.add_argument("--marketplace", choices=["ebay", "amazon", "other"], default="other")
    p.add_argument("--notes", default="")
    p.set_defaults(func=cmd_add_sale)

    p = sub.add_parser("list-sales", help="List recorded sales")
    p.add_argument("--state", default=None)
    p.set_defaults(func=cmd_list_sales)

    p = sub.add_parser("add-filing", help="Add a filing due-date reminder")
    p.add_argument("state", help="State (e.g. IN)")
    p.add_argument("--due-date", required=True, help="Filing due date YYYY-MM-DD")
    p.add_argument("--period", default="", help="Filing period (e.g. Q1 2027)")
    p.add_argument("--notes", default="")
    p.set_defaults(func=cmd_add_filing)

    p = sub.add_parser("list-filings", help="List filing reminders")
    p.add_argument("--state", default=None)
    p.set_defaults(func=cmd_list_filings)

    p = sub.add_parser("add-remittance", help="Record tax remitted to a state")
    p.add_argument("state", help="State (e.g. IN)")
    p.add_argument("amount", type=float, help="Amount remitted")
    p.add_argument("--date", default=None, help="Remittance date YYYY-MM-DD (default: today)")
    p.add_argument("--confirmation", default="")
    p.set_defaults(func=cmd_add_remittance)

    p = sub.add_parser("summary", help="Show collected/remitted/owed for a state")
    p.add_argument("state", help="State (e.g. IN)")
    p.set_defaults(func=cmd_summary)

    p = sub.add_parser("export-csv", help="Export all records to CSV")
    p.add_argument("path", help="Output CSV path")
    p.set_defaults(func=cmd_export_csv)

    p = sub.add_parser("tax", help="Compute sales tax for an amount and rate (education only)")
    p.add_argument("amount", type=float)
    p.add_argument("rate", type=float, help="Tax rate in percent")
    p.set_defaults(func=cmd_tax)

    return parser


def os_env_storage() -> str:
    import os

    return os.environ.get("RESALE_TAX_STORAGE", DEFAULT_PATH)


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    storage = Storage(args.storage)
    print(DISCLAIMER)
    return args.func(args, storage)


if __name__ == "__main__":
    sys.exit(main())
