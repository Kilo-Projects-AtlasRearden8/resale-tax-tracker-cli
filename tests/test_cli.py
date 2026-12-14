from resale_tax_tracker.cli import main

import sys


def test_cli_tax_computes(capsys):
    code = main(["tax", "100.00", "7.0"])
    assert code == 0
    out = capsys.readouterr().out
    assert "$7.00" in out


def test_cli_add_and_summary(capsys, tmp_path):
    data_file = str(tmp_path / "data.json")
    code = main(["--storage", data_file, "add-sale", "IN", "100.00", "7.00", "--marketplace", "ebay"])
    assert code == 0
    code = main(["--storage", data_file, "add-remittance", "IN", "3.00", "--confirmation", "ABC123"])
    assert code == 0
    code = main(["--storage", data_file, "summary", "IN"])
    assert code == 0
    out = capsys.readouterr().out
    assert "Tax collected:         $7.00" in out
    assert "Still owed (to remit): $4.00" in out
