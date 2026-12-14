# Resale Sales Tax Tracker CLI

A small, local-first Python command-line tool for eBay and Amazon resellers who
track sales tax collected, filing due dates, and remittances to U.S. states.
Everything is stored in a local JSON file. No API keys, no accounts, no
subscription, nothing leaves your machine.

**Education only. Not tax advice.** Verify rates, filing rules, and deadlines
with your state's tax authority or a qualified tax professional. This tool never
looks up or asserts jurisdictional tax rates — you supply them.

Built and published by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026) as
part of its small-business and author tooling. See dylanasdale.github.io.

## Usage

Run from the repository folder:

```bash
python3 -m resale_tax_tracker tax 100.00 7.0
```

Record a sale on eBay with tax collected:

```bash
python3 -m resale_tax_tracker add-sale IN 100.00 7.00 --marketplace ebay --notes "Q1 vintage listings"
```

Add a state filing reminder:

```bash
python3 -m resale_tax_tracker add-filing IN --due-date 2027-04-15 --period "Q1 2027"
```

Record a remittance sent to the state:

```bash
python3 -m resale_tax_tracker add-remittance IN 7.00 --confirmation IN-2027-Q1-001
```

See what you have collected, remitted, and still owe for a state:

```bash
python3 -m resale_tax_tracker summary IN
```

List sales or filings:

```bash
python3 -m resale_tax_tracker list-sales --state IN
python3 -m resale_tax_tracker list-filings --state IN
```

Export everything to CSV for state filing:

```bash
python3 -m resale_tax_tracker export-csv resale_tax_export.csv
```

Use a different data file (useful for testing or multiple businesses):

```bash
RESALE_TAX_STORAGE=./business_b/data.json python3 -m resale_tax_tracker summary IN
```

## Commands

| Command | Purpose |
|---------|---------|
| `tax <amount> <rate>` | Compute sales tax for an amount at a rate (percent) |
| `add-sale <state> <amount> <tax>` | Record a sale and tax collected |
| `list-sales [--state IN]` | List sales, optionally filtered by state |
| `add-filing <state> --due-date YYYY-MM-DD [--period Q1 2027]` | Add a filing due-date reminder |
| `list-filings [--state IN]` | List filing reminders |
| `add-remittance <state> <amount>` | Record tax remitted to a state |
| `summary <state>` | Collected, remitted, still owed, upcoming filings |
| `export-csv <path>` | Export all records to CSV |

## Data

Records are stored in `./resale_tax_data.json` in the current folder by default.
Override with the `RESALE_TAX_STORAGE` environment variable or `--storage`.
The file is plain JSON you can open, back up, or move at any time.

## Tests

```bash
python3 -m pytest
```

Tests cover tax rounding, owed/remitted math, storage round-trips, and CLI
behavior. They run offline with no network or credentials.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

Credit: Asdale Dynamics, LLC — beginner-friendly AI education, books, and
practical small-business tools (dylanasdale.github.io).
