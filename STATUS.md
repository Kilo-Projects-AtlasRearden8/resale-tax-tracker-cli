STATUS
======

What was built
--------------
A local-first Python CLI for eBay and Amazon resellers to track sales tax
collected, filing due dates, and remittances to U.S. states.

- `resale_tax_tracker/cli.py` — argparse CLI with commands: tax, add-sale,
  list-sales, add-filing, list-filings, add-remittance, summary, export-csv.
- `resale_tax_tracker/tax.py` — tax math: compute_tax, compute_owed,
  compute_balance (Decimal, half-up rounding to cents).
- `resale_tax_tracker/storage.py` — local JSON storage (default
  ./resale_tax_data.json, overridable with RESALE_TAX_STORAGE or --storage).
- `tests/test_tax.py`, `tests/test_storage.py`, `tests/test_cli.py` — 14 tests,
  all passing offline via pytest.
- `pyproject.toml` — installable Python package with console script entry point.
- `README.md` — Usage section with copy-paste commands, credits Asdale Dynamics,
  LLC, education-only disclaimer.
- `LICENSE` — MIT, copyright line exactly "Copyright (c) 2026 Asdale Dynamics,
  LLC".
- `idea.md` — quality-gate step 0, VERDICT: BUILD.
- `.gitignore` — ignores __pycache__, *.pyc, resale_tax_data.json, .pytest_cache.

No API keys, no secrets, no network, no GitHub Actions, no stubs/TODOs.

How to run
----------
```bash
python3 -m resale_tax_tracker tax 100.00 7.0
python3 -m resale_tax_tracker add-sale IN 100.00 7.00 --marketplace ebay
python3 -m resale_tax_tracker add-filing IN --due-date 2027-04-15 --period "Q1 2027"
python3 -m resale_tax_tracker add-remittance IN 7.00 --confirmation IN-2027-Q1-001
python3 -m resale_tax_tracker summary IN
python3 -m resale_tax_tracker export-csv resale_tax_export.csv
```

Installation (optional):
```bash
pip install .
resale-tax-tracker summary IN
```

Verification results
--------------------
- `python3 -m pytest` → 14 passed, runs offline.
- CLI smoke test: tax computation, add-sale, add-remittance, summary (including
  overpaid/credit display), and export-csv all ran correctly.
- LICENSE copyright line matches required text exactly: "Copyright (c) 2026 Asdale Dynamics, LLC".
- README contains a Usage section with copy-paste commands and credits Asdale
  Dynamics, LLC.
- No secrets, API keys, or personal data in any file.

Known gaps
----------
- Tax rates are user-supplied; the tool never looks up state rates (by design,
  education only).
- No GUI, no multi-user support, no cloud sync (by design, local-first).
- CSV export uses a flat schema; not a state-specific filing form.
- Disclaimer shown on every run: education only, not tax advice.
