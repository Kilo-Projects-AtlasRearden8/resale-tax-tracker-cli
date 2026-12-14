# Resale Sales Tax Tracker CLI

A small, local-first Python command-line tool for eBay and Amazon resellers who
need to track sales tax collected, filing due dates, and remittances to U.S.
states. Everything stays on your machine in a plain JSON file. No API keys, no
accounts, no subscription, nothing ever leaves your computer.

**Education only. Not tax advice.** This tool never looks up or asserts state
tax rates — you supply them. Always verify rates, filing rules, and deadlines
with your state's tax authority or a qualified tax professional.

Built and published by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026) as
part of its small-business and author tooling. Learn more at
dylanasdale.github.io.

---

## Who this is for

You sell on eBay or Amazon and collect sales tax yourself in at least one
state. You need a simple place to log each sale's tax, remember when filings
are due, and record what you've remitted — without paying for a full accounting
subscription or handing your data to a cloud service.

Today, many resellers cope with spreadsheets, paper receipts, and memory. That
hurts because states charge late-filing penalties and interest, and
under-collected tax comes out of your own pocket at audit time. This tool gives
you one local, private record of what you collected, what you owe, and when it's
due.

---

## Usage

Run from the project folder:

```bash
python3 -m resale_tax_tracker tax 100.00 7.0
```

### Record a sale

```bash
python3 -m resale_tax_tracker add-sale IN 100.00 7.00 --marketplace ebay --notes "Q1 vintage listings"
```

### Add a filing reminder

```bash
python3 -m resale_tax_tracker add-filing IN --due-date 2027-04-15 --period "Q1 2027"
```

### Record a remittance

```bash
python3 -m resale_tax_tracker add-remittance IN 7.00 --confirmation IN-2027-Q1-001
```

### See what you owe for a state

```bash
python3 -m resale_tax_tracker summary IN
```

### List sales or filings

```bash
python3 -m resale_tax_tracker list-sales --state IN
python3 -m resale_tax_tracker list-filings --state IN
```

### Export to CSV for your state filing

```bash
python3 -m resale_tax_tracker export-csv resale_tax_export.csv
```

### Use a different data file

```bash
RESALE_TAX_STORAGE=./business_b/data.json python3 -m resale_tax_tracker summary IN
```

---

## Commands

| Command | What it does |
|---------|-------------|
| `tax <amount> <rate>` | Compute sales tax for an amount at a given rate (percent) |
| `add-sale <state> <amount> <tax>` | Record a sale and the sales tax collected |
| `list-sales [--state IN]` | List recorded sales, optionally filtered by state |
| `add-filing <state> --due-date YYYY-MM-DD [--period Q1 2027]` | Add a filing due-date reminder |
| `list-filings [--state IN]` | List filing reminders |
| `add-remittance <state> <amount>` | Record tax remitted to a state |
| `summary <state>` | Show collected, remitted, still owed, and upcoming filings |
| `export-csv <path>` | Export all records to CSV |

---

## Data

Records are stored in `./resale_tax_data.json` in your current folder by default.
Override the location with the `RESALE_TAX_STORAGE` environment variable or the
`--storage` flag. The file is plain JSON — open it, back it up, or move it at
any time. No cloud, no sync, no accounts.

---

## Tests

```bash
python3 -m pytest
```

Tests cover tax rounding, collected-vs-remitted math, storage round-trips, CLI
behavior, and CSV export. They run fully offline with no network or credentials.

---

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

Credit: Asdale Dynamics, LLC — beginner-friendly AI education, books, and
practical small-business tools (dylanasdale.github.io).
