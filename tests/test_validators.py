import pytest
from app.utils.validators import is_valid_username, is_valid_credit_card


@pytest.mark.parametrize("username,expected", [
    ("Bobby",   True),
    ("ab",      False),   # too short
    ("a" * 16,  False),   # too long
    ("has space", False),
])
def test_is_valid_username(username, expected):
    assert is_valid_username(username) is expected


@pytest.mark.parametrize("card,expected", [
    ("4111111111111111", True),
    ("4242424242424242", True),
    ("0000000000000000", False),
    ("",                False),
])
def test_is_valid_credit_card(card, expected):
    assert is_valid_credit_card(card) is expected
