from resale_tax_tracker.cli import main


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


def test_cli_summary_overpaid(capsys, tmp_path):
    data_file = str(tmp_path / "data.json")
    main(["--storage", data_file, "add-sale", "IN", "100.00", "7.00", "--marketplace", "ebay"])
    main(["--storage", data_file, "add-remittance", "IN", "10.00", "--confirmation", "XYZ"])
    code = main(["--storage", data_file, "summary", "IN"])
    assert code == 0
    out = capsys.readouterr().out
    assert "Overpaid (credit): $3.00" in out


def test_cli_export_csv(tmp_path):
    data_file = str(tmp_path / "data.json")
    csv_file = str(tmp_path / "export.csv")
    main(["--storage", data_file, "add-sale", "IN", "100.00", "7.00", "--marketplace", "ebay", "--notes", "test sale"])
    main(["--storage", data_file, "add-filing", "IN", "--due-date", "2027-04-15", "--period", "Q1 2027"])
    main(["--storage", data_file, "add-remittance", "IN", "3.00", "--date", "2027-04-10", "--confirmation", "ABC123"])
    code = main(["--storage", data_file, "export-csv", csv_file])
    assert code == 0
    with open(csv_file, "r", encoding="utf-8") as fh:
        content = fh.read()
    assert "section,id,state,date,amount,tax_collected,marketplace,notes,confirmation" in content
    assert "sale,1,IN," in content
    assert "7.0" in content and "ebay" in content and "test sale" in content
    assert "filing,1,IN,2027-04-15" in content and "Q1 2027" in content
    assert "remittance,1,IN,2027-04-10,3.0" in content and "ABC123" in content
