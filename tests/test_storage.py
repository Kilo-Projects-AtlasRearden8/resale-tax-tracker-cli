"""Tests for local JSON storage."""

import json
import os
import tempfile

from resale_tax_tracker.storage import DEFAULT_PATH, Filing, Remittance, Sale, Storage


def _tmp_store():
    fd, path = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    return Storage(path), path


def test_save_and_load_roundtrip():
    storage, path = _tmp_store()
    try:
        store = storage.load()
        assert store.sales == []
        store = storage.add_sale(
            store, Sale(id=0, state="IN", amount=100.0, tax_collected=7.0, date="2027-01-05")
        )
        assert store.sales[0].id == 1
        loaded = storage.load()
        assert len(loaded.sales) == 1
        assert loaded.sales[0].state == "IN"
        assert loaded.sales[0].tax_collected == 7.0
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        assert set(data.keys()) == {"sales", "filings", "remittances"}
    finally:
        os.unlink(path)


def test_add_filing_and_remittance():
    storage, path = _tmp_store()
    try:
        store = storage.load()
        store = storage.add_filing(
            store, Filing(id=0, state="IN", due_date="2027-04-15", period="Q1 2027")
        )
        assert store.filings[0].id == 1
        store = storage.add_remittance(
            store, Remittance(id=0, state="IN", amount=50.0, date="2027-04-10")
        )
        assert store.remittances[0].id == 1
        loaded = storage.load()
        assert len(loaded.filings) == 1
        assert len(loaded.remittances) == 1
    finally:
        os.unlink(path)


def test_default_path_is_local():
    assert DEFAULT_PATH.endswith("resale_tax_data.json")
    assert "~" not in DEFAULT_PATH


def test_empty_file_loads_as_empty_store():
    storage, path = _tmp_store()
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("")
        loaded = storage.load()
        assert loaded.sales == []
        assert loaded.filings == []
        assert loaded.remittances == []
    finally:
        os.unlink(path)


def test_missing_file_loads_as_empty_store():
    storage, path = _tmp_store()
    try:
        os.unlink(path)
        loaded = storage.load()
        assert loaded.sales == []
        assert loaded.filings == []
        assert loaded.remittances == []
    finally:
        pass
