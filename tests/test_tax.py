"""Tests for tax calculation helpers."""

from resale_tax_tracker.tax import compute_owed, compute_tax


def test_compute_tax_rounds_to_cents():
    assert compute_tax(100.00, 7.0) == 7.00
    assert compute_tax(10.00, 7.0) == 0.70
    assert compute_tax(0.005, 100.0) == 0.01  # half-up rounding of exactly 0.005


def test_compute_tax_zero_rate():
    assert compute_tax(123.45, 0.0) == 0.0


def test_compute_tax_large_amount():
    assert compute_tax(8400.00, 7.0) == 588.00


def test_compute_owed_positive():
    assert compute_owed(504.00, 200.00) == 304.00


def test_compute_owed_fully_remitted():
    assert compute_owed(504.00, 504.00) == 0.0


def test_compute_owed_over_remitted():
    assert compute_owed(100.00, 150.00) == -50.00


def test_compute_owed_negative_zero():
    assert compute_owed(0.00, 0.00) == 0.0
