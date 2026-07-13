import pytest
from falco_ledger import apply_ledger_payout


# Standard payout
def test_standard_payout():
    result = apply_ledger_payout(8000, 2000)

    assert result["status"] == "APPROVED"
    assert result["new_balance"] == 6000
    assert result["payout_disbursed"] == 2000


# High-tier payout (10% bonus)
def test_high_tier_payout():
    result = apply_ledger_payout(9000, 3000, True)

    assert result["status"] == "APPROVED"
    assert result["new_balance"] == 6000
    assert result["payout_disbursed"] == 3300


# Insufficient funds
def test_insufficient_funds():
    result = apply_ledger_payout(400, 800)

    assert result == "ERROR_INSUFFICIENT_LEDGER_FUNDS"


# Lower boundary (0)
def test_zero_limit():
    with pytest.raises(ValueError):
        apply_ledger_payout(6000, 0)


# Negative value
def test_negative_payout():
    with pytest.raises(ValueError):
        apply_ledger_payout(6000, -50)


# Upper valid boundary (10000)
def test_upper_valid_limit():
    result = apply_ledger_payout(12000, 10000)

    assert result["status"] == "APPROVED"
    assert result["new_balance"] == 2000
    assert result["payout_disbursed"] == 10000


# Above upper boundary
def test_above_upper_limit():
    with pytest.raises(ValueError):
        apply_ledger_payout(15000, 12000)